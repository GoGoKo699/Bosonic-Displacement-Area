# Checking the readout and the area bound

From the repository root with Python 3.12, install NumPy and run with assertions enabled.

```bash
python -m pip install -r verification/requirements.txt
python verification/check_area.py
python verification/check_square.py
```

| Calculation | Expected observation | What it tests |
| --- | --- | --- |
| Seven overlapping label states | Coherent Bell overlap is seven times the overlap after measuring the label | The [coherent extraction step](../science/converse.md#label-extraction) must preserve superpositions. This finite example uses diagonal effects and controlled swaps. |
| Square of side two, qubit memory | Lower gap from the corner density about 0.14519071 | The normalization and finite constants in the [Gaussian test](../science/converse.md#an-explicit-gap) |
| Direct position translation, momentum modulation and Fourier readout | Maximum logical matrix error below $`10^{-9}`$. Reversing the correction phase gives error above one. | The sign, site permutation and residual phase in the [modular decoder](../science/readout.md#what-the-receiver-actually-sees) |
| Six grid widths and 262145 positions, including both endpoints | At most one bad scale. Choosing the deepest lift instead gives six. | The direction of the [boundary decision](../science/boundary.md) using integer comparisons, including worst-case ties |
| [Lossy square](../science/loss.md) at $`N=128,256`$ and $`c=1/2,1,2`$ | Relative variance error below $`10^{-9}`$ in both bases. Holding the sites fixed gives more than 9% error. | A 512-site inverse Zak transform with 256 offsets per site and a full momentum FFT check the two logical parities, energy and one characteristic function value per residual. The vacuum average is analytic. |

The Fourier calculation uses dimensions 2, 3 and 5, all three lifts, one nonzero offset inside each packet, 32768 sampled angles and site indices from −7000 to 7000. It compares the whole conditional matrix with the predicted scalar identity after dividing out the common position packet value. The endpoint check uses zero and both extremes of the allowed position noise. The analytic proofs handle unbounded mode dimension, arbitrary encoders, all offsets, smooth truncation and the order of limits.
