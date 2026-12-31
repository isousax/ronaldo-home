# grava cada cena em mp3 e escreve os tempos das frases (narr.json). uso: grava.py [cena...]
import numpy as np,soundfile as sf,json,os,sys,subprocess,librosa,difflib,re,sherpa_onnx as S
from gera import *; from texto import N
VOZ,VEL=3,1.08; os.makedirs('mp3',exist_ok=True); t=make('sup'); R=None
R=S.OfflineRecognizer.from_whisper(encoder='m/sherpa-onnx-whisper-small/small-encoder.int8.onnx',decoder='m/sherpa-onnx-whisper-small/small-decoder.int8.onnx',tokens='m/sherpa-onnx-whisper-small/small-tokens.txt',language='pt',num_threads=4)
J=json.load(open('narr.json')) if os.path.exists('narr.json') else {}
lim=lambda s:re.sub(r'[^a-zà-ú0-9 ]','',s.lower())
def apara(a,sr):
    i=np.where(np.abs(a)>.012)[0]; return a[max(0,i[0]-int(.03*sr)):i[-1]+int(.09*sr)]
def ouve(a,sr):
    w=np.pad(librosa.resample(a,orig_sr=sr,target_sr=16000),(4000,12000)); st=R.create_stream(); st.accept_waveform(16000,w); R.decode_stream(st); return st.result.text.strip()
for k,F in N.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    sr=44100; o=[np.zeros(int(.45*sr),np.float32)]; pos=.45; T=[]
    for l,f in F:
        best=None
        for tent in range(2):      # a voz sorteia a entonacao: fica a leitura que o reconhecedor entende melhor
            a,sr=fala(t,'sup',f,VOZ,VEL,8); a=apara(a,sr); x=ouve(a,sr); q=max(difflib.SequenceMatcher(None,lim(x),lim(z)).ratio() for z in(l,f))
            if not best or q>best[0]: best=(q,a,x)
            if q>.9: break
        q,a,x=best; T.append([round(pos,2),l]); o+=[a,np.zeros(int(.38*sr),np.float32)]; pos+=len(a)/sr+.38
        print(k,round(q,2),round(len(a)/sr,1),x if q<.97 else '',flush=True)
    y=np.concatenate(o); sf.write('t.wav',y,sr); subprocess.run(['ffmpeg','-y','-v','error','-i','t.wav','-af','highpass=f=70,loudnorm=I=-17:TP=-1.5:LRA=9','-ar','44100','-ac','1','-b:a','64k',f'mp3/{k}.mp3'],check=True)
    J[k]=[round(len(y)/sr-.38,2),T]
J={k:J[k] for k in N}; json.dump(J,open('narr.json','w'),ensure_ascii=False); print('total',round(sum(v[0] for v in J.values())),'s'); os.system('du -sh mp3')
