# One oscillator, two estimates and a quantum output

A force at an unknown phase can move an oscillator in both position and momentum. Suppose the oscillator is already storing a quantum state. A grid code can report two modular coordinates while protecting the state, but a displacement outside the grid cell can give the same report as one inside. Does this ambiguity limit *every* instrument? And can a finite-energy sensor distinguish the two ends of a closed interval right at the limit?

## Experiment

Use dimensionless quadratures $`[Q,P]=i`$ and the number operator $`\hat n=(Q^2+P^2-1)/2`$. A completely positive trace-preserving encoder $`\mathcal E`$ maps a logical input of fixed dimension $`d\ge1`$ into one oscillator. The constraint

```math
\sup_\rho\mathrm{Tr}\big[\hat n\,\mathcal E(\rho)\big]\le N
```

includes all information stored in the oscillator. There is **no bypass**. No second mode, classical label, retained ancilla or preshared entanglement can carry information around the exposure. The encoder can use local randomness and discard an environment. A reference can test the returned state and is unavailable to both devices.

The mode undergoes one displacement $`s=(u,v)`$ acting as

```math
\begin{aligned}
D(s)&=\exp[i(vQ-uP)],\\
(D(s)f)(x)&=e^{iv(x-u/2)} f(x-u).
\end{aligned}
```

The only unknown is this shift. There is no additional loss or noise. A calibrated receiver knows the rectangle of possible shifts, with fixed full widths $`W,H\gt0`$. A known displacement at the receiver removes its center, so take

```math
R=[-W/2,W/2]\times[-H/2,H/2].
```

An arbitrary common instrument on the shifted mode outputs an estimate $`\hat s`$ and a logical register. Fresh local workspace is allowed after exposure. Assume ideal operations, including non-Gaussian preparations and continuous readout. The resource is mean photon number at the encoder output. We do not bound circuit size, duration or calibration precision.

Discarding the estimate gives a logical channel $`\mathcal L_s`$. Define

```math
\begin{aligned}
\epsilon&=\sup_{s\in R}\tfrac12
\|\mathcal L_s-\mathrm{id}_d\|_\diamond,\\
\mathcal R&=\sup_{\rho,\ s\in R}
\mathbb E_{\rho,s}\|\hat s-s\|_2^2 .
\end{aligned}
```

The first quantity tests trace distance even on states entangled with a reference. The second adds the two ordinary squared errors. A wrap by an entire period counts. Clip the estimates to the rectangle without increasing the risk. A shift is fixed independently of any private randomness. All outcomes count, including failures. Both guarantees concern the same instrument, averaged over its outcomes at each input and shift.

## Area theorem

A sequence with both errors tending to zero as $`N\to\infty`$ exists **if and only if**

```math
d W H\le 2\pi .
```

| Regime | Guarantee | Proof |
| --- | --- | --- |
| $`dWH\gt2\pi`$ | A positive lower bound on a weighted sum of memory error and root mean-square error, independent of energy | [Converse](converse.md) |
| $`dWH\lt2\pi`$ | For large enough $`N`$, exact memory and optimal leading risk $`(1+o(1))/(2N)`$ | [Modular readout and precision](readout.md) |
| $`dWH=2\pi`$ | Both errors at most $`O(1/\log N)`$ uniformly on the closed rectangle | [Resolving the boundary](boundary.md) |

The labels in the converse and in the boundary code play different roles. In the converse a reference tests whether an enlarged register could survive a hypothetical channel. In the code a scale label physically occupies a portion of the oscillator's position range. Its energy is charged.

## Consequences and scope

A bare sensor has $`d=1`$. A square of side two falls below its threshold, but keeping a qubit on the same device makes that square too large. The [converse example](converse.md#an-explicit-gap) quantifies this distinction. A qubit permits a square of side $`\sqrt{\pi}`$, including its edges and corners.

A good local sensitivity need not resolve a full range of shifts. The result is for a fixed rectangle in orthogonal quadratures. A known rotation of the axes is free because it preserves the number operator. The proof makes no claim of sharp sufficiency for other shapes, a rate optimum on the boundary, a hard photon cutoff, or a lossy interrogation. [Related work](../references/RELATED_WORK.md) compares the different physical assumptions.

## A separate experiment with loss

For the closed unit square and $`d=2`$, insert vacuum attenuation of loss fraction $`c/N`$ before the displacement. The [lossy readout](loss.md) has exponentially small logical error and attains the optimal leading summed risk. At $`c=1`$ each of the two raw offsets has variance $`1/N`$ up to exponentially small errors. The proof keeps both original grid periods and uses the signs of alternating bins to check the returned qubit.
