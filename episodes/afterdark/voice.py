"""Record linked phrases with Kokoro locally. The output contains synthetic speech only."""
import os
import subprocess
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS','3')
import soundfile as sf
from kokoro_onnx import Kokoro

# Sentence boundaries leave room for the cut, breath and final reveal.
lines=list(enumerate(['My Minecraft statue moved while I was asleep.', 'I built it eight blocks from my bedroom window.', 'By morning, there were seven.', 'So I marked its feet with a line of red concrete.', 'Then I went to bed.', 'It was standing on the line.', 'Every night, it came one block closer.', 'Until it was right up against my window.', 'That night, I stayed awake.', 'For hours, neither of us moved.', 'Then I blinked.', 'I could see the roof of my house.', 'But my head wouldn’t turn.', 'Someone was in my room. Wearing my skin.', 'In his hand was my red concrete.', 'He marked the windowsill.', 'Then he went to bed.', 'Only one of these three walls can fool my alarm.', 'I jump. The sensor picks up my landing, and that lamp lights up.', 'First, a wall of glass.', 'Caught me instantly.', 'What about obsidian?', 'Same jump. Still caught.', 'Now try something soft. Just wool.', 'Nothing. The wool blocked the vibration.', 'But watch what happens if I leave one tiny gap.', 'Same wool, same jump.', 'Busted.']))
def main():
    repo = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
    files = ['kokoro-v1.0.onnx', 'voices-v1.0.bin']
    for name in files:
        if not Path(name).exists():
            subprocess.run(['curl', '-fsSL', '--retry', '3', repo + name, '-o', name], check=True)
    model = Kokoro(*files)
    Path('speech').mkdir(exist_ok=True)
    for idx, sentence in lines:
        samples, rate = model.create(sentence, voice='am_michael' if idx<17 else 'af_heart', lang='en-us',
                                     speed=.94 if idx<17 else 1.06)
        print(idx, len(samples)/rate, sentence, flush=True)
        sf.write(f'speech/{idx:02}.wav', samples, rate)

if __name__ == '__main__':
    main()

