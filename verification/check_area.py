"""Finite checks for the displacement rectangle result. Run with assertions enabled."""
import math

import numpy as np


def bump(theta, width):
    """Unnormalized smooth function supported inside one Fourier interval."""
    values = np.zeros_like(theta)
    inside = np.abs(theta) < width
    values[inside] = np.exp(1 - 1/(1 - (theta[inside]/width)**2))
    return values


def transfer(d, lift, sign=1):
    """Compute a conditional logical matrix via the position representation.

    Full position width is one. The common position packet value and Fourier
    normalization cancel from the comparison. sign=1 undoes the logical phase.
    """
    delta = 1/8
    a = 1-delta
    height = 2*math.pi/d
    v = .49*height
    u = .5*lift if lift else .13
    r0 = delta/48
    r = r0+u-a*lift
    theta0 = math.pi*delta/10
    theta = d*a*v+theta0
    assert -a/2 <= r < a/2 and -math.pi < theta < math.pi
    # A packet with y support ±H*delta/8 as in the boundary construction.
    width = d*a*height*delta/8
    assert abs(theta0) < width
    n = np.arange(-7000, 7001)
    grid = 2*math.pi*(np.arange(32768)/32768-.5)
    h = bump(grid, width)
    table = np.array([
        np.fft.ifft(np.fft.ifftshift(h*np.exp(1j*grid*k/d))) for k in range(d)
    ])
    logical = np.zeros((d, d), complex)
    for ell in range(d):
        x = a*(n*d+ell)+r
        # Find sites from physical x-u without using the predicted label.
        site = np.rint((x-u)/a).astype(int)
        k = site % d
        vals = table[k, (site//d) % len(grid)] * np.exp(1j*v*(x-u/2))
        for j in range(d):
            transformed = np.sum(vals*(k == j)*np.exp(-1j*n*theta))
            logical[(ell-lift) % d, j] = transformed*np.exp(-sign*1j*ell*theta/d)
    factor = bump(np.array([theta0]), width)[0]
    phase = v*(r+a*lift-u/2)-lift*theta/d
    expected = factor*np.exp(1j*phase)*np.eye(d)
    return np.max(abs(logical-expected))


def edges(reverse=False):
    """Exact integer decisions for six scales at 262145 positions."""
    K = 6
    W = 32*8*4**(K-1)
    x = np.arange(-W//2, W//2+1)
    count = np.zeros(len(x), int)
    for j in range(K):
        delta = (W//8)//4**j
        a, e = W-delta, delta//32
        bad = np.zeros(len(x), bool)
        for noise in (-e, 0, e):
            base = x+noise
            depth = np.abs(np.abs(base)-W//2)
            for lift in (-1, 1):
                alt = base+lift*a
                other_depth = np.abs(np.abs(alt)-W//2)
                loses = other_depth >= depth if reverse else other_depth <= depth
                bad |= loses & (np.abs(alt) <= W//2+e)
        if not reverse:
            edge = W//2-np.abs(x)
            assert np.all((32*edge[bad] >= 15*delta) & (16*edge[bad] <= 17*delta))
        count += bad
    return int(count.max())


def coherent_label():
    """A nonorthogonal label example with explicit projected and ideal vectors."""
    # Each candidate is mostly its own basis vector plus a common component.
    K, p = 7, .03
    vectors = np.zeros((K, K+1))
    vectors[:, :K] = np.sqrt(1-p)*np.eye(K)
    vectors[:, K] = np.sqrt(p)
    effects = np.eye(K, K+1)
    effects[:, K] = 1/K
    # Indices: reference label, extracted label, residual mode.
    actual = vectors[:, None, :]*np.sqrt(effects)[None, :, :]/np.sqrt(K)
    ideal = vectors[:, None, :]*np.eye(K)[:, :, None]/np.sqrt(K)
    assert np.isclose(np.linalg.norm(actual), 1)
    assert np.linalg.norm(actual-ideal)**2 <= 2*p*(1-1/K)
    # Undo the centered translates by swapping the dominant basis vector to 0.
    for i in range(K):
        block = actual[:, i, :]
        block[:, [0, i]] = block[:, [i, 0]]
    # Bell overlap after tracing the remaining mode, with and without coherence.
    diagonal = actual[np.arange(K), np.arange(K), :]
    coherent = np.linalg.norm(diagonal.sum(axis=0))**2/K
    measured = np.linalg.norm(diagonal)**2/K
    assert np.isclose(coherent, 1-p+p/K) and np.isclose(coherent, K*measured)


def finite_gap():
    n, d = 100, 2
    half = .97/n
    # Normal probability over the inner square and a lower corner bound.
    mass = math.erf(half/math.sqrt(2))**2
    corner = (2*half)**2*math.exp(-half**2)/(2*math.pi)
    assert 0 < corner < mass
    gap = 1-2/n-1/(d*n*n*corner)
    assert gap > .145
    print(f"Lower gap from the Gaussian corner density: {gap:.8f}")


if __name__ == "__main__":
    coherent_label()
    finite_gap()
    error, fault = [
        max(transfer(d, lift, sign) for d in (2, 3, 5) for lift in (-1, 0, 1))
        for sign in (1, -1)
    ]
    print(f"Logical matrix error: {error:.3g}. Reversed phase: {fault:.3g}.")
    assert error < 1e-9 and fault > 1
    good, bad = edges(), edges(reverse=True)
    print(f"Worst bad-scale counts: {good} for nearest edge, {bad} for deepest.")
    assert good == 1 and bad == 6
