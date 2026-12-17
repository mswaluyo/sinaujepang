import glob, os, json, sys
import subprocess
import soundfile as sf
import numpy as np
from faster_whisper import WhisperModel

print("Loading faster-whisper model (small)...")
model = WhisperModel("small", device="cpu", compute_type="int8")

audio_dir = r"public\assets\quizzes\kudamono2612-quiz\audio"
audios = sorted(glob.glob(os.path.join(audio_dir, "*.m4a")))

results = {}

for audio_path in audios:
    fname = os.path.basename(audio_path)
    print(f"Converting and transcribing {fname}...")
    
    # Convert m4a to 16kHz wav mono temporary using ffmpeg
    wav_tmp = os.path.join(r"tools", fname.replace(".m4a", ".wav"))
    cmd = f'ffmpeg -y -i "{audio_path}" -ar 16000 -ac 1 "{wav_tmp}" -loglevel error'
    subprocess.run(cmd, shell=True, check=True)
    
    # Read audio array with soundfile to avoid PyAV issue
    data, orig_sr = sf.read(wav_tmp)
    if data.ndim > 1:
        data = data.mean(axis=1)
    data = data.astype(np.float32)
    
    segments, info = model.transcribe(data, language="ja", beam_size=5)
    text_list = []
    for s in segments:
        text_list.append(s.text.strip())
    full_text = " ".join(text_list)
    results[fname] = {
        'full_text': full_text,
        'segments': text_list
    }
    sys.stdout.buffer.write(f"Done {fname}: {full_text}\n".encode('utf-8'))
    sys.stdout.flush()
    if os.path.exists(wav_tmp):
        os.remove(wav_tmp)

with open(r"tools\kudamono_whisper_transcripts.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("Saved transcripts to tools/kudamono_whisper_transcripts.json")
