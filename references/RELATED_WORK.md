# What the area theorem adds

[Scientific account](../science/README.md) · [Bibliography](references.bib) · [Reading bridge](../learning/BRIDGE.md)

## A grid cell and a universal limit

[Gottesman, Kitaev and Preskill](https://arxiv.org/abs/quant-ph/0008040v3) give the stabilizer and dual lattices of oscillator codes. In units with $`[Q,P]=i`$, a single-mode stabilizer cell of area $`2\pi d`$ gives a **syndrome** cell of area $`2\pi/d`$. This accounts for the natural scale in the question. It leaves open whether a different encoder, measurement or use of a nonperiodic state could exceed that range while returning a quantum register.

[Duivenvoorden, Terhal and Weigand](https://arxiv.org/abs/1603.02242v4) study a bare grid sensor, including a cell of area $`2\pi`$ in Fig. 1. [Labarca and collaborators](https://arxiv.org/abs/2506.20627v1) analyze stabilized two-quadrature sensing, finite ranges and Gaussian priors. Local sensitivity, average error for a fixed prior, and uniform ordinary displacement error on a closed rectangle impose different tests. In particular, edge points can carry zero prior probability and still control the uniform error.

The [converse](../science/converse.md) starts from arbitrary channels and instruments. Its key step is converting a fine estimate into a coherent cell label, multiplying the tested memory dimension by the number of cells. That lets a Gaussian channel which breaks entanglement probe an arbitrarily small common neighborhood of every cell center. [Burchards](https://arxiv.org/abs/2502.09514v2), Theorems 1–2, instead bounds oscillator codes by distance using radial error-detection conditions. For a one-dimensional code every error has scalar compression, yet a bare sensor still faces a range bound.

## What is inherited in the construction

[Pantaleoni, Baragiola and Menicucci](https://arxiv.org/abs/2210.09494v2) describe Zak coordinates and logical phase correction. [Shaw, Doherty and Grimsmo](https://arxiv.org/abs/2210.14919v3), especially Eqs. (18a–b), explain the logical effect of crossing a stabilizer subsystem boundary. [Matsuura, Menicucci and Yamasaki](https://arxiv.org/abs/2410.12365v1) use support-restricted syndrome states in fault-tolerant computation. These ingredients underlie the [interior code](../science/readout.md). The precision comparison uses a scalar Bayesian information bound on each axis and derives it directly.

At equality a fixed periodic readout fails to separate both ends of the full interval. The [boundary construction](../science/boundary.md) chooses among different grid widths and resolves an ambiguous residue toward the nearer edge. Each possible true shift can cause a mistake on at most one width. Spatial separation, a smooth cutoff and an isometric correction keep the choice inside the only transmitted mode.

## Different ways of storing information

[Bai and collaborators](https://arxiv.org/abs/2610.39208v1) combine a one-parameter force phase with a recoverable qubit under continuous photon loss. Their two probe quadratures in Supplement I.2 concern one phase. [Bosonic Sensor Memory Limit](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/tree/a8987b4a3c0f178866097aa311ad7137dd41807c) treats a scalar position shift after loss that decreases inversely with energy. It bounds the growth of the memory dimension through the loss environment. Here a second independent shift direction imposes a finite area limit even **without** loss. No comparison of loss exponents follows.

[Bosonic Noise Dimension](https://github.com/GoGoKo699/Bosonic-Noise-Dimension/blob/b25feb88bdccf988b1980cf5754ef12ce53de29a/science/03-converse.md) also uses a heterodyne reference channel. It concerns repeated transmission through a known random shift law without demanding a shift estimate. Direct relative-entropy comparison of uniform noise on a centered rectangle with the unit Gaussian gives $`\ln(2\pi/(WH))+(W^2+H^2)/24`$ nats. The strictly positive second term prevents that direct comparison from giving the sharp threshold here.

An untouched idler changes the problem. [D'Ariano, Lo Presti and Paris](https://arxiv.org/abs/quant-ph/0109040v1), Eq. (3), give an entangled two-mode displacement strategy. If an idler could reach the decoder, the Gaussian test on the exposed mode would no longer force separability across the whole receiver. These comparisons concern the specified results and interfaces, not a general classification of simultaneous sensing and error correction.

## How loss changes the two-axis problem

The [lossy square theorem](../science/loss.md) combines the interior Zak coordinates with the above attenuation model. It keeps the two syndrome periods fixed. In particular the scalar receiver’s contraction of its position period cannot be applied independently on both axes while keeping the product of periods fixed. [Harris et al.](https://arxiv.org/abs/2504.13497) analyze logical channels under loss, including the effect of contraction. Here the outcome itself has to estimate two additional unknown shifts uniformly. We derive the law of those outcomes and certify the qubit for that same readout.

The [joint precision proof](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/blob/b2722027556affc2dda7b6798a139444f39531be/science/joint.md) gives the lower bound and classical endpoint correction. The contribution here is the matching one-mode realization and memory guarantee. These statements concern an interior square with inverse-energy loss. They do not establish a lossy area threshold.
