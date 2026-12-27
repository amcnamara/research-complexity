# Variable owners and impossible data

[`adaptive.py`](adaptive.py) tests the [directed calculation](information.md#many-separated-targets) on a fixed finite machine. Run `python3 -B adaptive.py`. This is a test of the record and weights. The tile width and heavy threshold are chosen to exercise the cases at small sizes.

Use two blocks of side two, reveal after two or four bundles and try all four selector vectors. Hold all physical data fixed except five identity bits $`x_0,\ldots,x_4`$ and their five targets $`y_0,\ldots,y_4`$. These are vertices zero, one and two in the first block and zero and one in the second, in order. Give as preparation $`x_0\oplus y_0`$ and a noisy flag from each array. For the source, set

```math
A(x)=32+(-1)^{x_1+x_2}+2(-1)^{x_3+x_4}
```

and emit one with probability $`A(x)/64`$, analogously and independently for targets. Inspect the preparation with parity zero and both flags one. The conditional marginals relative to the uniform free arrays have densities $`A(x)/32`$ and $`A(y)/32`$. Each averages to one and leaves its first bit fair. Under the true law $`x_0=y_0`$. Under the comparison product law the first bits can disagree. Clip each density at $`33/32`$, deleting atoms above this threshold, so the ones with numerator 35 contribute zero.

The machine compares that first pair against the prepared parity, entering an infinite input hold if they disagree with it. It otherwise advances through the data in unit steps. It writes the current symbol by XOR into the old cell and changes its route according to the old cell, data and selector. The marker answer is the current work bit. These rules only use a bounded input index in control and local reads. They need no knowledge of the observer's partition. One can use the prepared parity in the initial state and ignore the flags.

Take width four, all offsets, and split on a strict majority of early identities. Test all 1,024 inputs in each of the 32 settings. Check that each finite record determines the free-bit labels and is the product of its projections to those labels. Use just the early free identities with separated matching targets to choose a directed cut. Verify that each side determines its subtotals, that refined classes are rectangular and that selection and total movement are constant within each. Take a cap at the median finite cost for the given setting. For each retained rectangle fix the bits outside the directed matching. After removing the inner-product sign, check factorization by the two-by-two minors through a nonzero entry. Also check the unnormalized squared sign bound $`n^3 33^4`$ for integer weight numerators and $`n=2^l`$ where $`l`$ is the size of the directed matching.

The run has 16,384 looping and 16,384 halting paths. Summing distinct free-bit ownership lists within each setting gives 402, so the partition really varies with data. The script checks 6,375 products and 963 retained rectangles. It checks 2,350 endpoint slices, with 11 having multiple nonzero rows **and** multiple nonzero columns. The counts include only bounded tests. The [proof](information.md) deals separately with unbounded holds, large tapes and fresh coins.
