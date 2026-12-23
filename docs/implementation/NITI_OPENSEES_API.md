# OpenSees custom NiTi material API

Pinned source: OpenSees tag v3.8.0, commit `6e55293513192aa05c7e1205e66a5a1a1ed088c4`.

The official dynamic-loading note is the OpenSees Dynamic API description of `UniaxialMaterial`. The v3.8.0 Tcl interpreter registers materials in `OpenSeesUniaxialMaterialCommands.cpp`. The build copy also adds the older `TclModelBuilderUniaxialMaterialCommand` branch. The OpenSees source is not committed to this repository. `inject_niti.py` copies the adapter into a build tree and registers the command name `NiTiSuperelastic`.

Command:

```
uniaxialMaterial NiTiSuperelastic tag E eps_L sigma_Ms sigma_Mf sigma_As sigma_Af H_f H_r
```

The factory requires exactly those nine arguments after the command name. Invalid or inconsistent parameters return a null material. Nothing is clipped.

The class derives from `UniaxialMaterial` and implements `setTrialStrain`, `getStress`, `getTangent`, `getInitialTangent`, `commitState`, `revertToLastCommit`, `revertToStart`, `getCopy`, `sendSelf`, and `recvSelf`. Strain rate is ignored. The law is rate independent.

The response name `martensite` returns the trial signed fraction. Stress, strain, and tangent use the base uniaxial responses.

The class tag is `MAT_TAG_NiTiSuperelastic` 237, added only in the build copy. `FEM_ObjectBrokerAllClasses` constructs the class for that tag.

The installed OpenSeesPy wheel reports version 3.8.0. That wheel is not the interpreter that loads `NiTiSuperelastic`. The structural run uses the Tcl executable built from the pinned source with the class compiled in.

This adapter is not a published Auricchio implementation. It is the Academy signed-martensite update placed behind the OpenSees uniaxial interface.
