# A finite-energy modular readout

[Model and theorem](README.md) · [Boundary construction](boundary.md) · [Sources](../references/RELATED_WORK.md)

The oscillator can carry a discrete register and two small continuous offsets. We write the code in Zak coordinates to separate the logical information from the offsets **exactly**. Compact support below concerns the two commuting modular coordinates. It does not assert compact support in physical position and momentum.

## Coordinates and input energy

Choose position period $`a\gt0`$ for the syndrome. Put $`L=da`$ and $`B=2\pi/L`$. The two syndrome periods satisfy $`aB=2\pi/d`$. For a wavefunction $`f`$ use the coordinates

```math
\begin{aligned}
x&=Ln+ak+r,\quad n\in\mathbb Z,\quad 0\le k\lt d,\\
-a/2&\le r\lt a/2,\qquad -B/2\le y\lt B/2,\\
(Zf)_k(r,y)&=\frac1{\sqrt B}\sum_{n\in\mathbb Z}
  e^{-inLy}f(Ln+ak+r).
\end{aligned}
```

The decomposition of $`x`$ is unique. For each $`k,r`$ the last line is a unitary Fourier series from sequences to functions of $`y`$ with measure $`dy`$. Thus $`Z`$ is unitary onto the logical factor tensored with square-integrable functions of the cell, with measure $`dr\,dy`$.

Choose real, even, normalized smooth packets $`g,h`$ with compact support in the interiors of the two intervals. Encode logical amplitudes $`\psi_k`$ by the inverse transform of

```math
(Zf)_k(r,y)=\psi_k e^{iaky}g(r)h(y).
```

The phase compensates for the site offset. Indeed, in these coordinates $`Q=r+ak+i\partial_y`$ and $`P=-i\partial_r`$ on the code. Support away from the boundaries removes edge terms. Differentiating the phase cancels $`ak`$ and the remaining real and imaginary parts have zero cross term. For every logical state, including mixed inputs,

```math
\langle Q^2+P^2\rangle=
\|r g\|_2^2+\|g'\|_2^2+\|h'\|_2^2.
```

This yields finite input energy, even though the individual site amplitudes generally occupy infinitely many sites.

## What the receiver actually sees

Suppose the momentum shift $`v`$ plus the support of $`h`$ stays inside its cell. Position may wrap. Write $`r_0,y_0`$ for offsets drawn with density $`|g(r_0)h(y_0)|^2`$. The observed modular coordinates have the distribution

```math
y=v+y_0,\qquad r+ma=u+r_0
```

for an integer $`m`$ making $`r`$ the centered remainder. The receiver sees $`r,y`$ and must infer the lift $`m`$. To derive the law, fix the actual lift and output component $`l`$. Let $`k=(l-m)\bmod d`$, $`j=(l-m-k)/d`$. In the position-space action of $`D(u,v)`$, the point $`Ln+al+r-u`$ belongs to the input site $`L(n+j)+ak`$ at offset $`r+ma-u`$. Shifting the Fourier summation index by $`j`$ gives the exact output component

```math
\begin{aligned}
(ZD(u,v)f)_l(r,y)
&=e^{iv(r+ma-u/2)}e^{ia(l-m)y}\\
&\quad\times\psi_k\,g(r+ma-u)h(y-v).
\end{aligned}
```

Only one lift contributes at any fixed observation and shift because the input packet is shorter than $`a`$. The squared norm summed over $`l`$ has the stated distribution, independently of the logical state.

Apply the phase $`e^{-ialy}`$ to component $`l`$ and measure the two continuous coordinates, retaining the $`d`$-dimensional factor. Given the right lift, send label $`l`$ to $`(l-m)\bmod d`$. Every remaining phase is common to all components. The logical map conditional on correct data is therefore the identity, also on entangled inputs. A wrong lift gives a logical cyclic shift. Report $`(r+ma,y)`$ using the chosen lift, clipped to the rectangle.

## Strictly below the area limit

If $`dWH\lt2\pi`$, choose $`W\lt a\lt 2\pi/(dH)`$. Restrict $`g,h`$ to the open intervals centered at zero with half-widths $`(a-W)/2,(B-H)/2`$. No wrap is possible, including at the outermost shifts. The correct lift is always zero, so recovery is exact. Risk is at most the sum of the two packet variances.

For an explicit energy sequence, multiply the square root of a centered Gaussian density of variance

```math
\sigma_N^2=\frac{1+N^{-1/2}}{4N}
```

by fixed even smooth cutoffs equal to one near zero and supported inside the two margins. Normalize each packet separately. Outside a fixed neighborhood of zero all Gaussian tail integrals used for normalization, variance and derivative energy are exponentially small in $`N`$, even with polynomial factors. Each derivative norm squared is $`1/(4\sigma_N^2)`$ up to such an error. The energy formula gives mean photon number

```math
\frac{1}{4\sigma_N^2}+\frac{\sigma_N^2-1}{2}
+O(e^{-cN})\le N
```

for a constant $`c\gt0`$ and sufficiently large $`N`$. The risk is at most $`2\sigma_N^2+O(e^{-cN})`$.

## Why the leading precision is optimal

For a lower bound fix any logical input. Denote the variances in its encoded state by $`V_Q,V_P`$. For a fixed value of the other shift coordinate, the classical Fisher informations in any readout are at most $`4V_P`$ for $`u`$ and $`4V_Q`$ for $`v`$. To see this, purify the encoded state and choose the phase of its derivative to subtract the generator mean. Its squared derivative norm is the generator variance, since commuting past the known other displacement adds only a scalar. For each measurement effect $`M`$, Cauchy–Schwarz gives

```math
|\partial\langle\psi|M|\psi\rangle|^2
\le4\langle\psi|M|\psi\rangle
\langle\partial\psi|M|\partial\psi\rangle.
```

Summing the Fisher terms, or integrating the corresponding densities, gives the bound. Finite second moments ensure the norm derivatives exist.

Take independent smooth priors supported strictly inside the two intervals, with finite Fisher informations $`J_u,J_v`$. The scalar van Trees inequality gives

```math
\begin{aligned}
\mathcal R
&\ge\frac1{4V_P+J_u}+\frac1{4V_Q+J_v}\\
&\ge\frac4{8N+4+J_u+J_v}.
\end{aligned}
```

For the first step, integrate by parts in one coordinate against the joint law of the shift and observation. The estimation error times that coordinate's joint score has mean one. The score's second moment is the prior information plus the mean conditional information, since the conditional score has mean zero. Apply Cauchy–Schwarz and repeat for the other coordinate. Equivalently, first round the clipped estimates to a finite mesh and pass to the limit by bounded convergence. For the last step use $`V_Q+V_P\le2N+1`$.

The lower bound ignores recovery entirely. The exact-memory code therefore reaches the leading optimum of a dedicated sensor. As the area approaches the threshold the fixed margins disappear, so this estimate is not uniform in the rectangle. The [boundary protocol](boundary.md) has a different rate.
