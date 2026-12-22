import numpy as np,subprocess,json
P=json.load(open('plan.json'));SR=48000;N=int(P['T']*SR);out=np.zeros(N);rng=np.random.default_rng(3)
def load(f,trim=True):
    af='silenceremove=start_periods=1:start_threshold=-45dB' if trim else 'anull'
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(r,np.float32).astype(float);
    e=np.where(np.abs(x)>.004)[0];x=x[:e[-1]+1] if len(e) else x
    return x/np.abs(x).max()
def put(x,t,g,mx=None):
    x=x.copy()
    if mx: x=x[:int(mx*SR)]
    f=min(len(x),int(.04*SR));x[-f:]*=np.linspace(1,0,f)
    i=int(t*SR);n=min(len(x),N-i);out[i:i+n]+=x[:n]*g
def pluck(fq,d=.3):
    t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*fq*t)+.35*np.sin(4*np.pi*fq*t))*np.exp(-t*13)
def scrape(d):
    n=int(d*SR);w=rng.standard_normal(n);w=np.convolve(w,np.ones(9)/9,'same')-np.convolve(w,np.ones(60)/60,'same')
    t=np.arange(n)/SR;return w*(.6+.4*np.sin(2*np.pi*34*t))*np.sin(np.pi*np.arange(n)/n)**.5/np.abs(w).max()

def tone(fs,d=.5,dec=7):
    t=np.arange(int(d*SR))/SR;return sum(np.sin(2*np.pi*f*t)*np.exp(-t*dec) for f in fs)/len(fs)
def thud():
    t=np.arange(int(.28*SR))/SR;return np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-t*16)+.35*rng.standard_normal(len(t))*np.exp(-t*60)
seq=[392,494,587,494,440,523,659,523];up=[523,659,784,659,587,698,880,698]
for k in range(200):
    t=.05+k*.24
    if t>P['T']-.7:break
    if P['zero']-.05<t<P['d']or P['same']-.05<t<P['e']:continue
    q=up if t>=P['e'] else seq
    put(pluck(q[k%8]/2 if k%2==0 else q[k%8]),t,.13)
    if t>=P['e'] and k%2==0: put(thud(),t,.10)
put(scrape(.7),0,.30)
for k in ['x1','x2','x3']: put(scrape(.14),P[k],.45);put(tone([196,185],.22,10),P[k]+.03,.45)
put(load('sfx/744.mp3'),P['zero']-.02,.38,.55);put(thud(),P['zero'],.8)
put(load('sfx/1490.mp3'),P['c']-.12,.4,.6);put(load('sfx/2894.mp3'),P['c']+.02,.45,.7)
for i,k in enumerate(['k1','k2','k3']): put(load('sfx/2364.mp3'),P[k],.5,.4);put(tone([[523],[659],[784]][i]+[[1046],[1318],[1568]][i],.5),P[k],.40)
put(thud(),P['same'],1.0);put(tone([1046,1318,1568],.8,5),P['same']+.05,.42)
put(load('sfx/1490.mp3'),P['e']-.12,.4,.6);put(thud(),P['e'],.9);put(tone([523,659,784,1046],1.0,4),P['e'],.5);put(tone([784,988,1175],.7,5),P['e']+.45,.42)
for x in [P['f'],P['f']+.3,P['f']+.52,P['f']+.74,P['cta'],P['cta']+.45]: put(load('sfx/2364.mp3'),x,.42,.4)
put(tone([784,1046,1318],.9,5),P['cta']+.45,.38)
out=np.tanh(out*.95);(out*.9).astype(np.float32).tofile('a.f32')
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 1 -i a.f32 -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -ac 2 a.wav',shell=True)
