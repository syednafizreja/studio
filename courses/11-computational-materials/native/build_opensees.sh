#!/usr/bin/env bash
# Build the pinned OpenSees Tcl interpreter with NiTiSuperelastic registered.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"
NATIVE="$ROOT/courses/11-computational-materials/native"
SRC="${OPENSEES_SRC:-$HOME/opensees-v3.8.0}"
BUILD="${OPENSEES_BUILD:-$HOME/opensees-niti-build}"
PIN="6e55293513192aa05c7e1205e66a5a1a1ed088c4"

if [ ! -d "$SRC/.git" ]; then
  git clone --depth 1 --branch v3.8.0 https://github.com/OpenSees/OpenSees.git "$SRC"
fi
HEAD="$(git -C "$SRC" rev-parse HEAD)"
if [ "$HEAD" != "$PIN" ]; then
  echo "OpenSees source is $HEAD, expected $PIN" >&2
  exit 1
fi
python3 "$NATIVE/inject_niti.py" "$SRC"
python3 -m pip install conan
conan profile detect --force
cd "$SRC"
conan install . --build=missing -s build_type=Release
cmake -S . -B "$BUILD" -DCMAKE_TOOLCHAIN_FILE="$SRC/build/Release/generators/conan_toolchain.cmake" -DCMAKE_BUILD_TYPE=Release
cmake --build "$BUILD" --target OpenSees -j"$(nproc)"
test -x "$BUILD/OpenSees"
echo "OpenSees $BUILD/OpenSees"
