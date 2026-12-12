"""Record linked phrases with Kokoro locally. The output contains synthetic speech only."""
import os
import subprocess
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS','3')
import soundfile as sf
from kokoro_onnx import Kokoro

# Sentence boundaries leave room for the cut, breath and final reveal.
lines=list(enumerate([
 "This entire Minecraft village was copying me.",
 "I walked forward. So did they.",
 "I pulled out an apple.",
 "Three more apples.",
 "A diamond? Same thing.",
 "So I put everything away.",
 "Watch the one in red.",
 "He took out a poppy.",
 "My hand was empty.",
 "Then... there it was.",
 "I didn't even have a poppy.",
 "He turned around.",
 "I took my hands off the keyboard.",
 "And I followed him."
]))
def main():
    repo = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
    files = ['kokoro-v1.0.onnx', 'voices-v1.0.bin']
    for name in files:
        if not Path(name).exists():
            subprocess.run(['curl', '-fsSL', '--retry', '3', repo + name, '-o', name], check=True)
    model = Kokoro(*files)
    Path('speech').mkdir(exist_ok=True)
    for idx, sentence in lines:
        samples, rate = model.create(sentence, voice='af_heart', lang='en-us',
                                     speed=.99 if idx<8 else .89)
        print(idx, len(samples)/rate, sentence, flush=True)
        sf.write(f'speech/{idx:02}.wav', samples, rate)

if __name__ == '__main__':
    main()
