# Trilha original sintetizada (sem direito autoral): batida a 90 bpm, com um clique em cada troca de arte.
import numpy as np, wave, os
R=44100; B=60/90; D=18; o=np.zeros(R*D+R); rng=np.random.default_rng(3)
def add(s,b,g=1):
    i=int(b*B*R); n=min(len(s),len(o)-i); o[i:i+n]+=s[:n]*g
def t(d): return np.arange(int(d*R))/R
def bumbo(): x=t(.32); return np.sin(2*np.pi*(48*x+ 9*(1-np.exp(-x*28))))*np.exp(-x*11)
def chimb(d=.05): x=t(d); return np.diff(rng.normal(0,1,len(x)+1))*np.exp(-x*(4/d))*.5
def palma(): x=t(.2); n=np.diff(rng.normal(0,1,len(x)+1)); return n*(np.exp(-x*26)+.6*np.exp(-np.abs(x-.012)*300))*.5
def nota(f,d=.45,k=7): x=t(d); return (np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)*np.exp(-x*9)+.12*np.sin(6*np.pi*f*x)*np.exp(-x*14))*np.exp(-x*k)*np.minimum(1,x*400)
def estalo(): x=t(.09); return np.sin(2*np.pi*(500*x+ 3500*x*x*2))*np.exp(-x*45)
def vento(d=.5): x=t(d); n=np.convolve(rng.normal(0,1,len(x)),np.ones(14)/14,'same'); return n*np.sin(np.pi*x/d)**2
hz=lambda m:440*2**((m-69)/12)
ac=[(45,[60,64,67,71]),(50,[60,65,69,72]),(43,[59,62,65,69]),(48,[59,64,67,72])]   # Am7 Dm7 G7 C
for c in range(0,27,2):
    r,ns=ac[(c//2)%4]; cheio=c>=7-1
    for k,off in enumerate([0,.75,1.5]): add(sum(nota(hz(n),.5,6) for n in ns),c+off,.055 if cheio else .04)
    if cheio:
        add(nota(hz(r-12+12),.5,5),c,.3); add(nota(hz(r),.3,8),c+.75,.2); add(nota(hz(r+7),.3,8),c+1.5,.2)
for b in range(27):
    if b>=7 and b<25:
        add(bumbo(),b,.75)
        if b%2: add(palma(),b,.28)
        for q in(.5,.75) : add(chimb(),b+q,.10)
    elif b<7: add(chimb(),b+.5,.07)
add(vento(),1.7,.5); add(estalo(),3.05,.35); add(estalo(),5.5,.4); add(vento(.3),6.7,.4)
for k in range(9): add(estalo(),7+k,.5)
for k in range(9): add(estalo(),16+k*.09,.22)
add(vento(),20.2,.5)
for n in (60,64,67,72): add(nota(hz(n),1.6,2),25,.09)
o=o[:R*D]; o[-int(.5*R):]*=np.linspace(1,0,int(.5*R)); o=np.tanh(o*1.3); o*=.82/np.abs(o).max()
with wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'trilha.wav'),'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes())
