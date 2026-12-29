# From a square grid to two outputs

A bare square grid repeats after a shift of $`\sqrt{2\pi}`$ on either axis. For a stored qubit the syndrome repeats after $`\sqrt\pi`$. Consider a force known only to move the oscillator by up to one unit in either direction. The square of possible shifts fits the first grid and exceeds the second. The surprising step is to show that even a sensor built without any grid cannot solve the second problem reliably.

Start with the [reading bridge](BRIDGE.md) to the review by Brady and collaborators. The [30 milestones](milestones.md) organize twelve background ideas and eighteen steps through the result.

| Question | Route |
| --- | --- |
| Why can't a completely different probe beat the area? | M13–M19 and the [coherent label test](../science/converse.md) |
| Can position and momentum be measured accurately without exposing the logical amplitudes? | M20–M25 and the [modular readout](../science/readout.md) |
| What happens to the two opposite endpoints? | M26–M28 and the [critical construction](../science/boundary.md) |
| What changes on a square of side one after vacuum loss? | M29–M30 and the [two-axis readout](../science/loss.md) |

For a concrete endpoint example, set the full position width to one. With period $`7/8`$, the shift $`1/2`$ and the shift $`-3/8`$ give the same noiseless residue. Favoring the nearer edge saves $`1/2`$ and sacrifices $`-3/8`$. On the next grid the period is $`31/32`$, and the latter point has no competing lift. The proof shows why this happens uniformly, including when the grid packets have nonzero width. [Run the finite checks](../verification/README.md) to see what reverses when the decoder instead chooses the deeper point.
