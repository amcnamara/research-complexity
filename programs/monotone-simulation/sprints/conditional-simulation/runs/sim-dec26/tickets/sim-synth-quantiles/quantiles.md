# Repairing a shared weight quantile

Fix a finite law of positive nested score cuts as in [the ordered test](paths.md#setup-and-gap). Let $`t=2K-1`$, $`0\le J\le t`$ and $`p_i=\Pr[J\ge i]`$. Assume pointwise parity error at most $`\epsilon`$. Use an upper quantile at level $`h\in(0,1]`$, the largest $i$ with $`p_i\ge h`$. A tie passes. One level per weight is shared by **all** addresses and words at that weight.

The question changes according to what is rounded. On native HALF-CLIQUE with ordinary polynomial size, the leading worst-case guarantees for two specific rules on a given population are as follows. Let $M$ count weights containing both answers.

| Rule | Sufficient top-level test | Boundary |
|---|---|---|
| Take the unmodified score quantile | All draws correct | Can fail even at exponentially small error |
| Raise a wrong score by one, paying for both signs of the answer on the layer | $`M\epsilon\lt1`$ | For any fixed factor above one, some law defeats every nonincreasing level schedule |
| Keep the quantile rank and replace its answer, using only the tails, weight and singleton clips as positive readout | $`2(M-1)\epsilon\lt1`$ | For any fixed factor above one in this test, some law defeats every nonincreasing level schedule |

The sufficient strict inequalities in the last two rows use inverse-polynomial slack for compilation from arbitrary finite laws. A given polynomial-size empirical list with its actual error bound needs no extra slack. The negative examples concern rounding **the given distribution**, including threshold ties. They allow an exact circuit of another design. The last row changes if wider clips are available. In particular a larger constant in $`\epsilon=O(1/n)`$ can be absorbed by changing the ordinary-to-positive size exponent.

## A guard for an approximate tail

Work on consecutive bands indexed in increasing order. Write $a$ for a band and $`\ell_a`$ for its first weight. For the moment use exact probabilities of a fixed list with $m$ equally weighted draws. Write $`U_i`$ for the raw tail frequencies and $`V_i`$ for the frequencies after pointwise repair. The former are available by positive counts. Suppose on band $a$ that

```math
V_i\le U_i+\alpha_a,\qquad U_i\le V_i+\beta_a.
```

Let $`Q_{i,a}`$ be a positive test equal there to $`[V_i\ge h_a]`$. Allow arbitrary values off the band. If $`h_a-h_{a+1}\ge\alpha_a+\beta_{a+1}`$ with nonnegative tolerances, then all repaired cuts are positive via

```math
L_i=\bigvee_a\left([|x|\ge\ell_a]\land
[U_i\ge h_a-\alpha_a]\land Q_{i,a}\right).
\qquad (12)
```

At the true band $c$ the guard preserves every success and $`Q_{i,c}`$ is exact. Each earlier term that passes gives $`V_i\ge h_a-\alpha_a-\beta_c\ge h_c`$. Later bands are disabled. This extends [(2)–(4) in GLOBAL's lift](https://github.com/amcnamara/research-complexity/blob/0b321964a0b430080490a05f8013e5ac648bbc9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/lift.md#taking-one-sample-for-every-graph-and-every-cut). That lift starts with exact parity and changes the representative. We change the error atoms themselves. No representative map is needed.

For an increasing nonconstant bit $F$, let $l$ be the least yes weight and $u$ the greatest no weight. All weights below $l$ have answer zero and those above $u$ have answer one. Every intermediate weight has both labels by extension and restriction. Work only on $`[l,u]`$, of size $`M=u-l+1`$. If empty, use a weight threshold. Otherwise force score zero below and $t$ above by one lower mask and one upper OR per cut. This is part of the rules in the table. For arbitrary bits use all $`n+1`$ weights instead.

## Two repairs

**Upward.** On each word replace $J$ by

```math
J^+=J+[J\bmod2\ne F].
```

For a fixed answer this map preserves weak order on scores, so applying it before taking the quantile gives the same value as applying it to the quantile. The added value $`2K`$ can occur only on a no with $`J=t`$. Let $`e_a`$ bound the empirical error anywhere at weight $a$, now using singleton bands. The repaired tail at $i$ is $`U_{i-1}`$ if $`(i-1)\bmod 2\ne F`$, and $`U_i`$ otherwise. Hence use $`\alpha_a=e_a,\beta_a=0`$ and

```math
h_a=1-\sum_{b\lt a}e_b,\qquad
Q_{i,a}=[U_i\ge h_a]\lor
 \left([(i-1)\bmod 2\ne F]\land[U_{i-1}\ge h_a]\right)
\qquad (13)
```

on the intended layer. Its two possible signs of $F$ are supplied by the layer circuit. When $`\sum_a e_a\lt1`$, each $`h_a\gt e_a`$. Thus the quantile never selects the overflow, including at ties of other atoms. Every selected value is in range and has correct parity. At $`h_a=e_a`$ the overflow could pass, so the strict comparison matters.

**Keep the rank.** Replace $J$ by $`2\lfloor J/2\rfloor+F`$. This also preserves order at a fixed word. Even tails stay unchanged, and the tail at $`2j+1`$ is $`U_{2j}`$ on a yes and $`U_{2j+2}`$ on a no. With exterior tails one and zero, on band $a$ use

```math
Q_{2j+1,a}=[U_{2j+2}\ge h_a]\lor
 \left(F_a\land[U_{2j}\ge h_a]\right),\qquad
Q_{2j,a}=[U_{2j}\ge h_a].
\qquad (14)
```

Here $`F_a`$ needs only the positive sign. One may use the clipped version. Take $`\alpha_a`$ to bound each individual erroneous atom $`J=2j`$ at every yes in band $a$, and $`\beta_a`$ to bound each $`J=2j+1`$ at every no there. These may be smaller than the total error. Start at one and subtract $`\alpha_a+\beta_{a+1}`$ at each band boundary. It suffices that

```math
\sum_{a=1}^{B-1}(\alpha_a+\beta_{a+1})\lt1.
\qquad (15)
```

With a common error bound $e$ this costs $`2(B-1)e`$. Thus if $`\epsilon\le C/n`$ for fixed $C$, choose **fixed** band width $`d\gt2C`$. For large lengths (15) leaves constant slack. [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) supplies those bands for an increasing target at ordinary size $A$. Both (13) and (14) construct all the thresholds of a single score with the original $K$ available levels. They may use fewer levels.

**Cost and sampling.** Let $`0\lt\eta\le1`$ be the slack of the population test and set $`\nu=\eta/(4(B+1))`$. Increase the error tolerances of the relevant rule by $`\nu`$. For

```math
m=\left\lceil 16(n+\lceil\log_2(t+2)\rceil+4)/\nu^2\right\rceil
```

the union bound and Hoeffding on error events and individual wrong atoms, as in [the common sampling proof](paths.md#compiling-an-inverse-polynomial-gap), give a list obeying the increased tolerances with total price at most $`4m(S+1)`$, for mean joint size $S$. The increases lose less than half the slack. Thresholds on frequencies reduce to integer counts, including constants for levels outside the count range. A joint sufficient price is

```math
4m(S+1)+2tm^2+2(n+1)n^2+P+2B+5Bt+2t .
\qquad (16)
```

Here $P$ pays for the band answers. At singleton weights use $`P=2BA`$ by the two-rail substitution in [the setup](paths.md#setup-and-gap), which supplies both signs. Otherwise use $`P=B n^{d+O(1)}(A+1)`$ for fixed $d$ in (14). This pays the full weight and omitted-input counts, all sample counters, clipping if needed, two gates for each local formula, three for each masked term including the final union, and the exterior masks. All prices have one fixed polynomial bound when $K$, $S$, $A$ and $`1/\eta`$ do. This establishes existence of an exact rank. The empirical rank need not coincide with the one defined using the true probabilities.

## A wrong atom exactly at the raw quantile

Use native HALF-CLIQUE at $`n=\binom v2`$, $`k=\lceil v/2\rceil`$. Start with any cheap exact score $Z$ for this bit. Under the ordinary assumption one may take $`Z=2|x|+F`$ by single-layer clipping. For $`l=\lfloor(k-2)/4\rfloor`$, take a clique of size $k$ and $l$ disjoint pairs of extra vertices with neighbours only in it. At pair $i$, starting at zero, prescribe their degrees as either

```math
(4i+1,4i+4)\quad\text{or}\quad(4i+2,4i+3).
```

These choices have the same sum. All unmentioned vertices are isolated. The weight $`w_*=\binom k2+\sum_{i=0}^{l-1}(8i+5)`$ is $`(3/8+o(1))n`$. The presence of a vertex of degree $`4i+2`$ reads the second choice exactly, since these degrees lie below $`k-1`$. The same tests on arbitrary words define an invariant integer $`H\in[0,2^l-1]`$ with all values attained on this layer. A polynomial ordinary circuit suffices, by degree thresholds and equality gates.

Draw $r$ uniformly among those integers. Add to $Z$ an integer that is zero below $`w_*`$, two above, and $`[r\le H]+[r\lt H]`$ on that layer. Its two cuts have positive layer implementations clipped on both sides. Thresholds of the sum are positive by taking the OR of the three split comparisons for additions zero, one and two. The capacity rises by one, the price stays polynomial, and the error is at most $`2^{-l}`$ pointwise. With invariant $Z$ even each given score is invariant.

For **any** upper quantile at this weight choose the graph with $H$ equal to the selected label in increasing order of $r$. The addition decreases with the label, so the selected score has addition one and the wrong parity. This also applies to any nonempty empirical list, including repetitions and arbitrary reweightings of labels. Invariance of a statistic cannot remove this defect. Taking that statistic at a different threshold for each address is a different rule.

## How far a level must move

The following sharpness controls use true population probabilities and **one nonincreasing level schedule** shared by all addresses. For every fixed $`\xi\gt0`$ and all sufficiently large native lengths under ordinary polynomial size, the first control defeats (13) at $`\epsilon=(1+\xi)/M`$. The second defeats a class containing (12), (14) with singleton clips at $`\epsilon=(1+\xi)/(2M)`$. These statements do not impose a lower bound on unrestricted redesign, nor on a new empirical list chosen to discard inconvenient draws.

**Many adjacent weights.** Make a complete $`(k-1)`$-partite graph $G$ with part sizes differing by at most one. It is a no of weight $`g=n-O(v)`$. Choose two vertices in one part and one from every other part. On these $k$ vertices let $H$ consist of the clique minus the one intra-part edge $e$. Then $`H\subseteq G`$, $`|H|=\binom k2-1`$, and $`H+e`$ is a yes. Thus $`M=(3/4+o(1))n`$ by the least yes weight and this lower bound on the largest no weight.

Reserve $`s=\lceil 3\log_2 n\rceil`$ edges in $`G\setminus H`$ as digits, plus one further edge $z$ there. With $P$ remaining edges, take

```math
|H|+s+1\le w\le |H|+P-1.
```

At both $w$ and $`w+1`$ any digit word and either value of $z$ are available by filling unreserved edges. We will use either a no to yes step adding $e$ or a yes to heavier no step replacing $e$ by $z$ and one more unreserved edge. In the latter case the earlier yes has $`z=0`$. The displayed range leaves room in both cases. All these weights are mixed.

Use a baseline rank $`R=\lfloor |x|/d\rfloor`$ for a sufficiently large constant integer $d$. It has cheap positive cuts of $`2R+F`$ by the fixed-width result. On at least $`(1-1/d-o(1))M`$ of the displayed steps the rank stays constant. Choose a random reserved literal $X$ with probabilities proportional to $`1,2,\ldots,2^{s-1}`$ in geometric progression. Its chance of being high ranges over the grid of mesh $`1/(2^s-1)`$. Write $`\mu=1/(2^s-1)=o(1/M)`$. All draws below have polynomial joint price. Adding twice a literal to a score uses the old cut OR the conjunction of that literal with the cut two places below. Constant shifts and $`2R+j`$ use just thresholds of $R$.

### Upward repair

Use score $`2R+1`$ with probability $`\epsilon`$, otherwise $`2R+2X+F`$. Its only errors are on no words. At a stable step use the same digits on the no of weight $w$ and its extension by $e$. At address $`2R+2`$ the upward-repaired tail is $`a+\epsilon`$ on the no and $a$ on the yes, where $`a=(1-\epsilon)\Pr[X=1]`$. Choose the smallest grid value of $a$ reaching $`h_w-\epsilon`$, allowing zero. The no passes. If $`h_w\le\epsilon`$ the yes fails at every allowed level. Otherwise positivity on this comparable pair forces

```math
h_{w+1}\le a\le h_w-\epsilon+\mu .
\qquad (17)
```

Thus even monotonicity alone forces the decrease. No overflow is needed in this example.

### Retaining the quantile rank

Use each of $`2R+2`$ and $`2R+3`$ with probability $`\epsilon`$, and otherwise use $`2R+2X+2z+F`$. At each word exactly one of the two constant shifts errs. Use the yes at weight $w$ with $`z=0`$ and the no at $`w+1`$ with $`z=1`$ and the same digits. Put $`a=(1-2\epsilon)\Pr[X=1]`$ and $`j=R+1`$. The two tails at the rank boundaries are

| Word | At $`2j`$ | At $`2j+2`$ |
|---|---|---|
| Earlier yes | $`a+2\epsilon`$ | zero |
| Later no | one | $a$ |

Every **raw** score on the no is at least its value on the yes. On the last type of draw the gain in $`2z`$ pays for the loss of the answer. All tails, all weight tests and all singleton clips are therefore nondecreasing along this pair. Take the smallest grid value of $a$ reaching $`h_w-2\epsilon`$, allowing zero. The quantile rank is $j$ at the yes. If $`h_{w+1}\gt a`$ the rank at the no is also $j$. No increasing readout of these observations can give the odd comparison, which must accept the yes and reject the no. This includes (12) with (14) using singleton clips. Thus $`h_w\le 2\epsilon`$ is impossible there, and otherwise

```math
h_{w+1}\le a\le h_w-2\epsilon+\mu .
\qquad (18)
```

In each control choose $d$ so that $`(1-1/d)(1+\xi)\gt1`$. Summing the forced drops exceeds one. The other steps cannot increase a nonincreasing schedule. Both source laws themselves allow cheap exact redesign by the original fixed-band rank. In particular (18) is a limitation of the observations and the prescribed rank, including the singleton width in that rule.

## Checks

Run from here.

```sh
python3 -B quantiles.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Repair.lean
```

[Finite checks](quantiles.py) cover 104,704 quantiles with 4,165 overflow equalities, 40,481 guard comparisons and 36,828 invariant labels. At unit grid spacing the two adverse local controls have 25,280 and 40,920 failures respectively for insufficient level shifts. [Repair.lean](Repair.lean) checks asymmetric guard gluing, order, parity, tail gain, overflow and the two directed tolerances after clearing denominators. The six reports use at most `propext`, `Classical.choice` and `Quot.sound`. Graph placement, circuit costs, probability arguments and the asymptotic boundary are hand proofs.
