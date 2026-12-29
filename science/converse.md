# Turning a displacement estimate into a larger memory

[Model and theorem](README.md) · [Modular readout](readout.md)

Partition the promised rectangle into small cells. If a sensor can reliably identify a cell, we can extract its label **coherently**, undo the known displacement to its center and then recover the original register. The test below turns the number of cells into an entanglement requirement. No grid structure is imposed on the encoder.

## A channel for comparison

Let $`\Phi_m`$ denote the density matrix of the unit maximally entangled vector of dimension $`m`$ on each side. A separable state has overlap at most $`1/m`$ with it, by Cauchy–Schwarz for product vectors and convexity.

Add an independent Gaussian displacement with density

```math
g(t)=\frac{1}{2\pi}\exp(-\|t\|^2/2).
```

This channel is heterodyne measurement followed by coherent-state preparation and therefore breaks entanglement. To check the variance, write $`|s\rangle=D(s)|0\rangle`$. The heterodyne effects are $`|t\rangle\langle t|\,d^2t/(2\pi)`$, and $`|\langle t|s\rangle|^2=e^{-\|s-t\|^2/2}`$. On a coherent input both channels therefore give the same mixture of coherent states with center $`s`$ and unit variance in each coordinate. Equality extends to every input. Indeed the coherent diagonal of any bounded observable determines it, by expanding $`e^{|\alpha|^2}\langle\alpha|A|\alpha\rangle`$ in $`\alpha`$ and its conjugate, where $`\alpha=(u+iv)/\sqrt2`$. Apply this to the two adjoints on each observable. The use of Gaussian noise here is only a test of a proposed code.

## Label extraction

Divide each side of $`R`$ into $`n`$ equal parts. Put $`K=n^2`$ and denote the centers by $`s_j`$. For fixed $`0\lt\eta\lt1`$, take the centered rectangle $`T`$ of widths $`(1-\eta)W/n`$ and $`(1-\eta)H/n`$. If $`t\in T`$, then $`s_j+t`$ lies inside cell $`j`$ at distance at least

```math
b=\eta\min(W,H)/(2n)
```

from any cell boundary. Assign every clipped estimate to a cell, resolving ties by any fixed rule. The instrument induces a POVM $`\{M_j\}`$ on the shifted mode. For the encoded maximally mixed logical input and shift $`s_j+t`$, the probability of a wrong cell is at most $`p=\mathcal R/b^2`$ by the second-moment inequality.

Let $`|\Psi\rangle_{RAE}`$ purify the result of applying the encoder to half of $`\Phi_d`$, where $`A`$ is the mode, $`R`$ here denotes the untouched reference and $`E`$ purifies the encoder's discard. Form the test input

```math
\frac{1}{\sqrt K}\sum_{j=1}^{K}
|j\rangle_J D(s_j)_A|\Psi\rangle_{RAE}.
```

The orthogonal reference labels $`J`$ normalize this vector even if the translated states overlap. Neither a pure encoder nor a new isometry on a $`Kd`$-dimensional input is required. The comparison channel acts on $`A`$ alone. Its entanglement bound has no input energy constraint.

Condition temporarily on a particular Gaussian shift $`t\in T`$. The receiver applies the isometry

```math
V=\sum_\ell|\ell\rangle_L\otimes\sqrt{M_\ell},
```

then applies $`D(-s_\ell)`$ controlled by $`L`$. Finally it runs the original logical decoder on the mode, discarding its estimate. This is one fixed decoding map, independent of the unknown $`t`$.

For a normalized branch $`|\xi_j\rangle=D(t)D(s_j)|\Psi\rangle`$ the squared vector distance between $`V|\xi_j\rangle`$ and $`|j\rangle_L|\xi_j\rangle`$ is

```math
2-2\langle\xi_j|\sqrt{M_j}|\xi_j\rangle\le 2p,
```

because $`\sqrt{M_j}\ge M_j`$. Orthogonality in $`J`$ averages these squared distances without a factor of $`K`$. Importantly, $`L`$ remains coherent.

For the ideal appended label the controlled displacement gives

```math
D(-s_j)D(t)D(s_j)=
e^{i(t_p s_{j,q}-t_q s_{j,p})}D(t).
```

The phase magnitude in the exponent is at most $`WH/(2n)`$. Removing it adds at most this much vector error. The remaining ideal vector factors into the maximally entangled label pair and $`D(t)|\Psi\rangle`$. Since $`t`$ itself lies in the promised rectangle, the original decoder returns the logical pair with trace distance at most $`\epsilon`$ from $`\Phi_d`$, after tracing out $`E`$.

## The area bound

Trace distance of normalized pure states is at most their vector distance and cannot increase under decoding. The test for $`\Phi_K\otimes\Phi_d`$ therefore succeeds, for every $`t\in T`$, with probability at least

```math
1-\epsilon-\sqrt{2\mathcal R}/b-WH/(2n).
```

On Gaussian averaging the decoded state is separable across the reference and receiver, and the product test is a maximally entangled test of dimension $`Kd`$. Contributions from outside $`T`$ are nonnegative. Writing $`G(T)=\int_T g(t)\,d^2t`$ gives the finite bound

```math
\epsilon+\frac{\sqrt{2\mathcal R}}b
\ge 1-\frac{WH}{2n}-\frac1{Kd\,G(T)}.
```

First take both errors to zero for each fixed $`n,\eta`$. Then take $`n\to\infty`$. By continuity of the Gaussian density at zero,

```math
K G(T)\longrightarrow
(1-\eta)^2 WH/(2\pi).
```

Finally let $`\eta\downarrow0`$ to get $`dWH\le2\pi`$. For a strictly larger area, one can fix a small positive $`\eta`$ and then a finite $`n`$ making the right side positive. The argument actually needs reliable estimates only on the maximally mixed logical input and reliable memory only on its entangled purification.

## An explicit gap

For $`W=H=d=2`$, choose $`n=100`$ and $`\eta=0.03`$. Then $`b=0.0003`$ and $`G(T)`$ is the square of the standard normal mass of $`[-0.0097,0.0097]`$. Even bounding the density from below by its corner value gives

```math
\epsilon+\sqrt{2\mathcal R}/0.0003 \gt 0.145.
```

This numerical gap illustrates positivity. It is not optimized. Measuring the label irreversibly in the test would reduce the ideal label-pair overlap from one to $`1/K`$, losing the factor that makes the area bound sharp.
