#Ben Oswalt
#Damped oscillation with Euler Cromer method

import numpy as np
import matplotlib.pyplot as plt


#Euler Cromer
def EC(t0,tend,dt,r0,v0,k,m,B):
    #Frequency
    w=k/m

    n=int((tend-t0) / dt)
    t=np.linspace(0,tend,n)

#Initializing position and velocity vectors with initial conditions
    r=np.zeros(len(t))
    v=np.zeros(len(t))
    r[0]=r0
    v[0]=v0

#Defining next item in v and r based on previous item
    for i in range(len(t)-1):
        v[i+1]=v[i]+dt*(-2*B*v[i]-(w**2)*r[i])
        r[i+1]=r[i]+dt*v[i+1]
    return t,r,v

#End of t
tend=4*np.pi


#Underdamped
B = 0.5
t,r,v=EC(0,tend,0.01,0,2,1,1,B)

plt.scatter(t,r,marker='.')
plt.scatter(t,v,marker='.')
plt.grid(True, linestyle='--', linewidth=0.5, color='gray')
plt.axhline(linewidth=2, color='k')
plt.xlabel('Time (s)')
plt.ylabel('m, m/s')
plt.legend(['Position','Velocity'])
plt.title('Underdamped Motion')
plt.show()


#Critically damped
B = 1
t,r,v=EC(0,tend,0.01,0,2,1,1,B)

plt.scatter(t,r,marker='.')
plt.scatter(t,v,marker='.')
plt.grid(True, linestyle='--', linewidth=0.5, color='gray')
plt.axhline(linewidth=2, color='k')
plt.xlabel('Time (s)')
plt.ylabel('m, m/s')
plt.legend(['Position','Velocity'])
plt.title('Critically Damped Motion')
plt.show()


#Overdamped
B = 1.5
t,r,v=EC(0,tend,0.01,0,2,1,1,B)

plt.scatter(t,r,marker='.')
plt.scatter(t,v,marker='.')
plt.grid(True, linestyle='--', linewidth=0.5, color='gray')
plt.axhline(linewidth=2, color='k')
plt.xlabel('Time (s)')
plt.ylabel('m, m/s')
plt.legend(['Position','Velocity'])
plt.title('Overdamped Motion')
plt.show()