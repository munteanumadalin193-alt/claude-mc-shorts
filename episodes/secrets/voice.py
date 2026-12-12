"""Record linked phrases with Kokoro locally. The output contains synthetic speech only."""
import os
import subprocess
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS','3')
import soundfile as sf
from kokoro_onnx import Kokoro

# Sentence boundaries leave room for the cut, breath and final reveal.
lines=list(enumerate([
 "Four Minecraft secrets. Can you hear the last one?",
 "An evoker spots a blue sheep outside combat.",
 "Wololo!",
 "Red sheep. That's a hidden tribute to Age of Empires.",
 "In Java, curing a zombie villager normally takes three to five minutes.",
 "Nearby beds and iron bars can shave seconds off.",
 "Only fourteen blocks count.",
 "Before Pocket Edition had the Nether, you could bring it to you.",
 "Gold, cobblestone, and a reactor core summoned a giant netherrack tower in the Overworld.",
 "And those Enderman sounds? Some sound like English played backwards.",
 "Try this.",
 "Hiya!",
 "Flip it.",
 "Hear it? Now you know"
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
                                     speed=1.06 if idx not in (2,11) else .86)
        print(idx, len(samples)/rate, sentence, flush=True)
        sf.write(f'speech/{idx:02}.wav', samples, rate)

if __name__ == '__main__':
    main()
