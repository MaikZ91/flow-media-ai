#!/usr/bin/env python3
"""Alpha matte for a HeyGen clip without green screen (Video Agent: avatar on flat white).
Person segmentation (MediaPipe selfie_multiclass) + the flat white backdrop -> grayscale matte video.
Usage: python3 avatar_matte.py <avatar.mp4> <matte.mp4> <w:h:x:y crop>   (needs libegl1)"""
import os, subprocess, sys, urllib.request
import numpy as np, mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, ".cache"); os.makedirs(CACHE, exist_ok=True)
MODEL = os.path.join(CACHE, "selfie_multiclass_256x256.tflite")
if not os.path.exists(MODEL):
    urllib.request.urlretrieve("https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite", MODEL)
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=MODEL), output_confidence_masks=True, running_mode=vision.RunningMode.IMAGE))
def alpha(rgb):
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
    a = 1.0 - np.squeeze(r.confidence_masks[0].numpy_view())   # class 0 = background
    a = np.where((rgb.min(axis=2) > 238) & (a < 0.9), 0.0, a)   # flat white backdrop is never the person
    return np.clip((a - 0.35) / 0.4, 0, 1)
src, dst, crop = sys.argv[1:4]
w, h, x, y = map(int, crop.split(":"))
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"fps=25,crop={w}:{h}:{x}:{y}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{w}x{h}", "-r", "25", "-i", "-", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
prev = None
while True:
    b = dec.stdout.read(w * h * 3)
    if len(b) < w * h * 3: break
    a = alpha(np.frombuffer(b, np.uint8).reshape(h, w, 3))
    a = a if prev is None else 0.6 * a + 0.4 * prev; prev = a   # calm edge flicker
    enc.stdin.write((a * 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print("✓", dst)
