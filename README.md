# How much phase space can one oscillator sense and remember?

**A single oscillator can recover an unknown state of dimension $`d`$ and estimate both components of a displacement with uniformly vanishing errors exactly when**

```math
d\times\text{area of the shift rectangle}\le 2\pi .
```

The area theorem assumes lossless exposure. The rectangle includes its edges and corners. We use $`[Q,P]=i`$, one exposure and a growing mean photon budget $`N`$. No second system or classical label bypasses the displacement. An arbitrary joint readout must return the memory, including its entanglement with a reference, and report the actual shift on both axes. The [model and theorem](science/README.md) specify the two worst-case errors.

For example, a square of side two fits a bare sensor. The same square is too large for a sensor storing even one qubit. With a qubit, the largest possible square has side $`\sqrt\pi`$.

| Area of possible shifts | What one mode can achieve |
| --- | --- |
| Below $`2\pi/d`$ | [Exact recovery](science/readout.md) with optimal leading summed mean-square error $`(1+o(1))/(2N)`$ |
| Equal to $`2\pi/d`$ | [Both errors vanish](science/boundary.md) at least as fast as $`O(1/\log N)`$. The optimal boundary rate is open. |
| Above $`2\pi/d`$ | [No encoder and readout](science/converse.md) can make both errors vanish, regardless of energy. |

## Why the boundary matters

A grid code reads two modular coordinates while keeping the logical label coherent. Strictly inside the allowed area, narrow packets leave room for every shift. At equality a single periodic readout confuses opposite endpoints. The [boundary code](science/boundary.md) uses several grid widths, stored in widely separated position intervals of the same mode. The receiver reads the width and picks the candidate shift closest to an outer edge. Any fixed shift can fool at most one width. The photon budget includes the cost of separating these intervals.

The [universal upper bound](science/converse.md) uses no assumption about grids. An accurate estimate would let a receiver recover a cell label coherently alongside the stored quantum state. If the rectangle were too large, the resulting entanglement would exceed what a measurement followed by state preparation can preserve.

## What if the mode loses photons first?

On a closed square of side one, a qubit fits with room to spare. With vacuum loss fraction $`1/N`$ **before** the shift, the optimal leading summed risk changes from $`1/(2N)`$ to $`2/N`$. The [direct modular readout](science/loss.md) keeps the original grid periods and returns the qubit with exponentially small worst-case error. Contraction of distant sites costs as much precision as the finite width of the packets.

[Bosonic Sensor Memory Limit](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit) supplies the loss model and the [matching joint lower bound](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/blob/b2722027556affc2dda7b6798a139444f39531be/science/joint.md). The two proofs also give the transition for loss $`c/N`$ and the next term from using the known endpoints.

## Reading and reproduction

- [Scientific account](science/README.md) gives the assumptions, proof routes and a finite error bound.
- [Learning route](learning/README.md) connects a [review of GKP codes](learning/BRIDGE.md) with [30 milestones](learning/milestones.md).
- [Related work](references/RELATED_WORK.md) distinguishes the range limit from local sensitivity, error-detection distance and sensing under loss.
- [Verification](verification/README.md) explains the numerical checks and their limits. Run the following from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check_area.py
python verification/check_square.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
