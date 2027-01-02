# One signed mask law passes every proper test of presence and absence

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The [supervisor's proper-slot comparison](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc` embeds the entire grid while supplying a consistent law of every shorter ordered prefix. [MOMENT's simultaneous version](../cc-moment-selective/twins.md#one-law-on-all-shorter-prefixes) at `9ccd8d4c2640cc24fa8310055422ac755ff03c4e` additionally fixes the incident multisets. Here we require one signed law of **full masks** which assigns positive mass to every pattern on fewer than a full mask's worth of labels, allowing both required presences and required absences. This also supplies ordered prefixes. We do not impose the incident multiset condition.

## Claim

For every sufficiently large target size $R$ take $`s=\lfloor(R-6)/6\rfloor`$, $`m=3s+2`$. There is a uniform injection of the entire smaller [signed grid](../../../../MODEL.md) into the larger one. The genuine, forbidden and free statuses are preserved in both directions. Its mass $W$ and singleton totals are fixed and all pairs are positive.

On **every** image $Z$ there is a signed measure $Q$ on $R$-subsets of $`3R`$ labels with mass $W$ and pair totals $Z$. It has only one possible negative atom, a fixed mask $D$. Put $`\mathsf U`$ for the uniform law on these masks. For disjoint sets $`I,J`$ write
```math
             C(I,J)=\{A:I\subseteq A,\ J\cap A=\varnothing\}.
```
Then
```math
 \frac{Q(C(I,J))}{W}\ \ge\ \frac{\mathsf U(C(I,J))}{R^{26}}\ \gt0
                \quad\text{whenever } |I|+|J|\lt R .                   \qquad (1)
```
The same affine rule in the smaller decoded entries supplies $Q$ on all names. The rule has polynomial size, with one uniform term and explicit rational corrections on polynomially many masks. The negative atom is allowed even at genuine images. A separate nonnegative law must exist on those images and is proved below.

## Injection

Use $R$ markers, one opposite pair for each of $m$ variables, and $`2R-2m`$ fillers. The filler count is between $`R+2`$ and $`R+7`$. Let $D$ be the first $R$ fillers. Write $`v_A`$ for the pair incidence vector of a mask. The cuts $`S_x`$ include all markers and the literal true for each variable. As in [the box construction](../cc-rational-ordered/boxes.md#geometry-of-the-box) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf` let $`\mathcal T`$ consist of all masks meeting every $`S_x`$ once or twice. Set
```math
   B=2^{\lfloor w_R/32\rfloor},\qquad H=B^{14},\qquad
   Z_0=H\sum_{A\in\mathcal T}v_A,\qquad W=H|\mathcal T|.
```
The expected number of hits over uniform assignments is at least half the number of nonfillers. Hence a tight mask has at most four nonfillers. Enumerating these and the at most eleven excluded fillers suffices, testing the literal counts directly. Thus $`|\mathcal T|=O(R^{15})`$. Any pair belongs to a tight mask. Include a marker when necessary, or for two literals of different variables add an opposite of the first and complete with fillers. Two opposite literals already have exactly one hit.

Take [the signed coefficient map](slice.md#forward-map-and-signs) at `9e3983e47149ebcb1f23c48878231af3604f2ef2` with both controls, using the $m$ variables. Add its coefficients to $`Z_0`$ by [the four-edge trades](slice.md#if-physical-boxes-are-used) with two fixed fillers in $D$. For distinct nonfillers $`u,v`$ put
```math
   E(u,v;f,g)=e_{uv}+e_{fg}-e_{ug}-e_{vf}.
```
Use two markers, a marker and a positive literal, or two positive literals for a constant, linear or mixed coefficient, respectively. This is the pair reading of $`\delta_D-\delta_{D_1}-\delta_{D_2}+\delta_{D_{12}}`$ for swaps $`f\to u,g\to v`$. Every row sum is zero. Thus $`Z=Z_0+\Delta`$ has the asserted fixed profile. On designated cuts the losses are exactly the smaller polynomial. The zero input maps to the center and has zero designated losses.

The unsigned names use the positive and negative halves separately as in the cited map. The two fields of each smaller data pair can be recovered from the corresponding positive-label edge by removing its base offset and dividing by $`s(s-1)`$. The total unsigned contribution is bounded by $`\mathrm{poly}(R)2^{w_s}\lt B^9`$, since $`w_R/w_s\to6^7`$. Both sums fit with the fixed base in $`w_R`$ bits. The fixed mass $W$ itself also fits. The number of bits, all constants and the generating gate count are polynomial in the smaller input length. The nondesignated losses remain positive since the base contributes at least $H$ and the variable loss has magnitude at most $`\mathrm{poly}(R)B^9`$. Here we use the cited box description of the common zero cuts. The no-pin [ternary criterion](../cc-rational-ordered/boxes.md#an-exact-description-of-the-genuine-arrays) applies with these marker and filler counts. Together with the two-control exposure this gives genuine equivalence. It gives a positive law at required images independently of (1). The sign calculation includes the one-control negative-pair readings, common winner, mixtures and arbitrary strict losses. Hence it also preserves the free gap.

Restricting a separator valid on this image to the smaller cube adds polynomially many Boolean wire and input inequalities, charging the generator and using constant-bit gate rows, with the incoming row precision retained. Conversely a separator for the whole larger grid serves the image. Thus the whole question at polynomial or quasipolynomial scale remains even with (1) and the fixed profile.

## Paying a negative atom within two swaps

Call two signed measures equivalent when their masses and pair totals agree. For a mask $F$ and three disjoint exchanges into three new labels write $`F_I`$ for the result on a subset $I$ of the exchanges. Then
```math
                \sum_{I\subseteq\{1,2,3\}}(-1)^{|I|}\delta_{F_I}
                         \ \equiv\ 0 .                               \qquad (2)
```
Each pair looks at at most two of the swaps. This is the elementary alternating trade, used here to move all negative charges to tight masks or to $D$.

For **every** $A$ within two swaps of $D$, replace $`-\delta_A`$ by an equivalent measure of total absolute weight at most $`70`$, with negatives only on $`\mathcal T`$ or $D$. Fix label ordering throughout.

1. For $D$ or a tight mask do nothing. For another all-filler set $F$, move one filler back toward $D$, obtaining $`F_1`$. Use two other fillers for separate exchanges to two markers. In (2) the other six masks are tight. Thus replacing $`-\delta_F`$ by $`-\delta_{F_1}`$ costs at most six more signed units there. At most two steps give total cost at most $`13`$.
2. A remaining mask with one literal and no marker has the form $`F_1`$ with $F$ all fillers. To get $F$ replace the literal by a missing filler of $D$. Take the other exchanges to two markers. Subtract (2) from $`-\delta_{F_1}`$. The only negative nontight charge left is $`-\delta_F`$. The three double exchanges are tight, the triple has positive sign. This costs at most $`6+13=19`$.
3. The only remaining case is two literals of distinct variables. Start at $D$, use the two given exchanges to the literals, and add an exchange to the opposite of the first. Add (2) to $`-\delta_{D_{12}}`$. The triple is tight. Only the three single exchanges can still need correction. Thus the total absolute cost is at most $`4+3\cdot19\le70`$.

The two-marker step and all-filler corrections work even when an exchange has introduced one of the extra fillers. All required fresh markers and filler positions exist for $`R\ge4`$.

## An affine signed law with reserve

Let $`U_j`$ be uniform on masks obtained by exchanging exactly $j$ elements of $D$ with labels outside it. Write $`L=|A\setminus D|`$ for uniform $A$, $`b=\mathbb E L=2R/3`$, $`c=\mathbb E\binom L2=\binom{2R}2\binom R2/\binom{3R}2`$. Then
```math
        \mathsf U\equiv(1-b+c)U_0+(b-2c)U_1+cU_2 .                  \qquad (3)
```
Indeed at fixed $j$ each pair probability is quadratic in $j$, by drawing independently within $D$ and outside it. The right side has the prescribed total, first and second factorial moments of $j$. This identity uses only pair readings.

Set $`\epsilon=H/R^{10}`$. Take the signed swap measure representing $`\Delta`$ in the injection. Subtract $`\epsilon`$ times the right side of (3), obtaining coefficients $`c_A`$ on the at most $`2R^4`$ masks within two swaps. Their absolute values are bounded by $`P=10R^2\epsilon`$ by the unsigned bound on the trades and (3). Apply the following replacement **to every position**, including the ones with zero coefficient. Keep $`(P+c_A)\delta_A`$ and pay $`-P\delta_A`$ by $P$ times the fixed negative-unit replacement. This rule is affine. Denote the result by $V$. Its negative positions are confined to $`\mathcal T`$ and $D$, and
```math
            \|V\|_1\le 2R^4\cdot72P\lt H/2
```
for all sufficiently large $R$. Set
```math
             Q=H\sum_{A\in\mathcal T}\delta_A+\epsilon\mathsf U+V .
```
It has the desired mass and pair readings by (2) and (3). Every position other than $D$ has at least its uniform reserve. The excess over that reserve on every tight mask exceeds $`H/2`$. The possible deficit at $D$ is smaller. In fact $D$ has negative weight since a designated zero of the original direct polynomial exists for every input, the uniform term contributes positively there, and only $D$ can have negative weight.

A pattern on fewer than $R$ labels that contains $D$ among its completions leaves an unnamed filler of $D$ and an unnamed marker. Exchange those two. This gives a tight mask with the very same presences and absences on that pattern. Its excess pays the entire possible deficit. All patterns therefore retain at least the uniform reserve. Since $`\epsilon/W=1/(R^{10}|\mathcal T|)\ge R^{-26}`$ for large $R$, this proves (1).

The normalized signed law can be written with polynomially many explicit rational terms and one uniform distribution. Formula (3), the shell sizes $`\binom Rj\binom{2R}j`$ and the fixed mass suffice for all divisions. The bit precision including uniform probabilities is $`O(w_R+\log R)`$ by the fixed number of common denominators and $`\binom{3R}R\le2^{3R}`$. The expressions and each requested pattern total are generated in polynomial bit work, counting the uniform completions by a single binomial coefficient. Listing every pattern still costs exponentially many positions.

In particular, order each full mask uniformly and sum the signed weights. Every prescribed ordered prefix of length $`l\lt R`$ has probability equal to its unordered inclusion mass divided by $`W R(R-1)\cdots(R-l+1)`$, hence is positive and dominates the same fraction of its uniform reference. These proper distributions are consistent by summation. The new assertion additionally handles **arbitrary mixtures of named presences and absences** in one pattern. The full-mask weights remain signed. This does not produce a valid list of positive full masks.

## Checks

Run `python3 -B cylinders.py`. The [exact replay](cylinders.py) uses $`R=4,5,6`$, $`H=R^{10}`$ and $`\epsilon=1`$, with a four-edge deficit of loss minus one or zero according to a designated literal. It checks all 1,765 negative-unit substitutions including pair equality, signs and absolute cost, then verifies the entire signed law on each example. It covers 358,293 proper patterns by checking every named set's one pattern matching $D$ and checking all other atom excesses globally. The numerical examples use the reduced scales and a single trade. The injected signed-grid statement is the general proof above. [Cylinders.lean](Cylinders.lean) verifies cancellation of a quadratic on three exchanges, scalar shell interpolation and the finite-sum reserve argument with an agreeing partner. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. Independent review and priority are open.
