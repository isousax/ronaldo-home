import sherpa_onnx as S, soundfile as sf, numpy as np
def make(eng):
    if eng=='sup':
        D='m/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
        m=S.OfflineTtsModelConfig(supertonic=S.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=4)
    elif eng=='kok':
        D='m/kokoro-multi-lang-v1_0/'
        m=S.OfflineTtsModelConfig(kokoro=S.OfflineTtsKokoroModelConfig(model=D+'model.onnx',voices=D+'voices.bin',tokens=D+'tokens.txt',data_dir=D+'espeak-ng-data',lang='pt-br'),num_threads=4)
    else:
        D='m/vits-piper-pt_BR-faber-medium/'
        m=S.OfflineTtsModelConfig(vits=S.OfflineTtsVitsModelConfig(model=D+'pt_BR-faber-medium.onnx',tokens=D+'tokens.txt',data_dir=D+'espeak-ng-data'),num_threads=4)
    return S.OfflineTts(S.OfflineTtsConfig(model=m))
def fala(t,eng,txt,sid=0,speed=1.0,steps=16):
    if eng=='sup':
        g=S.GenerationConfig(); g.sid=sid; g.num_steps=steps; g.speed=speed; g.extra['lang']='pt'; a=t.generate(txt,g)
    else: a=t.generate(txt,sid=sid,speed=speed)
    return np.array(a.samples,dtype=np.float32),a.sample_rate
