import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

def dvdt(v,t):
    return 3*v**2 -5        #eqn of air motion under free fall with air resistance: v' - α² + β = 0    : v(0) = 0
v0 = 0

t=np.linspace(0, 1, 100)
sol = odeint(dvdt, v0, t) 

print(sol)
plt.plot(t, sol)
plt.xlabel("Time (s)")
plt.ylabel("Velocity")
plt.show()