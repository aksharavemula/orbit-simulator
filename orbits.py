import math
import matplotlib.pyplot as plt

MU_EARTH = 398600.4418  # km^3/s^2
R_EARTH = 6378.137      # km

def circular_velocity(altitude_km):
    r = R_EARTH + altitude_km
    return math.sqrt(MU_EARTH / r)

def orbital_period(altitude_km):
    r = R_EARTH + altitude_km
    v = circular_velocity(altitude_km)
    return 2*math.pi*r /v

def acceleration(x, y):
    r = math.sqrt(x**2 + y**2)      # distance from Earth's center (Pythagoras)
    ax = -(MU_EARTH*x/r**3)
    ay = -(MU_EARTH*y/r**3)
    return ax, ay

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


def derivatives(state):
    x, y, vx, vy = state
    ax, ay = acceleration(x, y)
    return [vx, vy, ax, ay]


def advance(state, rates, h):
    return [
        state[0] + rates[0] * h,
        state[1] + rates[1] * h,
        state[2] + rates[2] * h,
        state[3] + rates[3] * h,
    ]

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

def simulate(speed_factor, duration, dt):
    state = [R_EARTH + 400, 0, 0, speed_factor * circular_velocity(400)]
    xs = [state[0]]
    ys = [state[1]]

    for i in range(int(duration / dt)):
        state = rk4_step(state, dt)
        xs.append(state[0])
        ys.append(state[1])

    return xs, ys, state

def simulate_euler(duration, dt):
    x, y, vx, vy = R_EARTH + 400, 0, 0, circular_velocity(400)
    xs = [x]
    ys = [y]

    for i in range(int(duration / dt)):
        x, y, vx, vy = euler_step(x, y, vx, vy, dt)
        xs.append(x)
        ys.append(y)

    return xs, ys

circle_xs, circle_ys, circle_final = simulate(1.0, orbital_period(400), 10)
ellipse_xs, ellipse_ys, ellipse_final = simulate(1.1, 2 * orbital_period(400), 10)

apogee = 0
for i in range(len(ellipse_xs)):
    r = math.sqrt(ellipse_xs[i]**2 + ellipse_ys[i]**2)
    if r > apogee:
        apogee = r

print(f"Simulated apogee altitude: {apogee - R_EARTH:.3f} km")

start = [R_EARTH + 400, 0, 0, 1.1 * circular_velocity(400)]

energy_change = specific_energy(ellipse_final) - specific_energy(start)
h_change = specific_angular_momentum(ellipse_final) - specific_angular_momentum(start)

print(f"Change in energy: {energy_change:.2e} km^2/s^2")
print(f"Change in angular momentum: {h_change:.2e} km^2/s")

earth = plt.Circle((0, 0), R_EARTH, color="steelblue")
plt.gca().add_patch(earth)
plt.plot(circle_xs, circle_ys, color="green", label="Circular")
plt.plot(ellipse_xs, ellipse_ys, color="red", label="Elliptical")
plt.axis("equal")
plt.xlabel("x (km)")
plt.ylabel("y (km)")
plt.legend()
plt.show()

euler_xs, euler_ys = simulate_euler(orbital_period(400), 10)

plt.gca().add_patch(plt.Circle((0, 0), R_EARTH, color="steelblue"))
plt.plot(circle_xs, circle_ys, color="red", label="RK4")
plt.plot(euler_xs, euler_ys, color="orange", label="Euler")
plt.axis("equal")
plt.xlabel("x (km)")
plt.ylabel("y (km)")
plt.legend()
plt.show()