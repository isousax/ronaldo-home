# ouve os mp3 de novo e mostra o que o reconhecedor entendeu
import os,sys,subprocess,numpy as np,sherpa_onnx as S,soundfile as sf
D=os.environ.get('D','mp3'); R=S.OfflineRecognizer.from_whisper(encoder='m/sherpa-onnx-whisper-small/small-encoder.int8.onnx',decoder='m/sherpa-onnx-whisper-small/small-decoder.int8.onnx',tokens='m/sherpa-onnx-whisper-small/small-tokens.txt',language='pt',num_threads=4)
for k in sys.argv[1:]:
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'{D}/{k}.mp3','-ar','16000','o.wav']); a,_=sf.read('o.wav',dtype='float32'); st=R.create_stream(); st.accept_waveform(16000,np.pad(a,(0,12000))); R.decode_stream(st); print(k,'|',st.result.text.strip(),flush=True)
