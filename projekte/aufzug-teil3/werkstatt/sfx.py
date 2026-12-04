import numpy as np, wave, sys, os
SR=44100; OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
rng=np.random.default_rng(1)
def save(n,x):
    x=x/ (np.abs(x).max()+1e-9)*0.9
    w=wave.open(os.path.join(OUT,n),'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
def t(d): return np.arange(int(SR*d))/SR
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x);acc=0.0
    for i,v in enumerate(x): acc+=a*(v-acc);y[i]=acc
    return y
# Handy vibriert: 2 Brumm-Stöße
d=t(1.3);x=np.zeros_like(d)
for s0 in (0.0,0.65):
    m=(d>=s0)&(d<s0+0.45)
    env=np.clip((d-s0)/0.02,0,1)*np.clip((s0+0.45-d)/0.03,0,1)
    x+=m*env*(np.sign(np.sin(2*np.pi*155*d))*0.5+np.sin(2*np.pi*310*d)*0.3)*(0.8+0.2*np.sin(2*np.pi*23*d))
save("vibration.wav",lp(x,0.25))
# Telefon-Rauschen mit Knistern
d=t(3.0);n=rng.standard_normal(len(d));n=n-lp(n,0.05);n=lp(n,0.35)
cr=(rng.random(len(d))<0.0006)*rng.standard_normal(len(d))*6
env=np.clip(d/0.1,0,1)*np.clip((3.0-d)/0.4,0,1)*(0.7+0.3*np.sin(2*np.pi*0.7*d))
save("rauschen.wav",(n*0.5+lp(cr,0.5))*env)
# Knarzen (Holz): Impulsfolge mit wechselnder Rate durch Resonanzen
d=t(1.8);x=np.zeros_like(d);ph=0.0
rate=40+35*np.sin(2*np.pi*0.9*d)+rng.standard_normal(len(d))*3
env=np.clip(d/0.15,0,1)*np.clip((1.8-d)/0.4,0,1)*(0.6+0.4*np.sin(2*np.pi*1.3*d+1))
for i in range(len(d)):
    ph+=rate[i]/SR
    if ph>=1: ph-=1;x[i]=1
y=np.zeros_like(x)
for f,q in ((420,0.995),(780,0.993),(1300,0.99)):
    w=2*np.pi*f/SR;a1=2*q*np.cos(w);a2=-q*q;y1=y2=0.0;out=np.empty_like(x)
    for i,v in enumerate(x): y0=v+a1*y1+a2*y2;out[i]=y0;y2=y1;y1=y0
    y+=out
save("knarzen.wav",y*env)
# Tiefer Schlag (Stinger)
d=t(2.5);f=55*np.exp(-d*1.2)+30
boom=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-d*1.6)
hit=lp(rng.standard_normal(len(d)),0.08)*np.exp(-d*6)*0.6
save("schlag.wav",boom+hit)
# Wind / Haus-Atmo 20 s (loopbar weich)
d=t(20);n=lp(rng.standard_normal(len(d)),0.02);n=lp(n,0.03)
mod=0.6+0.4*np.sin(2*np.pi*d/20*3)*np.sin(2*np.pi*d/20)
fade=np.clip(d/1.5,0,1)*np.clip((20-d)/1.5,0,1)
save("wind.wav",n*mod*fade)
# Uhr-Ticken 1 s
d=t(1.0);x=np.zeros_like(d)
for s0 in (0.0,0.5):
    m=d>=s0;x+=m*np.sin(2*np.pi*2400*(d-s0))*np.exp(-(d-s0)*400)*(1 if s0==0 else 0.7)
save("ticken.wav",x)
print("ok")

# --- Erzähl-Stil ---
# Raumton: leises, tiefes Rauschen mit langsamem Schwanken
d=t(12.0);n=rng.standard_normal(len(d));n=lp(lp(n,0.02),0.05)
save("raumton.wav",n*(0.85+0.15*np.sin(2*np.pi*0.13*d))*0.6)
# Papier: kurzes Rascheln
d=t(0.7);n=rng.standard_normal(len(d));n=n-lp(n,0.2)
env=np.zeros_like(d)
for s0,l in ((0.0,0.18),(0.22,0.12),(0.38,0.25)):
    env+=np.clip((d-s0)/0.01,0,1)*np.clip((s0+l-d)/l,0,1)*(0.6+0.4*rng.random())
save("papier.wav",n*env*(0.5+0.5*np.abs(np.sin(2*np.pi*37*d))))

# --- Aufzug ---
# Ding: zwei weiche Glockentöne
d=t(1.6);x=np.zeros_like(d)
for s0,f in ((0.0,1318.5),(0.28,1046.5)):
    m=d>=s0;e=np.exp(-(d-s0)*3.2)*m
    x+=e*(np.sin(2*np.pi*f*(d-s0))+0.3*np.sin(2*np.pi*f*2.01*(d-s0))+0.15*np.sin(2*np.pi*f*3.0*(d-s0)))
save("ding.wav",x)
# Aufzugtür: gedämpftes Gleiten + leiser Anschlag
d=t(1.4);n=rng.standard_normal(len(d));n=lp(n,0.03)
env=np.clip(d/0.15,0,1)*np.clip((1.1-d)/0.2,0,1)
x=n*env*0.8+np.sin(2*np.pi*60*d)*env*0.2
k=(d>1.1)&(d<1.25);x+=k*np.exp(-(d-1.1)*30)*np.sin(2*np.pi*95*d)*0.8
save("aufzugtuer.wav",x)
# Schnelle Schritte auf der Treppe
d=t(2.4);x=np.zeros_like(d)
for i in range(9):
    s0=0.05+i*0.25;m=(d>=s0);e=np.exp(-(d-s0)*40)*m
    x+=e*lp(rng.standard_normal(len(d)),0.15)*(0.7+0.3*rng.random())+e*np.sin(2*np.pi*80*(d-s0))*0.6
save("schritte.wav",x)
