# From a grid state to a limit on every sensor

The educational anchor is the review by Anthony J. Brady, Alec Eickbusch, Shraddha Singh, Jing Wu and Quntao Zhuang, [*Advances in Bosonic Quantum Error Correction with Gottesman–Kitaev–Preskill Codes: Theory, Engineering and Applications*](https://arxiv.org/html/2308.02913v4), arXiv:2308.02913v4, 10 May 2025. Equation and section numbers below are for that version.

| Start in the review | Carry into this project |
| --- | --- |
| II.2.1–2, especially Eq. (14) | The two-component displacement vector becomes $`(u,v)`$. Both conventions have unit commutator scale. Check the [position action](../science/README.md#experiment) and the central phase in [label extraction](../science/converse.md#label-extraction). |
| Example II.7, Eq. (37) | Set the environment to vacuum. The signal amplitude is multiplied by $`\sqrt\eta`$ and the vacuum enters with amplitude $`\sqrt\lambda`$, where $`\lambda=1-\eta=c/N`$. The [lossy problem](../science/loss.md) applies the unknown displacement **after** this step. |
| IV.1, Eqs. (56)–(59), and IV.2–3 | Distinguish a full stabilizer translation from the shift that first repeats a syndrome. This distinction fixes the factor of $`d`$ in the [cell dimensions](../science/readout.md#coordinates-and-input-energy). |
| IV.4–5, especially Eqs. (85) and (89) | Replace the review's Zak period by $`L=da`$ here. Split the position remainder into $`ak+r`$ and keep $`k`$ as a quantum register. Our frequency coordinate is $`y`$. The normalization becomes $`\sqrt{L/(2\pi)}=1/\sqrt B`$. |
| VIII.3.2 | The same modular observable can resolve both small shifts. Compare the single-shot setting there with our [ordinary squared risk](../science/README.md#experiment), which penalizes a whole-period error. |

## Read the square example first

The review's canonical sensor has period $`\sqrt{2\pi}`$ on each axis. The qubit comb in Eq. (58) has two offsets separated by $`\sqrt{\pi}`$. Translating by that distance exchanges logical basis states while leaving the syndrome unchanged. Thus the full translation back to an identical basis state and the first repeated syndrome have different periods. For general $`d`$, the corresponding position periods here are $`da`$ and $`a`$.

In the [readout](../science/readout.md), the factor $`e^{iaky}`$ compensates for the logical position offset. Omitting it makes the unknown momentum act on the stored amplitudes. Smooth compact support in the modular variables permits exact recovery away from a wrap. This is a particular choice of finite-energy packet, distinct from simply truncating an ideal comb at a fixed Fock number.

## Two further steps

The review explains the lattice mechanism. To decide what happens for any encoder, [the converse](../science/converse.md) turns accurate estimates into coherent labels and tests the result on an entanglement-breaking channel. To handle the endpoints of the full cell, [the boundary argument](../science/boundary.md) changes the width across sectors of one mode. Neither step assumes that the unknown displacements avoid the boundary.

## What changes when the grid contracts?

Take a qubit and a square of **side one**. Its corners leave room inside a syndrome cell of side $`\sqrt\pi`$. Under loss, more distant sites move farther toward the origin. A model that simply adds vacuum noise misses that motion.

The [symmetric Zak packet](../science/loss.md) adds a common phase $`e^{iry/2}`$ to the encoding above. Exchanging logical bases then gives the same calculation for both quadratures. The receiver reads two remainders. The parities of the corresponding bins test the qubit in two bases in the proof. Recording either parity in the receiver would expose logical information.

At $`\lambda=1/N`$ each remainder has variance $`1/N`$ up to exponentially small errors before clipping. These two marginal laws suffice to add the risks. The [joint lower bound](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/blob/b2722027556affc2dda7b6798a139444f39531be/science/joint.md) explains why a single apparatus cannot reduce that leading sum, even if relieved of the memory task.

Continue to the [30 milestones](milestones.md) for the dependencies and proof locations.
