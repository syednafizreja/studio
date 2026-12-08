# Phase 3 report

Workspace: `C:\Users\ASUS\AppData\Local\Temp\studio-living-atlas-01`. The original checkout was not edited. Nothing was published.

## Laboratories

The registry has 175 laboratories, all with a dark colour scheme. The older count of 167 is not this tree. The list is `docs/laboratories/LABORATORY_INVENTORY_AND_TESTS.md`.

The existing instrument now names itself, gives the model the large column, and stacks the model first on a narrow screen. Ranges gain a typed number when the page did not have one. Invalid numbers are refused. Reset still restores the values captured at mount.

`test/laboratory.test.js` passed, including the registry match of 175 files and the range guard.

The Course 05 shear and moment laboratory was opened in headless Chrome. At the default station, 2 m, the readout was shear 8.00 kN and moment 16.00 kN·m. At 4 m it was shear -4.00 kN and moment 8.00 kN·m. That is the same 12 kN load at 2 m on a 6 m span. Typing 99 was refused and the station stayed at 4 m. Reset returned the station to 2 m. At 390 px the stage was about 439 px tall and the page did not overflow. There was no page error.

The other 174 laboratories were not each clicked. Their files were matched to the registry. Their own scripts still own the diagram and the numbers.

## Studio

`src/rooms.js` still has 40 rooms, first id `push`, five chapters of eight. `test/balance.test.js` was run with the laboratory tests. The room mechanics passed. The README board test failed because `README.md` starts with `# studio` and a carriage return. The original file has the same bytes. This pass did not edit it.

`studio.html#/push` opened. The hint names the pointer and the arrow keys. The path shows the eight rooms of the open chapter, not all forty at once. The other rooms were not played. Their prompts are in `docs/studio/STUDIO_INTERACTION_AUDIT.md`.

The goal checks, the room order, and `studio-arrows-cleared` were not changed.
