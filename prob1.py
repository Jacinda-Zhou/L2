import numpy as np
import plotly.graph_objects as go
import plotly.io as pio
from plotly.subplots import make_subplots as sp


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

# create subplots for X(t), Y(t), and Z(t)
fig = sp(
    rows=3, cols=1, shared_xaxes=True, 
    subplot_titles=("X(t)", "Y(t)", "Z(t)")
    )
fig.add_trace(go.Scatter(x=t, y=x, mode='lines', name='X(t)'), row=1, col=1)
fig.add_trace(go.Scatter(x=t, y=y, mode='lines', name='Y(t)'), row=2, col=1)
fig.add_trace(go.Scatter(x=t, y=z, mode='lines', name='Z(t)'), row=3, col=1)

# plotting the 3D trajectory of the Lorenz attractor
curve3d = go.Scatter3d(x=x, y=y, z=z, mode='lines', name='Lorenz Attractor')
start_point = go.Scatter3d(x=[x[0]], y=[y[0]], z=[z[0]], mode='markers', marker=dict(size=5, color='red',symbol = 'circle'), name='Start Point')
fig3d = go.Figure(data=[curve3d, start_point])

fig3d.update_layout(
    title=f"Sigma: {sigma}, Rho: {rho}, Beta: {beta}"
)


# plotting broswer
pio.renderers.default = "browser"
fig.show()
fig3d.show()
