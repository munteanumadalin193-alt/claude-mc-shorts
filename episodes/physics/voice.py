"""Record linked phrases with Kokoro locally. The output contains synthetic speech only."""
import os
import subprocess
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS','3')
import soundfile as sf
from kokoro_onnx import Kokoro

# Sentence boundaries leave room for the cut, breath and final reveal.
lines=list(enumerate([
 "Minecraft logic makes zero sense, and it actually saves your life.",
 "First, take your boat out of the water.",
 "On packed ice, it flies. On blue ice, it's almost twice as fast.",
 "That's your new highway.",
 "Next, jump onto slime.",
 "You bounce, and take zero fall damage.",
 "Hold shift on landing, and the bounce is gone.",
 "Finally, try sleeping in the Nether.",
 "Boom. Beds explode in the End, too.",
 "So keep your bed in the Overworld.",
 "And that's why",
 "Ouch. You still take fall damage."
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
                                     speed=1.13)
        print(idx, len(samples)/rate, sentence, flush=True)
        sf.write(f'speech/{idx:02}.wav', samples, rate)

if __name__ == '__main__':
    main()
