import cv2,numpy as np,os,sys,glob
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
from post import load,grade
from zwi import mid
W,H=1080,1920;FPS=24;BT=.3947
CUT=[('A',0,8),('B',8,14),('C',14,21),('D',21,27),('E',27,36)]
END=36*BT;N=round(END*FPS)
BL=(74,120,255);WH=(255,255,255)
O=lambda s:ImageFont.truetype('Oswald700.ttf',s); M=lambda s:ImageFont.truetype('Montserrat600.ttf',s)
def track(d,xy,t,f,fill,sp):
    w=sum(d.textlength(c,font=f)+sp for c in t)-sp; x=xy[0]-w/2
    for c in t: d.text((x,xy[1]),c,font=f,fill=fill,anchor='ls'); x+=d.textlength(c,font=f)+sp
def line(d,y,parts,f):   # parts: [(text,color)]
    w=sum(d.textlength(t,font=f) for t,_ in parts); x=(W-w)/2
    for t,c in parts: d.text((x,y),t,font=f,fill=(*c,255),anchor='ls'); x+=d.textlength(t,font=f)
def layer(fn):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); fn(ImageDraw.Draw(im)); a=np.array(im).astype(np.float32)/255
    al=a[...,3]; sh=np.clip(cv2.GaussianBlur(al,(0,0),16)*1.1,0,.6); return a[...,:3][...,::-1],al,sh
g=(214,220,228,255)
T={
'A1':layer(lambda d:(track(d,(540,300),'KI-DUELL · IN BLENDER',M(33),g,5),line(d,470,[('GPT-ADA',WH)],O(170)))),
'A2':layer(lambda d:(line(d,560,[('GEGEN',(190,198,208))],O(62)),line(d,725,[('OPUS 5.6.',BL)],O(170)))),
'A3':layer(lambda d:line(d,850,[('Eins davon darfst du nicht fahren.',WH)],O(60))),
'B1':layer(lambda d:(line(d,430,[('GPT-ADA?',WH)],O(170)),line(d,560,[('Bisher nur für',WH)],O(84)),line(d,665,[('ausgewählte Firmen.',WH)],O(84)))),
'C1':layer(lambda d:(line(d,430,[('OPUS 5.6?',BL)],O(170)),line(d,560,[('Kannst du heute',WH)],O(84)),line(d,665,[('schon nutzen.',WH)],O(84)),track(d,(540,745),'MIT CLAUDE-ABO, OHNE EINLADUNG',M(30),g,3))),
'D1':layer(lambda d:(track(d,(540,300),'UND ÜBRIGENS',M(33),g,5),line(d,425,[('Diesen Film hat',WH)],O(104)),line(d,555,[('OPUS 5.6',BL),(' gebaut.',WH)],O(104)))),
'D2':layer(lambda d:track(d,(540,640),'KAMERA, LICHT, REGEN: ALLES CODE',M(32),g,3)),
'E1':layer(lambda d:(line(d,900,[('Das beste Werkzeug?',WH)],O(98)),line(d,1020,[('Das, mit dem du',WH)],O(98)),line(d,1140,[('heute',BL),(' anfängst.',WH)],O(98)))),
'E2':layer(lambda d:(d.rounded_rectangle((190,1220,890,1312),46,fill=(47,91,255,255)),d.text((540,1266),'5-Tage Focus-Challenge',font=O(48),fill=(255,255,255,255),anchor='mm'),track(d,(540,1370),'KOSTENLOS · LINK IN DER BIO',M(29),g,3),line(d,1500,[('Team Ada oder Team Opus?',WH)],O(62)))),
}
c=Image.open('maik_kreis.jpg').convert('RGB').resize((330,330),Image.LANCZOS); mk=Image.new('L',(1320,1320),0); ImageDraw.Draw(mk).ellipse((0,0,1319,1319),fill=255); mk=mk.resize((330,330),Image.LANCZOS)
ci=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(ci).ellipse((371,411,709,749),fill=(255,255,255,255)); ci.paste(c,(375,415),mk); ca=np.array(ci).astype(np.float32)/255
T['E0']=(ca[...,:3][...,::-1],ca[...,3],np.clip(cv2.GaussianBlur(ca[...,3],(0,0),16),0,.6))
# name, start beat, end beat
SH=[('A1',-2,8),('A2',0,8),('A3',3,8),('B1',8,14),('C1',14,21),('D1',21,27),('D2',23,27),('E0',27,99),('E1',27.5,99),('E2',30,99)]
def put(fr,k,a,dy):
    c,al,sh=T[k]
    if dy: Mx=np.float32([[1,0,0],[0,1,dy]]); c,al,sh=[cv2.warpAffine(x,Mx,(W,H)) for x in(c,al,sh)]
    fr*=(1-sh*a)[...,None]; A=(al*a)[...,None]; fr*=(1-A); fr+=c*A
def frame(i,test=False):
    t=i/FPS; b=t/BT
    s,b0,b1=[x for x in CUT if x[1]<=b+1e-6][-1]; f=round((t-b0*BT)*FPS)
    if s=='E':
        im,mi=load(sorted(glob.glob('film/D*.exr'))[-1]); im=cv2.GaussianBlur(im,(0,0),9)*.42
    else:
        q=lambda k:f'film/{s}{k:04d}.exr'
        if os.path.exists(q(f)): im,mi=load(q(f))
        elif os.path.exists(q(f-1)) and os.path.exists(q(f+1)): im,mi=mid(load(q(f-1)),load(q(f+1)))
        else:
            while not os.path.exists(q(f)) and f>0: f-=1
            im,mi=load(q(f))
    fr=grade(im,mi,t,(W,H),seed=i,ra=.8).astype(np.float32)/255
    if b>=8 and f<3 and s!='E': fr=fr+(1-fr)*(.35*(1-f/3))
    if s!='E': yy=np.clip(1-np.arange(H)/1000,0,1)[:,None,None]; fr*=1-.30*yy
    fr=fr.astype(np.float32)
    for k,a,z in SH:
        if a<=b<z:
            u=min(1,(b-a)*BT/.2); u=1-(1-u)**3; put(fr,k,u,(1-u)*34)
    return (np.clip(fr,0,1)*255).astype(np.uint8)
def job(i): cv2.setNumThreads(1); cv2.imwrite(f'out/{i:04d}.png',frame(i),[cv2.IMWRITE_PNG_COMPRESSION,1]); return i
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    if len(sys.argv)>1 and sys.argv[1]=='t':
        cv2.imwrite('kt.jpg',np.hstack([cv2.resize(frame(round(float(b)*BT*FPS)),(432,768),interpolation=cv2.INTER_AREA) for b in sys.argv[2:]]))
    else:
        with ProcessPoolExecutor(4,mp_context=__import__('multiprocessing').get_context('spawn')) as ex: print(len(list(ex.map(job,range(N),chunksize=6))),'frames')
