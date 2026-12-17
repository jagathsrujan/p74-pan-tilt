#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh fc.sh reopen.py >reports/final.log
uv run --offline --python 3.13 --with shapely==2.2.0 python mesh.py >reports/mesh.txt
sh fc.sh check_mesh.py >reports/meshes.txt
sh fc.sh probe.py >reports/gaps.txt
sh fc.sh service.py >reports/service.txt
sh fc.sh sweep.py >reports/sweep.txt
sh fc.sh loads.py >reports/loads.txt
tail -1 reports/final.log
grep 'combined positions' reports/sweep.txt
