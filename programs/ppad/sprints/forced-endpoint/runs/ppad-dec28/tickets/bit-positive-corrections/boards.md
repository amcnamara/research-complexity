# Actual face counts and the parity condition

The [correction obstruction](transfer.md) can occur on valid boards for every placement. We give an unconditional example with a specified error set and a separate sign-preserving transformation of hypothetical exact pairs. A hard representation of an easy predicate can always be redesigned. These conclusions concern the stated corrections to the supplied representation.

## Observation protocol

Use the [two-board model](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#from-observations-to-a-fixed-cube). At most $n$ addresses out of $`4^n`$ are marked. A deterministic preparation prints both questions before either answer. The bit for each is positivity of the charge in the literal right half. Both questions must satisfy the [exterior, agreement, coverage and actual face promises](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#geometry-and-signs) on every allowed input. A threshold must work given any valid supplied full triangle. Preparation can produce one at its own cost. There is no free outside choice carrying data. Only the two bits are returned. The decoder may access the entire setup and make further queries. Its four possible branches are clocked. Off the promised domain answers are free.

Charge the printed circuits, headers, wire addresses, supplied data and the probes needed for preparation, for any one padded face inspection including preparation and all three labels, and for postprocessing. The two computations can share all physical gates and observations. Count the actual unsigned full faces of **both** halves on each board, including cancellations.

## Preserving the answer without preserving the corrected estimate

Take $`\sqrt n\le\lambda\le n^{3/5}`$ and use the [sample](sample.md) and $`W=1+2S^{2D}`$ of [the transfer](transfer.md#claim-and-quantifiers). Given any odd score $z=2P+1$ represented by signed unit words for $P$, replace it by a board from the following signed sum.

```math
 P'=P+S^{2D}(2P+1),\qquad 2P'+1=W z .                        \qquad (1)
```

Use ordered tuples of $2D$ active sample terms, allowing repetition, and separate copy indices for all coefficients. If $P$ has $U$ active words, the count before cancellation is exactly

```math
 U'=U+N_X^{2D}(2U+1).
```

The printed word test checks the tags, sorted lists, copy numbers and unique padding. It evaluates at most one old word plus at most $`2Dk`$ membership probes for the sample. It uses a polynomial number of additional Boolean gates and bits of advice, shared if desired. The count of possible words is allowed to be exponentially larger than the active count. Each possible word has a unique address.

For completeness, take the [separated seam layout](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#advice-active-terms-and-geometry) with a fixed left exterior face, three pairs per signed word and two positive bias pairs. If addresses use $w$ bits, take box side $`36\cdot 2^w`$. Each active pair contributes its word sign on the right and the opposite on the left. The right charge is $`d'=3P'+2`$ and the left charge $`1-d'`$. Both are nonzero. Only the two bottom boxes at the seam are occupied. This gives agreement and radius-zero coverage, and the exterior face can always be supplied. The board has

```math
 2d'-1=3Wz,\qquad H(X)=6U'+5 .                              \qquad (2)
```

Thus the answer bit is unchanged. With $`U\le e^{O(\lambda)}`$, we get $`H(X)\le e^{O(\lambda)}`$ always. At every linear input size $`\ln H(X)=\Theta(\lambda)`$ by the lower bound on $`N_X`$. This is an actual count, including the $`N_X^{2D}`$ tuple words even when their signed sum vanishes.

If $z$ came from a board of right charge $d$, take $`P=d-1`$ by enumerating all original right faces and a negative constant. This costs at most the old total activity plus one. An old normalized signed comparison can use its signed sum minus one in the same way. The inspection budget for the new board is $`O(q_0+2Dk+1)`$ probes given the original budget $`q_0`$, since only constantly many word tests are needed at a face. Keep the original printed data, including any supplied triangles, in the setup for use by the original decoder. Supply the fixed new triangles. The new bits still work with **any** valid supplied triangles. No extra membership probes are needed in preparation or decoding beyond the old ones. In particular the old empty-input setup and all four continuation branches retain their joint budget $`Q_0`$. The new prints are polynomial size if the old ones are, with polynomial advice for the sample. The logarithm of the number of sites and all address and label circuitry are included in this accounting.

## An unconditional pair with both answers varying

Let $T$ be any set of at most $`\lfloor\lambda/\ell\rfloor`$ even sizes between zero and $n$. We will accept exactly these sizes. There is **no error on odd inputs**. On every sufficiently interior odd layer of every linear restriction the three signed means are positive. We retain the large corrected ratios, even if $T$ is chosen to give high accuracy for parity under a designated distribution.

Use the [two rejecting scores](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#the-two-polynomials) $f,g$ at subset size $`j=\ell^2`$, choosing the signs as detailed below. Define

```math
 A(t)=\prod_{i\in T}(t-i)^2,\qquad
 z_1=1+2A(|X|)f,\qquad z_2=1+2A(|X|)g .
```

When $`|X|\in T`$ both scores are one. Otherwise $`A(|X|)\ge1`$, so both signs agree with the rejecting pair. Use (1) and (2) on each score and decode with AND. The output is correct for parity exactly on odd sizes and the even sizes in $T$. The product for $A$ uses at most $`(2n)^{2|T|}`$ active units by expanding each occurrence of $`|X|-i`$ into one word per mark and $i$ negative constants. Retain the choices and all cancellations. The two base scores each cost $`\exp(O(\ell^3))`$ active units with at most $`8j`$ probes per word. A new word requires at most $`2|T|+8j+2Dk`$ probes. Setup and AND decoding take no membership probes. All circuits and advice have polynomial size.

This realization has signed positive monomials for all placements, even before choosing a good cube. On **any** restriction with $`|B|+|R|\le n`$, the two $`z_i`$ have coefficient norms at most $`e^{O(\lambda)}`$ by counting active units at $`B\cup R`$. When the larger actual cap is $H$, (2) gives $`\ln H=\Theta(\lambda)`$. For corrections $`C_i\ge1`$ with norms $`H^{O(1)}`$ apply the transfer to $`F_i=3C_i z_i`$. For every allowed product law on every linear restriction, all mixed powers of total order at least a fixed positive multiple of $`n/\ln H`$ have fourth-to-first ratios at least $`\exp(\Omega(n/\ell^{14}))`$. This includes the powers required in the [parent test](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tilts.md#statement), even with any fixed constant increase of the log norm budget. If just the first score is given the factor $W$, the same holds when its power is at least half the total.

For instance take $`\lambda=n^{11/20}`$ and $T$ all even sizes within $`\lambda/(2\ell)`$ of $n/2$. For large $n$ this fits. For **every** top set of $n$ addresses, its uniform subinput has size distributed as a sum of $n$ independent fair bits. Its probability of error is at most $`2\exp(-\lambda^2/(8n\ell^2))=o(1)`$ by the size estimate in [the transfer](transfer.md#reducing-all-corrections-to-one-polynomial-weight). Many even inputs still fail. This distributional statement does not give exact correctness.

## Simultaneous means after multiplication

We verify the required choice of $f,g$. On each restricted layer take fixed ones $B$, free set $R$ and exactly $a$ free ones. Suppose $`s=\min(a,|R|-a)\ge\lceil1024 n\ln n/j\rceil`$. Use the three laws on the layer proportional to $`1,W,W^2`$. Fix $W$ first. Its maximum is $`e^{O(\lambda)}`$ and minimum at least one, so the density of each law relative to uniform is at most $`e^{O(\lambda)}`$.

For two independent uniform layer inputs $X,X'$, the probability of $`|X\setminus X'|\lt s/4`$ is at most $`e^{-\Omega(s)}`$. Draw the smaller of the two classes of bits of $X'$ without replacement. Each draw is a mismatch with the same class of $X$ with population frequency at least one half. The number of mismatches is $`|X\setminus X'|`$. For a proof of the bound, expand the product of factors $`e^{-1}+(1-e^{-1})[\text{match}]`$ over these draws. Any specified $b$ draws all match with probability at most $`2^{-b}`$. Hence the expected exponential of minus the mismatch count is at most $`((1+e^{-1})/2)^s`$. Markov gives the assertion. This remains $`e^{-\Omega(s)}`$ for two draws from any of the weighted laws since $`\lambda=o(s)`$.

In the [parent variance proof](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#a-single-sign-table-works-for-all-placements), with $`V=1+\binom{|X|}j`$, the fraction of symbols shared on the complementary event is at most

```math
 1/V+(1-s/(4n))^j\le 1/V+n^{-256}.
```

Here $`1/V`$ decays faster than any fixed inverse polynomial since $`|X|\ge s`$. Accordingly the expected squared shared fraction remains $`O(n^{-64})`$ for all three laws. The eight sign moments have the same expectations as in the parent proof because the symbol count is constant on the layer. The same variance, even moment and union bounds now apply to three times as many tests with independent advice for the signs of the rejecting scores. Thus $f,g,fg$ all have positive means under each of the three laws simultaneously.

On an odd layer $A$ is a positive constant. Expand $`z_1 z_2=1+2A(f+g)+4A^2 fg`$. This and the two individual formulas show that all three unweighted means after (2) are positive. The same proof covers giving $W$ only to the first score. Since no odd input accepts, each of the three rejecting sign patterns must occur on every such layer. Both individual answers genuinely depend on identities.

## What would follow for exact parity

Suppose a pair of exact oracle parity boards already exists at log cap $`O(\lambda)`$ with the above observation protocol and $`q_0,Q_0=2^{o(n)}`$. Apply (1) to **both** boards. Their answer functions and joint decoding are unchanged on every input. For each [good common cube](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#from-observations-to-a-fixed-cube) for the original inspections, the original scores have coefficient norm $`e^{O(\lambda)}`$. This continues to hold after any further fixing of coordinates. The transfer therefore defeats all the proposed corrections there.

One can require the same implication on every cube certified by the no-spoiled-leaf argument for the new boards. Use the literal seam inspection which on the address of a base word in the first summand of (1) evaluates the old word with its original transcript. Every nonzero leaf for an original right face is then present at a corresponding fixed right seam address. If a negative requirement of that leaf is spoiled, the same leaf is spoiled in the new inspection. The base summand therefore supplies an expansion for $`d-1`$ on a certified new cube, sufficient for the bound on $`2d-1`$. The empty-input branch avoidance is retained. This refers to the named inspections. No claim is made for a cube outside that argument where the old scores lack a small expansion.

For the new pair, with inspection and setup budgets $q,Q$ as charged above, the failure bound for a uniform top set is still

```math
 nQ/4^n+\frac{\epsilon}{1-\epsilon}\mathbb E(H_1+H_2),\qquad
 \epsilon=nq/(4^n-n).
```

It tends to zero. This pays for arbitrary shared computation and actual activity on the same input. It does not select favorable exponent pairs in advance.

The transformation is conditional on the original pair and permits polynomial-length advice. In particular, any hypothetical pair at $`\ln H=o(n^{3/5})`$ would also give one in this enlarged nonuniform model, still below the proposed lower bound, defeating the correction step. Take $`\lambda=\max(\sqrt n,\ln H)`$ in the transformation. We have neither constructed such an exact pair nor ruled one out. A proof for a specially chosen redesign or a minimum-cost representation would need a further argument.
