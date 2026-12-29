# Resolving both endpoints at the critical area

[Model and theorem](README.md) · [Modular readout](readout.md)

Let $`dWH=2\pi`$. A single grid with periods $`W,H`$ cannot assign both position endpoints from the same residue. The worst case includes both edges even if a continuous prior would give them zero mass. We use a grid slightly narrower in position and wider in momentum. The important choice is **how much narrower**.

## A family of grids

For an integer $`K\ge1`$, define $`K`$ scales indexed by $`j=0,\ldots,K-1`$. At each scale set

```math
\begin{aligned}
\delta_j&=\frac{W}{8}\,4^{-j},&
a_j&=W-\delta_j,\\
B_j&=\frac{2\pi}{d a_j}=\frac{HW}{W-\delta_j},&
e_j&=\frac{\delta_j}{32}.
\end{aligned}
```

Use the [modular encoding](readout.md) with packets supported in

```math
|r_0|\le e_j,\qquad |y_0|\le H\delta_j/(8W).
```

They may be rescaled copies of any fixed real even normalized smooth bump supported inside the unit interval $`(-1,1)`$. The second radius is strictly smaller than $`(B_j-H)/2`$, so there is no momentum wrap. Suppress the scale index temporarily.

Given a measured position residue $`r`$, keep every lift $`r+ma`$ in $`[-W/2-e,W/2+e]`$. Choose the one **nearest either endpoint of the original interval**, with a fixed tie rule. Use this lift to correct the logical shift, then clip the estimate. Define a fixed fallback if no lift is available. The ideal packets always have a valid lift.

## Why a fixed position loses on at most one scale

By reflection it suffices to take $`u\ge0`$. Write $`x=W/2-u`$ for its distance to the right edge. The true lifted value is $`W/2-x+r_0`$. Since $`a\ge7W/8`$, the only possible competitor subtracts one period. Its value is

```math
-W/2+\delta-x+r_0.
```

For this competitor to lie in the allowed enlarged interval we need $`x\le\delta+2e`$. Under that condition the two candidates are near opposite ends. The competitor can win only if

```math
|\delta-x+r_0|\le |x-r_0|,
\qquad\text{so}\qquad x\ge\delta/2-e .
```

Thus a wrong decision at scale $`j`$ requires

```math
15\delta_j/32\le x\le17\delta_j/16.
```

These closed intervals are disjoint because the next scale is four times smaller. The observation holds for **every** packet fluctuation in the prescribed supports. In particular $`x=0`$ is always decoded correctly. Choosing the representative deepest inside the interval would fail there on every scale.

For a uniform choice of scale, the total bad probability is at most $`1/K`$ for each fixed displacement. It is independent of the logical input. The average logical channel has half-diamond error at most $`1/K`$, since a wrong lift can cost at most one and all correct branches act identically on any reference. For the same instrument,

```math
\mathcal R\le
\frac{W^2+H^2}{K}
+\frac1K\sum_{j=0}^{K-1}
\left(e_j^2+\frac{H^2\delta_j^2}{64W^2}\right).
```

The sum is bounded independently of $`K`$. The order of quantifiers matters. The shift is fixed before averaging over the scale, and the bound is uniform in that shift.

## Paying for the scale inside the oscillator

A shared label outside the mode would violate the model. We next implement the uniform choice by a single encoder isometry into the oscillator. The ideal packets have tails at distant physical positions, so simply translating them far apart would not give exactly distinguishable labels.

Let $`V_j`$ be the ideal isometry at scale $`j`$. Its energy formula and the derivative cost of rescaling a fixed bump imply

```math
\|Q V_j\|+\|P V_j\|=O(4^K)
```

in operator norm, uniformly over the scales. Take $`M=K^2 4^K`$. Choose a smooth real function $`0\le\chi\le1`$ equal to one on $`[-1/2,1/2]`$ and zero outside $`[-1,1]`$. Set $`A_j=\chi(Q/M)V_j`$. Then

```math
\begin{aligned}
\|A_j-V_j\|&\le 2\|Q V_j\|/M=O(K^{-2}),\\
\|I-A_j^\dagger A_j\|&\le4\|Q V_j\|^2/M^2=O(K^{-4}).
\end{aligned}
```

The second estimate follows from the removed probability, using $`1-\chi^2`$ in the tail. For large $`K`$ the Gram matrix is invertible. Replace $`A_j`$ by

```math
U_j=A_j(A_j^\dagger A_j)^{-1/2}.
```

This exact isometry changes $`A_j`$ by $`O(K^{-4})`$, by the scalar inverse-square-root bound on eigenvalues near one. Its support stays in $`[-M,M]`$. The extra derivative from the cutoff costs at most $`\|\chi'\|_\infty/M`$, so the same uniform quadrature norm bound holds.

Choose centers $`c_j=j(3M+2W)`$. The encoder is

```math
U=\frac1{\sqrt K}\sum_{j=0}^{K-1}D(c_j,0)U_j.
```

The position supports are disjoint, making $`U`$ an isometry. Even after any promised shift, the enlarged intervals $`[c_j-M-W/2,c_j+M+W/2]`$ do not intersect. Measure which interval contains the mode, translate back by $`-c_j`$, and run the indicated scale decoder. The interval measurement preserves each branch exactly and gives each scale probability $`1/K`$. The unknown momentum produces only a global phase within that branch.

Replacing $`V_j`$ by $`U_j`$ changes the trace distance of the input to the scale decoder by at most $`\|V_j-U_j\|=O(K^{-2})`$, even with a reference. This controls the memory error by contraction. It also controls the change in risk up to the constant $`W^2+H^2`$ because the estimates are clipped. Thus both errors remain $`O(1/K)`$.

## Total energy

The disjoint supports also separate the position and derivative norm integrals. The largest center is $`O(KM)`$, so the full encoder has mean photon number $`O(K^2M^2)=O(K^6\,16^K)`$ for every input. With natural logarithms take $`K=\lfloor c\log N\rfloor`$ for any fixed $`0\lt c\lt1/\log16`$. This fits the budget for sufficiently large $`N`$ and proves uniform convergence at the closed boundary. Sharper rates remain open.
