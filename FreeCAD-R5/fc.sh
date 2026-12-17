#!/bin/sh
set -eu
cd "$(dirname "$0")"
F=/Applications/FreeCAD.app/Contents/Resources
export PYTHONPATH="$F/lib"
exec "$F/bin/python" -u "$@"
