"""Record linked phrases with Kokoro locally. The output contains synthetic speech only."""
import os
import subprocess
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS','3')
import soundfile as sf
from kokoro_onnx import Kokoro

# Sentence boundaries leave room for the cut, breath and final reveal.
lines=list(enumerate(['My friend left the server.', 'His character stayed.', 'I thought it was lag, until Finn sent me a message.', 'Why are you still here?', 'We built two note blocks outside our base.', "Two knocks meant it's me.", 'Three meant run.', 'I tapped mine twice.', "Finn didn't move.", 'His block answered anyway.', 'Then he sent me a screenshot.', 'Our street.', 'Same two blocks.', "Except on his screen, I was the one who'd left.", 'I asked what my character was doing.', 'He typed, walking towards me.', "I hadn't touched my keyboard.", 'Then his started walking too.', 'Both of us heard it.', 'Which block saves every heart from this fall?', "I'm dropping thirty two blocks, with no armour and no water.", 'First up, a hay bale.', 'That cost me two and a half hearts.', 'Honey looks softer.', 'Same tower, same fall, and exactly the same damage.', 'Now watch one layer of powder snow.', 'I sank right through it.', 'Look at my health.', 'Ten hearts.', 'But can I land on top without sinking?', "Let's try leather boots.", 'I still sank! But I kept every heart.']))
def main():
    repo = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
    files = ['kokoro-v1.0.onnx', 'voices-v1.0.bin']
    for name in files:
        if not Path(name).exists():
            subprocess.run(['curl', '-fsSL', '--retry', '3', repo + name, '-o', name], check=True)
    model = Kokoro(*files)
    Path('speech').mkdir(exist_ok=True)
    for idx, sentence in lines:
        samples, rate = model.create(sentence, voice=('am_michael' if idx in (3,15) else 'af_heart'), lang='en-us',
                                     speed=(.96 if idx<8 else .91) if idx<19 else 1.09)
        print(idx, len(samples)/rate, sentence, flush=True)
        sf.write(f'speech/{idx:02}.wav', samples, rate)

if __name__ == '__main__':
    main()

