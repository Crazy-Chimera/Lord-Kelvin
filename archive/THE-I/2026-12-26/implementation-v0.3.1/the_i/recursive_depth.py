"""Recursive-depth evidence contracts for THE I v0.3.6."""
from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from math import isfinite, log2
from typing import Iterable

class DepthBasis(str, Enum):
    THETA_RATIO = "THETA_RATIO"
    RHO_RATIO = "RHO_RATIO"
    SIGMA_RATIO = "SIGMA_RATIO"
    EXTERNAL = "EXTERNAL"

@dataclass(frozen=True)
class RecursiveDepthObservation:
    value: float
    basis: DepthBasis
    local_value: float | None = None
    background_value: float | None = None
    source_ref: str = ""

@dataclass(frozen=True)
class RecursiveDepthGrowth:
    alpha: float
    omega: float
    current_r: float
    r_max: float
    def rate(self) -> float:
        return self.alpha * self.omega * (self.r_max - self.current_r)

def validate_depth_observation(obs: RecursiveDepthObservation) -> tuple[str, ...]:
    errors=[]
    if isinstance(obs.value,bool) or not isinstance(obs.value,(int,float)) or not isfinite(float(obs.value)):
        errors.append("R_VALUE_NOT_FINITE")
    if obs.basis == DepthBasis.EXTERNAL:
        if obs.local_value is not None or obs.background_value is not None:
            errors.append("EXTERNAL_BASIS_MUST_NOT_CLAIM_RATIO_INPUTS")
        return tuple(errors)
    if obs.local_value is None or obs.background_value is None:
        errors.append("RATIO_INPUTS_REQUIRED")
        return tuple(errors)
    for label,value in (("LOCAL",obs.local_value),("BACKGROUND",obs.background_value)):
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not isfinite(float(value)) or float(value)<=0:
            errors.append(f"{label}_VALUE_MUST_BE_FINITE_POSITIVE")
    if not errors:
        expected=log2(float(obs.local_value)/float(obs.background_value))
        if abs(float(obs.value)-expected)>1e-9:
            errors.append("R_VALUE_DOES_NOT_MATCH_LOG2_RATIO")
    return tuple(errors)

def depth_from_ratio(basis: DepthBasis, local_value: float, background_value: float,
                     source_ref: str="") -> RecursiveDepthObservation:
    if basis == DepthBasis.EXTERNAL:
        raise ValueError("EXTERNAL basis cannot be constructed from a ratio")
    for value in (local_value,background_value):
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not isfinite(float(value)) or float(value)<=0:
            raise ValueError("Local and background values must be finite and positive")
    obs=RecursiveDepthObservation(log2(float(local_value)/float(background_value)),
                                  basis,float(local_value),float(background_value),source_ref)
    errors=validate_depth_observation(obs)
    if errors: raise ValueError(";".join(errors))
    return obs

def validate_growth_law(growth: RecursiveDepthGrowth) -> tuple[str,...]:
    errors=[]
    for name,value in (("ALPHA",growth.alpha),("OMEGA",growth.omega),
                       ("CURRENT_R",growth.current_r),("R_MAX",growth.r_max)):
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not isfinite(float(value)):
            errors.append(f"{name}_NOT_FINITE")
    if not errors:
        if growth.alpha<0: errors.append("ALPHA_NEGATIVE")
        if growth.current_r<0 or growth.r_max<0: errors.append("R_NEGATIVE")
        if growth.r_max<growth.current_r: errors.append("R_MAX_BELOW_CURRENT_R")
    return tuple(errors)

def depth_growth_rate(growth: RecursiveDepthGrowth) -> float:
    errors=validate_growth_law(growth)
    if errors: raise ValueError(";".join(errors))
    return growth.rate()

def path_depth(observations: Iterable[RecursiveDepthObservation]) -> float:
    items=tuple(observations)
    if not items: raise ValueError("PATH_DEPTH_REQUIRES_AT_LEAST_ONE_OBSERVATION")
    if len({item.basis for item in items})!=1: raise ValueError("MIXED_RECURSIVE_DEPTH_BASES")
    errors=[err for item in items for err in validate_depth_observation(item)]
    if errors: raise ValueError(";".join(errors))
    return min(float(item.value) for item in items)
