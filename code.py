import numpy as np 
import matplotlib.pyplot as plt 


def magg(arr):
    return np.sqrt(arr[:,0]**2 + arr[:,1]**2)[:,None]

def scattering_angle(b_values,v0,r0,q1 = 1 , q = 1 , m  = 1,k=1,time_stamp = 10000):
    n = np.size(b_values)
    initial_pos = np.zeros((n,2),dtype=float)
    initial_vel = np.zeros((n,2),dtype=float)
    initial_pos[:,0] , initial_pos[:,1] = -r0,b_values
    initial_vel[:,0] = v0
    a1 = (k*q1*q/((magg(initial_pos)**3)*m))*(initial_pos)

    dt = 0.01
    E = []

    for _ in range(time_stamp):
        E.append(0.5 * m * magg(initial_vel)**2 + k * q1 * q / magg(initial_pos))
        new_pos = initial_pos + initial_vel * dt + 0.5*a1*dt**2
        a2 = (k*q1*q/((magg(new_pos)**3)*m))*(new_pos)
        new_vel = initial_vel + 0.5*(a1+a2)*dt

        a1 = a2 
        initial_pos = new_pos
        initial_vel = new_vel

    E = np.array(E)
    del_E = np.abs(E - E[0])
    print( np.max(del_E))
        

    return np.degrees(np.arctan2(abs(initial_vel[:,1]), initial_vel[:,0])) , np.max(del_E)


def trajectory(b_values,v0,r0,q1 = 1 , q = 1 , m  = 1,k=1,time_stamp = 12000):
    n = np.size(b_values)
    x = []
    y = []
    initial_pos = np.zeros((n,2),dtype=float)
    initial_vel = np.zeros((n,2),dtype=float)
    initial_pos[:,0] , initial_pos[:,1] = -r0,b_values
    initial_vel[:,0] = v0
    a1 = (k*q1*q/((magg(initial_pos)**3)*m))*(initial_pos)

    dt = 0.01
    E = []

    for _ in range(time_stamp):
        E.append(0.5 * m * magg(initial_vel)**2 + k * q1 * q / magg(initial_pos))
        x.append(initial_pos[:,0].copy())
        y.append(initial_pos[:,1].copy())
        new_pos = initial_pos + initial_vel * dt + 0.5*a1*dt**2
        a2 = (k*q1*q/((magg(new_pos)**3)*m))*(new_pos)
        new_vel = initial_vel + 0.5*(a1+a2)*dt

        a1 = a2 
        initial_pos = new_pos
        initial_vel = new_vel

    E = np.array(E)
    del_E = np.abs(E - E[0])

    plt.plot(x,y)
    plt.plot(0, 0, marker='o', markersize=10, color='red')
    plt.xlabel("x")
    plt.ylabel("y")
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    plt.gca().set_aspect('equal')
    plt.show()
    print( np.max(del_E))
        

    


