"""Record linked phrases with Kokoro locally. The output contains synthetic speech only."""
import os
import subprocess
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS','3')
import soundfile as sf
from kokoro_onnx import Kokoro

# Sentence boundaries leave room for the cut, breath and final reveal.
lines=list(enumerate([
 "Four Minecraft facts that sound completely fake, yet are one hundred percent real.",
 "First, gold tools are actually the fastest in the game,",
 "mining blocks even faster than Netherite. They just break in two seconds.",
 "Second, half of all snow igloos have a secret basement hidden right under the carpet,",
 "complete with a golden apple and a caged zombie villager.",
 "Third, if you throw enough eggs, you'll witness a one in two hundred and fifty six miracle",
 "where a single egg hatches four baby chickens at once.",
 "Finally, Mojang removed the Killer Bunny,",
 "a tiny white rabbit that could two shot you without armor, and those are..."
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
                                     speed=1.19)
        print(idx, len(samples)/rate, sentence, flush=True)
        sf.write(f'speech/{idx:02}.wav', samples, rate)

if __name__ == '__main__':
    main()
