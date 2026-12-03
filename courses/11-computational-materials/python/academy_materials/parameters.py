"""Classroom constants. NiTi defaults match constitutive_sma.NiTiParams at 1f648409.

Stress is in MPa and strain is dimensionless unless a function says otherwise.
The OpenSees fuse uses pascals. Convert at the boundary. Do not mix them.
"""

from dataclasses import dataclass


BAR_FORCE_N = 10_000.0
BAR_AREA_M2 = 2.0e-4
BAR_LENGTH_M = 2.0
BAR_E_MPA = 200_000.0
BAR_NU = 0.3

PLASTIC_E_MPA = 200_000.0
PLASTIC_YIELD_MPA = 250.0
PLASTIC_H_MPA = 10_000.0
PLASTIC_STRAIN = 0.002

TENSOR_SX_MPA = 80.0
TENSOR_SY_MPA = 20.0
TENSOR_TXY_MPA = 30.0

STRUCT_AREA_MM2 = 100.0
STRUCT_LENGTH_M = 1.0
STRUCT_DISPLACEMENT_M = 0.02
STRUCT_FORCE_N = 50_000.0
BILINEAR_H_MPA = 2_000.0


@dataclass(frozen=True)
class ElasticParams:
    young_modulus_MPa: float = BAR_E_MPA
    poisson: float = BAR_NU


@dataclass(frozen=True)
class PlasticParams:
    young_modulus_MPa: float = PLASTIC_E_MPA
    yield_stress_MPa: float = PLASTIC_YIELD_MPA
    hardening_MPa: float = PLASTIC_H_MPA


@dataclass(frozen=True)
class NiTiParams:
    """Isothermal signed-martensite parameters. Units are MPa and strain."""

    E: float = 40_000.0
    eps_L: float = 0.06
    sigma_Ms: float = 380.0
    sigma_Mf: float = 450.0
    sigma_As: float = 180.0
    sigma_Af: float = 110.0

    @property
    def H_f(self) -> float:
        return self.sigma_Mf - self.sigma_Ms

    @property
    def H_r(self) -> float:
        return self.sigma_As - self.sigma_Af


@dataclass(frozen=True)
class FlagParams:
    """Educational reading of OpenSees SelfCentering, expressed in MPa.

    The source file solver_opensees.py passes pascals. k1 there is 40.0e9 Pa,
    which is 40000 MPa. k2 uses the same algebraic expression as the forward
    return-map tangent. beta * sigAct is the vertical gap, not the reverse stress.
    """

    k1_MPa: float = 40_000.0
    sig_act_MPa: float = 380.0
    sigma_af_MPa: float = 110.0
    h_f_MPa: float = 70.0
    eps_L: float = 0.06
    eps_slip: float = 0.0
    eps_bear: float = 0.071
    r_bear: float = 1.0

    @property
    def beta(self) -> float:
        return (self.sig_act_MPa - self.sigma_af_MPa) / self.sig_act_MPa

    @property
    def k2_MPa(self) -> float:
        return (self.k1_MPa * self.h_f_MPa) / (self.k1_MPa * self.eps_L + self.h_f_MPa)

    @property
    def gap_MPa(self) -> float:
        return self.beta * self.sig_act_MPa

    @property
    def initial_reverse_MPa(self) -> float:
        return (1.0 - self.beta) * self.sig_act_MPa


STEEL_FY_PA = 355.0e6
NITI_SIG_ACT_PA = 380.0e6
STEEL_E_PA = 200.0e9
NITI_E_PA = 40.0e9
STEEL02_B = 0.01
STEEL02_R0 = 18.0
STEEL02_CR1 = 0.925
STEEL02_CR2 = 0.15


def steel_area_ratio() -> float:
    """A_steel / A_niti so that Fy * A_steel = sigAct * A_niti."""

    return NITI_SIG_ACT_PA / STEEL_FY_PA


def steel_stiffness_ratio() -> float:
    """(E_steel * A_steel) / (E_niti * A_niti) at the equal activation force."""

    return STEEL_E_PA * steel_area_ratio() / NITI_E_PA
