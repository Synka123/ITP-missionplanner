import math

STANDARD_GRAVITY = 9.80665


def delta_v(initial_mass: float, final_mass: float, specific_impulse: float) -> float:
    if initial_mass <= 0 or final_mass <= 0 or initial_mass <= final_mass:
        raise ValueError("initial_mass must be greater than final_mass and positive")
    if specific_impulse <= 0:
        raise ValueError("specific_impulse must be positive")
    return specific_impulse * STANDARD_GRAVITY * math.log(initial_mass / final_mass)
