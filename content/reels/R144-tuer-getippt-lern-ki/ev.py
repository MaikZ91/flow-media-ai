import json,random
random.seed(4);EV=[];K=[]
def tip(base,txt,a,b):
    n=len(txt)
    for i in range(1,n+1):
        t=round(a+(b-a)*(i-1)/max(1,n-1),3);EV.append([t,base+txt[:i]]);K.append(t)
def weg(base,txt,a,b):
    n=len(txt)
    for i in range(1,n+1):
        t=round(a+(b-a)*(i-1)/(n-1),3);EV.append([t,base+txt[:n-i]]);K.append(t)
EV.append([0,"Achtung,\nSelbst"]);tip("Achtung,\nSelbst","ständige!",.03,.33)
tip("","Alles selbst machen",.95,1.55)
tip("Alles selbst machen\n","kann zu Nebenwirkungen\nführen.",2.55,3.5)
EV.append([4.2,""])
json.dump(EV,open('ev.json','w'));json.dump(K,open('tasten.json','w'));open('ev.js','w').write('const EV='+json.dumps(EV,ensure_ascii=False))
