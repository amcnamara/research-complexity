# What the polynomial price buys in extraction

Here is a direct use of [the construction](lift.md). Keep the exact clipped model (6) with source price $s$. Use $`S_j`$ for minimum size with at most $j$ NOTs. For any nonempty bipartite pattern the raw ballot of a bit $g$ with high clip $U'$ is

```math
T'=\bigvee_{ij}\left(U'(z_i\lor z_j)\lor g(z_i\land z_j)\right),
\qquad q=\lceil\log_2(r+1)\rceil ,
\qquad (12)
```

where each vertex has an independent raw input and $r$ is the maximum induced matching size. Let $t$ count edges. All costs follow (7) with arbitrary redesign and no promise. The following two polynomial statements are equivalent.

* **Clipped deletion.** Every supplied clipped source $f$ satisfies $`S_0(f)\le\mathrm{poly}(n+s)`$.
* **Raw ballot.** Every supplied clipped source $g$ and every such pattern satisfy $`S_q(T')\le\mathrm{poly}(N+t+s')`$, where $`N,s'`$ are the block length and supplied price of $g$.

Each polynomial must be fixed over all inputs. In the second statement it even suffices to treat the special patterns and sources below. This comparison is specific to the weight-split hypothesis. It makes no equivalence claim for arbitrary one-NOT guards.

The easy direction is to use positive copies of $g$ at all meets, the supplied high clip on joins and one OR. This costs $`O(t(N+s'+S_0(g)))`$. For the other direction the construction yields, for every sufficiently large $n$ and **every** source (6), one instance with

```math
\begin{aligned}
t&=O(n^8),\quad N=O(n^{266}),\quad s'=O(n^{268}+n^8s),\\[0pt]
S_0(f)&\le O(n^9)(S_q(T')+1),\\[0pt]
S_{q+1}(T')&\le O(n^{276}+n^{16}s).
\end{aligned}
\qquad (13)
```

Only the published complete-host comparison is needed. The degree-three matching premise used in [the earlier fixed power example](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lower.md#substitution-of-the-published-controls) plays no role.

## Applying the finite inequality

Use [the two-verifier construction](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#from-two-verifiers-to-a-single-threshold) with 32 copies per atom, zero slack, [the enlarged padding](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/ballots.md#one-deletion-and-the-full-input) and [the complete bipartite matching instance](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#matching-instances) of shore size $`n^4`$. These are the existing graph bounds. Specifically there are $`a=n^8`$ public bits and minimum positive separator size

```math
B\ge 2^{n^{4/3-o(1)}}
```

by [Cavalar et al., v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) on the public function. The construction has $`t=O(n^8)`$, with $`t\lt 2^{q+1}`$ and $`M=2^q-1=r`$. It marks a subset of fixed private slots by uncomplemented public bits and constants. These slots have disjoint endpoints. At every yes input there is an induced matching of $`L_+`$ marked slots. At every no input there is an induced matching of $`L_-`$ edges apart from every mark, meaning disjoint and with no cross. With all the isolated padding on the no side, $`L_++L_-=M+32`$ and $`1\le L_+\le M`$.

The graph supplied to (7) has as vertices the $`m=O(n^8)`$ potentially marked slots. Edges are conflicts between these slots in the pattern. Its degree is at most $`28\cdot32=896`$. Use the one resulting bit $g$ at **every** ballot edge. Equation (7) gives the length and source costs in (13), since $`k=O(n)`$ and there are $`O(m)`$ conflicts.

[The finite inequality (18)](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lower.md#finite-extraction-inequality) uses only the three projection and joint law properties proved in [the new lift](lift.md#full-projections-and-the-joint-drawing). In this notation it gives

```math
S_q(T')+1\ge
\min\left\{\frac{S_0(f)}{2(n+1)L_+},\frac{B}{2(a+1)}\right\}.
\qquad (14)
```

To verify the substitution, take any circuit of size $P$ at the indicated budget. Its transcript is the binary number formed by the inputs to the NOTs in topological order. The [frozen cut proof](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#positive-cuts-of-arbitrary-redesigns) gives positive threshold cuts of twice this number plus the output, of cost at most $P$ each. The transcript is increasing.

Suppose $`S_0(f)\gt 2(n+1)L_+(P+1)`$. The [greedy cover argument](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lower.md#positive-cuts-and-a-hard-one-draw-law) gives one law on rejections of $f$ on which every positive cover of $f$ of size at most $P$ accepts with probability greater than $`1-1/(2L_+)`$. Here a cover must accept every true input. Indeed if one could always reject at least the fraction $`1/(2L_+)`$ of the remaining rejections, conjoining at most $`2(n+1)L_+`$ such covers would decide $f$. Property 3 gives the same lower bound on acceptance for each marginal of the new drawing, by fixing a projection independently of its sample.

Assign the same sampled block at both endpoints of each marked slot, with zero elsewhere. Property 1 gives rejection even with all marks filled. At an edge apart from occupied slots, varying both fresh endpoints identically computes $g$ exactly. From an existing transcript level at least $i$, the odd cut at $`2i+1`$ is therefore a positive cover of $g$ on this diagonal. Passing it on a rejection forces level at least $`i+1`$.

* At a yes word fill the marked packing first. By property 2 the fresh marginal still obeys the acceptance bound after conditioning on earlier packing values. With probability at least $`1/2`$ the level reaches $`L_+`$, and adding all remaining marks cannot decrease it.
* At a no word starting at level $`L_+`$ would permit $`L_-`$ more advances by successively choosing rejecting witnesses at fresh edges. This would exceed $M$. Hence no drawing reaches that level.

Fixing a drawing makes each assigned raw bit a mark or zero. OR the even cuts at $`2L_+`$ for $`2(a+1)`$ independent drawings. A union bound over at most $`2^a`$ yes words gives a successful deterministic choice, separating at cost at most $`2(a+1)(P+1)`$. This proves (14). No cost of the sampling process enters the circuit. All uses after fixing the draws are positive projections and fully charged copies of the cuts.

Finally, $`S_0(f)\le n2^n`$ by listing true supports. Therefore $`B/(2(a+1))`$ dominates the first entry of the minimum uniformly in $s$ for large $n$. This proves the extraction in (13). For finitely many smaller lengths the same truth table bound is a constant for purposes of polynomial simulation.

## Adjacent budget and scope

For the last line of (13) form the join overrides and count, on all meets, the two positive lists of lower clips and high thresholds. With no override the first count exceeds the second exactly on acceptance. [The direct count circuit](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lower.md#the-adjacent-budget-and-polynomial-size-sources) uses at most $q+1$ NOTs because $`t\lt 2^{q+1}`$. Its size $`O(t(N+s')+t^2)`$ gives the claimed price.

For a polynomial source in active length, the resulting raw length, total number of input bits and upper price remain polynomial, with isolated vertices omitted. If there were a superpolynomial loss for deleting the last NOT on such clipped sources along a sequence, (13) would transfer it to these raw ballots at the adjacent budgets. No such starting loss is established here. The improvement over the earlier proof is that the reduction no longer charges a validation term exponential in active length. It does not by itself increase a fixed power loss into an unbounded one.

## Retrospective test on a reviewed power gap

This application adds the sparse matching premise **only in this section**. Take the already [reviewed two-child comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison) with the review's deletion count one. Use its parent bit as $f$ on $n$ active coordinates. For unbounded $K$ it gives

```math
n=K^{o(1)},\qquad S_0(f)\ge K^{2-o(1)},
\qquad\text{both child costs at most }K .
```

If the parent interval is $`[a,b]`$, split at the first weight $p$ of its upper child. The lower child is exactly $`f\lor H`$ and the upper child is $`f\land H`$, including below $a$ and above $b$. The parent is nonconstant, $`1\le p\le n`$, and the full source costs at most $`2K+2n^2+3`$. No assumption about the position of the selected step in the review is needed.

Apply (13). On these raw ballots, still at the prescribed budget determined by the induced matching number, we get

```math
N+t=K^{o(1)},\qquad
s',\ S_{q+1}(T')\le K^{1+o(1)},\qquad
S_q(T')\ge K^{2-o(1)} .
\qquad (15)
```

Thus **every** fixed exponent $`0\le\theta\lt2`$ fails in a proposed bound $`\mathrm{poly}(N+t+1)(s'+1)^\theta`$. The old [explicit enumeration](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md#gate-price) could not infer this from the stated parameters alone, since $`n=K^{o(1)}`$ need not make an exponential in $n$ affordable.

For a polynomial source price fix $`z\gt1`$. As in [the parent padding](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lower.md#the-adjacent-budget-and-polynomial-size-sources), enlarge each block to $`N_1=\lceil K^{1/z}\rceil`$ coordinates. OR the additional bits into $g$ and keep the split at $p'$ on the enlarged full weight. With $Y$ the OR of extra bits and $H_1$ the new threshold, use $`L'\lor Y`$ and $`U'\lor(H_1\land Y)`$ for the clips. For $Y=0$ these are the original clips and for $Y=1$ the answer must be one. The threshold costs $`O(N_1p')`$ with $`p'=K^{o(1)}`$. Zeroing all extra bits recovers the hard instance. Hence the new supplied price and the cost at $q+1$ are at most $`N_1^{z+o(1)}`$ and the cost at $q$ is at least $`N_1^{2z-o(1)}`$. Taking $z$ larger than the proposed polynomial degree divided by $`2-\theta`$ retains the failure at polynomial source price.

This transfers the reviewed power to the specified raw construction. It gives no larger exponent for the original two-child comparison and supplies no obstruction at exponent two itself.
