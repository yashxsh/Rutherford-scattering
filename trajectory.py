from code import trajectory as trac
import numpy as np 
import matplotlib.pyplot as plt

r0 = 10 
time_stamp = 2500
b_values = np.linspace(-10,10,20)
v0 = 1 

trac(b_values,v0,r0)

