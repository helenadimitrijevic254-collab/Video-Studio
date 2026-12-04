import json, numpy as np, wave, sys, subprocess
zeilen=json.load(open('/home/claude/aufzug/reels-studio/src/zeilen.json'))
def lade(f):
    w=wave.open(f);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;return x,sr
def pausen(x,sr):
    hop=int(sr*0.01);rms=np.array([np.sqrt((x[i:i+hop]**2).mean()) for i in range(0,len(x)-hop,hop)])
    db=20*np.log10(rms+1e-9);th=db.max()-38;low=db<th;runs=[];st=None
    for i,l in enumerate(low):
        if l and st is None: st=i
        if not l and st is not None:
            if i-st>=10: runs.append((st/100,i/100))
            st=None
    laut=np.where(~low)[0]
    return runs, laut[0]/100, (laut[-1]+1)/100
out={}
for stimme,datei in (("erzaehlerin","erz.wav"),("hausmeister","haus.wav"),("lotte","lotte.wav")):
    Z=[z for z in zeilen if z["stimme"]==stimme]
    texte=[(z.get("sprechtext") or z["text"]).replace("*","").replace("„","").replace("“","") for z in Z]
    x,sr=lade(datei);P,a,e=pausen(x,sr)
    n=len(Z);L=np.array([len(t) for t in texte],float)
    sprech=(e-a)-0.0;rate=sprech/L.sum()
    # DP über Kandidaten
    C=[(p0,p0+d) for p0,d in [(s,b-s) for s,b in P] if a<p0<e]
    m=len(C);INF=1e18
    def seg(s,t,i): return ((t-s)-L[i]*rate)**2
    # dp[i][j]: Zeile i endet an Pause j
    starts=[a]+[c[1] for c in C];ends=[c[0] for c in C]+[e]
    dp=np.full((n,m+1),INF);bk=np.zeros((n,m+1),int)
    for j in range(m+1):
        dp[0][j]=seg(a,ends[j],0)-(0 if j==m else 2*(C[j][1]-C[j][0]))
    for i in range(1,n):
        for j in range(i,m+1):
            best=INF;bj=-1
            for k in range(i-1,j):
                v=dp[i-1][k]+seg(starts[k+1],ends[j],i)-(0 if j==m else 2*(C[j][1]-C[j][0]))
                if v<best: best,bj=v,k
            dp[i][j]=best;bk[i][j]=bj
    j=m;cuts=[]
    for i in range(n-1,0,-1):
        k=bk[i][j];cuts.append(k);j=k
    cuts=cuts[::-1]
    segs=[];s=a
    for k in cuts: segs.append((s,C[k][0]));s=C[k][1]
    segs.append((s,e))
    for z,t,(s0,s1) in zip(Z,texte,segs):
        s0=max(0,s0-0.04);s1=min(len(x)/sr,s1+0.08)
        subprocess.run(["ffmpeg","-v","error","-y","-i",datei,"-ss",f"{s0:.3f}","-to",f"{s1:.3f}","-af","afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse","-ar","44100",f"/home/claude/el/zeilen/{z['datei']}"],check=True)
        print(z["datei"],stimme,f"{s1-s0:.2f}s erwartet {len(t)*rate:.2f}s",t[:60])
