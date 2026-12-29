# Two different sharp repetition scales

Use the [same fixed comparison, mask promise and outer event](obstruction.md) and the [actual unit-name equations](names.md). Here a family is fixed after the matrix and the mark but before any mask. All random variables below are for choosing the family nonuniformly. There is no random input to a circuit.

## Full clean event and its rank relaxation

Allow a deficiency of up to $`k-1`$ on **both** tests in (2), measured as cokernel and kernel dimensions respectively. Fix any order, matrix, mark, mask and cut. On an independent uniform list of linear forms, the probability of losing $k$ dimensions on the shorter test is at most $`4\cdot2^{-k(s+k)}`$. Indeed a fixed $k$-space of row combinations is zero on the enabled span of rank $r$ with probability $`2^{-kr}`$. There are at most $`4\cdot2^{k(r-s-k)}`$ such spaces when $`r-s\ge k`$, and otherwise the event is impossible. The count follows by dividing ordered independent tuple counts, using $`\prod_{j=1}^k(1-2^{-j})\ge1/4`$. On the longer test the enlarged dimension is at most $`r+2`$. A fixed $k$-space in it has probability $`2^{-k(r+s)}`$ of vanishing on the list, giving a bound $`4\cdot2^{-k(s+k-2)}`$. Thus with $F$ independent trials the probabilities of one bad trial at some cut and at least $h_1$ bad trials satisfy

```math
   q_k\le 8(n+1)2^{-k(s+k-2)},\qquad
   q_{k,F,h_1}\le {F\choose h_1}q_k^{h_1}.                           \qquad (11)
```

For $`s=\Theta(\sqrt n)`$, $`1\le k\le\sqrt n`$, take $`h_1=\lceil F/2\rceil`$. A union over at most $`2^n`$ masks fixes a strict majority good on every mask if $F$ is a sufficiently large constant times $`1+n/(k(s+k))`$. Indeed $`\log_2(1/q_k)\ge k(s+k)/2`$ eventually. An extra union over marks of linear height changes only the constant. Any fixed positive allowed failure fraction works with a corresponding change of constant.

Conversely (4) with $`a_i=0`$ defeats **all** trials at once for $`F(s+9g+l)\lt\lfloor P/(64k)\rfloor`$. Here $`n=32P`$. Thus the worst-case necessary and sufficient order of the minimum positive family size for a strict majority, even just for one successful trial, is

```math
              \Theta\left(1+\frac{n}{k(s+k)}\right).                 \qquad (12)
```

For large $k$ the lower estimate may follow simply from requiring one trial. For $`k\le g`$ the construction works even with different orders. For larger $k$ the necessity in (12) is for a prescribed order. The upper construction always uses a single fixed order. In particular for $`k=1`$ it settles the question for **arbitrary correlated families**. Even tolerance $`k=n^{o(1)}`$ cannot save a fixed power in this relaxation. For $`k=1`$ the same reasoning gives $`\Theta(n/s)`$ throughout $`u^2\le s\le O(\sqrt n)`$, with $`u=\lceil\log_2(n+2)\rceil`$.

**Size of the tradeoff before fixing a family.** Take $`h_1=F`$ or $`h_1=\lceil F/2\rceil`$ and assume $`H=h_1(s+9g+l)\le d/2`$ in (4). On the constructed matrix, even against any probability law over families, sample the tuple of normals uniformly, then take one fixed smaller promised word of a specified sign. By (6), even the event that the whole smaller problem is missed by the first $`h_1`$ trials has probability at least $`2^{-kH}(1-2^{H-d})^k`$. By averaging, **some fixed tuple** has this failure probability or higher over the random family. In the other direction independent lists give (11) for each fixed word, hence also for missing an entire restriction by at least that many trials. For $`s=\Theta(\sqrt n)`$ these inequalities agree in the leading negative binary logarithm

```math
                            (1+o(1))h_1 k(s+k).                       \qquad (13)
```

Indeed $`l=k`$ in the interior and $`k\le g=o(s)`$ when $`l=0`$. This distributional assertion does not exchange the input and family quantifiers in (12).

## Genuine name coverage alone

There is a smaller sufficient family for a weaker simultaneous test. At **every** cut require at least one list in a version to cover every name in (7) at the true rank $`\rho_i`$. The list may depend on the cut. Its witnesses also cover every lower rank by truncation. Require a strict majority of versions satisfying this for all cuts, within a strict majority of outer trials. We do not yet require the label interpretation, any updates, or membership tests.

For $`s=\Theta(\sqrt n)`$, $`p\ge s`$ versions, use either of the following pairs of list width $b$ and list count $T$ from the scans, where $`f=2\lceil\sqrt{48u}\rceil`$.

* Use $`(b,T)=(f+6,32u+1)`$ or $`(2f+6,16u+1)`$.
* For a test allowing all lists pooled, replace either pair by $`(bT,1)`$.

For each choice, at inverse bandwidth at most $`8s`$, the minimum family size in the worst case and a prescribed physical order is

```math
                           \Theta(n/(s b)).                            \qquad (14)
```

For the pooled case $b$ in (14) is the **new** width. Necessity follows from (10) with $`k=b+1`$, even if the inner choices can be made after the mask. When $`b+1\le g`$ the lower bound also allows arbitrary orders. Sufficiency uses fixed choices with the stated numbers of lists and versions and no advice.

### Proof of sufficiency

Let $`a=\lfloor b/4\rfloor`$, use $`N=4s\lceil(n+8s+1)/(4s)\rceil`$ base coordinates, and take independent uniform common forms in each trial. Require only deficit at most $a$ in each part of (2). By (11) failure for any fixed mask costs $`2^{-\Omega(bs)}`$. Given such common forms, draw independent versions with the [two invertible block mixings](../l3-shared-amplification/codes.md#nested-projections-that-move-only-a-short-boundary) at `29430da2b56417c05437786e7d5366bf33cabd8d`. Here is the rank calculation with the altered starting condition.

At one prefix of rank $`\rho`$, the initial coordinate rank at position $z$ is at least $`\min(z,\rho-s)-a`$, and at least $`\rho-a`$ for $`z\ge\rho+s`$. At midpoint $`y=z+2s`$ of a block of length $`4s`$ with endpoint ranks $`l_1,U_1`$, it follows that $`\min(l_1+2s,U_1)\ge\min(y,\rho)-a`$. For the right endpoint, either it is at least $`\rho+s`$ in position or $`y\lt\rho-s`$. In the second case use the first rank bound.

Use independent uniform invertible mixes within the blocks. At any offset $j$ in a block with endpoint ranks $`l_1,U_1`$ one obtains rank at least $`\min(l_1+j,U_1)-a`$ except with probability $`16\cdot2^{-a^2}`$. The values on the earlier kernel give a space of dimension $`U_1-l_1`$. Before conditioning on invertibility the added rank is that of a uniform rectangle with this width and $j$ rows. Use the short-side subspace count of (11), losing a factor at most four on conditioning. At each midpoint we now lose at most $`2a`$ from ideal rank. The outside endpoints also meet that bound. Mix once more independently between consecutive midpoints including the two outside pieces. Interpolation from these bounds and a second application of the rectangle estimate yield

```math
      \mathrm{rank}((A_j C)_{[r]}\vert_{W_i})
                \ge \min(r,\rho_i)-3a                               \qquad (15)
```

simultaneously at every position and prefix except with probability $`32(n+1)(N+1)2^{-a^2}`$. Both the mixing and its inverse have bandwidth below $`8s`$.

At the true rank the deficiency is at most $`3a`$. For independent uniform auxiliary columns the probability one list does not fill that quotient is at most $`2^{3a-b}`$ by testing the nonzero functionals. Conditional on the mixing, the lists are independent. The total probability of version failure, including (15), is at most

```math
          32(n+1)(N+1)2^{-a^2}+(n+1)2^{-(b-3a)T}
                 \le 2^{-\Omega(b)}.                                \qquad (16)
```

For the two single-list-at-a-time scans, $`a^2\ge 12u`$ and $`T\ge16u`$. For pooling, $`b=\Theta(u^{3/2})`$. Thus both terms suffice even with the simultaneous requirements.

Conditional independence over versions bounds losing half of them by $`2^p(2^{-\Omega(b)})^{p/2}=2^{-\Omega(pb)}`$. Adding the common failure yields $`2^{-\Omega(sb)}`$ per trial. Taking independently a sufficiently large odd number of trials of order (14) and union bounding over masks proves the assertion. This allows substantially more failed versions than the stable routing argument requires in the joint construction.

### An adverse control for the missing implication

Even (14) with the same resources can hold with **every common projection killing the mark**. Instead draw the common forms on the quotient by $`\langle t\rangle`$. At each cut the enabled dimension drops by at most one. In the shorter test the subspace count for losing $`a+1`$ rows uses surplus at least $`s-1`$. In the longer test killing the mark already spends at most one loss, and losing another $a$ dimensions in the quotient costs at most $`4\cdot2^{-a(s+a-2)}`$. Thus the same starting tail and the entire proof through (16) apply at the original ranks.

Take a required negative word of (1). In every such projection $`Ct=0`$. The genuine pair $`Y=0,z=0`$ has exactly the projected mark, its boundary and all coded mark bits. Even perfect terminal tables and label checks on that projected data alone would report a match. This shows concretely why the saving $`\Theta(\sqrt u)`$ in trials for true name coverage cannot simply be substituted into the decision proof. A new lemma must certify the actual mark and next-column memberships in spite of the possible common kernel, as well as protect the updates and the tighter fault budget. This counterexample to the implication leaves open the existence of a more carefully chosen small family for a different decision invariant.

## A second scale

The lower bound (10) also applies to the premises of [the two-interval record](../l3-local-renewal/record.md#data-and-premises) at `375a36aa83b5d89e5edc31b78dbb3c129b8004f8`. This is a consequence for the interface, without assuming a service across its coarse boundaries. Take fine length $`\lceil n^{1/3}\rceil`$ and coarse length $S$ equal to its square. Each global sequence can have any number of centers and fine versions. The combined inverse displacement through the center change and the fine mixing is $`\Lambda=8S+8\lceil n^{1/3}\rceil`$. The name units are in center coordinates. Applying the inverse center change to them gives a spanning set of global names. After keeping the first $e$ coordinates used in (10) the set still spans all $e$ coordinates. Hence the identical dimension contradiction applies to these names. With one list of dimension $`O(\sqrt u)`$ it rules out $`o(n/(S\sqrt u))`$ global sequences for honest simultaneous coverage in the prescribed order. Requiring the clean outer event at surplus $S$ instead rules out $`o(n/S)`$ by (4). This leaves a construction using order $`n/S`$ sequences entirely possible.

[Ranks.lean](Ranks.lean) checks midpoint and second-stage interpolation, spare width for the auxiliary list, and the terminal collision with a genuine projected zero.
