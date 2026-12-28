import math
import matplotlib.pyplot as plt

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

def specific_energy(state):
    x, y, vx, vy = state
    r = math.sqrt(x**2 + y**2)
    v = math.sqrt(vx**2 + vy**2)
    return v**2 / 2 - MU_EARTH / r

def specific_angular_momentum(state):
    x, y, vx, vy = state
    return x*vy - y*vx

def euler_step(x, y, vx, vy, dt):
    ax, ay = acceleration(x, y)
    new_x = x + vx*dt
    new_y = y + vy*dt
    new_vx = vx + ax*dt
    new_vy = vy + ay*dt
    return new_x, new_y, new_vx, new_vy

r0 = R_EARTH + 400
v0 = circular_velocity(400)
print(euler_step(r0, 0, 0, v0, 1))

x, y = R_EARTH + 400, 0
vx, vy = 0, circular_velocity(400)
dt = 0.1
steps = int(orbital_period(400) / dt)

for i in range(steps):
    x, y, vx, vy = euler_step(x, y, vx, vy, dt)

final_altitude = math.sqrt(x**2 + y**2) - R_EARTH
print(f"Final altitude: {final_altitude:.1f} km")

def derivatives(state):
    x, y, vx, vy = state
    ax, ay = acceleration(x, y)
    return [vx, vy, ax, ay]

print(derivatives([R_EARTH + 400, 0, 0, circular_velocity(400)]))

def advance(state, rates, h):
    return [
        state[0] + rates[0] * h,
        state[1] + rates[1] * h,
        state[2] + rates[2] * h,
        state[3] + rates[3] * h,
    ]

start = [R_EARTH + 400, 0, 0, circular_velocity(400)]
rates = derivatives(start)
print(advance(start, rates, 1))

def rk4_step(state, dt):
    k1 = derivatives(state)
    k2 = derivatives(advance(state, k1, dt/2))
    k3 = derivatives(advance(state, k2, dt/2))
    k4 = derivatives(advance(state, k3, dt))

    new_state = []
    for i in range(4):
        average = (k1[i] + 2*k2[i] + 2*k3[i] + k4[i]) / 6
        new_state.append(state[i] + average * dt)
    return new_state

print(rk4_step(start, 1))

state = [R_EARTH + 400, 0, 0, circular_velocity(400)]
dt = 10
steps = int(orbital_period(400) / dt)

for i in range(steps):
    state = rk4_step(state, dt)

final_altitude = math.sqrt(state[0]**2 + state[1]**2) - R_EARTH
print(f"RK4 final altitude: {final_altitude:.6f} km")

state = [R_EARTH + 400, 0, 0, 1.1 * circular_velocity(400)]
dt = 10
steps = int(2 * orbital_period(400) / dt)
xs = [state[0]]
ys = [state[1]]

start_energy = specific_energy(state)
start_h = specific_angular_momentum(state)

for i in range(steps):
    state = rk4_step(state, dt)
    xs.append(state[0])
    ys.append(state[1])

end_energy = specific_energy(state)
print(f"Start energy: {start_energy:.8f}")
print(f"End energy:   {end_energy:.8f}")

end_h = specific_angular_momentum(state)
print(f"Start h: {start_h:.6f}")
print(f"End h:   {end_h:.6f}")

radii = []
for i in range(len(xs)):
    radii.append(math.sqrt(xs[i]**2 + ys[i]**2))

print(max(radii) - R_EARTH)

x, y, vx, vy = R_EARTH + 400, 0, 0, circular_velocity(400)
euler_xs = [x]
euler_ys = [y]

for i in range(steps):
    x, y, vx, vy = euler_step(x, y, vx, vy, dt)
    euler_xs.append(x)
    euler_ys.append(y)

earth = plt.Circle((0, 0), R_EARTH, color="steelblue")
plt.gca().add_patch(earth)
plt.plot(xs, ys, color="red", label="RK4")
# plt.plot(euler_xs, euler_ys, color="orange", label="Euler")
plt.axis("equal")
plt.xlabel("x (km)")
plt.ylabel("y (km)")
plt.legend()
plt.show()