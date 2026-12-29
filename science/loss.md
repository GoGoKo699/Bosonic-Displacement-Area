# Two shifts after loss, with the qubit intact

[Experiment](README.md) · [Zak coordinates](readout.md) · [Joint lower bound and interval correction](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/blob/b2722027556affc2dda7b6798a139444f39531be/science/joint.md) · [Numerical checks](../verification/README.md)

A grid can resolve a shift along each axis and keep a qubit. Attenuation moves the grid sites themselves. Keeping track of that motion gives the sharp precision after loss.

## The closed square

Use the [same energy and worst-case errors](README.md#experiment) with one qubit, one mode, no bypass and $`[Q,P]=i`$. Mix the mode with vacuum at loss fraction $`\lambda=c/N`$ for fixed $`c\gt0`$, then displace by $`z=(u,v)`$ in $`[-1/2,1/2]^2`$. A known translation of the square can be removed at readout. The received quadratures have gain $`s=\sqrt{1-\lambda}`$ and additive vacuum variance $`\lambda/2`$. The lost port is inaccessible. This is the [attenuation model](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/blob/a8987b4a3c0f178866097aa311ad7137dd41807c/science/model.md) with a second unknown shift.

**At loss $`1/N`$, direct modular readout achieves summed risk at most $`2/N+O(e^{-\gamma N})`$ and worst logical half-diamond error $`O(e^{-\gamma N})`$.** The joint lower bound is $`2/(N+4\pi^2)`$, even without a memory requirement. A change to the classical estimate alone attains the sharp expansion

```math
\mathcal R_{\rm opt}=\frac2N-\frac{8\pi^2}{N^2}+o(N^{-2}).
```

Here and below optimal means a lower bound for every instrument and a matching sequence with vanishing logical error. Constants in exponential bounds can change between lines and depend on fixed $`c`$.

More generally, put

```math
\begin{aligned}
m_*&=\min\{N,s^2/\lambda\},\\
w(t)&=(\sqrt{t+1}-s\sqrt t)^2,\qquad w_*=w(m_*).
\end{aligned}
```

We prove that the two raw residues have the law of independent normal estimates of variance $`w(m)`$ each, reduced modulo $`\sqrt\pi`$, up to exponentially small total variation. Here $`m=\min\{N-1/N,s^2/\lambda\}`$. The small energy reserve changes $`w_*`$ by $`O_c(N^{-3})`$ at most, by differentiating $`w`$ for $`t`$ of order $`N`$. The [companion proof](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/blob/b2722027556affc2dda7b6798a139444f39531be/science/joint.md) gives the converse and the correction yielding $`2w_*-8\pi^2w_*^2+o(N^{-2})`$. In particular the optimal leading coefficient is

```math
\lim N\mathcal R_{\rm opt}=
\begin{cases}
(1+c)^2/2 & 0\lt c\le1,\\
2c & c\ge1 .
\end{cases}
```

The obstruction at $`c=1`$ has a short explanation. For a fixed input, displacing the vacuum port by $`\sqrt N z`$ produces the same received state as the desired shift after loss. Every estimate then comes from a measurement on a single coherent state. Its two parameter derivatives, after removing global phases, differ by multiplication by $`i`$. The sum of their classical Fisher informations is at most $`2N`$. Integration by parts with a product cosine-squared prior gives the stated lower bound even for biased estimates.

The unit square lies strictly inside the qubit cell. The proof uses that fixed margin and leaves rates at the area boundary open.

## One symmetric packet

Set $`a=\sqrt\pi`$, $`I=[-a/2,a/2)`$. Use the [unitary Zak map](readout.md#coordinates-and-input-energy) with $`d=2`$, $`L=2a`$ and $`B=a`$. Absorb the phase correction and one symmetric phase into the coordinates,

```math
(Uf)_k(r,y)=e^{-iaky-iry/2}(Zf)_k(r,y),\quad (r,y)\in I^2.
```

The encoder applies $`U^\dagger`$ to $`\psi_k g(r)g(y)`$. Take $`g`$ real and even, obtained by multiplying the square root of a centered normal density of variance

```math
\nu=(\sqrt{m+1}-\sqrt m)^2
```

by a fixed smooth cutoff equal to one near zero and supported in $`(-a/4,a/4)`$, then normalizing. Compact support concerns modular coordinates only. At the receiver apply $`U`$, measure $`r,y`$ and return the qubit factor without measuring it. Keep the original periods after attenuation. Clip the two estimates to the square, or apply the interval correction before clipping.

In the interior the quadratures act as

```math
Q=r/2+i\partial_y,\qquad P=y/2-i\partial_r .
```

Differentiating the two phases in $`U^\dagger`$ gives the factors of one half. Boundary terms vanish on the packet. The real and imaginary terms have no cross term in squared norm. Each second moment, for every input, is

```math
\frac{\|xg\|^2}{4}+\|g'\|^2
=\frac{\nu+\nu^{-1}}4+O(e^{-\gamma N})
=m+\tfrac12+O(e^{-\gamma N}).
```

Indeed $`\nu=\Theta_c(1/N)`$ and the cutoff and its derivative change Gaussian integrals only in fixed tails, even with polynomial weights. The mean photon number is at most $`N`$ for all sufficiently large $`N`$. Only the oscillator passes through loss.

## Which information survives attenuation?

Write $`W(t)=\exp[i(t_1 Q+t_2 P)]`$ and $`x=(r,y)`$. Use $`Z_L,X_L`$ for logical Paulis. Multiplication by $`e^{iaQ}`$ alternates signs on successive position bins. Translation $`e^{iaP}`$ advances the site by one, with the Fourier phase at the change of period canceled by the logical phase correction. Thus in the $`U`$ coordinates

```math
\begin{aligned}
W(a,0)&=e^{iar} Z_L,\qquad W(0,a)=e^{iay} X_L,\\
W(t)&=e^{it\cdot x} I_L\quad(t\in 2a\mathbb Z^2).
\end{aligned}
```

The last identity uses $`a^2=\pi`$, so the Weyl product phase for the two even harmonics is one. These are exactly the joint Fourier tests of the measured residues. We also use $`t=ak e_j`$ on either axis for any integer $`k`$, where the logical factor is the corresponding Pauli to power $`k`$.

For all these tests the output characteristic function is

```math
e^{it\cdot z-\lambda |t|^2/4}
\langle W(t)W(-\delta t)\rangle_{\rm in},
\qquad \delta=1-s.
```

This follows by pulling the Weyl operator through the beam splitter and taking the vacuum expectation. The two arguments are parallel, so their product is exactly $`W(st)`$. Replacing $`W(st)`$ by $`W(t)`$ would lose the site motion.

For $`\delta |t|\le a/8`$ the second factor translates the packet inside the cell. The displayed differential operators give its action as multiplication by $`e^{-i\delta t\cdot x/2}`$ and evaluation at $`x+\delta(-t_2,t_1)`$. The displacement of the argument is perpendicular to $`t`$. Remove the logical factor from the expectation. Replacing both packets by full Gaussians on the plane costs $`O(e^{-\gamma N})`$ uniformly by the norm bound on the removed tails. Completing the square gives the remaining overlap

```math
\exp\!\left[-\frac{|t|^2}{2}
 \left(\frac{(1+s)^2}{4}\nu+\frac{\delta^2}{4\nu}\right)\right].
```

The product of the shifted amplitudes gives the second term. Its midpoint introduces no phase by perpendicularity. Including vacuum, the variance becomes

```math
\frac{(1+s)^2}{4}\nu
+\frac{(1-s)^2}{4\nu}+\frac{\lambda}{2}
=w(m).
```

At $`c=1`$ we have $`m=N-1`$ and $`w(m)=1/N`$ exactly. In order, the three terms times $`N`$ tend to $`1/4,1/4,1/2`$. The site contraction costs as much as the initial packet width.

There are only $`O_c(N^2)`$ frequencies in this low-frequency range. Above it, both the exact and model coefficients are bounded by $`e^{-\lambda |t|^2/4}`$. Their absolute tail sum is exponentially small since $`|t|\gt a/(8\delta)`$ is of order at least $`N`$. Fourier inversion on the square torus now bounds the density difference uniformly, hence also in total variation. The estimates before clipping therefore agree to this accuracy with independent normals of means $`u,v`$ and variance $`w(m)`$, wrapped into $`I`$. The distance from the promised square to a wrap is at least $`(a-1)/2`$, including at the corners. Gaussian tails and bounded clipped loss give the direct risk bound $`2w(m)+O(e^{-\gamma N})`$.

## Why these estimates leave a qubit

The measured residues alone cannot certify memory. Test a logical $`Z_L`$ eigenstate with eigenvalue $`(-1)^b`$. The additional one-axis harmonics above give the physical output position modulo $`2a`$ the law of a normal variable centered at $`u+ab`$, of variance $`w(m)`$, wrapped with period $`2a`$, to exponentially small total variation. Indeed the extra multiplier is $`(-1)^{bk}`$. For an $`X_L`$ eigenstate the identical argument uses momentum and $`v+ab`$.

On the output mode, the sign of $`\cos(aQ)`$ is the decoded $`Z_L`$ by the first harmonic identity and positivity of $`\cos(ar)`$ inside the cell. Likewise the sign of $`\cos(aP)`$ is the decoded $`X_L`$. Endpoints have zero probability. The two tests are performed in separate thought experiments. Each wrong sign costs a fluctuation of at least $`(a-1)/2`$, so each probability is exponentially small.

Feed half a Bell pair to the encoder. Conditioning on a reference measurement in either real basis gives precisely the preceding eigenstate tests. The commuting Bell checks $`Z_L Z_R`$ and $`X_L X_R`$ therefore fail with exponentially small total probability. Their common positive eigenspace is the target Bell state. The normalized Choi state has exponentially small trace distance from it by the pure-state fidelity bound. The half-diamond distance is at most twice that trace distance, since every two-qubit pure input comes from a Bell pair by a reference operator of norm at most $`\sqrt2`$. Purification and convexity cover mixed inputs.

The actual decoder never measures a logical Pauli or the lost port. The memory statement averages over all estimates at each displacement. No guarantee for each rare conditional output is required.
