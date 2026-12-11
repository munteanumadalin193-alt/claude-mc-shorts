"""Record linked phrases with Kokoro locally. The output contains synthetic speech only."""
import os
import subprocess
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS','3')
import soundfile as sf
from kokoro_onnx import Kokoro

# Sentence boundaries leave room for the cut, breath and final reveal.
lines = [
    (0, 'My friend went A F K for five minutes.'),
    (2, "I made it look like he'd been gone a hundred years."),
    (4, 'I tore the roofs off the village, let vines swallow his house,'),
    (6, 'and planted a forest right on top of his farm.'),
    (8, 'Then I built him a statue.'),
    (9, 'Our founder.'),
    (10, 'Last seen in twenty twenty-six.'),
    (11, 'I even built a museum for his first wooden pickaxe.'),
    (13, 'When he came back, he took a few steps,'),
    (15, 'looked up at the statue, and checked the date.'),
    (17, 'Then he looked in his chest.'),
    (18, 'There was a book inside.'),
    (19, "I didn't put that there."),
    (20, "You're not the first one..."),
    (21, 'to wake up.')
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
                                     speed=1.07 if idx<17 else .96)
        print(idx, len(samples)/rate, sentence, flush=True)
        sf.write(f'speech/{idx:02}.wav', samples, rate)

if __name__ == '__main__':
    main()
