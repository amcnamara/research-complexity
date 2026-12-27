# When outside replies still allow independent copies

MERGE · Candidate hand proof under the [same exact decision model](answer.md). Use $`m=N-B`$, $`K=\log|Y|=O(n^2\log n)`$, $`t=\lfloor n\log n/8\rfloor`$. This note considers a **different interface**, the transcript of all exchanges before a final decision private to the outside party. This distinction avoids [the singleton outside cell](answer.md#the-two-transcript-tests) forced by recording the answer.

Fix one such transcript with rectangle $`R\times C`$. Even with repeated feedback, any $`a,b\in R`$ give the **same answer for each fixed outside word in** $C$. The common answer can vary with that word. Only this pointwise agreement on $C$ is used. A record of an incomplete conversation need not have it. A trace that also records the answer has it but then the sharper [monochromatic counts](profiles.md) apply.

The [stronger test via one unused input](feedback.md) works at every prefix for arbitrary locations up to $`h-3`$ prescriptions. Here we test the permutation proof in its own right. It gives additional reach for zero prescriptions.

## A quantitative guard for arbitrary prescriptions

Let $p$ be the $h$-bit prefix, $`w=|p|`$ its weight. Suppose $C$ contains a cylinder with at most $q$ fixed outside positions and **arbitrary** prescribed values. Under
```math
q+3\le w\le h-q-3 \qquad (5)
```
every row of weight at most $t$ in $R$ must be alone there, even against nonsparse alternatives. In particular this works at all typical prefixes for
```math
q\le h/2-\sqrt{h\ln n}-3 .
```
Indeed all but an $`O(n^{-2})`$ fraction of prefixes have $`|w-h/2|\le\sqrt{h\ln n}`$ by the binary tail inequality. Both block regimes have $`h=\Theta(n)`$.

**Separate the prescribed positions.** List their distinct prefixes together with $p$. Select at most $q$ prefix coordinates $I$ which distinguish all these prefixes. As long as any two remain tied, add a coordinate where they differ. Every addition increases the number of classes. In particular every prescribed position has a different restriction to $I$ from $p$. The pair consisting of these bits and the free suffix also distinguishes all prescribed positions from one another, including different prescriptions on the same prefix.

**Pay for the background.** Start with $`a\in R`$ of weight at most $t$. On the guard $`x_I=p_I`$ repeat $a$ for every choice of the remaining prefix. Off the guard assign one to the keys of the prescribed ones and zero elsewhere. This satisfies every prescribed bit. With $`u=\lfloor\log n\rfloor`$, use shared chunk indicators as in [the sparse ball calculation](answer.md#the-two-transcript-tests) separately on the $d$ suffix coordinates and on the at most $n$ key coordinates. The total paid inner cost, allowing gates for the guard, both zero cases and combination, is at most
```math
t\lceil d/u\rceil + q\lceil n/u\rceil +8\lceil n/u\rceil 2^u + O(n)
\le(1/8+o(1))s.
```
This accounts for all sparse writes, even when their images under permutation cover many positions. In particular the background is in $Y$.

**Substitute independently.** Permute only the prefix coordinates outside $I$. The number of distinct images of $p$ is
```math
\binom{h-|I|}{w-|p_I|}\ge\binom{h-q}{3}\gt K .
```
Both the remaining ones and the remaining zeros are at least three. The last inequality uses $`h-q=\Omega(n)`$. Each permutation preserves membership in $Y$ by relabeling the inputs of the inner circuit. It takes the prescribed positions to positions with the **same keys**, all outside the guard. For any copy still labeled $a$, undo its particular permutation. Whatever replacements have already occurred in other copies, the resulting outside assignment is in the original cylinder. Pointwise agreement permits replacing $a$ by $b$ there and permuting back. If $`b\ne a`$, the independent choices would give more than $`2^K`$ distinct positive tables. This is impossible.

The only requirement on the outside cell is the presence of the cylinder. In particular, for a fixed transcript the outside responses may use a decision tree of at most $q$ raw queries **in total**, since a consistent path fixes at most $q$ positions. A short message need not have that property. For $`q=0`$ the argument reduces to a version of the [supervisor's prefix orbit lemma](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md), which handles every extendible row without the extra writes.

### Unit prefixes can require incompatible assignments

The copies need not coexist for arbitrary prescriptions of length $h$. Let $`2\le w\lt h`$. At the $h$ unit prefixes $`e_i`$ with the same fixed suffix prescribe $`p_i`$. All these positions are outside the block. A permutation sending $p$ to $`p'`$ sends the prescription at $`e_i`$ to the value $`p'_j`$ at the corresponding $`e_j`$. Two distinct target prefixes require contradictory values on some common position. No one background satisfies even two distinct transported prescriptions. The original prescription has only $w$ ones, and by itself it has a sparse positive completion. This example rules out the simultaneous prefix-copy argument in that range. It gives no protocol collision.

## If all prescribed values are zero

There is a larger range in this case. At every prefix with $`|w-h/2|\le\sqrt{h\ln n}`$, a cylinder fixing at most $`2^h/n^{2048}`$ outside positions **to zero** already implies the same uniqueness for rows of weight at most $t$. The exponent is a convenient loose constant.

First choose just $`2^k`$ target prefixes, with $`k=\lceil3\log n\rceil`$. Pair up $`a_0=\min(w,h-w)`$ opposite bits of $p$. Swap pairs as indicated by binary strings in a systematic linear code of dimension $k$ and length $`a_0`$. Keep the first $k$ bits systematic and use independent random linear forms for the rest. For any nonzero message the nonsystematic bits are independent and fair. A binary tail bound and a union bound over fewer than $`2n^3`$ messages allow one choice in which every nonzero word has weight $j$ satisfying
```math
|j-a_0/2|\le2\sqrt{a_0\ln n}+k.
```
The same holds for pairwise differences by linearity. Membership in these target prefixes takes $`O(nk)`$ gates. Test the unchanged bits and pair orientations, recover the systematic bits from the first pairs, and check the remaining parity equations. Repeat the sparse row exactly on these copies and set all other labels to zero. This witness costs at most $`(1/8+o(1))s`$.

Fix a target $`p'`$. Choose uniformly among **all** prefix permutations sending $p$ to $`p'`$, separately for each target. Any prescribed outside prefix cannot be sent to $`p'`$. To be sent to another target, it must have weight $w$ and differ from $p$ by changing $j$ ones and $j$ zeros for a $j$ as above. Its conditional image is then uniform on a class of size
```math
\binom wj\binom{h-w}j\ge 2^h/n^{1204}.
```
Indeed for $`z=w,h-w`$ we have $`z\ge h/3`$ and $j$ is within $`D=\lceil4\sqrt{h\ln n}\rceil`$ of $`z/2`$. Starting at the central binomial coefficient, each of at most $`D+1`$ successive ratios is at least $`1-4(D+1)/z`$. Thus the retained factor is at least $`\exp(-8(D+1)^2/z)\ge n^{-600}`$ eventually. The central coefficient is at least $`2^z/(z+1)`$.

The union bound for this fixed target over the prescribed positions and the other targets is at most $`(2^h/n^{2048})(2n^3)n^{1204}/2^h=o(1)`$. Choose a successful permutation for each target. All transported zero prescriptions now miss all target copies, even after independent substitutions. As $`2^k\gt K`$, the earlier argument finishes. This proof uses the fact that overlaps of the transported zero prescriptions are harmless.

## Genuine failures

**One feedback bit.** The outside party can announce whether its entire input is zero. If so the block party sends just its decision at that outside word. Otherwise send the block's projection index, reserving failure for impossible rows. This is exact. On every sparse row with zero outside the transcript is the same. The outside cell for that transcript is a singleton. A mixed OR of the outside activity and the local activity off a selected $t$-set suffices for the analogous circuit example in [the resource check](resources.md).

**A protocol with a cylinder in every pre-answer cell.** For $`1\le r\le A`$ there is a collision of $r$ sparse patterns with
```math
q\le L-\log(A-r+1)+O(s)
```
prescriptions allowed in every outside cell. Use [the rejecting count in (2)](profiles.md#counting-in-both-directions) to find a cylinder $J$ and a set $R$ of $r$ sparse rows with $`R\times J`$ all negative. Let $Z$ be the outside ball of radius $t$. All of $`R\times Z`$ is positive because the same chunk calculation with $`2t`$ costs $`(1/4+o(1))s`$. In particular $J$ misses $Z$.

The outside sends the single bit for membership in $`J\cup Z`$. In the positive branch the block party sends whether its row is in $R$. If yes the outside party can decide privately by membership in $Z$. In all remaining cases send the row and decide exactly. Every nonempty **pre-answer** outside cell is either $`J\cup Z`$ or its complement. The former contains $J$. For the latter fix one bit contradicting $J$ and $`t+1`$ further bits to one, using fewer than $q$ positions eventually for the choice in (2). Thus even the common trace on $`R\times Z`$ has a large cylinder in its outside cell. Recording the final answer splits this cell. Its accepting part $Z$ no longer contains that cylinder.

At $`r=A`$ the unextendible prescription of length $`\lfloor K\rfloor+1`$ suffices and the whole sparse product collides. At $`r=2`$ the smaller threshold suffices. [Erasing three coordinates](feedback.md#guarantees-and-limits) improves (5) and closes the leading gap for locations passing that test. The gap for adversarial locations persists. The unit-prefix obstruction alone cannot close it.

## Verification

[Guard.lean](Guard.lean) proves that legal replacements produce every binary choice on a finite list of copies, and that excluding the resulting injection into accepted words forces the patterns to agree. It also checks the incompatible unit prescriptions. The permutation, witness costs and probabilistic choices remain hand arguments. Run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/Guard.lean)
```

Lean 4.19.0 reported `propext` and `Quot.sound` for `replacements`, also `Classical.choice` for `guarded`, and `Quot.sound` for `unitTie`.
