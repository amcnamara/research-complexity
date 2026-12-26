# One pair of weights per rank already tests raw guards

This is a weakening of the **premise on the cover** in [the feature obstruction (8)](features.md). It gives a separation from arbitrary positive guards on exactly the same promise, even when the designer of the raw list can redesign all rank thresholds within the comparison model.

Let $`n=\binom v2`$, $`h=\lceil v/2\rceil`$, $`W=\binom h2`$. Use the comparison pool, feature arity $r$, occurrence bound $D$ per edge per comparison and at most $`b-1`$ comparison witnesses from (8). Set

```math
L=rbD+2,\qquad a_i=W+Li,\qquad c_i=a_i+L-1\quad (0\le i\lt K). \qquad (9)
```

At rank $i$ impose only the following two requirements.

* On yes inputs of weight $`a_i`$, enable some name at most $`a_i`$.
* On no inputs of weight $`c_i`$, every enabled name is at least $`c_i`$.

Only the promised yes inputs need a certificate for their actual rank threshold. Allow arbitrary repetitions, arbitrary lengths of raw terms and all ranks with this certificate property. The schedule (9) is specified before any rank or guards are chosen.

**Claim.** If $`bD=o(v/\log n)`$, there is a constant $`\eta_r\gt0`$ such that no polynomial pool and polynomial list work eventually with $`1\le K\le\eta_r n/(bD)`$. The quantifier is pointwise at sufficiently large lengths for any fixed polynomial bounds. This holds even if the promises are restricted to the hidden cliques and their one-edge deletions with optional edges. For fixed $b,D,r$ it rules out sublinear ranks with this representation even on these slices.

## Advance by a fixed number of edges

Choose the hidden core $B$ and optional set $P$ given by [the prefix lemma](features.md#many-fresh-occurrences) after the list and comparison pool are fixed. Use the same potential and constants $`\alpha,H,\lambda`$. Build yes inputs

```math
x_i=B\cup U_i,\qquad |U_i|=Li,\qquad R(x_i)\ge i .
```

Start with the empty optional set. Suppose the prefix invariant holds at $i$. If $`R(x_i)\gt i`$, simply add a uniform $L$-set of fresh optional edges. Monotonicity gives the next rank inequality. This case handles jumps over one or more ranks.

If $`R(x_i)=i`$, choose a guard witnessing the promise and retain the comparison certificate as in [the assignment proof](features.md#replacing-several-losses-without-counting-one-gain-twice). For a uniform eligible core edge $e$ take just the assigned supports first, with union $Z$. We have $`|Z|\le rbD`$. Fill to **exactly** $L$ edges by a uniform subset of the remaining fresh optionals. Call the resulting set $Y$. All selected tests and the guard still hold at

```math
y=(x_i\setminus\{e\})\cup Y,\qquad |y|=a_i-1+L=c_i .
```

This no is at rank at least $i$ by the certificate. At equality its enabled name at most $`a_i`$ would contradict the second promise. Thus the rank at $`x_{i+1}=x_i\cup Y`$ is at least $`i+1`$.

Both steps fit the same budget. There are more than $`\alpha n/2`$ fresh raw edges by the dummy order. Even conditional on $Z$, for large lengths at least $`\alpha n/4`$ remain. In either case use the inclusion bound $`J'bD/n`$ for each raw edge, where

```math
J'=8H+4(r+2)/\alpha .
```

Indeed the assignment part contributes at most $`8HbD/n`$ and the fill contributes at most $`4L/(\alpha n)`$. Increments in the exponent remain at most one, since $`L\le(r+2)bD`$. Thus the [potential proof](features.md#paying-for-the-used-occurrences) selects an extension with the prefix invariant for

```math
K\le \left\lfloor\frac{\alpha n}{8rJ'bD}\right\rfloor .
```

These choices are consistent with one another by induction. This bounds the weights within the native range and gives the claim with $`\eta_r=\alpha/(8rJ')`$. The last input would have rank at least $K$, a contradiction. This proof chooses the input *after* the representation. It gives no distribution that fools all positive tests at these weights.

## Same slices with arbitrary positive guards

Fix $`r,D,b`$ as constants with $`b\ge 2`$. Under eventual ordinary size $`s\le n^A`$ for native HC, arbitrary positive guards pass this same test on **all** native inputs in (9). Use $`E_0=1`$, $`E_K=0`$, and $`E_i=[|x|\ge a_i]`$ for the internal cuts. Thus the thresholds have single-comparison certificates and cost at most $`2n^2`$ together. At rank $i$ use one positive guard agreeing with HC throughout the interval from $`a_i`$ through $`c_i`$, with name zero. On a promised yes it fires. On a promised no the enabled set is empty.

By [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) the guard price over all ranks is at most $`K n^{L+O(1)}(s+1)`$, one polynomial for fixed parameters. The general guard here is charged at its circuit size, with no requirement of a feature certificate for that guard. The [raw guard lower bound](features.md) only charges one extra comparison for a conjunction because raw conjunctions have that representation. Clipping these guards between adjacent cuts and selecting costs $`O(K)`$ binary gates and $`\lceil\log K\rceil`$ NOTs for the promised slices. This gives no assertion on the rest of the cube. In particular the change in representational power is genuine even at this thin promise.

## Implication for tests on moving windows

This is a receiver observation for the [alternating-laws criterion](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md#finite-statement). Suppose a schedule of $`2K`$ positions gives a weight window at each position. Use one descending chain of even cuts $`E_0,\ldots,E_K`$ as above, now allowing arbitrary cheap positive cuts with the same constant endpoints. At rank $i$ require [direction (1)](diagonal.md#model-and-same-length-price) only for yes words in window $`2i`$ and no words in window $`2i+1`$. Under the ordinary size assumption let $`G_i`$ be the paid receiver of that section, with off-promise behavior free. Put

```math
C_{2i}=E_i,\qquad C_{2i+1}=E_{i+1}\lor(E_i\land G_i),\qquad C_{2K}=0.
```

On each position $j$ with its prescribed sign the two adjacent values $`C_j,C_{j+1}`$ agree. At rank $i$ the odd cut reads the promised bit. At any other rank the two bounding even cuts already agree. For any laws on the corresponding promises, the directed drops telescope to one, so some positive test has drop at least $`1/(2K-1)`$. A different chain for each prescribed schedule would suffice for this conclusion if a single polynomial buys all tests per schedule. This observation is conditional on having those chains. Any transfer to arbitrary hard lists by localizing them is separate and unverified here. The slice result rules out one class of chains with raw guards even for singleton windows. It does not rule out the cheaper local positive tests above or decide the unrestricted game.

## Verification

[Slices.lean](Slices.lean) proves the induction to contradiction with separate hypotheses for a skipped rank and an exact hit. It also proves both adjacent-cut identities assuming the respective local correctness conditions at the indicated rank. The prefix construction providing the induction steps, the interval circuit and the comparison with the alternating test are by hand.
