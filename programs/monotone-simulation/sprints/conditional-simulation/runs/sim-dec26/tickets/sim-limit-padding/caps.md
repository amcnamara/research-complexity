# How many whole layers can a single circuit cover?

**Decision.** Under the [sparse matching input below](#external-inputs), a polynomial positive answer for HC or K3 fits at most logarithmically many weights in the middle third. They need not be consecutive. Even if the answer may use $q$ NOTs, the bound is $`O_B(2^q\log N)`$ at size $`N^B`$ with pointwise success at least $2/3$, using two additional published circuit results. The first bound limits the positive-band method. The second also applies directly to a whole-function circuit. Neither bound disproves polynomial ordinary size of these targets.

Use the [same model and notation](layers.md) with binary logarithms. Below $B$ denotes a gate exponent. For native HC use $`N=\binom v2`$, $`k=\lceil v/2\rceil`$. For K3 use its full length $N$, $`v=\lfloor\sqrt{N/8}\rfloor`$ and the same $k$ on $`Q=\binom v2`$ root edge bits. All bounds are eventual on these respective lengths. A layer means **all** words of that weight.

## Ignored inputs, with the source exponent fixed first

Take the specified sparse host at side $r$ with $`r\le m_r\le 3r`$ actual edges, and its increasing perfect-matching predicate $`g_r`$. Write $M$ for minimum positive size, and choose fixed $`a,\lambda\gt0`$ such that, eventually,

```math
\mathrm{size}(g_r)\le r^a,\qquad M(g_r)\ge 2^{\lambda r}. \qquad (4)
```

The [earlier ceiling](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/metrics/2026-12-25-circuits/central-bands.md) uses a control fitting some polynomial. Even for a **prescribed** ordinary exponent $`A\gt0`$, choose $`0\lt\delta\lt\min(1,A/a)`$ once. At a tested multiple of four $N$ with a claimed width $`1\le D\le N/4`$ starting at $N/2$, take

```math
r=\min\left(\left\lfloor\frac{D-1}{3}\right\rfloor,\lfloor N^\delta\rfloor\right).
```

Whenever $r$ is large enough, ignore all but $`m_r`$ inputs. Ordinary size fits $`N^A`$. Fix exactly $N/2$ spare bits high. The entire free cube lands within the interval. A single positive simulator of size $`N^B`$ would force $`\lambda r\le B\log N`$. The power cutoff eventually exceeds that logarithmic bound. Small $r$ means bounded width. Hence

```math
D\le (3B/\lambda)\log N+O(1). \qquad (5)
```

An unbounded ratio on even a subsequence rules out that universal premise. A stronger control fixes one family before the proposed width. Take the same recipe with $`r=\lfloor(\log N)^2\rfloor`$ and disjoint copies of hosts at successively halved side lengths down to constant size, including the first. OR their answers and ignore the other inputs. The total ordinary size is polylogarithmic, hence fits every fixed positive $A$ eventually. To test $D$, isolate the largest listed side with $`3r\le D-1`$ by setting other blocks low. If the width grows faster than log along a subsequence, this side divided by $`\log N`$ is unbounded there. Ignored bits still suffice for exactly $N/2$ ones. This last version may lose a constant in (5). See also the [earlier all-essential host](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/bands.md) with a different construction.

**Logarithmic boundary.** At $`D=\lfloor C\log N\rfloor`$ the first test excludes $`B\lt\lambda C/3`$. Equality is undecided. This forces degree dependence if $C$ varies without bound. It cannot exclude a degree depending on a fixed $C$. Indeed the isolated monotone core itself has positive DNF size at most $`O(m_r2^{m_r})\le N^{C+o(1)}`$ in this test. This observation concerns the core only. It supplies no upper bound on the remaining parts of a fixed benchmark. In particular, none of the arguments excludes the universal statement for **one** coefficient and **some** degree. The [coefficient rescaling](layers.md#consequences-with-one-size-degree) explains why that statement suffices for every fixed coefficient separately.

## Putting the control inside both targets

Suppose a positive circuit agrees with the fixed target at $d$ arbitrarily selected weights in $`I_N`$. Set

```math
r=\min\left(\left\lfloor(d-1)/3\right\rfloor,\lfloor v/256\rfloor\right).
```

For large $r$ use one part per row with one vertex per actual host edge in that row. A singleton anchor sees each vertex along the corresponding input edge. Between rows connect two vertices exactly when the right endpoints differ. A transversal selects an injection between equal shores, hence a perfect matching. Each variable appears once. This uses $r+1$ parts, $`m_r-r`$ excess vertices and $`m_r`$ variable edges, all at most $v/64$. Thus the [native padding and gap argument](layers.md#native-hc) applies directly, including for K3 by fixing opposite children. It needs only those three bounds, bypassing a possibly larger circuit description of matching.

With $s$ gates we obtain, by (3) on $`m_r+1\le d`$ selected weights,

```math
2^{\lambda r}\le s+2m_r^2. \qquad (6)
```

In particular $`s\ge2^{\Omega(\min(d,\sqrt N))}`$ for all sufficiently large $d$. For $`s\le N^B`$, $`B\gt0`$, initially (6) gives $`r=O_B(\log N)`$. Now $`m_r^2=o(N^B)`$, so the coefficient in (5) holds also for $d$. This step uses no assumption about ordinary size of the target. Under the hypothesis of ordinary size $`N^A`$ for **that same family**, the obstruction persists at every fixed output degree $B(A)$.

Thus covering the middle third requires $`\Omega_B(N/\log N)`$ positive answers even if an answer can be reused on widely separated layers. This counts answers whose domains each contain whole layers. It gives a lower bound on the number of intervals charged by the specific partition test. It gives no lower bound on the number of NOTs needed to select an arbitrary collection of answers by some other design.

## Allowing internal NOTs on a set of layers

Fix $`B\gt0`$. Take a finite law independent of the input over circuits, each with size at most $`N^B`$ and at most $q$ NOTs, succeeding with probability at least $2/3$ at each word on the same $d$ selected layers in $`I_N`$. A point mass covers exact deterministic circuits. We claim

```math
d\le C_B\,2^q\log N. \qquad (7)
```

Without loss take $`q\le\lfloor\log N\rfloor`$, since larger budgets make the bound trivial. We transfer the **same law** for all inputs of a smaller instance, with the original NOT count. The gates for filling weight gaps are positive. The two cases keep the size polynomial in the parameter required by the external lower bound.

### Up to a linear number of layers in the vertex count

Let $`d\le v/64`$, $`r=\lceil K\log N\rceil`$, where $`\lambda K\gt\max(B+2,6)`$, and $`m=m_r`$. Take $`t=\lfloor(d-1)/m\rfloor`$. The case $d=0$ is vacuous, and if $t=0$ then $`d\le m`$. Otherwise use $t$ disjoint copies of the $m$ data bits in the same $r$ row parts. Label each row choice also by its copy. Between rows additionally require equal copy labels. With one anchor this implements the OR of $t$ independent copies, using each data edge once. For one row the common label is automatic. The number of parts $r+1$, excess vertex count $tm-r$ and data count $tm$ are at most $v/64$. Apply (3) on $tm+1$ of the selected weights. The restricted law has $L=tm$ inputs, size cap $`S=N^B+2L^2+2`$ after charging two shared constants, and the same pointwise guarantee.

The finite transfer below has $`R=1024(L+1)2^q=O(N^2)`$ and positive test cost

```math
V=R(S+q+1)+40(R+1)^3+6=O(N^{B+2}+N^6).
```

Round the size budget down to an integer if necessary. By (4) the seed is harder than $V$ and vanishes at zero. Thus $`t\le6(2^q-1)`$ and $`d\le(t+1)m\le18\cdot 2^q r`$. A direct invocation of an asymptotic full HC lower bound on just $d$ bits could fail here because $`N^B`$ need not be polynomial in $d$.

### More layers

Let $`d\gt v/64`$. Then $`N=O(d^2)`$. Take a native HC graph on $`z=\lfloor\sqrt d/512\rfloor`$ vertices with $`l=\lceil z/2\rceil`$ and $`L=\binom z2=\Theta(d)\le d-1`$. Eventually $`2\le l\le z\le v/64`$ since $`d\le N\lt8(v+1)^2`$ for K3 and $`N\lt v^2`$ for HC. Join those vertices completely to a fresh clique of $k-l$ vertices. Remaining vertices have optional edges **only** to that fresh clique. A clique involving a remaining vertex has at most $k-l+1$ members. A clique of size $k$ therefore exists exactly when the original $z$ vertices contain a clique of size $l$.

There are $`F=(v-k-z+l)(k-l)`$ free edges. The fixed-one count $b$ satisfies

```math
\binom{k-l}{2}\le b,\qquad b+L\le\binom{k+z}{2},\qquad
b+L\le\binom v2/3,\qquad b+F\ge 2\binom v2/3.
```

The last two bounds use the same estimates as (2). For K3 instead use the root restriction and ignored positions as before. Apply (3) with $L+1$ weights to the full native graph cube. Now $`N^B+2L^2+2`$ is bounded by one fixed power of $L$, because $`N=O(d^2)=O(L^2)`$. By `halfClique_negations` below,

```math
\lfloor\log L\rfloor\le q+\lfloor\log\lfloor\log L\rfloor\rfloor+O_B(1).
```

This gives $`d=O_B(2^q\log N)`$, proving (7).

**Reading the result.** A collection in which answer $i$ uses at most $`q_i`$ NOTs and the same size exponent must have $`\sum_i 2^{q_i}=\Omega_B(N/\log N)`$ to cover the middle third by whole layers. This holds even if each layer chooses a different answer for free. The payments are per answer, with no assertion of disjoint gates. For one exact circuit on the whole cube, (7) recovers the known $`q\ge\log N-\log\log N-O_B(1)`$ scale. That special case already follows from the full HC theorem by restriction, as in the [lower team's opening comparison](https://github.com/amcnamara/research-complexity/blob/c38d91549e678574373b0ba6d9a93d47dd9224eb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-095217-startup.md). The extra claim here concerns a promise of arbitrary selected whole layers.

## External inputs

All three are from Cslib Frontier at `377e003c2f0a2316cacab66131eab604dc40ad76`, 25 December 2026. I inspected the pinned statements. The [previous source audit](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [build receipt](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) document Lean 4.38.0-rc2 coverage. These are external formal results, without a new build here or a peer-review claim.

* [`degreeThree_lower_bound`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107) supplies one bounded-degree host per side length and an eventual exponential monotone bound for the all-pairs subgraph promise. A circuit on actual edges becomes one for the promise by reading those pairs. Even charging input nodes and constants adds only a polynomial, absorbed by slightly reducing the exponent. Large hosts must admit a perfect matching or the zero circuit would suffice. Polynomial ordinary size follows from ordinary bipartite matching with the host fixed as nonuniform advice. No efficient host selection is needed. Only (4) enters (5) and (6).
* [`not_bound_of_packed`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L171-L208) gives the displayed bound on the number of independent OR blocks when no positive test of size $V$ decides the seed. We apply it to the OR itself with the identity projection, **after** composing the layer circuit with the positive thresholds.
* [Artsemyeu, `halfClique_negations`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L211-L225) gives the indicated integer inequality with a constant depending on the excluded size exponent. Both circuit statements use binary gates, all NOTs charged, finite input-independent laws, per-draw bounds and pointwise two-thirds success. Free constants cost at most two extra gates.

[Caps.lean](Caps.lean) checks the large-graph clique count `coreSize`, the edge capacity inequalities `available` and the last-block bound `narrow`, given their finite hypotheses. Same [replay](layers.md#checks-and-provenance) with `Caps.lean` in place of `Layers.lean`. On Lean 4.19.0 these printed only `propext`, `Classical.choice` and `Quot.sound`. The asymptotic estimates, graph realizations and applications of external inputs remain hand arguments.

Run `python3 -B caps.py` here for the [finite controls](caps.py). They checked 1,587 floor and endpoint cases for the log-width calculation using toy exponents, 19,950 packing cases including the first disallowed block, and 1,635 inner graph capacities at odd and even vertex counts. These tests supply no hardness constant.
