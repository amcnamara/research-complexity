# Arbitrary hubs and retained weight pairs

**Candidate theorem.** With a polynomial pool of nonnegative weighted comparisons of fixed-arity increasing Boolean features, *any* occurrence counts are allowed. If at most $b$ of the comparisons together certify the required distinction at each yes input, native HALF-CLIQUE needs

```math
Kb=\Omega_r(n) \qquad (4)
```

for $`1\le b\le n^{1/(16\cdot 3^{2r})}`$. Here $K$ counts the levels on the full cube and $r$ bounds the number of raw edges read by one feature. In particular a constant-size certificate forces linearly many levels even if every edge is a hub in every comparison. The comparison bound counts the number of **simultaneously necessary true tests**, independently of how many possible certificates there are.

This strengthens [the per-certificate light-edge result](plant.md). It also extends [the supervisor's omission argument](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md) to a different schedule of weights. The proof is unconditional and applies under the hypothetical eventual ordinary size $`n^A`$, $A$ fixed. It does not cover general positive circuits in the absence of these certificates.

## Precise scheduled form

Take the graph notation, $`d,\xi,p,Q_i,\gamma,\delta`$ and records from [the replacement lemma](packing.md). Set $`m=\lceil1/\gamma\rceil`$, $`L=mb+2`$. For every sufficiently large $v$ and

```math
1\le K\le\kappa_r n/b,\qquad
(a_i,c_i)=(W_0+Li,\ W_0+Li+L-1),\quad 0\le i\lt K,
```

retain any nonempty subsequence of the $K$ pairs. Here $`\kappa_r\gt0`$ is a small constant specified below. The rank can be **any** nondecreasing function with values from zero through $`k-1`$, where $k$ is the number of retained pairs. The pool of comparisons and rank can depend on the retained schedule. A single polynomial bounds the pool size. If pair $i$ is retained at new index $j$ starting at zero, impose only this condition.

> For every yes $x$ of weight $`a_i`$ with $`R(x)=j`$, there are at most $b$ true comparisons from the pool such that every no $y$ of weight $`c_i`$ satisfying them has $`R(y)\gt j`$.

The claim is that no such representation exists. Taking all pairs implies (4) for a global representation obeying the condition on all relevant weights. There is no condition on which comparisons certify different yes inputs.

**Directional application.** At a yes take a certificate of at most $`b-1`$ true comparisons implying $`R\ge j`$, and its witnessing raw conjunction with name at most $`a_i`$. Encode the latter by one sum of singleton bits. A no at $`c_i`$ keeping these cannot have rank $j$ by the name condition. This proves the quoted implication. It suffices also if threshold and guard **together** have such a certificate, or if any true comparisons within the budget on a yes imply the corresponding odd score cut $`[2R+F\ge 2j+1]`$, where $F$ is the native answer. The latter application needs no auxiliary name at all.

## Keeping the optional edges usable

Fix the representation, and then use [the single graph and the records](packing.md#the-graph-and-the-assertion) for its pool. Keep the sets $G$ of all records of size at least $`\delta p`$, and also the entire optional set $P$ as a dummy set. Write $`\mathcal G`$ for this family. Its logarithmic size is $`o(n/b^2)`$. At any step with used optional set $U$ maintain

```math
|U\cap G|\lt |G|/2\qquad (G\in\mathcal G). \qquad (5)
```

The yes input is $`x_i=X\cup U`$ with $`|U|=Li`$. Let $j$ count pairs retained strictly before $i$. Require $`R(x_i)\ge j`$. This holds at the start. For an omitted pair, including at equality, or a retained pair with $`R(x_i)\gt j`$, use a uniform $L$-set $Y$ of fresh optionals as the proposed addition. The rank inequality at the next step follows by monotonicity. At a retained hit $`R(x_i)=j`$ the following construction gives a law on additions, each of which increases the rank.

### An exact hit

Choose the at most $b$ comparisons at this input. For each chosen score separately sort **all** raw edges in order of decreasing loss at $`x_i`$. Inspect indices $`\ell=p,2p,4p,\ldots`$ up to $n$. At each positive value $`T_\ell`$ take a record as in (2). For each score exclude the first $`p-1`$ edges from deletion, and also all edges incident to any of its inspected anchor sets. Since

```math
b(p-1)\le n/32,\qquad
b(1+\log_2 n)d^2Q_d v=o(n),\qquad
|B|=(1/4+o(1))n,
```

at least $`n/8`$ core edges remain eligible simultaneously. Taking geometrically spaced indices is important here. The anchor sets could change at every index.

For one score, consider each eligible edge of positive loss at its original position $t$ in that score's order. Use the record from $`\ell\le t\lt2\ell`$. The fresh part of its $G$ offers at least $`\delta t/4`$ possible pivots by (5). Select $m$ distinct pivots there for this deletion. This covers the loss even if the other comparisons make further additions, by (2) and $`m\gamma T_\ell\ge T_\ell\ge D_e(x_i)`$. A zero loss needs nothing.

We can make all assignments for this score with each pivot serving at most $`H=\lceil 8m/\delta\rceil`$ eligible edges. Process edges in the score's order. Fewer than $`mt`$ assignments have been made at position $t$, so at most $`\delta t/8`$ pivots are full. This leaves at least $m$ choices for large $n$ since $`t\ge p\to\infty`$. This capacity is imposed afresh in each score.

Draw an eligible $e$ uniformly and take the union of its assigned pivots for all chosen scores. Fill to exactly $L$ from the remaining fresh optionals uniformly. At the graph

```math
y=(x_i\setminus\{e\})\cup Y
```

all the comparisons survive. The graph is a no by uniqueness of the possible clique and has weight $`c_i`$. The quoted implication forces rank strictly above $j$. Thus $`x_{i+1}=x_i\cup Y`$ has rank at least $`j+1`$. This holds for every proposed outcome.

### All steps, including omissions

Under (5) there are more than $`n/24`$ fresh optionals, so at least $`n/48`$ remain before the uniform fill for large lengths. Any particular raw edge has inclusion probability at most

```math
8Hb/n+48L/n\le Jb/n,\qquad J=8H+48(m+2),
```

by summing over the chosen scores and the fill. This also covers the purely uniform case. Use the [parent potential method](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/scores.md#keeping-later-choices-available), applied here to the sets of available pivots. Put

```math
\lambda=\delta p/L,\qquad
\Phi(U)=\sum_{G\in\mathcal G}\exp\left(\lambda\frac{|G\cap U|}{|G|}\right).
```

The dummy set has size at least $`\delta p`$ too. Each exponent increases by at most one with mean increment at most $`\lambda Jb/n`$. By $`\exp(z)\le1+2z`$ for $`0\le z\le1`$, there is an outcome increasing the potential by a factor of at most $`1+2\lambda Jb/n`$. Fix one. Through **all** $K$ original steps, taking $`\kappa_r=1/(16J)`$, the potential stays at most

```math
|\mathcal G|\exp(2\lambda JKb/n)
\le |\mathcal G|\exp(\lambda/8)
\lt\exp(\lambda/2).
```

The last inequality follows since $`\lambda=\Omega_r(n/b^2)`$. This proves (5) inductively. It also keeps all these weights within range, since $`KL\le n/24`$. At the end the rank is at least $k$, contradicting its prescribed range. The probabilistic choices serve only to prove existence.

## Which schedule is defeated?

Use the [SYNTH anchor rule and its receiver, (5)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#a-polynomial-number-of-schedules) on alternating full domains. Assign the weights above to the positions before splitting. Each is nonempty with the prescribed sign. For the yes use the planted graph with the required optional count. For the no add the next $L$ edges and delete a core edge. The entire list of weights is increasing. Thus its anchor labels never decrease, and every intervening weight lies in the required range. Under the parameters retaining a positive fraction, some pair survives. At the surviving schedule the domains include the two indicated layers of the right signs for each surviving pair.

This follows the [retained-pairs observation](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md) with the **shifted** starting weight and the spacing used here. The same renumbering applies to [the light-edge theorem](plant.md#forcing-the-next-rank) at its own spacing. An omitted step there can use any fresh fill, because its bound on previously used pivots depends only on the total number of steps. Neither proof needs the original unshifted layers.

Consequently even fresh wiring after the schedule is specified cannot make this certificate model work on every schedule in the stated range. The argument does not produce a hard list against all positive tests. It does not exclude guards computed by general positive circuits, or change the ordinary-size assumption used for reading equality.

## Verification

[Retained.lean](Retained.lean) checks the induction to contradiction given a fill at any step and a strict step at an exact retained hit. Its resource invariant can carry both the graph form and the step-dependent bound on the potential. [capacity.py](capacity.py) tests the greedy assignment with nested and rotated or shuffled candidate sets, including 7,780 capacity saturations across 381,024 assignments. It also checks rank minima with every possible initial rank over the 131,054 nonempty schedules through sixteen original pairs. These calculations do not check the analytic potential bound, the graph lemma or the SYNTH schedule split. Those implications are hand arguments.
