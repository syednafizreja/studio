# Global Newton solution and state management

Each accepted roof step starts from the committed displacement and the committed brace fraction.

Within a Newton iteration the trial strain is computed from the current trial displacement. The brace update receives that strain and the committed fraction. It does not receive the previous trial fraction. The residual is the internal force on the three free degrees of freedom. No external load is applied to those degrees of freedom. The Newton correction solves the free tangent block.

The fraction is committed only after the free residual is at most 1e-6 N. A failed step raises an error and leaves the caller's displacement and fraction unchanged. If a step fails, the remaining roof gap is halved and the attempt is repeated, up to eight cutbacks. A cutback still commits only the converged state.

On the classroom protocol every accepted step converged after one correction. At the first 120 mm station the free residual fell from about 2.0e6 N to 7.3e-12 N. That count belongs to this model. It is not a general Newton rule.

The C++ material follows the same transaction. `setTrialStrain` always starts from the committed fraction. `commitState` copies the trial into the committed state. `revertToLastCommit` restores the committed state. `revertToStart` restores zero strain, zero stress, zero fraction, and tangent E. An invalid trial returns an error and does not change the committed state.
