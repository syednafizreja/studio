"""Copy NiTiSuperelastic into a pinned OpenSees tree and register it.

The OpenSees source is not committed. This script edits only the build copy.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _insert_once(path: Path, needle: str, addition: str) -> None:
    text = path.read_text(encoding="utf-8")
    if addition.strip() in text:
        return
    if needle not in text:
        raise SystemExit(f"{path} does not contain the expected anchor")
    path.write_text(text.replace(needle, needle + addition, 1), encoding="utf-8")


def inject(root: Path) -> None:
    uniaxial = root / "SRC" / "material" / "uniaxial"
    if not (uniaxial / "ElasticMaterial.cpp").is_file():
        raise SystemExit(f"{root} is not an OpenSees source tree")
    shutil.copy2(HERE / "NiTiSuperelastic.cpp", uniaxial / "NiTiSuperelastic.cpp")
    shutil.copy2(HERE / "NiTiSuperelastic.h", uniaxial / "NiTiSuperelastic.h")
    shutil.copy2(HERE / "include" / "niti_update.hpp", uniaxial / "niti_update.hpp")

    _insert_once(
        uniaxial / "CMakeLists.txt",
        "      ElasticMaterial.cpp\n",
        "      NiTiSuperelastic.cpp\n",
    )
    _insert_once(
        uniaxial / "CMakeLists.txt",
        "      ElasticMaterial.h\n",
        "      NiTiSuperelastic.h\n      niti_update.hpp\n",
    )
    _insert_once(
        root / "SRC" / "classTags.h",
        "#define MAT_TAG_CreepShrinkageACI209 236\n",
        "#define MAT_TAG_NiTiSuperelastic 237\n",
    )
    commands = root / "SRC" / "interpreter" / "OpenSeesUniaxialMaterialCommands.cpp"
    _insert_once(
        commands,
        "void* OPS_ElasticMaterial();\n",
        "void* OPS_NiTiSuperelastic();\n",
    )
    _insert_once(
        commands,
        '      std::make_pair("Elastic", &OPS_ElasticMaterial));\n',
        '  uniaxialMaterialsMap.insert(\n      std::make_pair("NiTiSuperelastic", &OPS_NiTiSuperelastic));\n',
    )
    old = root / "SRC" / "material" / "uniaxial" / "TclModelBuilderUniaxialMaterialCommand.cpp"
    _insert_once(
        old,
        "extern void *OPS_ElasticMaterial(void);\n",
        "extern void *OPS_NiTiSuperelastic(void);\n",
    )
    _insert_once(
        old,
        """    if (strcmp(argv[1],"Elastic") == 0) {

      void *theMat = OPS_ElasticMaterial();
      if (theMat != 0) 
	theMaterial = (UniaxialMaterial *)theMat;
      else 
	return TCL_ERROR;

    }
""",
        """    if (strcmp(argv[1],"NiTiSuperelastic") == 0) {
      void *theMat = OPS_NiTiSuperelastic();
      if (theMat != 0)
	theMaterial = (UniaxialMaterial *)theMat;
      else
	return TCL_ERROR;
    }

""",
    )
    broker = root / "SRC" / "actor" / "objectBroker" / "FEM_ObjectBrokerAllClasses.cpp"
    _insert_once(broker, '#include "ElasticMaterial.h"\n', '#include "NiTiSuperelastic.h"\n')
    _insert_once(
        broker,
        """	case MAT_TAG_ElasticMaterial:
	     return new ElasticMaterial();
""",
        """	case MAT_TAG_NiTiSuperelastic:
	     return new NiTiSuperelastic();

""",
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: inject_niti.py OPEN_SEES_SOURCE", file=sys.stderr)
        return 2
    inject(Path(sys.argv[1]))
    print("injected NiTiSuperelastic")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
