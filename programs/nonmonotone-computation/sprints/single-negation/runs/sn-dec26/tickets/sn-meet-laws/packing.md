# What survives across a whole packing?

The [constant improvement for a single coupled slot](coupling.md#size-of-the-difference) does not yield the separator obstruction in [the parent, (2)](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#a-quantitative-implication-for-every-raw-circuit). On the same controls we can prove the required size inequality **without a raw circuit**. This even allows different laws per slot, a simultaneous choice among marked packings and the full slack in their required length.

## Set-up and conclusion

Use the [two verifiers](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#a-graph-of-local-assignments) on $N$ public bits, with nonempty yes set $Y$, no set $Z$, no $`y\in Y`$ below any $`z\in Z`$, and minimum positive separator cost $B$. Let $`a_+`$ count first-side groups, $`d=32`$, $`L=32a_+`$. A slot is a private copy of a first-side atom. Take **one joint drawing** of values at all these slots, independent of the public input, with any marginals. Require rejecting words at all slots, rejecting joins on all conflicts and independence on every packing. It also suffices that $U$ vanish on all conflict joins, as in [the proof of (11)](coupling.md#an-exact-limit-for-each-fixed-conflict-graph).

Use the prefix controls and $P$ of [the ball estimate (7)–(8)](coupling.md#removing-heavy-balls). Take $`1\le N\le P`$. This last condition is mild for testing a raw size bound. On one full yes packing, set both endpoint blocks of each slot to a repeated single input bit of its own and set all other blocks to zero in [the restricted ballot](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#removing-the-controls-without-losing-the-budget). Since $f$ preserves endpoints, this computes OR on $L$ bits. A circuit of fan-in at most two depending on $L$ inputs needs at least $`L-1`$ gates by counting edges in the connected output subgraph. Here $`L-1\ge N`$.

For each slot $i$ let $`\gamma_i`$ be the minimum acceptance of a positive cover of size at most $P$ on its marginal. Apply the particular cover (7) separately at every slot using that marginal. Define

```math
\begin{aligned}
\mathcal P(x)&=\{\pi:\pi\text{ is a marked private packing at }x,\ |\pi|\ge L-31\},\\[0pt]
\lambda&=\min_{x\in Y}\max_{\pi\in\mathcal P(x)}\prod_{i\in\pi}\gamma_i,\\[0pt]
\Lambda&=\min_{x\in Y}\Pr[\text{some }\pi\in\mathcal P(x)
                       \text{ has every slot passing its cover}].
\end{aligned}
```

The [threshold requirement](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#setting-the-budget) in the parent asks for at least $`L-31+\sigma`$ advances with $`0\le\sigma\le31`$. The tests here include all those lengths. They obey, for all sufficiently large controls,

```math
\left(\min_i\gamma_i\right)^L\le\lambda\le\Lambda,\qquad
B\Lambda\le N(N+1)\le(N+2)(P+1).
\qquad (13)
```

Every yes word has a full marked packing and its values are independent, proving the first comparisons. The covers are individual tests of marginal acceptance. We do not add their sizes or assert that a common circuit of size at most $P$ implements them simultaneously.

## Two alternatives in one public group

For bit $j$ and value $`e\in\{0,1\}`$ let $`E_{je}`$ be the event that at least 16 of the 32 copies of that first-side input atom pass, whether marked or not. Write $`b_{je}=\Pr(E_{je})`$. We claim

```math
b_{j0}+b_{j1}\le1+\xi,\qquad
\xi=\binom{32}{16}P^{-15/2}.
\qquad (14)
```

On the intersection, choose 16 passing copies of alternative zero and any one passing copy of alternative one. Each of the 16 conflicts with the latter, so the [path bound](Meet.lean) puts them all within distance $`4(w-1)`$ of the first of the 16. For a fixed subset of 16 they are independent since copies of the same atom are apart. Condition on the first and use (8) on the other 15. The bound is $`\delta^{15}`$. We removed the condition on the other alternative **before** using independence. A union bound over the subsets and the probability formula for two events give (14). No symmetry of the coupling is needed.

## Summing over minimal yes words

Let $`Y_0`$ denote the coordinatewise minimal elements of $Y$. A marked packing can use at most one atom per group since distinct alternatives conflict. With at most 31 omissions from $L$, every group must be represented. The represented atoms specify a consistent accepting computation because gate constraints, equality tests and the output pin all have representatives. Its public input $y$ is in $Y$ with $`y\le x`$ by the mark rule. For $`x\in Y_0`$ this forces $y=x$.

At most one group has fewer than 16 representatives. Two such groups would omit at least 34 slots. Consequently for each minimal yes word, survival of any qualifying packing implies $`E_{i,x_i}`$ for all but at most one public bit. If there is no exception we may ignore any one bit. For fixed $x$ the copies of these public choices together are a packing, so their events are independent. It follows that

```math
\begin{aligned}
|Y_0|\Lambda
&\le\sum_{j=1}^N\sum_{x\in Y_0}\prod_{i\ne j} b_{i,x_i}\\[0pt]
&\le\sum_{j=1}^N\prod_{i\ne j}(b_{i0}+b_{i1})
\le N(1+\xi)^{N-1}\le N+1 .
\end{aligned}
\qquad (15)
```

Deleting bit $j$ is injective on an antichain, which gives the second inequality by expanding the product. For the last, $`N\le P`$ and $`P^2\xi\to0`$, so $`\exp(N\xi)\le 1+2N\xi\le1+1/N`$ eventually. The OR over $`Y_0`$ of the ANDs of its one positions separates at cost at most $`N|Y_0|`$, including the outer OR. This proves (13).

**Consequence for extraction.** If the argument lower-bounds the probability of advances using only that each successive odd cut is some positive cover of size at most $P$, fixed per-slot covers ignoring history are among the allowed tests. Even a guarantee for some surviving marked packing against every such choice is bounded by $`\Lambda`$. The separator comparison then holds automatically on these controls. This leaves open a use of the common wiring, consistency between cuts or a different assignment mechanism. The tests in this proof have no supplied common transcript. In particular (13) is neither a raw upper bound nor a proof that the actual cuts can attain the small survival probability.
