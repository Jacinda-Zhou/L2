import numpy as np







dt = 0.01  # time step
t_f = 50
t = np.arange(0, t_f, dt)   
n = len(t)

# defing variables to store the position data
x = np.zeros(n)
y = np.zeros(n)
z = np.zeros(n)

# define parameters 
sigma = 10.0
rho = 28.0
beta  = 3/8
 
# initial conditions
x[0] = 1.0
y[0] = 0.5
z[0] = 20

# go for time integration using Euler's method
for i in range(n-1):
    x[i+1] = x[i] + dt * (sigma * (y[i] - x[i]))
    y[i+1] = y[i] + dt * (x[i] * (rho - z[i]) - y[i])
    z[i+1] = z[i] + dt * (x[i] * y[i] - beta * z[i])

