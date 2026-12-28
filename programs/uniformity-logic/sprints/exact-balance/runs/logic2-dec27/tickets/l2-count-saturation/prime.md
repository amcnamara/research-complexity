# A residue of the unrestricted middle

COUNT · candidate · [connected expansion](routes.md#an-exact-residual-sum) · [finite table](Slopes.lean) · [cyclic graph checks](prime.py)

Write $P_n$ for the true labelled polynomial of the distance-four saturation vote on simple subcubic graphs. In (8)–(9) use any one base $`a\in\{b_1,c,b_*\}`$ from [the route count](routes.md). Write $`P_{n,K}`$ for the sum over the **same** graphs giving each component with $d=b-a$ missed marks the factor

```math
 z^a\sum_{j=0}^{\min(K,d)}\binom dj(z-1)^j .
 \qquad (10)
```

Multiply over components. There is no cap on their number. Let $`p>64`$ be prime, $`n=4p`$, and set $`T=[z^{2p}]P_{4p}`$, $`T_K=[z^{2p}]P_{4p,K}`$. For every $`0\le K\lt 2p`$,

```math
 T\equiv 2T_K\equiv 2(T-T_K)\equiv 3p\pmod {p^2}.
 \qquad (11)
```

Thus the signed error has $p$-adic valuation exactly one, even allowing $`K=2p-1`$. This concerns a truncation **after** regrouping by roots and components. It uses the original sentence, with isolated vertices losing. The [rank-four calculation](https://github.com/amcnamara/research-complexity/blob/0381922cb432341e29612cd2660d0d0dbd85cc6a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/difference.md) uses an extra disjunct and a different deletion. Neither congruence rules out computing the missing sum by other means.

## Four fixed blocks

Partition the labels once into four sets of size $p$, with coordinates in $`\mathbb F_p`$. Translate independently. Graph weights in (10) are invariant integers coefficientwise. An orbit whose stabilizer has codimension at least two contributes zero modulo $`p^2`$. This uses the familiar orbit argument for prime-power groups, compare [Dörfler et al., Lemma 9](https://arxiv.org/pdf/1904.10479v1#page=9). Here we keep the index-$p$ stabilizers too.

Suppose the stabilizer has codimension at most one. If two blocks $i,j$ have an edge between them, the stabilizer projects to dimension at least one on those coordinates. It contains no projected vector moving just one of the two blocks, since that edge would give a vertex at least $p$ neighbours. Hence the projection is a line of nonzero slope. The whole stabilizer must be the hyperplane $`t_j=\lambda t_i`$ for that slope. In particular no second pair has a cross edge. Order the pair by block index and renumber the second block by $`\lambda^{-1}`$ so the rotations agree.

Without a cross edge, the stabilizer projects nontrivially on at least three blocks. Each such block is empty or a single cycle of step $`\pm h`$, $`h\ne0`$, by translation invariance and the degree bound. Neither graph has winners. At most $p$ wins remain, too few since (10) has degree at most $b$.

With a cross edge, the two inactive blocks independently have the empty or cycle options, giving $`R=((p+1)/2)^2`$ choices. Both weights are one on them. We need **all** $2p$ vertices of the active pair to win. There are six choices for the pair and $p-1$ for its slope. Each graph is counted once since the edge forces both. An invariant set of cross edges is the union of $q$ shift matchings from $L_i$ to $`R_{i+h}`$, $`1\le q\le3`$, with distinct $h$. Within either side there is room for a step cycle only for $q=1$.

* Two shifts alone give a cycle of length $2p$. One shift alone gives isolated edges. Both fail.
* One shift and one step cycle give a cycle with a leaf at every site. All marks win by leaves. Use the leaf three sites away from a cycle mark, two sites away from a leaf mark, in the cyclic step order. There are $`p\cdot2\cdot(p-1)/2=p(p-1)`$ choices.
* With one shift and two step cycles, translate to make the matching vertical and rescale both coordinates to make the left step one. Write $`\alpha\ne0`$ for the right step.
* With three shifts, order them temporarily, translate and rescale to obtain $`0,1,\alpha`$, $`\alpha\ne0,1`$.

These last two are the usual generalized Petersen and cyclic Haar graph descriptions. We only use their displayed edge sets. For the surviving three shifts, equivalent to the shifts $0,1,4$ by permuting the order before normalization, compare [Kiss, Miklavič and Szőnyi, Example 5.2](https://real.mtak.hu/134892/1/girthreg_0910.pdf#page=14).

## Checking the two cubic families

Translation leaves only the two side roots to test. Every walk of length at most four from either at coordinate zero ends at $`i+j\alpha`$ with $`|i|+|j|\le4`$. We need exactly the equalities of those endpoints within each side. Indeed the length-three routes give the exact third layer, and arrivals from it at a fourth-layer point must exhaust its three neighbours. For the common-first rule restrict the arrivals to one first step. No comparisons of length five against length four are required. In a cubic graph $`W_*=W_0`$ since the only extra links allowed in a connected choice are equalities of depth-two points. If these connect all arms they have the same depth-two point, so any prefix reaching it can be used for all of them.

If a nontrivial equality occurs then $`\alpha=s/t`$ in the field with $`t>0`$, $`s\ne0`$, $`|s|+t\le8`$ and coprime numerator and denominator. These fractions are distinct modulo $p$ by cross multiplication, since the absolute determinant is at most 64. At such a fraction the equality of coordinates is precisely equality over the integers with steps $t,s$. For any difference $`i+j\alpha`$ under test, $`|it+js|\le64\lt p`$. The generic case without such an equality is represented formally by integer steps $1,9$, since no nonzero pair with $`|i|+|j|\le8`$ satisfies $`i+9j=0`$.

For reproducibility [Slopes.lean](Slopes.lean) defines these integer graphs. In each case and from each side it grows layers by taking the union of the previous layer's neighbours and removing all earlier points. At layer four test inclusion of the entire neighbourhood in layer three, then test whether all these neighbours can be reached in two steps from a single first step. The inclusion test at layer four agrees with the arrival count just proved sufficient, since these graphs also have degree three. The finite results, including the generic row in the number of cases, are

| Family | Cases | Both roots win | Both win and neither has a common first step |
|---|---:|---|---|
| Vertical matching and steps | 43 | none | none |
| Three shifts | 42 | $`-3,4,-1/3,4/3,1/4,3/4`$ | the same six |

The displayed fractions omit the field reduction. The second family excludes slope one. The four finite statements use `decide +kernel` and report only `propext` in Lean 4.19. The reduction from finite graphs and the orbit argument are by hand.

## Restoring the labels

For three shifts the first can be arbitrary, the second different, and the normalized third has six choices. Divide by the six orders, giving $p(p-1)$, exactly as many as for the cycle with leaves. The three-shift graph is connected since the first two shifts already make a spanning cycle. Its base score is zero for each of the three proposed bases, and its true score is $2p$. Its middle term in (10) vanishes. The cycle with leaves contributes one in both calculations. Each kind occurs with multiplicity

```math
 6(p-1)R\,p(p-1)\equiv 3p/2\pmod {p^2}.
```

This proves (11). It accounts for all other supports, signs and components by invariance. Only the cap used on components of order $2p$ matters here.

More generally leave $r$ extra labels fixed, $`0\le r\lt 2p`$. For $`p+r\lt k\le 2p+r`$ we have, with negative subscripts of coefficient extraction giving zero,

```math[0pt]
 \begin{aligned}
 [z^k]P_{4p+r}&\equiv 3p[z^{k-2p}]P_r \pmod {p^2},\\
 2[z^k]P_{4p+r,K}&\equiv 3p[z^{k-2p}]P_{r,K} \pmod {p^2}.
 \end{aligned}
 \qquad (12)
```

Use the same cap in both factors. A block with nontrivial projection cannot touch the fixed labels by the degree bound. Without an active pair at most $p+r$ marks can win. With one, successes on the pair come in multiples of $p$, so both sides must win. The cycle with leaves still contributes $`z^{2p}`$. On the three-shift graph any surviving summand reaching this range needs $`p\lt j\lt 2p`$, so $`p\mid\binom{2p}j`$ by the binomial theorem modulo $p$. Its multiplicity already contains another $p$.

[prime.py](prime.py) checks the finite cyclic graphs at primes 67, 71, 73, 83, 101, 127 and 193 for every normalized parameter. At the first three it also varies both step sizes and all three-shift sets containing zero, undoing the incidence factor $3/p$ by translation. It checks the resulting multiplicities and residues. This is a direct test of the small-orbit calculation, separate from the [complete small orders](routes.md#finite-checks).
