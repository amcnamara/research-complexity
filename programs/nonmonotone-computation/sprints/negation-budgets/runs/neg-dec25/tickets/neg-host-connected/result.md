# HOST handback · expansion preserves the obstruction

**Yes, for one ambient host per admissible length.** The [cycle construction](cycles.md) embeds any subcubic bipartite source graph of the stated size. The host is simple, cubic, connected, logspace generated and has uniform edge expansion at least $1/3332$. Every edge belongs to a specified perfect matching and is pivotal even within two central layers. The [band transfer](bands.md) puts a single hard family on all $N=3m$ bits, $`m\ge3`$, with no unused coordinates. PM and EVEN give separate examples on the same host. No coherence between different lengths is required.

For any $D$ consecutive weights containing either rounding of $N/2$, zero NOTs cost $`2^{\Omega(D)}`$ gates for large $D$. At size at most $`N^A`$ one needs $`D=O_A(2^q\log N)`$. Full-input agreement gives exponential monotone size and forces $`q\ge\log N-\log\log N-O_A(1)`$ at polynomial size. Use one-output Boolean DAGs with binary AND and OR, constants, charged unary NOTs, unrestricted depth and sharing, per-outcome size and NOT caps $s,q$, a finite input-independent distribution and success at least $2/3$ on every promised input. The functions are total. The promise restricts the correctness test.

Expansion holds **before** setting the constants. The restriction deliberately recovers separate components. Connectedness of the selected spanning graph itself is impossible at either center for $`m\ge4`$ by edge count. The argument gives no lower bound on a promise of selected expansion and no residual theorem for a general first shared NOT.

## An estimate at every budget on the same family

There is a further hand consequence for any $q$, including sizes between polynomial and exponential. Uniformly for large $N$ and all the above $D$, put $`Q=2^q`$. Then

```math
N\le12s+6,\qquad
\log_2(s+2)=\Omega\!\left(
\min\left\{\frac{D}{Q},\sqrt{\frac{N\log_2 N}{Q}}\right\}\right).
```

In particular full-input agreement gives $`\log_2(s+2)=\Omega(\max\{\log_2 N,\sqrt{N\log_2 N/Q}\})`$. For $`N/Q\lt\log_2 N`$ the linear size bound suffices for this last conclusion. At $q=0$ use the stronger exponential estimate in [the band proof](bands.md).

**One weight already forces linear size.** Enumerate the left vertices cyclically and the three perfect matching colors cyclically. Permute the edges by sending each $e$ to the edge $`\pi(e)`$ with the next left endpoint and the next color. In the rejecting witness of weight $w$ from [edge relevance](cycles.md#all-lengths-and-edge-relevance), include $`\pi(e)`$ among the added edges. It qualifies since it has a different color and avoids the isolated left endpoint. Swapping it out for $e$ gives an accepting input of weight $w$. With probability at least $1/3$ a sampled circuit is right on both, and therefore reads at least one of these edges. Summing over $e$ counts each read coordinate at most twice. Each outcome reads at most $2s+1$ coordinates, allowing direct output of one input. Thus $`N/3\le2(2s+1)`$. With two or more layers use adjacent weights in the interval at $w$ and a single-bit pivot to get $`N\le6s+3`$.

**Price a block using the size budget.** Use the same source and parameters $n,d,R$ as in [the transfer](bands.md#source-and-exact-length-loss). Assume $`Q\le N`$, since otherwise $`D/Q\le2`$. Let $`L=\lceil\log_2(s+2)\rceil`$. In the [source layout](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md#an-infinite-layout) use the last complete interval indexed by $j$, so $`2^{j+1}\le R\lt2^{j+2}`$. Set $T=j+1$. Thus $`2^j=\Theta(N)`$ and $`T=\Theta(\log N)`$. Also $`T\le L`$ for large $N$, since $`2^T\le R\le N/24`$ and $`N\le12s+6`$.

Write $P$ for the fixed power of two rounding the blueprint's number of kinds. Choose the least power $`z=2^i`$ with $`zT\ge64PL`$, and let $B$ be the least $`P4^h`$ with $`h\ge0`$ and $`B\ge zT`$. Set $b=6(Q-1)+1$, $M=3Bb$. We have

```math
64PL\le zT\lt128PL,\qquad zT\le B\lt4zT,\qquad Q\le b\le6Q.
```

The request for $b$ identical source blocks must fail at least one of

```math
M\le d-1,\qquad zbB\le 2^{j-2}.
```

Indeed the second inequality would imply $`i\le j-2`$. The group for $i$ has $`2^{j-2-i}`$ rows, a multiple of $B$ when the inequality holds, so $b$ complete blocks fit. The first inequality then permits the [old exact placement](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/bands.md#exact-placement) of their entire $M$-bit slot cube in the $d$ source layers. Any missing slot there is internal to the projection. The ambient input has exactly one coordinate per physical edge.

By [`restrict_band`](Transfer.lean) the source mixture has costs $s+2,q$. Its block projection is an AND of $b$ independent copies accepting all ones. By the [finite AND transfer](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/AndTransfer.lean) and [block cost](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md#the-block-and-its-specified-matching), the choice $`b\gt6(Q-1)`$ forces

```math
2^{2B/P}\lt 3B+V(M,s+4,q),\qquad
V(M,u,q)=J(u+q+1)+40(J+1)^3+6,\qquad J=1024(M+1)Q.
```

The block threshold applies since $`B/P\ge64L`$ grows. The vote charged two more shared constants for the old projection. As $`M\le N`$, $`Q\le N`$ and $N=O(s+2)$, the right hand side is $`O((s+2)^6)`$. The left hand side is at least $`(s+2)^{128}`$. This rules out simultaneous fit with an onset independent of $D,s,q$.

**The two failures.** If $`M\ge d`$, then $`D\le74d\le74M\lt681984PQL`$. If $`zbB\gt2^{j-2}`$, then $`2^{j-2}T\lt393216P^2QL^2`$. These give respectively $D=O(QL)$ or $`N\log N=O(QL^2)`$, proving the estimate.

[Integer controls](scales.py), run as `python3 scales.py`, check both ends of the range of $m$ at nine choices of $t$ from 450 through $`2^{64}`$ for four toy values of $P$ and three size scales. They cover the free-slot boundary, divisibility, row capacity, both numerical failure bounds and the vote comparison on simultaneous fit. Counts were 31,772 slot failures, 5,964 further row failures and 12,168 fits. Fit here means the arithmetic allows the blocks. The contradiction for a successful mixture still uses actual hard blocks.

## Scope and next decision

* **Dependencies.** This extends [the prior matching result](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/result.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d`. The [CF audit](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) pins the signed vote theorem, matching separation, and Claude note 000153 (Theorem 4.1, Proposition 4.9 and Corollary 5.2). The lower bounds use that separation and the earlier AND argument. Degree reduction by paths and expansion by replacement are prior techniques. [The comparison](cycles.md#dependencies-and-verification) explains the changes for the cubic host. The restrictions use one common input family across budgets, with part of each cycle reserved for centering. The shared index and public searches for cubic bipartite expanders, matching-covered graphs and monotone matching did not settle priority.
* **Verification.** The wiring and projections are hand arguments. [Expansion.lean](Expansion.lean) checks the cut inequality on the indexed cycles, local matching equations and placement arithmetic. [Transfer.lean](Transfer.lean) checks the finite length and distribution transfer conditional on the substitution identities. See the [replay receipt](cycles.md#dependencies-and-verification) and [wiring controls](bands.md#receipts). The all-budget optimization above is a hand proof. This is a candidate for independent review. The class threshold is unchanged.
* **Decision.** Test reuse across scales. In a single partition of at most $N$ rows into indivisible blocks, obtaining $`b\ge Q`$ complete equal blocks each of size $`B\ge cN/Q`$ for fixed $`c\gt0`$ spends at least $cN$ rows per scale. Also $`B\le N/Q`$. Choose $q$ values spaced by a fixed integer $k$ with $`2^k\gt1/c`$. Their allowed size intervals are disjoint, so none of the same partition blocks can serve two such values. At most $1/c$ such scales can fit. This rules out a uniform constant-loss allocation by this whole-block recipe. A distinct test would allow overlapping row sets at different scales while demanding independent inputs within each scale. The expansion condition alone does not rule that out.
