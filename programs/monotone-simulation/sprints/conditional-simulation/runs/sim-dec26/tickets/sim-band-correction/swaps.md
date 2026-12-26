# Two weights and a single adjacent swap per sample

## A family test on a restricted class of laws

Use [the signed premise, price and timing of (1)](correction.md#timing-ranges-and-price) for the actual filled order. Use [schedule (36)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/result.md#a-different-sufficient-test-and-its-converse) with one cell per block. Call the native ballot order $v$, put $`m=\binom v2`$, $`p=m+1`$, and take $`n=p^{E_0}`$ for a fixed sufficiently large integer $`E_0`$. This is the outer K3 length. The native ballot asks for a clique of size $`\lceil v/2\rceil`$. As in (36), the signed premise at $`8v^2`$ gives polynomial ordinary size by restriction. All the following are nonuniform. Gates are charged as in (1).

The requested family conclusion is equivalent to the following test. Fix one polynomial price, $`\epsilon\gt0`$ and one sequence of integer gaps $`d=d(v)\to\infty`$, which may be required to satisfy $`d\le\log_2 p`$.

At every sufficiently large $v$ take **only** laws with these properties.

* The weight of the pair is uniform on $`w=\lfloor m/2\rfloor`$ and $`w+d`$. Within each pair the weights are equal.
* The yes and no graphs differ by deleting one edge and adding another with a common endpoint.
* The joint law is invariant under simultaneous vertex relabelling. Thus even conditional on either weight the observed value of every single edge has identical marginals on the two signs.

For **each** such law require a fresh correction at the prescribed price with
```math
I(\Sigma;V)=o(H\log p),\quad W=o(n),\quad
\mathcal L\le \tfrac12-\epsilon . \qquad (7)
```
Asymptotic bounds are uniform over the laws. The forecast $U$ and the program description follow (19). Only the sampled endpoint supports need be correct for each cut of $B$. Omitted pivot probabilities count in $`\mathcal L`$. On the full order take the original exact pivot classifier throughout. Growing positive bands will give (7) with zero loss and no information.

The boundary $`1/2`$ is attainable already by taking a positive test on the first layer and accepting above it. This uses the ordinary circuit with positive input complements on one weight, a lower weight guard and the strict upper weight test. Its cost is $`O(t+m^3)`$ at ordinary size $t$. This vote has gap exactly $`1/2`$. Use [the single correction in (2)](correction.md#the-amount-of-decrease). More generally on $k$ equally likely weights the same construction pays for one of them and achieves loss at most $`1-1/k`$.

## A chain of swaps

Let the inner problem be an increasing bit on $`m_0`$ flags, with a law on yes/no pairs at weights in $`[a,a+d]`$, $`1\le d\le m_0`$, $`a+d\le m_0`$. Use $`k+1`$ panels carrying independent pairs. Each panel has $`2d`$ spare positions in addition to its $`m_0`$ original flags. The spare positions do not affect the label.

At stage $`j=1,\ldots,k`$ put no words on the first $j$ panels and yes words on the rest. Give a yes word $y$ a spare prefix of length $`a+d-|y|`$. Give a no word $z$ one of length $`a+2d-|z|`$. These lengths lie in $`[0,d]`$ and $`[d,2d]`$ respectively. The total weights of the padded words are $`a+d`$ and $`a+2d`$.

At a **single** stage keep all these words fixed. On the yes graph $`Y_j`$ enable just panel $`j+1`$ and on the no graph $`N_j`$ enable just panel $j$. The two enable edges are incident. The host below reads the selected label, including when another disabled panel would accept. Choose the stage uniformly and apply a common independent uniform relabelling. Conditional on this relabelling the argument still holds.

For an arbitrary positive host test $T$ write $`\Delta`$ for the best inner gap at the same price. Consider $`Y_j`$ versus $`N_{j+1}`$ for $`j\lt k`$. They select the same panel $`j+1`$. All other words agree. Fix those words and the permutation. Replace the selected spare prefix by **exactly $d$ pins** on both sides. This can only increase the yes output and decrease the no output. The selected word remains a free draw from the inner law, since the different panels used independent pairs. The resulting circuit uses constants and one wire per flag and costs at most the price of $T$. Consequently
```math
\begin{aligned}
k\,\mathrm{gap}(T)
 &= \mathbb E[T(Y_k)-T(N_1)]
    +\sum_{j=1}^{k-1}\mathbb E[T(Y_j)-T(N_{j+1})]\\[0pt]
 &\le 1+(k-1)\Delta .
\end{aligned}\qquad (8)
```
Only the comparisons **between** consecutive stages free an inner word. Allowing the endpoint classifier to know the index of the eventual swap before the pair draw would invalidate this use of (8).

## Host dimensions and counts

Here are two placements into native HALF-CLIQUE. Each has a multipartite core with $s$ parts on $R$ vertices, $`3\le s\le R\le v/64`$. Within a part edges are absent. A complete transversal with one enabled edge realizes exactly the desired selection. All data flags, including dormant ones, are edges used once.

1. For inner HALF-CLIQUE at order $u$ use [the membership construction (12)–(13)](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/placement.md). Use $`k+1`$ columns with all the panels in one row, disabling and pinning low every unused cell. The common row gives the incident enable edges. The two parts per inner vertex record matching membership bits, with a selected row and column for the ones. The shared carry records enforce exactly $`\lceil u/2\rceil`$ ones. For each pair of names the left-to-right membership edge of that cell requires the corresponding data bit. A larger clique from a disabled graph cannot replace a missing part. Taking a square of side $`k+1`$ costs at most $`40(k+1)u`$ core vertices by the same part count.
2. For a bipartite host on $r$ vertices per shore with $`m_0\le3r`$ actual edges use one selector part with $`k+1`$ choices, one anchor singleton and one part for each left vertex. The latter has one vertex per incident edge. Two records from different left vertices agree just when their right endpoints differ. Selector $j$ reads panel $j$ on its edges to the records. The anchor reads the enable on its edge to each selector and is adjacent to all records. A transversal chooses a perfect matching on the selected panel and conversely. Assume the full host admits a perfect matching. The cost is $`k+2+m_0`$ vertices.

Adjoin a clique of size $`b_0=\lceil v/2\rceil-s`$ joined to the whole core. All remaining vertices are independent and have optional edges only to this clique, so a clique through one of them has size at most $`b_0+1\lt\lceil v/2\rceil`$. The threshold therefore requires every core part. Before optional edges the count of constant ones $C_0$ is at most $`\binom{b_0+R}2\lt m/3`$ for all sufficiently large $v$. With all optional edges it is at least $`\binom{b_0}2+b_0(v-b_0-R)\gt2m/3`$, since both factors of the product are at least $`31v/64-1`$.

Assume $`(k+1)(m_0+2d)+1\le m/12`$. Set
```math
w-C_0-1-(k+1)(a+d)-d
```
optional edges constantly high and allocate $`2d(k+1)`$ other optional edges to the spare prefixes. These fit by the two bounds, and all unused edges are low. At stage $j$ the total weight on both sides is exactly
```math
w+(j-1)d . \qquad (9)
```
Thus the stage law has the claimed geometry. Each permutation is drawn independently of the program. Once the permutation is fixed at most $`(k+1)(m_0+2d+1)`$ graph positions can vary, which will matter for the sharper information price.

## Why (7) suffices

For each desired inner order $u$ take $`k=2`$ and $`v=4096(k+1)u`$. This fits both size inequalities for $`m_0=\binom u2`$ and $`d\le m_0`$. Use the growing $d$ at this $v$. Take any inner interval of $`d+1`$ weights and any pair law there. Under (7), [the fixed-law bound (1)](correction.md) gives a positive test of price $s$ on the swap mixture with gap at least $`1/2+\epsilon/2`$ eventually. It is a test on the native $v$-vertex input, with the outer roles and all unused positions already fixed. Equation (8) implies $`\Delta\ge\epsilon`$ on the inner law.

By [deterministic pair rounding (3)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/mass.md#a-sufficient-condition-with-losses) a single positive answer on the inner interval costs at most
```math
Ts+T(T-1),\qquad T=\lceil8(m_0+1)/\epsilon^2\rceil .
```
A missing sign needs only a constant. Truncate at the ends by containment. Since $`n=(1+\binom v2)^{E_0}`$, this is polynomial at one degree across all orders and starts. The [native selection and majority lift](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/result.md#from-native-answers-to-a-new-global-order) then give a new global K3 order with $`o(N)`$ runs and one run per layer at every large target length $N$. The cost there includes all answers, guards and the readout.

Conversely the requested unrestricted separate counts on a common opposed cylinder give positive native bands by [the separate layer transfer (27)](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/result.md#one-degree-and-all-large-lengths). Take the width minus one, truncated to $`\lfloor\log_2 p\rfloor`$, for $d$. The positive answer on the full containing band pays the correction with coefficient $`M-1`$ and zero information. This proves the equivalence. It does not prove that such positive answers follow from the signed premise alone.

## Checks

[Swaps.lean](Swaps.lean) verifies the common prefix, panel weights, telescoping over an arbitrary list and the two-stage surplus. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [swaps.py](swaps.py) checked 12,288 clique decisions and 1,008 adjacent swaps on a small anchor core, 1,364 telescoping comparisons, 23,640 host prices and 45,525 common prefixes. The graph construction, probability comparisons and size implications are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-correction
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Swaps.lean")
python3 -B "$dir/swaps.py"
node graph/github_math.cjs "$dir/swaps.md"
```
