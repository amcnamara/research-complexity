# Reconstructing the entire old word

Assume eventual ordinary polynomial size for native HALF-CLIQUE at one fixed degree. The negative results below do not need this premise. The constructive upper bounds count binary AND and OR and every unary NOT, with free wires, constants and fan-out. A signed computation is a positive DAG on both sets of input rails. On a genuine input the rails are complementary. In the survival experiment only data negatives can be turned off. All witnesses and choices of wiring are fixed before sampling a word, lift and mask.

## The direct experiment

Keep [the corrected layout (1)–(2)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md) with fixed $`\gamma\gt0`$, integer $`p\gt\max(2,2/\gamma)`$ and

```math
 k=\lceil v/2\rceil,\quad r=\binom v2,\quad V=v^p,\quad
 N=\binom V2,\quad w=\lfloor N/2\rfloor,\quad
 g=\lceil\sqrt{\log_2 N}\rceil,\quad q=w+g.
 \qquad (1)
```

Inside the fixed matching of size $`M=\lfloor V/2\rfloor`$, there are $r$ data groups and one reserve, each of size

```math
 D=2d,\qquad d=\left\lfloor\frac{M}{2(r+1)\lceil\log_2 V\rceil}\right\rfloor
 =\Theta(v^{p-2}/\log v).
 \qquad (2)
```

There are also $r$ dummies. The fixed part contributes $`w-rd-r`$ ones. The layout predicate is HALF-CLIQUE of the old graph whose bit $i$ is one above $d$ highs in group $i$, regardless of dummy and reserve values. For an arbitrary nonempty family of true old words of weight $a$, take a uniform word $x$. Independently in each group choose $`d+x_i`$ uniform highs. Take the first $`r-a`$ dummies high, the others and reserve low. The lift has weight $w$. Turn off each data negative independently at rate $`\beta`$. The only rejection requirement is on genuine false layouts at **exactly** $q$. No challenge, extra marks, menu or higher-order layer is part of the experiment.

## First test and constructive price

At fixed choices of data positions one can implement arbitrary ordinary tests of their values by dualizing the gates, paying at most twice the ordinary size plus input signs. Require both-rail availability in the sense that **at least one** sign is present for each chosen position. This costs one OR and one AND per position including the conjunction. Each fixed choice must have an adequate guard. The OR of $J$ independently sound branches of sizes $`S_i`$ costs $`\sum_i S_i+J-1`$ including the ORs. Shared gates can be charged once.

More generally, for a fixed set of $s$ data positions, the probability that they are all readable is at most

```math
 (1-\beta/3)^s
 \qquad (3)
```

eventually, uniformly in $x$. Conditional on the lift the probability is the product of $`1-\beta+\beta X_j`$ there, with $`X_j`$ the positive bit. In the expansion every coefficient is nonnegative. Within a group the probability of seeing all highs on $h$ specified positions is at most $`((d+1)/(2d))^h`$ by sampling without replacement. Use independence across groups and $`(d+1)/(2d)\le 2/3`$. Thus a polynomial OR of choices each with $`\beta s\gg\ln N`$ in the sense of a diverging ratio has negligible success. Smaller choices cannot just be assumed to reveal the threshold bits.

Here is a redesign that need only establish **one sign per old bit**. For each group supply

```math
 H_i=[\text{at least }d+1\text{ positives}],\qquad
 Z_i=[\text{at least }d\text{ negatives}].
 \qquad (4)
```

Guard by $`\bigwedge_i(H_i\lor Z_i)`$ and give these signals to the signed version of an ordinary old HC circuit of size $S$. On every genuine layout this is exact. The extra guards requiring $d$ highs per group and the prescribed high dummies may also be included. They pass at every low lift and force at most $`a+g`$ threshold highs at $q$. No test reads the mask. The total cost is at most $`2S+O(rD^2+r)`$ using binary prefix thresholds, all signs, the guards and the output. Add $`O(N^2)`$ if explicit whole-weight thresholds are used. If desired, [the matching decoder (13)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md#substitute-without-changing-proof-prices) adds $`O(N^2+M^7)`$ once and preserves all low partial evaluations and genuine upper rejections.

This entry works on **every** true subfamily with exact mean

```math
 (1-\beta)^{d(r-a)}.
 \qquad (5)
```

A low group needs all $d$ negatives and a high group needs none. Thus even full reconstruction succeeds at inverse polynomial mean for $`\beta dr=O(\log N)`$.

## Sharp barrier for faithful answers

Allow any signed implementation with any sharing. Associate to each rail input a family of old words, increasing by inclusion as rails are added. Require that whenever the entry succeeds on a masked lift, its family contains the **actual** old word. Suppose that on every genuine upper completion used below this family has size at most $B$. For instance take a union over all enabled calls of the words supported by their available signs. If every enabled call there is consistent, its contribution is at most one. An arbitrary code works too if the decoder associates represented words monotonically with the supplied rails. These hypotheses constrain what the interface reveals, independently of its implementation. In particular the list bound here applies on **true** upper completions.

Fix a clique on $k$ vertices and put $`b=\binom k2`$. Set all its edges high, and choose $j$ of the $`r-b`$ remaining edges uniformly, with $`a=b+j`$ and $`m=r-a\ge g`$. This is a uniform true subfamily. Then every such entry has masked mean at most

```math
 \Pr[\mathrm{Bin}(m,\rho)\lt g]+\frac{B}{\binom{j+g}g},
 \qquad \rho=1-(1-\beta)^d.
 \qquad (6)
```

In the $m$ low groups independently mark those with at least one erased zero. If at least $g$ are marked, choose $g$ of the marked groups uniformly. In each, turn on a uniformly chosen erased zero. This is a genuine upper layout of weight $q$ keeping every other position fixed. Its rails dominate the masked lift.

Conditional on enough hits, the $g$ changed labels are uniform among all $g$-subsets of the low groups, by exchangeability. Conditional on the word and changed labels, in every changed group the new set of highs is uniform of size $`d+1`$. Indeed the hit indicators are independent of the actual low high-sets, and the added position averaged over erasures is uniform among the zeros. Even conditioning on the whole hit pattern this last choice is independent across changed groups. Thus the entire upper graph, including the unchanged dummies, has identical likelihood for each possible predecessor on its $`j+g`$ free highs. Exactly $`\binom{j+g}g`$ predecessors are equally likely. Inclusion of families now gives (6), without any independence between success and the hit pattern.

Take $j$ and $m$ both of order $r$. For polynomial $B$ the second term is $`N^{-\omega(1)}`$. If $`\beta dr/\ln N\to\infty`$, then $`m\rho/\ln N\to\infty`$ using $`\rho\ge(1-e^{-1})\min(1,\beta d)`$. The first term is at most $`\exp(g-m\rho/2)`$ by the exponential moment at $`-1`$. Thus no common inverse-polynomial guarantee survives, even allowing redesign of the entire faithful interface. An unbounded ratio suffices to fail along a subsequence.

For $`\beta dr=O(\log N)`$ the first term in (6) is

```math
 (1-\beta)^{dm}\sum_{i=0}^{g-1}\binom mi
        \big((1-\beta)^{-d}-1\big)^i
 \le (1-\beta)^{dm}\,N^{o(1)} .
 \qquad (7)
```

Indeed $`\beta d=o(1)`$, so each factor raised to $i$ in parentheses is $`O(\beta d)`$. The sum is at most $`g(1+O(\log N))^g`$. Equations (5) and (7) match up to a subpolynomial factor. At this scale the second term of (6) is negligible even relative to (5).

This is a rate boundary for **faithful recovery**. The family used in (6) even admits a positive answer testing only the fixed clique. The next test removes the faithfulness condition and any consistency requirement at true upper words.
