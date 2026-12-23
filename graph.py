from code import scattering_angle as s
import numpy as np 
import matplotlib.pyplot as plt 

vec_scatter = np.vectorize(s)
k =1 
q1 = 1 
q = 1
m=1
v0 = 1 
r0 = 50 

b_vals = np.linspace(-6, 6, 101)
angles, del_errors = s(b_vals, v0=v0, r0=r0,k=k,q1 = q1 , q = q,m=m)

analytic_angle = np.degrees(2 * np.arctan(k * q1 * q / (m * np.abs(b_vals) * v0**2)))

plt.plot(b_vals,angles,label = "numerical")
plt.plot(b_vals,analytic_angle, '--' , label = "analytic")
plt.legend()
plt.xlabel("impact parameter")
plt.ylabel("angles")
plt.show()
print((del_errors))