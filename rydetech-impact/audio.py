import numpy as np,wave
sr=44100;n=sr*4;t=np.arange(n)/sr;x=np.zeros(n)
rng=np.random.default_rng(1)
# 0-1s: rising sub swell
env=np.clip(t,0,1)**2*(t<1.0);x+=env*np.sin(2*np.pi*(40+30*t)*t)*0.5
# impact at 1.0s: pitch-dropping kick + noise crack
m=t>=1;e=t-1
x+=m*np.exp(-e*3.5)*np.sin(2*np.pi*(120*np.exp(-e*6)+38)*e)*1.0
x+=m*np.exp(-e*30)*rng.standard_normal(n)*0.6
# 1.8-3.0 rising shimmer
sh=((t>1.8)&(t<3.2))*np.clip((t-1.8)/1.2,0,1)
x+=sh*(np.sin(2*np.pi*(600+700*(t-1.8))*t)*0.08+rng.standard_normal(n)*0.03)
# 3.0 final deep hit
m2=t>=3.0;e2=t-3.0
x+=m2*np.exp(-e2*4)*np.sin(2*np.pi*(90*np.exp(-e2*5)+34)*e2)*0.9
x*=np.clip((4-t)/0.4,0,1)
x=np.tanh(x*1.3)*0.9
w=wave.open('audio.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
w.writeframes((x*32767).astype('<i2').tobytes());w.close()
