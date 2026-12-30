"""Finite packet checks for the unknown crossing. Requires NumPy."""
import numpy as np

B = 8
L = 2047
l = np.arange(1, L+1)
env = np.sqrt(2/(L+1))*np.sin(np.pi*l/(L+1))
m = np.rint(-np.arccos(-np.array([-3.,0.,3.])/(2*B))*(L+1)/(4*np.pi))
k = 4*np.pi*m/(L+1)
modes = env[:,None]*np.exp(1j*np.outer(l,k))
assert np.allclose(modes.conj().T@modes,np.eye(3))
assert np.isclose(abs(np.sum(env**2*np.exp(2j*np.pi*l/(L+1)))),.5)
# Odd extension on a long finite line implements a discrete sine transform.
length = 16384
padded = np.zeros((length,3),complex)
padded[l] = modes
padded[-l] = -modes
powers = abs(np.fft.fft(padded,axis=0)[1:length//2])**2/length
assert np.allclose(powers.sum(axis=0),1)
y = -2*B*np.cos(2*np.pi*np.arange(1,length//2)/length)
for a in [1.,1.5,2.]:
    for x in [-2.,-.25,1.,2.]:
        prob = 1/(1+np.exp(a*(y-x)))
        slope = prob*(1-prob)
        jac = powers[:,[0,2]].T @ np.column_stack((-(y-x)*slope,a*slope))
        assert np.linalg.det(jac)>0
        z = a*(np.array([-3,3])-x)
        aa = (z[1]-z[0])/6
        assert np.isclose(aa,a) and np.isclose(-sum(z)/(2*aa),x)
print("Packet orthogonality, adjacent-step failure and 12 two-band fits passed.")
