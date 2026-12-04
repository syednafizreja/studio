"""Errors for a quantity, a unit, or a factor that cannot enter an inventory."""


class LCAError(ValueError):
    """The calculation was refused."""


class UnitError(LCAError):
    """A quantity unit does not match the factor unit."""


class FactorError(LCAError):
    """A factor is missing provenance or is being used outside its stated boundary."""
