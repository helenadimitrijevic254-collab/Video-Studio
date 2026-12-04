import json,wave,numpy as np,re,subprocess
Z=json.load(open('/home/claude/aufzug/reels-studio/src/zeilen.json'))
T={}
def silben(w): return max(1,len(re.findall(r'[aeiouäöüy]+',w.lower())))
for z in Z:
    p='zeilen/'+z['datei'];w=wave.open(p);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
    dauer=len(x)/sr;hop=int(sr*0.01)
    r=np.array([np.sqrt((x[i:i+hop]**2).mean()) for i in range(0,len(x)-hop,hop)]);db=20*np.log10(r+1e-9);low=db<db.max()-35
    laut=np.where(~low)[0];a,e=laut[0]/100,(laut[-1]+1)/100
    runs=[];st=None
    for i,l in enumerate(low):
        if l and st is None: st=i
        if not l and st is not None:
            if i-st>=12 and st/100>a: runs.append((st/100,i/100))
            st=None
    text=(z.get('sprechtext') or z['text']).replace('*','').replace('„','').replace('“','')
    saetze=[s for s in re.split(r'(?<=[.!?,…])\s+',text) if s]
    # Satzgrenzen auf die längsten Pausen legen
    k=min(len(saetze)-1,len(runs))
    gr=sorted(sorted(runs,key=lambda r:r[1]-r[0],reverse=True)[:k])
    # Teile mit Pausen bilden: wenn weniger Pausen als Satzteile, Teile zusammenfassen
    teile=[];cur=[]
    # Satzteile auf k+1 Blöcke verteilen nach Silbenanteil
    if k==0: bloecke=[saetze]
    else:
        # einfache Zuordnung: Blockgrenzen an den Satzteil-Grenzen, deren Zeitpunkt (proportional) der Pause am nächsten liegt
        sil=np.array([sum(silben(w) for w in s.split()) for s in saetze],float);cum=np.cumsum(sil)/sil.sum()
        idx=[]
        for g0,g1 in gr:
            f=(g0-a)/(e-a);j=int(np.argmin([abs(c-f) if q not in idx else 9 for q,c in enumerate(cum[:-1])]));idx.append(j)
        idx=sorted(set(idx));bloecke=[];s0=0
        for j in idx: bloecke.append(saetze[s0:j+1]);s0=j+1
        bloecke.append(saetze[s0:]);gr=gr[:len(bloecke)-1]
    zeiten=[(a,gr[0][0] if gr else e)]+[(gr[i][1],gr[i+1][0] if i+1<len(gr) else e) for i in range(len(gr))]
    starts=[]
    for b,(t0,t1) in zip(bloecke,zeiten):
        ws=" ".join(b).split();sl=np.array([silben(w) for w in ws],float);c=np.concatenate([[0],np.cumsum(sl)[:-1]])/sl.sum()
        starts+=[round(t0+v*(t1-t0),3) for v in c]
    T[z['datei']]={'dauer':round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout),3),'woerter':starts}
    assert len(starts)==len(text.split()),z['datei']
json.dump(T,open('zeilen/timing.json','w'),indent=1)
print(T['07.wav'])
