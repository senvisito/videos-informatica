#!/usr/bin/env bash
# Genera todos los vídeos de un guion, de 2 en 2.
cd "$(dirname "$0")"
python3 -c "import json,sys; print('\n'.join(v['id'] for v in json.load(open(sys.argv[1]))))" "$1" | xargs -P 2 -I{} python3 build.py "$1" {}
