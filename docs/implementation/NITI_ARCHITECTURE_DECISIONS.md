# Architecture decisions

## OpenSees uniaxial interface

The Academy law is one-dimensional. OpenSees `UniaxialMaterial` is the interface that already asks for trial strain, stress, tangent, commit, and revert. A three-dimensional CalculiX UMAT would need a continuum law this release does not have. The one-dimensional law is not mapped into a solid user material.

## Tcl interpreter, not the OpenSeesPy wheel

The documented OpenSeesPy material list does not include an arbitrary compiled class. The structural model is a Tcl script run by an interpreter built from OpenSees v3.8.0 with `NiTiSuperelastic` registered. The report does not call that run an OpenSeesPy run.

## Stock truss element

In v3.8.0 the `truss` element measures strain from the original direction cosines and the original length. That is the linear B matrix used by the Python reference. The corotational truss is not used.

## Python reference stays independent

The reference solver calls `niti_update`. It is not fitted to the OpenSees output. A disagreement is investigated.

## Parameter file is generated

The Tcl model sources a file written from the calibration object. Default classroom numbers are not typed into the model script.

## No new course structure

Lesson counts, laboratory counts, prerequisites, progress keys, and colour tokens stay as they were. The teaching additions sit inside existing lessons.
