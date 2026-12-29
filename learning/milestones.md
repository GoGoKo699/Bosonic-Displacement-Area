# Understanding the displacement area law

The first twelve milestones connect oscillator kinematics, quantum recovery and the limitations of modular readout. The remaining eighteen reconstruct the range limit, the two lossless constructions and the effect of vacuum loss on precision inside the allowed area. Section and equation numbers for the review refer to the [Brady et al. reading bridge](BRIDGE.md).

## Background and preliminaries

### M01 · What does energy buy in an oscillator?

The vacuum contributes one half to each quadrature variance. Express the mean photon budget as a bound on the sum of second moments. This is the starting resource for the [experiment](../science/README.md#experiment). Read II.2.1 and trace how Example II.7 changes the second moments with a vacuum environment.

### M02 · How does a displacement act on a wavefunction?

Use M01 to separate position translation from momentum modulation and identify the common half-phase. Match the [physical shift](../science/README.md#experiment) to Eq. (14) of the review.

### M03 · When can a common phase matter?

Compose two shifts from M02 in opposite orders. A branch-dependent phase becomes observable when labels stay coherent. This will enter [label extraction](../science/converse.md#label-extraction).

### M04 · Why keep a reference out of reach?

Use the quantum output in M02 to compare preserving basis populations with preserving all correlations. Identify what the [memory error](../science/README.md#experiment) tests and why a reference cannot assist recovery.

### M05 · What does the receiver report?

Combine M02 and M04. An instrument returns an estimate and a register. Averaging over reports defines its logical channel. Check which averages and suprema appear in the [two criteria](../science/README.md#experiment).

### M06 · Why is the entire rectangle important?

Use M05 to compare clipping, periodic loss and ordinary squared error. A prior may ignore an endpoint that controls a worst case. Compare VIII.3.2 with the [closed-rectangle statement](../science/README.md#area-theorem).

### M07 · Which modular quantities commute?

Use M03 to recognize when the Weyl phase equals one. Connect the two commuting stabilizers of Eq. (57) to reading two modular offsets in the [same mode](../science/readout.md).

### M08 · Where does the logical dimension enter?

Starting from M07 and Eqs. (58)–(59), distinguish a translation that exchanges qubit labels from one preserving every label. This motivates [two different periods](BRIDGE.md#read-the-square-example-first).

### M09 · How can a line carry two continuous coordinates?

Use M08 to split position into a cell index, a logical label and a remainder. Fourier transforming the integer index gives the second bounded coordinate. Compare Eq. (89) with the [unitary transform](../science/readout.md#coordinates-and-input-energy).

### M10 · How does a narrow modular packet cost energy?

Combine M01 and M09. A derivative in the Fourier coordinate measures the spread of the cell index. A derivative in the position remainder measures momentum. Read IV.4–5 and the [energy identity](../science/readout.md#coordinates-and-input-energy).

### M11 · What survives a measurement followed by preparation?

Use M04 to bound the overlap of a product vector with a maximally entangled state. Extend the argument to mixtures and recognize why [heterodyne and reprepare](../science/converse.md#a-channel-for-comparison) can serve as a test.

### M12 · What does a lattice example leave open?

Combine M05–M11. State the difference between a local sensitivity, a range achieved by one grid, and a limit on all instruments. Locate these distinctions in the [area theorem](../science/README.md#area-theorem) and [comparisons](../references/RELATED_WORK.md).

## Narrative and innovation

### M13 · How does an estimate identify a cell?

From M06 and M12, place a smaller rectangle around each cell center. Convert the distance to a boundary into the [wrong-cell bound](../science/converse.md#label-extraction) using the mean squared error.

### M14 · Which labels may be put in superposition?

Use M04 and M13 to build the translated test input. Explain why orthogonality in the reference normalizes the superposition even with overlapping [mode states](../science/converse.md#label-extraction).

### M15 · How can a readout avoid destroying relative phases?

Use M13–M14 to replace the measurement with a square-root isometry. Compare the [vector error](../science/converse.md#label-extraction) to the chance of misidentification and explain why errors average without a factor of the label count.

### M16 · How much phase remains after recentring?

Combine M03 and M15. Track the phase left by the controlled inverse translation. Its magnitude is [uniformly small](../science/converse.md#label-extraction) because the common displacement shrinks with the cell.

### M17 · Why does the original decoder suffice?

Use M05 and M16. Once the center is removed all branches have the same residual displacement inside the promise. Recover the original pair together with the [entangled label pair](../science/converse.md#the-area-bound).

### M18 · How does a tiny probability bound a large area?

Combine M11 and M17. The Gaussian probability of the small rectangle shrinks at precisely the rate at which the label dimension grows. Derive the [finite inequality](../science/converse.md#the-area-bound) before taking limits.

### M19 · What keeps the bound uniform in energy?

Use M18 to order the energy, mesh and margin limits. Then fix a finite grid to see the obstruction on a [square of side two](../science/converse.md#an-explicit-gap) with qubit memory.

### M20 · Which phase protects the stored amplitudes?

Return to M09–M10. Differentiate the logical phase in the [inverse Zak encoding](../science/readout.md#coordinates-and-input-energy) and see how it cancels the dependence of the position cost on the logical label.

### M21 · What does a wrap do to the register?

Use M02 and M20 to relabel the Fourier sum after translation. Separate the [cyclic logical shift](../science/readout.md#what-the-receiver-actually-sees) from the common phase and the measurable noise offsets.

### M22 · When is the estimate also a recovery instruction?

Join M05 and M21. Undo the measured phase, identify the correct lift and invert the cyclic permutation. Check that [the observed density](../science/readout.md#what-the-receiver-actually-sees) carries no logical information.

### M23 · Why do strict margins permit exact recovery?

Use M08 and M22 to choose a period strictly between the two width constraints. Compact support gives [two simultaneous guard intervals](../science/readout.md#strictly-below-the-area-limit) even at finite energy.

### M24 · How should the probe divide its energy?

Combine M10 and M23. Compare the derivative cost and measurement variance of each cut-off Gaussian. Equal widths attain the [leading precision](../science/readout.md#strictly-below-the-area-limit) while preserving the register exactly.

### M25 · Can any readout beat that leading coefficient?

Use M01 and M24. Apply the score bound separately on the two axes and combine the reciprocal terms with the total variance budget. The [lower bound](../science/readout.md#why-the-leading-precision-is-optimal) also holds for a bare sensor.

### M26 · Why narrow a grid that is already too small?

Starting from M06 and M23, reduce the position period to free momentum slack. Locate the only remaining ambiguity in [two possible lifts](../science/boundary.md#a-family-of-grids).

### M27 · Why choose the nearer outer edge?

Use M21 and M26 to derive a two-sided condition on the true distance to the edge. Compare with a rule that favors the center. Their [endpoint errors](../science/boundary.md#why-a-fixed-position-loses-on-at-most-one-scale) differ even for a perfectly known residue.

### M28 · How can an oscillator carry several grid scales?

Use M27 to show that a fixed shift lies in at most one bad interval. Average over a [uniform scale label](../science/boundary.md#why-a-fixed-position-loses-on-at-most-one-scale) before taking the worst case. Use M10 to account for smooth truncation, restored orthogonality and the [energy cost](../science/boundary.md#paying-for-the-scale-inside-the-oscillator) of separating the scales inside the oscillator.

### M29 · How can the same grid tolerate vacuum loss?

Return to M04 and M20–M24 on a square of side one. Use the [symmetric phase](../science/loss.md) to relate the two quadrature laws. Track both site contraction and vacuum noise. Explain why two parity correlations certify a Bell pair while the actual receiver reads only the remainders.

### M30 · Which limits are sharp?

Combine M19, M25 and M28 to recover the [closed lossless threshold](../science/README.md#area-theorem), the interior optimum and the unresolved rate at equality. Explain why a bypassing [idler](../references/RELATED_WORK.md#different-ways-of-storing-information) changes that problem. For M29, match the two marginal risks at loss $`1/N`$ to the [joint bound](https://github.com/GoGoKo699/Bosonic-Sensor-Memory-Limit/blob/b2722027556affc2dda7b6798a139444f39531be/science/joint.md) and identify which gain comes from using the known interval after readout.
