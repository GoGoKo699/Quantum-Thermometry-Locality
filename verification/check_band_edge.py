"""Independent finite checks for the slow-wave thermometry law."""
import argparse
import json
from functools import reduce
from pathlib import Path

import numpy as np
from scipy.fft import dst
from scipy.linalg import expm, norm
from scipy.special import expit


def purification_check():
    """Three physical spins with a transverse drive and three idle purifiers."""
    n, b = 3, 3.5
    identity = np.eye(2)
    z = np.diag([1., -1.])
    c = np.array([[0., 1.], [0., 0.]])
    kron = lambda ops: reduce(np.kron, ops)

    def site(A, i, count):
        ops = [identity]*count
        ops[i] = A
        return kron(ops)

    spins = [site(c, i, n) for i in range(n)]
    field = spins[0]+spins[0].T
    bath = sum(2*s.T@s for s in spins)
    for x, y in zip(spins[:-1], spins[1:]):
        bath -= x.T@y+y.T@x
    h = 2*np.eye(n)-np.eye(n, k=1)-np.eye(n, k=-1)
    E, V = np.linalg.eigh(h)
    modes = [kron([identity]*i+[c]+[z]*(2*n-1-i)) for i in range(2*n)]
    cc = np.array(modes).transpose(0, 2, 1)
    R = expit(-b*E)
    psi = np.eye(2**(2*n))[:, 0]
    for j in range(n):
        coeff = np.r_[np.sqrt(R[j])*V[:, j], np.sqrt(1-R[j])*V[:, j]]
        psi = np.einsum("i,ijk,k->j", coeff, cc, psi)

    def gibbs(u):
        raw = expm(-u*bath)
        return raw/np.trace(raw)

    psi_matrix = psi.reshape(2**n, -1)
    error_state = norm(psi_matrix@psi_matrix.T-gibbs(b))
    full = np.kron(bath+1.3*field, np.eye(2**n))
    obs = np.kron(site(z, 0, n), np.eye(2**n))

    def generator(F):
        pair = np.einsum("ij,ikl,jlm->km", F, cc[:n], modes[n:], optimize=True)
        return 1j*(pair.conj().T-pair)

    G = (V*(b*E/(4*np.cosh(b*E/2))))@V.T
    t = 0.8
    U = expm(-1j*full*t)
    O = U.conj().T@obs@U
    K = generator(G)
    slope = (1j*psi@(K@O-O@K)@psi).real

    def response(delta):
        state = np.kron(gibbs(b*np.exp(delta)), np.eye(2**n)/(2**n))
        return np.trace(O@state).real

    eps = 1.e-5
    reference = (response(eps)-response(-eps))/(2*eps)
    error_slope = abs(slope-reference)
    assert abs(reference) > 1.e-3
    # Last site only. This cutoff leaves sites 1 and 2 untouched.
    chi = np.diag([0., 0., 1.])

    def comparison(time):
        w = expm(-1j*full*time)
        P = expm(-1j*h*time)@G
        return w.conj().T@generator(chi@P)@w

    derivative = (comparison(t+eps)-comparison(t-eps))/(2*eps)
    defect = 1j*(h@chi-chi@h)@expm(-1j*h*t)@G
    error_defect = norm(derivative-U.conj().T@generator(defect)@U)
    comm = norm(comparison(t)@O-O@comparison(t))
    assert max(error_state, error_slope, error_defect, comm) < 1.e-8
    return dict(gibbs_error=error_state, slope_error=error_slope,
                comparison_derivative_error=error_defect, terminal_commutator=comm)


def spectrum(size):
    k = np.pi*np.arange(1, size+1)/(size+1)
    return 4*np.sin(k/2)**2


def sine(v):
    return dst(v, type=1, norm="ortho")


def packet_check(L):
    B, m = L*L, 16*L
    t = 128*B
    size = 4*t
    k = -2*np.arcsin(1/(2*L))
    v = 2*np.sin(k)
    j = np.arange(1, m+1)
    packet = np.sqrt(2/(m+1))*np.sin(np.pi*j/(m+1))*np.exp(1j*k*j)
    # Bath sites begin at array index size. Lead sites end at size - 1.
    center = size-1+round(3*v*t/8)
    initial = np.zeros(2*size, dtype=complex)
    initial[center-m//2:center+m//2] = packet
    back = sine(np.exp(1j*t*spectrum(2*size))*sine(initial))[size:]
    spatial = np.zeros(size, dtype=complex)
    spatial[:m] = packet
    E = spectrum(size)
    band = (B*E >= .5) & (B*E <= 1.5)
    data = {}
    for name, q in (("spatial", spatial), ("temporal", back)):
        mass = abs(sine(q))**2
        slope = []
        for b in (B, 1.5*B, 2*B):
            f = expit(-b*E)
            slope.append(float(mass@(b*E*f*(1-f))))
        assert mass[band].sum() > .5 and min(slope) > .08
        data[name] = dict(band_weight=float(mass[band].sum()), min_slope=min(slope))
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = dict(check="quadratic_band_edge", status="passed",
                  purification=purification_check(),
                  packets={str(L*L): packet_check(L) for L in (4, 8, 12)})
    text = json.dumps(report, indent=2)
    print(text)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
