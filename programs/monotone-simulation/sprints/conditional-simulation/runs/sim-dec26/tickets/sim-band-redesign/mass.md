# What mass can be discarded when recounting a placed order?

## One source and many possible tests

Use [the fixed model and rank definitions](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/order.md#setup). In [Kardeş v1, (6)](https://arxiv.org/pdf/2612.00464v1#page=7) take $`\varepsilon=1`$, $`v=\lfloor\sqrt{n/8}\rfloor`$ and $`Q=\binom v2`$. Use binary AND and OR, unary NOT paid even on inputs, free constants, wires, reuse and unrestricted depth. Size is nonuniform. Positive means zero NOTs. Fix a globally exact signed K3 source of size $s$ with one order of its $q$ NOTs. Sort distinct keys consisting of the NOT inputs and the answer. Let $r$ count answer falls through the current key. Then $`0\le r\lt M\le2^q`$ for $M$ actual runs. All suffixes of $`S=2r+f`$ have positive size at most $s$ by [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8).

Fix opposite majority-branch words of combined weight $c$. Use all graphs $G$ of order $v$ and one ignored prefix order. Write $`r_G(t)`$ for rank at ignored count $t$, and take $h$ distinct middle-third total weights $`w\in I`$. For any graph its reference at $w$ uses $`t=w-c-|G|`$. Write $`D_b`$ for the largest increase in $`r_G`$ over the whole ignored chain for graphs of label $b$, and $`\Delta=\min(D_0,D_1)\le M-1`$.

Consider any mixed interval of $`\ell`$ consecutive weights of an increasing $m$-bit function $g$. Use [the enabled placement](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/transfer.md#finite-implication) of $j$ disjoint copies with one edge per input even on disabled copies. At stage $i$ from zero through $`j-1`$ the graph computes the OR through that position. The weight is $`C+i+\sum_a |x_a|`$. The only change between consecutive stages at identical data is an added enable edge. For $`g=\mathrm{HC}_u`$, $`m=\binom u2`$, a sufficient condition is [the actual vertex bound](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/placement.md)
```math
80\lceil\sqrt j\rceil u\le v . \qquad (1)
```

Take **any** law on ordered yes/no pairs in the interval, draw $j$ independent pairs and form graphs $`Y_i,N_i`$ using earlier no words, later yes words, and the indicated sign at the pivot $i$. Let $`P_w,Q_w`$ be the distributions of the reference score at a uniform stage on the yes and no side respectively. They are supported on odd and even integers. The letter $`Q_w`$ here denotes a law.

## A sufficient condition with losses

At each $w$ choose any binary prediction $`p_w`$ on $`0,\ldots,2M-1`$. Let $`k_w`$ be its number of descents and $`E_w(a)`$ the descents through score $a$. Define

```math
\begin{aligned}
A&=\sum_w(P_w p_w-Q_w p_w),\qquad K=\sum_w k_w,\\[0pt]
B&=\sum_w\mathbb E\left[E_w(S_w(N_{j-1}))-E_w(S_w(Y_0))\right]\le K,\\[0pt]
\gamma&=\frac{jA-B-(j\ell-1)\Delta}{j(h+K)} .
\end{aligned} \qquad (2)
```

Here $`S_w(G)`$ is the reference score and a law applied to a function denotes expectation. If **for every law** the choices make $`\gamma\ge\eta\gt0`$, there is one positive answer on the whole interval of price
```math
Ts+T(T-1),\qquad T=\left\lceil 8(m+1)/\eta^2\right\rceil . \qquad (3)
```
Use the same $s$ and $`\eta`$ for all laws. Choices before drawing the independent pairs can include the source, NOT order, opposed cylinder, placement, layers and predictions. No choice can depend on the actual free input. The common order, cylinder and placement must work throughout each experiment. Taking $K$ instead of $B$ is always safe.

In particular one may retain arbitrary subsets of the **placed scores** separately at each reference. Let $`k_w`$ now count the descents of the true labels on that retained list. Extend between consecutive retained scores by holding the earlier label, and use constant extensions outside, or a constant function on an empty list. The number of descents is unchanged. If $`e_w`$ is the sum of the two omitted probabilities then

```math
A\ge h-\sum_w e_w . \qquad (4)
```

Each discarded example costs at most **one**, irrespective of how far its score is from any retained key. For example, retaining probability $`3/4`$ on each sign and $`K\le jh/4`$ leaves normalized surplus at least $`1/4-\ell\Delta/h`$ before division by $`1+K/h`$. This tolerates a constant discarded fraction even when $j$ grows polynomially.

## Proof of the price

Define $`O_w=E_w+p_w`$. When the prediction rises, $`O_w`$ increases by one. When it falls, $`E_w`$ increases by one. These counters are sums of positive suffix tests, including a possible constant in $`O_w`$. There are at most $`k_w+1`$ terms in $`O_w`$. Over two successive score steps, each counter increases by at most one. At a fixed label the change in either counter is thus at most the change in rank, **including at discarded positions**.

If $`D_0\le D_1`$, evaluate the odd counter $`O_w`$ with constant ignored pins calculated at the lowest allowed free weight, keeping all nonpivot data fixed. This can only help the yes vote. On a no the upward shift of the ignored count from its reference is at most $`\ell-1`$ and is the same for every $w$. Each rank increment can be crossed at most $`\ell-1`$ times. Thus the total loss over layers is at most $`(\ell-1)\Delta`$ at this pivot. For the transition from $`N_i`$ to $`Y_{i+1}`$, decrease the ignored reference count on the no by one. Now the inputs are comparable and all $`E_w`$ increase weakly across the bridge, at total correction cost at most $`\Delta`$. If $`D_1\lt D_0`$, instead use the upper allowed weight and extend the ignored count on the next yes for the bridge. See [the explicit counts and pins (9)–(11)](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/transfer.md#the-price-of-restoring-comparability). The active length is at most $`3n/16`$, so all pins fit.

Sum the resulting actual odd vote gaps. The reference contribution of the predictions is $`jA`$ in expectation, since the free pair at each pivot has the same law. The even differences telescope to at least $`-B-(j-1)\Delta`$. This proves the numerator of (2) after subtracting the pivot losses. Average over the at most $`j(h+K)`$ individual votes and then fix the nonpivot pairs. Independence leaves the full original law of the free pair. Each chosen test costs at most $s$. The prediction is used only to choose suffixes. It need not be computed by a positive gate. In particular, changing the NOT order between laws costs no shared readout in the delivered circuit.

Use [the deterministic separation and rounding](https://github.com/amcnamara/research-complexity/blob/ce610b5da6fbc3169fe2bc90f9114c531f47f18a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/transfer.md#one-circuit-independent-of-the-input) with gap $`\eta`$. Reweight ordered pairs by $`(1-\eta/2)^b`$ for the chosen test gap $`b\in\{-1,0,1\}`$. The total falls by a factor at most $`1-\eta^2/4`$ each round. After $T$ choices it is below one from at most $`2^{2m}`$ initial pairs, so all pairs have strictly positive vote sum. Threshold at the least yes count using unary insertion. This proves (3), including exactness for each input.

## The precise obstruction to this recount

There is a simple finite test of the best prediction with the conservative charge $K$. For each layer send mass from $`P_w`$ at its score to $`Q_w`$ at a **strictly higher** score. No mass may be used twice. At most $`1/j`$ mass may cross any one gap between consecutive scores. Write $`1-\lambda_w`$ for the greatest mass routable. Then

```math
\lambda_w=\max_p\left(P_w p-Q_w p-\frac{\#\text{ descents of }p}{j}\right). \qquad (5)
```

Indeed connect the source to each score with capacity equal to its yes mass, each score to the sink with capacity its no mass, and each score to its successor with capacity $`1/j`$. Score parity precludes staying put. A cut with prediction one on its source side costs one minus the parenthesized expression. Apply finite max-flow min-cut. Equivalently pass stock forward, satisfying as much local demand as possible and carrying at most $`1/j`$ to the next score. This is a calculation on distributions in the proof.

Suppose no positive answer of price (3) exists. By the same rounding argument there is one pair law defeating **every** positive test of size at most $s$ at gap $`\eta`$. It works simultaneously against all choices in (2). Applying (2) to the maximizers in (5) gives

```math
\frac1h\sum_w\lambda_w
\le (\ell-1/j)\frac{\Delta}{h}+(1+M)\eta . \qquad (6)
```

For any set of $a$ ranks, either sign places mass at most $`a/j+\lambda_w`$ there. Each routed yes must leave its odd score over the next gap, and each routed no must enter its even score over the preceding gap. At the endpoints lacking such a gap the routed mass is zero. The sets may vary with $w$ and the law. Thus an adverse law has to disperse **both** signs on the placements themselves. The transport condition controls more than individual atom sizes. A low no score cannot consume high yes mass.

For $`h=\Theta(n)`$, $`\ell M=o(n)`$ and $`\eta\le n^{-3}`$, the right hand side of (6) tends to zero. At almost all selected weights even retaining a fixed positive fraction on one sign requires $`\Omega(j)`$ ranks. This is a necessary condition on an adverse law. It does not show such a law exists. The threshold $j$ still matters when $`M=n^{1-o(1)}`$ because the disjoint placement requires $`jm+j-1\le Q`$.

## Comparison and checks

[Fathi v1, Lemma 12 and Theorem 13](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) already bound lists of transcripts under a mixture of alternating yes laws. [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) uses product comparisons. The changes here are the per-layer prediction, the loss for moving to an exact placed layer with input-dependent reference counts, and the congestion formulation for arbitrary retained scores. The signed prediction can also distinguish an interior interval carrying excess yes mass even if both signs have small atoms.

[Loss.lean](Loss.lean) proves the two-step slope, the full shift bound and the list accounting with prediction errors. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [loss.py](loss.py) tested 14,220 transport identities against exhaustive predictions, 245,760 pivot bounds, 37,632 tight cases and 9,304 positive guarantees with prediction errors. The circuit, coupling and asymptotic conclusions are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Loss.lean")
python3 -B "$dir/loss.py"
node graph/github_math.cjs "$dir/mass.md"
```
