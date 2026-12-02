# Oscillator project

Educational text CC BY 4.0, Syed Nafiz Reja Hasib.

Study one pedagogical spring-mass oscillator. It is not a building, and it is not a result from the portfolio.

Do these twelve things in writing, with your own sentences.

1. Define the physical oscillator: one mass, one spring, one damper, one horizontal axis.
2. Give mass, stiffness and damping, with units.
3. Derive `m x'' + c x' + k x = F(t)` from Newton's second law. Name the sign of the spring force.
4. State the initial displacement and velocity.
5. Derive the analytical free response for the underdamped case, including `omega_n = sqrt(k/m)` and `omega_d = omega_n sqrt(1 - zeta^2)`.
6. Implement Euler and classical Runge-Kutta in Python. You may start from `oscillator_study.py`.
7. Compare both with the analytical undamped solution at one period.
8. Halve the time step and report how the error changes.
9. Give displacement, velocity and acceleration at one time you choose, from the analytical damped solution.
10. Say what the motion does, in physical language.
11. Say where the numerical error comes from. Include the Euler energy ratio.
12. Defend the assumptions. Say which assumption fails first if someone claims this is a building.

The oral rubric is on the assessment page. A printed script is not the defence.

`python/maths.py` is the reference implementation. If your numbers disagree with it, find out which formula moved. Do not edit the reference to match a wrong derivation.
