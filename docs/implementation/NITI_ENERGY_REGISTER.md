# Energy verification register

Brace material work is A L times the trapezoidal integral of stress with respect to strain. In N-mm units the result is divided by 1000 to give joules.

Structural work is the trapezoidal integral of base shear with respect to roof displacement.

The elastic members are integrated the same way. External work is not defined to equal brace work.

On the classroom protocol:

| Ledger | Closed cycle, J | First +120 mm peak, J |
| --- | ---: | ---: |
| Structural external work | 3807.1721648755674 | 2767.696898586207 |
| Brace material work | 3807.172164875569 | 2765.6333004791713 |
| Elastic member work | 0.0 | 2.0635981070362033 |
| Imbalance, structural minus internal sum | -1.4e-12 | -4.7e-13 |

At the peak the elastic bars still hold about 2.06 J. Over the closed cycle they return that work, so the net structural work and the net brace work meet at roundoff. That meeting is a result of elastic recovery. It is not a definition that the two ledgers are the same object.

A positive closed-cycle brace work is dissipated work of this isothermal law. It is not a fatigue life and not a damage index. Repeating the cycle does not change the material parameters.
