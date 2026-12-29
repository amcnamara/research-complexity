# Cuts, collisions and shared values

## One wire between two full batches

Take two successive two-row slabs on label directions $`(0,1)`$ and $`(2,3)`$. Fix all unused bits at zero in each chosen batch. The first uses labels $`0,1,2,3`$ and the second uses $`0,4,8,12`$. Each batch is full. They share only label zero at their common level. Its actual lifted site is used with opposite signs in their integer changes.

[The two-batch test](controls.py) checks the two-leaf selection rule on every odd-total choice of the 15 distinct boundary bits. The two leaves form a local test. The full generator is checked separately. Among the 16,384 choices, selected changes $`-3,-1,1,3`$ occur 1,024, 7,168, 7,168 and 1,024 times respectively. In each case all four frozen sums are evaluated and exactly one equals one. It agrees with the shared register.

For example let the first batch receive four ones, have all zero intermediate wires and output a one only on label zero. The changes are $`2,2,-1,0`$. Let the second receive only that one and send three ones. The first batch is selected. At its change of three every term uses the same factor $`1/3`$. Giving the negative term its own unit multiplier would change the result to $`1/3`$. Discarding changes of two would give $`-1/3`$.

## Repeat a whole source in every frozen sum

In the first row take a switch with constant inputs one and fix the four lifted output bits to zero, a complete failure of magnitude two. In [the list (5)](normalize.md#print-and-charge) the empty magnitude mask occurs with positive coefficient before applying the sign. This ordinary source can therefore occur across all frozen sums with the same path. The product expansion from [the previous lower bound](../bit-joint-helpers/products.md#products-with-overlapping-refinements) must allow identical ordinary factors.

Repeat this ordinary indicator $s$ times. Before collecting, each factor has 16 equally weighted Walsh masks. Their XOR is uniform on 16 masks, exactly four of which use only whole pairs. Thus the surviving fraction is $`1/4`$ at every positive multiplicity. A factor $`4^{-s}`$ would already be false for $`s=2`$.

For a separate subtraction test, let the exterior raw outputs both be one, lifted independently and uniformly. The ordinary failure is zero there. The moment for each full pair contributes a minus sign. Add four interior bits with zero frequency. Project to the nearer of the zero and all-ones words on eight bits, with coordinate costs $`256+2^{7-i}`$ for $`0\le i\lt8`$ and the exterior positions first. The indicator of projecting to zero excludes exactly the all-ones exterior frequency. Holding this test on the total mask gives signed average $`-1/16`$ after the Fourier weights. Omitting any nonempty set of masks from the test gives zero after summation, since a missing variable restores the incompatible whole source. The script verifies these cancellations separately through $`s=4`$. This checks the subtraction in isolation, with a constant hard cutoff.

## A minimal support split between two dense groups

Here is an analytic stress test for [the earlier cut argument](../bit-joint-helpers/diameter.md#a-cut-grown-from-the-middle) at `8add699f30d268900e5fb960ce4c8911220ca79c`. It concerns the mask space in that proof. The [new counterexample](normalize.md) needs no correlation hypothesis.

Use the earlier $`\delta=2^{-80}/(K^2\lceil\log_2(K+1)\rceil^2)`$, $`p=1/\delta`$ and $`\beta=\delta`$. Take two blocks $A,B$ of $p$ coordinates and one additional coordinate. The two-dimensional space repeats a bit on each block and puts their XOR on the additional coordinate. The support $`T=A\cup B`$ is minimal. Flipping either block lies in the coset of the single additional coordinate. At common positive field $`\delta`$ the two signs $X,Y$ of the blocks have weight proportional to

```math
\exp(X+Y+\delta XY).
```

Write $`u=\tanh 1`$ and $`v=\tanh\delta`$. The coset ratio from reversing the first block is

```math
R(A)=R(B)=\frac{1-vu^2}{1+vu^2},\qquad
-2\log R(A)=4\mathop{\mathrm{arctanh}}\nolimits(vu^2)\in[\delta,3\delta] .
```

Indeed $`3/4\lt u\lt4/5`$, $`\delta/2\le v\le\delta`$ and $`x\le\mathop{\mathrm{arctanh}}\nolimits x\le x/(1-x)`$ for $`0\le x\lt1`$. These formulas follow by expanding the two-spin weight using $`1+vXY`$. The space already meets the earlier stopping rule. Reversing any proper nonempty part of a block makes its effective field have absolute value at most $`1-2\delta`$. Replacing both block fields and the interaction by absolute values can only increase the partition sum, by the expansion into hyperbolic cosines and sines. With all parameters nonnegative the log derivative in that block field $x$ is at least $`\tanh x`$. The final interval from $`1-2\delta`$ to one alone gives a log deficit at least $`\delta`$. Whole-block reversals give the space itself or the ratio above.

The ratio of cross-block covariance to within-block covariance is

```math
\frac{\mathop{\mathrm{Cov}}\nolimits(X,Y)}{\mathop{\mathrm{Var}}\nolimits(X)}
=\frac{v(1-u^2)}{1-v^2u^2}
\in[9\delta/50,\delta].
```

In fact the cross covariance is $`v(1-u^2)^2/(1+vu^2)^2`$. With the earlier off-diagonal weight $`\beta^2 C_{ij}/128`$, the distances from one endpoint to the remaining points of its block and to the other block differ by at least $`\log(1/\delta)`$. There is an empty interval between two large groups of positions in that projection. Nevertheless the log gap of the split has order $`\delta`$. There are $`p^2`$ crossing pairs, each with $`\beta^2 C_{ij}=\Theta(\delta^3)`$. Their sum has order $`\delta`$ as well. Large separation alone does not let one discard the multiplicity of the crossing pairs. This example does not meet the excessive-diameter hypothesis used to derive a contradiction in the earlier proof.

## Scope of the tests

The restricted bound [in (8)](cells.md) pays for cuts in the physical network. It uses a shared set of affine pivots and a bound on the number of switches per sweep for arbitrary cells. The mask-space example above tests a different step of the earlier general lower bound. Neither test imposes an independent choice of helper value per use.
