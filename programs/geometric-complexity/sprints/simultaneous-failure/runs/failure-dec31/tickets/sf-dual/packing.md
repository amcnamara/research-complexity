# When zeros prevent sharing across translations

**DUAL · limit on a structural lower bound · author proof.** One proposed way to add the [local dimensions](defect.md) is to separate the probes into groups so that no physical inequality can pay at probes from two different groups. Here we test the version where a crossed zero enforces each such exclusion. The groups can be arbitrary, including incomparable faces. They may be chosen after seeing the lifts and all prices.

There is a quadratic ceiling on the **sum of logarithmic rectangle bounds** for disjoint single-hit probes and unit-gap selector probes. It becomes $`O(n^2\log n)`$ for arbitrary real prices when each tested losing word is outside the affine hull of the winning words. This includes any slack that is a sum of squares of affine functions of the bits. The ceiling is $`o(D^{3/2})`$. It applies even if one grants the local dimension charges without further proof that the charged directions are disjoint.

## What the zeros buy

In the [sprint model](../../../../SPRINT.md) fix $Q$, $`R=C_n+Q`$ and arbitrary real lifts with $a,b$ inequalities. For each of finitely many probes $i$ choose a real price $`w_i`$, a word $`x_i\in\{0,1\}^n`$ and $`q_i\in Q`$. Require a strictly positive target gap $`H_{ii}`$, where

```math
 \begin{aligned}
 H_{ij}&=h_{C_n}(w_i)-w_i\cdot p(x_j),\\[0pt]
 T_{ij}&=H_{ij}+h_Q(w_i)-w_i\cdot q_j .
 \end{aligned}
```

The $`q_i`$ may be arbitrary maximizers at their prices or any other points. Prices, words and columns may repeat. Partition the probes into nonempty groups. For any two probes in different groups impose

```math
             T_{ij} T_{ji}=0.                                         \qquad (11)
```

At every occurrence choose an optimal multiplier of the positive lift and any preimage over the given sum. The dot product of multiplier $i$ with slacks at preimage $j$ equals $`T_{ij}`$. A physical inequality making a strictly positive contribution at probes $i$ and $j$ would make both crossed entries positive. Thus (11) excludes all such reuse, even for new preimage choices at repeated columns. Conversely, when both crossed entries are positive, the zero pattern on these probes allows a rank-one term supported on the two rows and two columns. That observation alone gives no extension to a full factorization. The bound below needs only $`H_{ij}H_{ji}=0`$ across groups, which (11) implies.

For group $g$ let $`\tau_g`$ be the least number of rectangles of strictly positive entries of $H$ covering its **selected diagonal entries**. Restrict to its rows and columns, without any requirement to cover every other positive entry. The rectangle count for $T$ on those entries is at most $`\tau_g`$. Put $d=n+1$ and write $`L=\sum_g\log_2(1+\tau_g)`$.

**Theorem.**

1. Suppose for each probe there is an integral affine function of the bits vanishing on all its winning words and odd at $`x_i`$. Then $`L\le d^2`$. In particular this holds for the [single-hit rows](defect.md#set-up-and-bound) at disjoint probes, using $`1-\sum_{k\in A}x_k`$, and the sprint selector rows at unit gap, using $`z-\sum_{k\in A}x_k`$.
2. Suppose only that $`x_i`$ lies outside the real affine hull of the winning words at $`w_i`$. Then

```math
                 L\le (1+2\log_2(8d^2))d^2.                           \qquad (12)
```

The affine hull is in the original $n$ bits. In the space of images under $p$, a losing point would always lie outside the hyperplane of winners. For a sum of real affine squares, every constituent vanishes on every winner and at least one is nonzero on the tested loser.

Both conclusions allow equations, affine outputs, ties and unbounded fibers. They apply again after any replacement, after [padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) and with fully separate positive and negative factors. The slack of the negative body enters only by its nonnegativity in the crossed entries.

## The matrix of crossed readings

Choose affine readings $`f_i`$ vanishing on the winning words and nonzero at the test diagonal, over the field in use. Let $`\xi_j=(1,x_j)`$ and $`c_i`$ be the coefficient vector, so that $`f_i(x_j)=c_i\cdot\xi_j`$. Form

```math
        M_{ij}=f_i(x_j)f_j(x_i)
            =\sum_{k,l=1}^d (c_{ik}\xi_{il})(\xi_{jk}c_{jl}).          \qquad (13)
```

This matrix is block diagonal by group, with nonzero diagonal. For its block ranks $`r_g`$ over the same field,

```math
                   1\le r_g,\qquad \sum_g r_g\le d^2.                 \qquad (14)
```

Within a block, equal rows give a rectangle. Indeed if rows $i,j$ coincide then $`M_{ij}=M_{jj}\ne0`$. Both readings are nonzero, hence both target slacks are positive. The same reasoning for each pair in the class gives the full rectangle. This implication still holds after any reduction of integer readings that preserves the diagonal entries as nonzero on the class.

For part 1 take the field of two elements. There are at most $`2^{r_g}-1`$ distinct nonzero rows of a block. Summing the logarithmic bound proves the claim.

Here is another way to see the product bound used in part 1. In each group take one representative for each distinct row, and adjoin a null choice with zero readings and zero word vector. Sum the outer products $`c_i\xi_i^\top`$ of one choice per group. Taking the entrywise inner product of this sum with $`\xi_j c_j^\top`$ for any original probe $j$ gives exactly its entry in the row chosen for its group. The other groups contribute zero by (13). The sum therefore identifies every choice, including the null choice. At most $`2^{d^2}`$ sums exist.

## Arbitrary real separating forms

The field for (14) will now be the rationals. For each $i$ take a basis of the span of the vectors $(1,x)$ of winning words, using those vectors themselves. Append $`\xi_i`$, which increases the rank by hypothesis, and complete to a basis by coordinate vectors. Take the determinant with the appended row replaced by $(1,x)$ as $`f_i(x)`$. The coefficients are integers and $`1\le |f_i(x_i)|\le d!`$ by the determinant expansion. All zero implications needed in (13) hold.

Put $`m_*=8d^2`$. For every probe there is some integer modulus $m$ between $2$ and $`m_*`$ for which $`M_{ii}`$ stays nonzero. Indeed the least common multiple of the integers up to $`m_*`$ is at least $`2^{m_*}/(m_*+1)`$. Each binomial coefficient at that level divides the least common multiple. In the exponent of a prime $p$ in a binomial coefficient, each power of $p$ up to $`m_*`$ contributes at most one by the factorial valuation formula. The largest binomial coefficient is at least the average. This lower bound on the least common multiple exceeds $`(d!)^2`$, since $`\log_2(m_*+1)\le m_*/2`$ and $`2\log_2(d!)\le 2d^2`$.

Give each probe one such modulus. At fixed modulus within a group there are at most $`m^{r_g}`$ distinct reduced rows. Indeed the integer span of the rows is a free abelian group of rank $`r_g`$. To see this directly, project to the first coordinate. A nonzero image is generated by a single integer, whose lift splits off one free summand. Recurse on the kernel in the remaining coordinates, skipping zero images. The basis so obtained is independent over the rationals by clearing denominators and spans the rational row space. Reducing its coefficients modulo $m$ gives the stated count even for composite $m$.

Group by modulus and by reduced row. Equality within a class still gives a rectangle, by the surviving diagonal. Therefore

```math
       \tau_g\le\sum_{m=2}^{m_*}m^{r_g}\le m_*^{r_g+1}.
```

Equation (14) bounds both the number of groups and the sum of ranks by $`d^2`$, proving (12).

## What this rules out

**Local charges.** Consider an attempted proof of a dimension lower bound $`k_g`$ by showing that dimension below $`k_g`$ gives a rectangle cover using at most $`N_g`$ labels, and contradicting this by the numerical requirement $`\tau_g\gt N_g`$. The [subset labels](defect.md#why-one-more-negative-row-matters) of size at most $`k_g-1`$ give a budget of at least $`2^{k_g-1}`$ whenever the pool has at least $`k_g-1`$ slots. Extra labels for negative rows only increase that budget. Thus $`k_g\le 1+\log_2\tau_g`$. For nonempty groups we have $`1+\log_2\tau_g\le 2\log_2(1+\tau_g)`$, so the sum of these charges is at most $2L$. This conclusion also holds if one uses the count for $T$, or permits rectangles constrained only by a subset of the target zeros. The conclusion concerns an inference from the **number** of possible labels. Restrictions on which particular rectangles can arise may be stronger.

**Using outside probes.** Variation in a probe may use witnesses outside its group, so (11) alone need not even justify summing the [extrapolated dimensions](defect.md#subtracting-affine-motion). Even if it did, consider giving every group one global charge from the unrestricted subset count with all $b$ slots available. There are at most $`2^n`$ rectangles needed for positive target cells, one per word. For a charge $k$ from the count alone one must have

```math
               \sum_{i=0}^{k-1}\binom bi\lt 2^n .
```

Since $`b\ge D`$ by [the slack dimension bound](charge.md#the-charge), for large $n$ this forces $`k-1\lt n`$ by considering $`\binom bn`$. For $`1\le k-1\lt n`$ the term at $k-1$ is at least $`(b/(k-1))^{k-1}\ge(n/2)^{k-1}`$. Thus even this allowance over at most $`d^2`$ groups totals $`O(n^3/\log n)=o(D^{3/2})`$ in the setting of (12).

**Necessary change for general prices.** For arbitrary rows split each group according to whether the tested losing word lies outside or inside the affine hull of the winners. Use zero for the count of an empty part. Each cover remains valid on its own rows and columns inside the original group. The covers combine, and $`1+s+t\le(1+s)(1+t)`$. Thus if $`L=\Omega(D^{3/2})`$, the inside parts alone must contribute $`\Omega(n^3)`$ to $L$. Each such part can be covered once per distinct price, or once per distinct word. No price can occur in two groups because the target diagonal gaps would give both crossed gaps positive. The same holds for a repeated word. Since $`\log_2(1+t)\le t`$ for nonnegative integers, the failure of affine separation must occur for $`\Omega(n^3)`$ distinct prices and $`\Omega(n^3)`$ distinct words. This condition is specific to this lower-bound argument.

This does not bound the sum of the cover counts themselves, the nonnegative rank of the full table or charges from quantitative restrictions on the shared coefficients. Fractional accounting permitting an inequality to serve several groups also requires a different argument. The [numerical limitation on chains](charge.md) and the present obstruction leave the cubic decision open.

## Verification and attribution

[Packing.lean](Packing.lean) proves the identity reading one group from the sum, the product inequality for representative counts over a finite commutative semiring, and the implication from equal rows to compatibility at a surviving diagonal. For the null choice both vectors are zero, and the tests for distinctness still include all the original columns. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` on the three declarations. The geometric application, the determinant and modulus argument, rank estimates and cost implications are hand proofs. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-dual
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Packing.lean")
node graph/github_math.cjs "$d/packing.md"
```

The crossed product is classical. See [Dietzfelbinger, Hromkovič and Schnitger, 1996](https://doi.org/10.1016/S0304-3975(96)00062-X), as stated with its rank argument in [Friesen et al., v3, equation (2)](https://arxiv.org/pdf/1208.2920v3#page=1). [Fiorini et al., v2, Section 5.3](https://arxiv.org/pdf/1111.0444v2#page=18) discuss the clique bound for polytope supports. [Balla, v2, Theorem 13](https://arxiv.org/pdf/2310.17482v2#page=4) concerns a separation of nonnegative and ordinary ranks. The earlier [paired columns proof](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/optimal.md#a-fooling-set-certifying-the-exact-minimum) at `7640c81f7cd1f9186b8feccc37c0f4814f85907b` uses the single-entry fooling set test. Here we retain the ranks within entire blocks, take readings on the original bits, and control a product of cover counts for the translation probes, including real affine separation. The [variation proof](defect.md) and [chain argument](charge.md) are pinned together at `930a334c3e6ddb903edb4f5468681a26e28a7966`.

I searched the program, historical and paper indexes under fooling set, matrix rank and rectangle cover. The historical semantic index flagged staleness. I also checked the pinned program files directly. With the [coverage recorded earlier](defect.md#verification-and-attribution) I checked the academic graph for references and citations for the 1996 DOI and for 1208.2920, 1111.0444 and 2310.17482 under both preprint and journal identifiers. The early citation lists are particularly incomplete. I checked the statement of the 1996 bound through Friesen et al. Priority for the block and affine applications is open.
