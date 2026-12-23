#!/usr/bin/env bash
# Build the pinned OpenSees Tcl interpreter with NiTiSuperelastic registered.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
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
CONAN_ROOT="${CONAN_HOME:-$HOME/.conan2}"
INIT="$(find "$CONAN_ROOT/p" -path "*/lib/tcl8.6/init.tcl" | head -n 1)"
if [ -z "$INIT" ]; then
  echo "Tcl init.tcl was not found under $CONAN_ROOT/p" >&2
  exit 1
fi
mkdir -p "$BUILD/lib"
rm -rf "$BUILD/lib/tcl8.6" "$BUILD/lib/tcl8"
cp -R "$(dirname "$INIT")" "$BUILD/lib/tcl8.6"
if [ -d "$(dirname "$INIT")/../tcl8" ]; then
  cp -R "$(dirname "$INIT")/../tcl8" "$BUILD/lib/tcl8"
fi
test -f "$BUILD/lib/tcl8.6/init.tcl"
echo "OpenSees $BUILD/OpenSees"
