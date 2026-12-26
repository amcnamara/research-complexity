# Arbitrary NOTs and transcript reversals

Use the [native model and common exceptional sets](projection.md), [rates (7)–(12)](rates.md) and the [sparse matching premise](endpoints.md#a-quantitative-obstruction-at-the-same-scale). The two results below concern different promises. The first counts good layers of a possibly inexact signed circuit. The second constrains pairs of layers for the NOT-input transcript of a fully exact circuit.

## Signed circuits on scattered weights

The [lower team's layer-size report at 7bfac9ddb](https://github.com/amcnamara/research-complexity/blob/7bfac9ddb56107440a41fcc952d7c644ae90aa88/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/layer-size.md) allowed fewer than $`2^{\lfloor N/64\rfloor}`$ exceptional words in the union. We recover its size lower bound on native HALF-CLIQUE for the density-dependent **per-weight** allowances (9). Here is also a version with a varying gap.

Use $d$ distinct central weights $`w_i`$. Assume a deterministic circuit of size at most $s$ with at most $q$ unary NOTs, right on both classes outside the fixed exceptions. Alternatively take a finite input-independent law with these **per-draw** caps and success at least $`2/3`$ at each such word. Define $`P=2^q`$ in the first case and $`P=6(2^q-1)+1`$ in the second. Assume

```math
E_i\le Y_{w_i}2^{-Rv}\quad\text{for all }i,\qquad R\ge3.
```

For large graph orders, with constants independent of $`q,d,R`$,

```math
\log(s+2)=\Omega\left(
\max\left\{\log N,\min\{v,d/P,R,R^2/P\}\right\}\right).
\qquad (23)
```

**Support.** For distinct coordinates $`e,f`$, choose a $k$-set containing edge $e$ and just one endpoint of $f$. On the set make every edge except $e$ high. Compare $`(e,f)=(1,0)`$ and $`(0,1)`$. In both graphs fill the same $`w-K`$ other outside positions at a selected weight $w$, where $`K=\binom k2`$. With the core complete and $f$ also high, condition the random outside set of size $`w-K+1`$ on containing $f$. This conditioning has probability bounded below by a constant. The danger estimate (3) with $`c=h=k`$ still costs only $`2^{-\Omega(v)}`$, since the extra one preserves the ratio bound. Thus there are at least

```math
(1-2^{-\Omega(v)})\binom{N-K-1}{w-K}
\ge \tfrac14\,2^{-v}Y_w
```

disjoint opposite-answer pairs. The last inequality uses (12) and $`(w-K)/(N-K)\le2/3`$. A pair survives the exceptions. Couple its two words by one draw. With probability at least $`1/3`$ the output cone must read one of these two coordinates. This holds for each pair of coordinates, so the expected number read is at least $`\binom N2/(3(N-1))=N/6`$. A connected cone of $s$ gates reads at most $`s+1`$ distinct inputs. This proves the first term unconditionally.

**Order of the core.** Put $`U=\min(\alpha_0 v,R/B)`$ for the constants of (8) and

```math
h=\left\lfloor\min\left\{U/16,\ U^2/(192P),\ (d-1)/(3P)\right\}\right\rfloor .
```

It is enough to treat $h$ above the seed threshold. Indeed $`d\le N+1\le v^2`$ and $h$ is at least an absolute constant times the inner minimum of (23) minus two.

Use the [selector and panel construction](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md). For $l$ actual host edges at side $h$, choose

```math
t=\left\lceil\sqrt{P/(3h)}\right\rceil,\quad
a=\lceil P/t\rceil,\quad
u_0=a+tl\le1+3h+2\sqrt{3hP}.
\qquad (24)
```

Here $`P/t\le\sqrt{3hP}`$ and $`3ht\le3h+\sqrt{3hP}`$. Thus $`u_0+1\le U`$ since $`3h\le3U/16`$, $`2\sqrt{3hP}\le U/4`$ and $`U\ge16`$. Use one part of $a$ selectors and $h$ parts of matching edges grouped by left row, with $t$ panels. Join edge vertices just when the panels agree and the two left and two right endpoints are distinct. Selector-to-panel edges carry one copy of the flags per slot, using $P$ slots among $`at`$ and zeros elsewhere. A transversal requires a single selector and a single panel, with all matching flags set in that copy. Conversely one passing copy supplies a transversal. This uses $`r=Pl\le d-1`$ distinct data edges.

Apply (8) to any $`r+1`$ of the weights. The identity permutation suffices. Substitution gives the OR of the copies on the full cube with no extra NOTs and cost at most $`s+2r^2`$ per draw. Here the positive thresholds for gaps matter. The endpoint interpolation (20) needs a positive output and does not apply to arbitrary signed draws.

**Lower comparison.** In the deterministic case [the disjoint OR argument](https://github.com/amcnamara/research-complexity/blob/52886880b8b6d04e0892db7ddfc3bb50532a714f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-native/review.md#removing-nots-with-shared-gates) yields positive seed size at most $`s+2r^2`$. In the voting case use the pinned [packed negation bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L166-L208) on the identity packing **after** substitution. The seed rejects zero and $`P\gt6(2^q-1)`$. As in the report, charging two shared constants, a positive seed test must exist at cost at most

```math
J_*=1024(r+1)2^q,\qquad
V=J_*(s+2r^2+q+3)+40(J_*+1)^3+6 .
```

Since $`2^q\le P\le r\le N`$ and $`s=\Omega(N)`$, both costs are $`O((s+2)^6)`$. The seed bound gives (23).

In (9) one can take $`R=\Omega_\delta(v)`$. Then (23) becomes $`\log(s+2)=\Omega_\delta(\max\{\log N,\min\{v,d/2^q\}\})`$. More generally at size $`N^A`$, taking $R$ at least a sufficiently large degree-dependent constant times $`\log N+\sqrt{2^q\log N}`$ forces $`d=O_A(2^q\log N)`$. We have no matching necessity for the $`R^2/P`$ term. The distinction between count and span is real. Under polynomial ordinary size for HALF-CLIQUE, each separate layer has a polynomial positive answer by propagating both signs and replacing each negative input by the appropriate threshold on the other inputs. One NOT on a weight threshold then selects between any two such layers, however far apart.

## Large sets with every cross pair reversed

The [reversals report at eda394fd](https://github.com/amcnamara/research-complexity/blob/eda394fd4efce3579e68a6d8605f5a42f3726c7c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reversals.md) controls disjoint reversed pairs **within** a weight, with tolerance $`2^{\lfloor N/128\rfloor}`$. Here is a stronger cross-weight implication for native HALF-CLIQUE. It needs no bound on the number of within-layer reversals.

Consider an exact design with $b$ binary gates and $q$ NOTs. Read the inputs of the NOTs in any topological order as an integer rank $`T\in[0,2^q-1]`$, most significant first, keeping gaps. By [GLOBAL's comparator](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md#a-comparison-with-no-address-promise) the odd cut

```math
G_j=[2T+F\ge 2j+1],\qquad 0\le j\lt 2^q
```

has positive size at most $`b+4q+1`$, with $F$ the exact answer. A yes word is missed for $`T\lt j`$, a no word leaked for $`T\gt j`$. A tie is correct on both classes.

For any fixed exponent $A$ let $`b+4q+1\le N^A`$. There is $`C_A`$ such that for all sufficiently large $v$ and every central pair with $`w_+-w_-\gt C_A\log N`$, there is a cut value $t$ with

```math
\begin{aligned}
|\{x: |x|=w_-,\ F(x)=1,\ T(x)\le t\}| &\gt Y_{w_-}\,2^{-C_A v\log N},\\[0pt]
|\{z: |z|=w_+,\ F(z)=0,\ T(z)\gt t\}| &\gt Y_{w_+}\,2^{-C_A v\log N}.
\end{aligned}
\qquad (25)
```

Every pair across these two sets is strictly reversed, giving in particular a disjoint packing up to the smaller cardinality. Both thresholds use **yes counts** at their own weights.

Indeed put $`e(w)=Y_w2^{-C_Av\log N}`$. No odd cut can simultaneously miss at most $`e(w_-)`$ lower yes words and leak at most $`e(w_+)`$ upper no words. Such a circuit in (21) has $`\varepsilon=1`$, $`S\le N^A`$ and $`R_*\ge C_A\log N`$, a contradiction with $`C_A`$ chosen sufficiently large. Let $t$ be the largest address satisfying the lower tolerance. Zero qualifies, and the last address cannot qualify because it never leaks. Thus $`t+1`$ misses too many lower yes words, and $t$ leaks too many upper no words. This is (25).

At an individual weight let $`m_w`$ be the maximum number of disjoint strictly reversed yes/no pairs there. The report's greedy pairing shows that the least total number of errors of an odd cut is exactly $`m_w`$. Hence when $`m_w\le e(w)`$, the integer interval of cuts meeting **both** individual class tolerances is nonempty. For any two such weights far enough apart **every** admissible lower address is strictly smaller than **every** admissible upper address. Otherwise the upper address would also meet the lower miss tolerance. In particular $G$ such weights satisfy $`G\le2^q(1+\lfloor C_A\log N\rfloor)`$. The ordering constraint need not hold between nearby weights.

Conversely, for a transfer at a fixed entropy gap one can use $`m_w\le 2^{N(I(w/N)-\delta)}`$ as the good-weight criterion. Picking one minimizing address per weight gives an address occurring at least $`\lceil G/2^q\rceil`$ times. Its extreme weights supply a positive circuit for the endpoint theorem at this width or larger. A single admissible address for two distant one-sided promises would suffice directly. These deductions charge each original NOT when setting the cap. A property of a particular transcript gives no right to assume an improved NOT budget under arbitrary redesign.

## Verification

From this directory run

```sh
python3 -B endpoints.py
python3 -B rectangles.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Rectangles.lean
```

[Panel replay](endpoints.py) checks (24) and slot capacity in 12,480 cases. [Rectangle replay](rectangles.py) checks the common-cut versus strictly reversed sets alternative in 176,454 histogram and tolerance cases on up to four ranks. There were 134,820 common and 41,634 blocked cases, with 38,446 cases having both labels at a unique common cut. [Rectangles.lean](Rectangles.lean) proves the two set bounds and strict cross order, and strict ordering of admissible addresses given the no-common-cut hypothesis. The two axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The comparison and size results used as inputs remain imported, and the new circuit and asymptotic applications remain hand arguments.
