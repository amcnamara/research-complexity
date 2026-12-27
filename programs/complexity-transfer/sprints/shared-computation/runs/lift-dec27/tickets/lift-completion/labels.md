# A quadratic tradeoff with the mean number of different labels

This strengthens [the average overlap bound](average.md). The smaller answer alphabet eliminates the logarithmic loss. A second proof below keeps the dependence on the projection order when it grows more slowly than the word length.

Keep independent rows $`x\sim\nu`$ and columns $`y\sim\pi`$ conditioned on rejection $B$, with $`\pi(B)=\beta\ge b_0\gt0`$. Take a uniform mask of $`h\ge\eta N`$ positions, with fixed $`\eta\gt0`$. Allow $`K\le N`$ tending to infinity. As before, the row law is uniform on projections of size at most $K$. In a cover by $L$ directional rectangles, index the **labels** by $i$, with $`L_i`$ rectangles carrying label $i$. Each label is a position and a sign. Write $`p_i`$ for the probability of matching **at least one** rectangle of label $i$, and $`\mu_*=\sum_i p_i`$ for the mean number of distinct matching labels. Then

```math
\sum_i\min(1,\sqrt{L_i p_i})=\Omega_{\eta,b_0}(K),\qquad
L\mu_*=\Omega_{\eta,b_0}(K^2).
\qquad (33)
```

In particular for linear uniformity, bounded mean label ambiguity requires **quadratically many rectangles**, even if the same label occurs many times in one match. At $L=O(N)$ a constant fraction of all pairs must have a linear number of different matched labels, since at most $N$ positions disagree. In fact a linear number of labels $i$ must each have $`L_i p_i`$ bounded away from zero. A bound of $u$ on the number of copies of each label forces $`\mu_*=\Omega(N/u)`$.

**Physical gates.** Use the rectangles of [independent proof reach](ambiguity.md#which-rectangles-survive-sharing), cutting at the individual **wires supplying input rails to gates**. There are at most $2g$ such wires for $g$ binary gates. A match here requires both proofs to use that very wire. Group the matches by rail, ignoring how often each rail was matched. For any family of choices of separate proofs the mean number of distinct resulting labels times $g$ is $`\Omega(K^2)`$. Thus a polynomial proposal with constant mean in this sense, even for a single family of choices, needs $`\Omega(N^2)`$ gates when $K$ is linear. This conclusion is about wires at the input boundary. Coalescing their sources into one vertex per rail and then taking common vertices can produce additional matches. The latter convention always gives linear mean for linear $K$. Neither convention counts all histories.

## Selecting the cheaper side locally

For label $i$, consider the union of its rectangles as a bipartite graph. Cover its edges by marking individual rows and columns, charging their probabilities under the two input laws. This can be done at cost at most $`\min(1,\sqrt{L_i p_i})`$.

Indeed process the $`L_i`$ rectangles in any order, starting afresh for this label. In each rectangle discard previously marked rows and columns. On its remaining product of masses $a,b$, mark all the rows if $`a\le b`$ and all the columns otherwise. Pay at most $`\sqrt{ab}`$. The remaining products used in this accounting are **pairwise disjoint within the label** because one entire side has been marked before every later step. Their masses therefore sum to at most the union mass $`p_i`$. Cauchy–Schwarz gives the stated square-root bound. Alternatively mark all incident rows at cost at most one.

Each party now privately lists the positions of labels marking their input. Every pair has some known disagreement in the union of the two lists. This remains true if repeated positions are removed. The expected sum of the list sizes is at most the left side of (33). It remains to lower bound this expectation $w$ for any such lists.

When $`K=\Theta(N)`$ there is a quick proof. As in the [rarer endpoint argument](average.md#a-lower-bound-from-the-rarer-endpoint), keep each side where the list has length at most $`4w/b_0`$. The remaining product has masses $`\alpha\ge1-b_0/4,\ \beta'\ge3b_0/4`$ in the original laws. If $w=o(N)$, the parties can name both sets of **positions** with $o(N)$ bits by binomial encoding. They can exchange all their symbols on these positions, including stars, in another $o(N)$ bits and return a disagreement. This contradicts (2) of the [kernel](kernel.md) since the product has $`\alpha+\beta'\gt1`$ by a constant and the kernel error is exponentially small. This argument locates a legal rail without identifying a matching copy. The bound on $w$ implies (33) by Cauchy–Schwarz across labels.

## Two private lists, for general projection order

The following direct signed estimate avoids even naming the positions. Keep the product $`A\times B'`$ of the preceding proof, with each list of size at most $`u=\lfloor4w/b_0\rfloor`$. Write $P(x),Q(y)$ for these lists. Put $`d=\lfloor K/2\rfloor`$. Assume $`2u\le d`$, since larger $u$ already proves the claim. For the flat kernel through degree $d$,

```math
|T(A,B')|\le
2^{3u}\left(\sum_{j=0}^u\binom dj\right)
\sqrt{(1-h/N)^{d-2u+1}\alpha\beta'}.
\qquad (34)
```

To prove it use the [one-sided selection calculation](gates.md#a-rectangle-where-the-witness-can-depend-on-one-side) with the following change. At each pair put $`W=P(x)\cup Q(y)`$. Since some known sign in $W$ is opposite, terms with $`|S\setminus W|\le d-2u`$ cancel by toggling that position. As in (13) expand the indicator of the remaining range into a sum over $`D\subseteq S`$ of coefficients $`c_S(D)`$ times $`\mathbf1_{D\subseteq W}`$, using threshold $d-2u$. The coefficients are zero if $`|S|\le d-2u`$. Retain only $`|D|\le2u`$, where $`|c_S(D)|\le2^{2u}`$.

To separate the two parties expand the last indicator as

```math
\mathbf1_{D\subseteq W}=
\sum_{I,J\subseteq D,\ I\cup J=D}
(-1)^{|I\cap J|}
\mathbf1_{I\subseteq P(x)}\mathbf1_{J\subseteq Q(y)} .
```

This is the product of the two-set union identities on the positions in $D$. Keep $`|I|,|J|\le u`$. Each pair of subsets determines its own $D$, so the integral is a sum over $S,I,J$ of products of row and column coefficients with the indicated scalar weights.

Set $`M=\sum_{j=0}^u\binom dj`$. For the row coefficients the sum of squares is at most $`M 2^u\alpha`$. Indeed for each $I,S$ the other index $`J\subseteq S`$ has at most $M$ choices. At fixed $I$ apply Bessel over $S$ to $`A\,\mathbf1_{I\subseteq P(x)}`$, then sum over $I$. Each row appears at most $`2^u`$ times. For the columns the same argument gives $`M 2^u(1-h/N)^{d-2u+1}\beta'`$ since all surviving monomials have squared norm at most $`(1-h/N)^{d-2u+1}`$. Cauchy–Schwarz and the coefficient bound give (34).

If $w$ is a sufficiently small constant times $K$ or smaller, the binomial entropy bound makes (34) exponentially small in $K$. But the centered lower bound $`\alpha\beta'-\sqrt{\alpha(1-\alpha)\beta'(1-\beta')}`$ is bounded below by a positive constant. Thus $`w=\Omega(K)`$, as required. This two-list argument, like (13), adapts the selector expansion of [Sheshadri, Lemma 10](https://arxiv.org/pdf/2608.07611v2#page=15) from the supervisor's comparison.

## How close can a cover get?

Here is a comparison for **mean** ambiguity, allowing exceptional columns. It uses only covers, with no assertion of a small circuit for the original separator. At linear $K$ the exponent two in the cost for bounded mean cannot be uniformly increased by a fixed positive power of $N$ over all positive constant erasure rates.

Choose a small $`\xi\gt0`$ and take $`k=\lceil(1+\xi)\log_2 N\rceil`$ predetermined positions. Split by Alice's signs on those positions. Within each of the $`2^k`$ classes, if Bob has a known disagreement there, split by its first position and give that answer. Otherwise use all $2N$ raw rail rectangles restricted to this class and the absence of a known disagreement there. This costs at most $`2^k(k+2N)`$ rectangles. Before conditioning on $B$, the probability of no known disagreement among these positions is

```math
2^{-k}\mathbb E 2^{|J\cap[k]|}
\le \left(\frac{1+h/N}{2}\right)^k .
```

Indeed expand the power as a sum over subsets of the $k$ positions. Each subset of size $j$ is contained in $J$ with probability at most $`(h/N)^j`$ under sampling without replacement. The mean number of matches after conditioning on $B$ is at most one plus $`2N/b_0`$ times this bound. For a sufficiently small **fixed positive** erasure rate $`\eta`$ with $`(1+\xi)\log_2(2/(1+\eta))\gt1`$ and $`h=\lfloor\eta N\rfloor`$, the mean is $1+o(1)$ at $`L=O(N^{2+\xi})`$. Nonempty examples with $`\beta`$ bounded below and linear $K$ follow from the [affine construction](masks.md#affine-examples-and-their-gate-costs). For a fixed arbitrary $`\eta`$, the [linewise construction](average.md#an-almost-unambiguous-cover-on-every-line) instead gives polynomial cost without this near-quadratic guarantee.
