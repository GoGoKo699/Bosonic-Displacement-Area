"""Finite Fourier check of the lossy qubit readout. Run with assertions enabled."""
import math

import numpy as np


a = math.sqrt(math.pi)


def encode(x, v):
    """Invert the rephased Zak transform for both logical basis vectors."""
    # Smooth cutoff with a flat central region, wholly inside the cell.
    t = np.clip((abs(x)/a-.25)/.15, 0, 1)
    with np.errstate(divide="ignore"):
        left, right = np.exp(-1/t), np.exp(-1/(1-t))
    g = np.exp(-x**2/(4*v))*right/(left+right)
    g /= np.linalg.norm(g)
    packet = np.outer(g, g)*np.exp(.5j*np.outer(x, x))
    size = len(x)
    states = np.zeros((2, 2*size, size), complex)
    for k in (0, 1):
        zak = packet*np.exp(1j*a*k*x)
        sites = np.fft.ifft(np.fft.ifftshift(zak, axes=1), axis=1, norm="ortho")
        states[k, k::2, :] = np.fft.fftshift(sites, axes=1).T
    return states


def check(N, c, size=256):
    loss = c/N
    s = math.sqrt(1-loss)
    m = min(N-1/N, (1-loss)/loss)
    v = (math.sqrt(m+1)-math.sqrt(m))**2
    w = (math.sqrt(m+1)-s*math.sqrt(m))**2
    x = a*np.arange(-size//2, size//2)/size
    j = np.arange(-size, size)
    grid = a*j[:, None]+x
    position = encode(x, v)
    # Form X eigenstates and transform the entire physical position grid.
    # Its spacing a/size gives the same momentum spacing since a² = pi.
    hadamard = np.array([[1, 1], [1, -1]])/math.sqrt(2)
    waves = hadamard @ position.reshape(2, -1)
    bins = np.arange(grid.size)-grid.size//2-size//2
    momentum = np.fft.fft(waves, norm="ortho")[:, bins].reshape(position.shape)
    # Translate the attenuated physical coordinate back to the original site.
    # Integrate the independent vacuum term analytically in each comparison.
    residual = s*grid-a*j[:, None]
    phase = np.exp(1j*residual/math.sqrt(w)-loss/(4*w))
    errors, faults = [], []
    for waves in (position, momentum):
        for sign, wave in enumerate(waves):
            p = abs(wave)**2
            assert abs(p.sum()-1) < 1e-12
            assert p[j % 2 != sign].sum() < 1e-20
            assert abs((p*grid**2).sum()-(m+.5)) < 1e-8
            measured = (p*residual**2).sum()+loss/2
            errors.append(abs(measured/w-1))
            assert abs((p*phase).sum()-math.exp(-.5)) < 1e-9
            # Fault control keeps each site centre fixed under loss.
            frozen = (p*(s*x)**2).sum()+loss/2
            faults.append(abs(frozen/w-1))
    print(f"N={N}, c={c:g}, max relative variance error {max(errors):.3g}, "
          f"min error with frozen sites {min(faults):.3g}")
    assert max(errors) < 1e-9 and min(faults) > .09


if __name__ == "__main__":
    for budget in (128, 256):
        for constant in (.5, 1, 2):
            check(budget, constant)
