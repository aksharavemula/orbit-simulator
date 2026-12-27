# Satellite Orbital Dynamics Simulator

This project simulates a satellite orbit 400 km above Earth, in 2D, under Earth's gravity alone. To calculate the trajectory of the satellite, I used Euler's method and RK4. By comparing these two methods, I could see how much error builds up over one orbit. With a 1-second time step, Euler drifted 95.8 km too high, while RK4 stayed on the circular orbital path, ending at 400.00 km. I used Python and matplotlib.

## How to run

Install matplotlib:

```
python3 -m pip install matplotlib
```

Then run the simulation from the project folder:

```
python3 orbits.py
```

## Results

![Euler vs RK4 orbits, dt = 10 s](euler_vs_rk4.png)

*Euler vs. RK4 over one orbital period, dt = 10 s.*

| Method | Time step | Final altitude error |
|---|---|---|
| Euler | 1 s | 95.8 km |
| Euler | 0.1 s | 9.6 km |
| RK4 | 60 s | about 1.7 m |

Making Euler's time step 10 times smaller made its error about 10 times smaller, which is what a first-order method should do.

## Next steps

- Simulate elliptical orbits
- Check that energy and angular momentum are conserved
- Extend the simulation to 3D
- Add the J2 perturbation from Earth's equatorial bulge
- Write tests to validate the results

