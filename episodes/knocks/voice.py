"""Record linked phrases with Kokoro locally. The output contains synthetic speech only."""
import os
import subprocess
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS','3')
import soundfile as sf
from kokoro_onnx import Kokoro

# Sentence boundaries leave room for the cut, breath and final reveal.
lines = [
 (0,"I found my own grave in Minecraft."),
 (1,"That's my username."),
 (2,"And that date? That's tomorrow."),
 (3,"I left a yellow flower on it."),
 (4,"Then I heard this."),
 (5,"It came from underneath."),
 (6,"I dug down."),
 (7,"There was a tunnel. It ran right under the path."),
 (8,"At the end, I looked up through the glass."),
 (9,"That's me."),
 (10,"Same scarf. Same yellow flower."),
 (11,"I tried to warn him."),
 (12,"So I knocked.")
]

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
