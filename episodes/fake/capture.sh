set -euo pipefail
scene=$1
plan=episodes/fake/$scene.json
if [[ "$scene" == arena ]]; then
  python3 engine/tools/scene.py run "$plan" --record --retakes 3 --keep-open
  python3 episodes/fake/follow.py
  python3 engine/tools/scene.py run "$plan" --export
  exit 0
fi
if [[ "$scene" == eggs ]]; then
  for take in 1 2 3; do
    python3 engine/tools/scene.py run "$plan" --record --retakes 2 --keep-open
    if python3 episodes/fake/select_egg.py; then
      python3 engine/tools/scene.py run "$plan" --export
      exit 0
    fi
  done
  exit 1
fi
python3 engine/tools/scene.py run "$plan" --retakes 3
