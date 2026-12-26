# Compressing populations when only weight is visible

**LIMIT · candidate for [obstruction](../../../../../../OBLIGATIONS.md).** Use the direct linear case of [the previous support test](../sim-limit-support/result.md#quantifiers-and-size) at `5c4f99a677945eb69f7b8e32e519309ab6a47043`. Here is the full convention.

* At order $`V`$ let $`N=\binom V2`$, $`\ell=\log_2 N`$, $`q=\lfloor\ell\rfloor`$, $`R=\ell^{3/2}`$. The affirmative label for HC at any order is a clique on at least half the vertices, rounded up.
* Fix one finite input-independent law of single-output circuits at each order. Count binary AND and OR and at most $`q`$ unary NOTs per draw, including input negations. Constants, wires, fan-out and sharing are free. In a fixed topological order per draw, the next NOT input after **every** prefix of NOT outputs has a positive unbounded-fan-in description of depth at most two. Both mean actual size and mean sum of description sizes over all prefixes, including unreachable ones, are polynomial. Frozen positive continuations may have arbitrary depth.
* Use $`b=\lfloor\delta V\rfloor`$ source vertices for sufficiently small fixed $`\delta\gt0`$, at most $`1/200`$. Join a clique of size $`f=\lceil V/2\rceil-\lceil b/2\rceil`$ to the source graph $`Z`$. In the middle interval $`I=[\lceil N/3\rceil,\lfloor 2N/3\rfloor]`$ of $`W`$ integer weights, fill to weight $`w`$ by the first $`w-\binom f2-fb-|E(Z)|`$ edges of one uniform order on the $`J=N-\binom{b+f}2`$ positions outside the joined core. Condition on no threshold clique meeting an outside vertex at the largest prefix even after completing the core. Then the label is that of $`Z`$ throughout. Apply an independent uniform data permutation.
* The only visible information is $`w`$. The response $`P_Z(w)`$ averages over the order, data labels and draw. Minimize over a yes law $`\mu`$ and no law $`\nu`$ on source graphs **fixed across all weights**, with arbitrary atom masses. Write $`H`$ for the unrestricted minimum, $`H_m`$ for that with at most $`m`$ graphs per side. The objective is

```math
F(\mu,\nu)=\frac1W\sum_{w\in I}
\left(\mathbb E_\mu P_Z(w)-\mathbb E_\nu P_Z(w)\right)_+ .
```

By minimax $`H`$ is the best worst-pair signed gap with a single selector in $`[0,1]^I`$, since the positive part maximizes over that interval at each weight. The support restriction permits a different selector for each pair of populations.

## Why variation is available

For each $`Z`$,

```math
\sum_{w,w+1\in I}|P_Z(w+1)-P_Z(w)|\le B,\qquad B=O(R),\quad B\ge1 . \qquad (1)
```

First omit the safety conditioning and fix the permutation. The $`J=\Theta(N)`$ free positions face constant pins on the rest. Their counts run through consecutive integers with fractions between $`1/16`$ and $`2/3`$ by [the inner padding bound](../sim-limit-averages/bands.md#the-inner-random-padding) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`. Apply [the slice variation estimate (1)](../sim-limit-scattered/variation.md) at `96353e2ec5bafdefe6999d9382f765616d216d72` with $`\sigma=1/32`$, then average the permutation by the triangle inequality. Each unconditioned prefix gives the uniform subset at its size. Safety fails with probability $`2^{-\Omega(V)}`$ by the same padding bound. Conditioning changes each coordinate by at most that probability, adding at most $`2W\,2^{-\Omega(V)}`$ to variation. All constants are uniform in the source. This application uses the hidden draw and a fixed law. It does not bound variation along each sampled chain. The underlying variation estimate was included in [the earlier independent review](../sim-check-scattered/review.md#checking-the-variation-bound) at `c64a5ad16e66c10e83a4cdf5731da4417c913639`.

## A finite compression lemma

Suppose any finite family of rows in $`[0,1]^W`$ has variation at most $`B\ge1`$ per row. Use the Euclidean norm with **uniform probability** on the columns. Every mixture of rows has a mixture on at most $`m`$ of the original rows within

```math
\min\left(m^{-1/2},\,256\sqrt B/m\right) . \qquad (2)
```

The first bound follows by independent sampling and the sum of coordinate variances under uniform column weights. It also suffices for $`m\lt16`$. For the other bound, first reduce support to at most $`W+1`$ by affine dependence. Move along a nonzero dependence preserving the sum of masses and all columns, stopping when some mass hits zero, and repeat.

At a step with $`n\gt m\ge16`$ positive masses $`x_i`$, set $`k=\lfloor n/8\rfloor\ge n/16`$. Partition the columns into $`k\le W`$ consecutive bins of sizes differing by at most one. From each row subtract its mean in each bin. Within one bin, a squared residual is bounded by the squared oscillation, hence by the variation there, since the oscillation is at most one. Each bin has measure at most $`2/k`$. Thus each residual row has squared norm at most $`2B/k`$.

Let $`E`$ take ordinary Euclidean coefficient vectors to combinations of these residual rows in the probability norm. Its squared singular values sum to at most $`2Bn/k`$. For a movement $`d`$ orthogonal to its first $`k`$ right singular vectors,

```math
\|Ed\|^2\le (2Bn/k^2)\|d\|_2^2 . \qquad (3)
```

Indeed the next squared singular value is bounded by the average of the first $`k`$. Zero singular values pose no problem.

Freeze the masses at least $`4/n`$. Move the rest inside $`[0,4/n]`$ preserving the sum, the mixture mean in each bin, and the $`k`$ linear coordinates along those right singular vectors. Whenever more than $`2k+1`$ coordinates are interior, there is a nonzero movement on those coordinates preserving all constraints. Move until the next endpoint. This leaves at most $`2k+1`$ interior masses. The heavy and capped masses together number at most $`n/4`$, so the new support is at most $`3n/4`$.

For the net movement $`d=y-x`$, each moved coordinate has $`|d_i|\le4/n`$ and $`|d_i|\le x_i+y_i`$. Thus $`\|d\|_2^2\le 8/n`$. The full response movement equals $`Ed`$ because all bin means are fixed. Its norm is at most $`4\sqrt B/k\le64\sqrt B/n`$. The reciprocals of the successive starting supports sum to at most $`4/m`$, by the geometric decrease read backwards from the last step. This proves (2). Equivalently, the remaining sum at $`n\gt m`$ is bounded inductively by $`4/m-3/n`$, with zero at a stopping support.

## Consequence for the same law

Apply (2) separately to the two minimizers for $`H`$. The positive part is 1-Lipschitz and the column mean absolute error is bounded by the probability norm. Hence

```math
0\le H_m-H\le 2\min\left(m^{-1/2},\,256\sqrt B/m\right),\qquad
m=\Omega(b^2/\sqrt R)\ \Longrightarrow\space
\left(\frac{b^2H_m}R\to\infty\ \Longleftrightarrow\ \frac{b^2H}R\to\infty\right) . \qquad (4)
```

The loss in the normalized units is bounded at this support. The second estimate in (2) uses arbitrary weights, so the improvement is not asserted for uniform multisets.

[Compression.lean](Compression.lean) checks the squared error sum in a bin, light-mass movement, the scalar trace bound and geometric induction step. The subspace argument, choice of endpoints and application to laws are hand proofs. [compression.py](compression.py) tested 1,080 mixtures including repeated, monotone and oscillating rows, unequal populations and an atom of mass one half. It checked 1,431 reductions, 57,996 endpoint moves and 1,377 fixed heavy entries using NumPy. Floating-point tolerances only test the finite implementation.
