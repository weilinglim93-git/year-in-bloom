# "Year in Bloom: calm loop" - an original piece generated from code for the app (so we own it; no licence needed).
# 4 slow chords (Dmaj7 - Bm9 - Gmaj7 - A6sus), soft pad + sparse kalimba-like notes + simple room echo. Seamless 48s loop.
import numpy as np, wave, sys
SR=22050; BPM=60; BAR=4.0  # seconds per chord
CH=[[50,57,61,66,69],[47,54,61,62,66],[43,55,59,62,66],[45,52,57,59,64]]  # midi
MEL=[[(0,74),(1.5,73),(2.5,69)],[(0.5,71),(2,73)],[(0,74),(1,78),(2.5,76)],[(1,73),(2.5,69)],
     [(0,69),(1.5,71),(3,73)],[(0.5,74),(2,71)],[(0,71),(1.5,74),(2.5,78)],[(1,76),(3,73)],
     [(0,74),(2,69)],[(0.5,73),(2.5,71)],[(0,74),(1.5,76)],[(1,73)]]
f=lambda m:440*2**((m-69)/12)
N=len(MEL); T=N*BAR; n=int(T*SR); t=np.arange(n)/SR
out=np.zeros(n)
def add(sig,start):
    i=int(start*SR)%n; L=len(sig)
    a=min(L,n-i); out[i:i+a]+=sig[:a]
    if L>a: out[:L-a]+=sig[a:]
# pad: each chord 6s long with 2s crossfade, detuned sines + soft triangle, lowpassed by nature
for b in range(N):
    notes=CH[b%4]; L=int((BAR+2.5)*SR); tt=np.arange(L)/SR
    env=np.minimum(1,tt/2.0)*np.minimum(1,(BAR+2.5-tt)/2.5)
    s=np.zeros(L)
    for k,m in enumerate(notes):
        fr=f(m); a=0.16 if k else 0.22
        s+=a*(np.sin(2*np.pi*fr*tt)+0.6*np.sin(2*np.pi*fr*1.003*tt+1)+0.5*np.sin(2*np.pi*fr*0.997*tt+2))/2.1
        s+=a*0.08*np.sin(2*np.pi*2*fr*tt)
    trem=1+0.08*np.sin(2*np.pi*0.18*tt+b)
    add(s*env*trem*0.5,b*BAR-1.0)
# kalimba-like plucks
for b,bar in enumerate(MEL):
    for (o,m) in bar:
        L=int(3.5*SR); tt=np.arange(L)/SR; fr=f(m)
        env=(1-np.exp(-tt*120))*np.exp(-tt*1.6)
        s=(np.sin(2*np.pi*fr*tt)+0.25*np.sin(2*np.pi*fr*2.01*tt)*np.exp(-tt*4)+0.1*np.sin(2*np.pi*fr*3.98*tt)*np.exp(-tt*8))*env*0.22
        add(s,b*BAR+o)
# echo (circular so the loop stays seamless)
wet=np.zeros(n)
for d,g in [(0.37,0.35),(0.74,0.2),(1.11,0.12),(1.6,0.07)]:
    wet+=g*np.roll(out,int(d*SR))
mix=out+wet
mix=np.convolve(mix,np.ones(3)/3,'same')  # gentle smoothing
mix/=np.abs(mix).max(); mix*=0.42
pcm=(mix*32767).astype(np.int16)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print('seconds',T)
