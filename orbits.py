import math

MU_EARTH = 398600.4418  # km^3/s^2
R_EARTH = 6378.137      # km

def gravity(altitude_km):
    r = R_EARTH + altitude_km
    return MU_EARTH / r**2

print(gravity(400))

def circular_velocity(altitude_km):
    r = R_EARTH + altitude_km
    return math.sqrt(MU_EARTH / r)

print(circular_velocity(400))

def orbital_period(altitude_km):
    r = R_EARTH + altitude_km
    v = circular_velocity(altitude_km)
    return 2*math.pi*r /v

T = orbital_period(400)

print(f"Period: {T / 60: .1f} minutes")

print(orbital_period(35786) / 3600)

def acceleration(x, y):
    r = math.sqrt(x**2 + y**2)      # distance from Earth's center (Pythagoras)
    ax = -(MU_EARTH*x/r**3)
    ay = -(MU_EARTH*y/r**3)
    return ax, ay

print(acceleration(R_EARTH + 400,0))