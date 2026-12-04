import sys,wave,numpy as np
w=wave.open(sys.argv[1]);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)
fs=[]
for i in range(0,len(x)-2048,512):
    fr=x[i:i+2048]
    if np.abs(fr).mean()<600: continue
    ac=np.correlate(fr,fr,'full')[2047:];lo,hi=int(sr/450),int(sr/70);l=lo+np.argmax(ac[lo:hi])
    if ac[l]>0.4*ac[0]: fs.append(sr/l)
fs=np.array(fs)
env=np.convolve(np.abs(x),np.ones(441)/441,'same')[::220];env=np.convolve(env,np.ones(5)/5,'same');th=np.percentile(env,40)
pk=[i for i in range(1,len(env)-1) if env[i]>env[i-1] and env[i]>=env[i+1] and env[i]>th*1.3]
m=[];[m.append(p) for p in pk if not m or p-m[-1]>10]
speech=(env>th).sum()/100
print(sys.argv[1].split('/')[-1],"pitch",int(np.median(fs)),"p10",int(np.percentile(fs,10)),"p90",int(np.percentile(fs,90)),"rate",round(len(m)/speech,2))
