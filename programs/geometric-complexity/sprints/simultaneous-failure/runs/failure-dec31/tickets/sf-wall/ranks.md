# Can simultaneous basis counts force the cubic lower bound?

**WALL · Structural obstruction, author proof.** The [unrestricted question](../../../../SPRINT.md) remains open. The [reviewed wall inequality](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-incidence/review.md) at `284975aebb9755f68ebe889f6e1a7004b269d9bd` could give the cubic lower bound if one edge had small total basis multiplicity. Here is a limitation on forcing such an edge by counting. The **same numerical row counts and ranks** on all actual sum faces pass the binomial tests below at subcubic scale whenever the negative cost is subcubic. This holds even charging separate bases for different chains ending at the same face and testing all ranks inside every interval. The test includes the scalar losses at record sizes.

The numbers need not come from any positive lift. In particular this is an obstruction to a lower-bound inference, with no upper bound on lift costs. The first missing information is whether the positive bases counted in different tests can use the same physical rows with their required incidences.

## 1. Which counts are tested?

Write $`C=C_n`$ for the correlation polytope on $`n\ge1`$ bits, $`D=n(n+1)/2`$ and $`R=C+Q`$ for any nonempty polytope $Q$ in that space. Fix an arbitrary real negative lift with $a$ physical inequalities. For each nonempty face $X$ of $R$ use its unique summand faces $`C_X,Q_X`$ and the set $`A(X)`$ of rows tight throughout the preimage of $`Q_X`$, omitting globally tight rows. Write $`\Phi_R(X,Y)`$ for the saturated flag count and $`N_R(X,Y)`$ for the number of nonempty strict chains, including singletons, inside $`[X,Y]`$. The [flag estimate](flags.md) at `956855956ba62438e8c567841a136bcb8dd5faf2` gives these definitions and the treatment of all ties. All logs here are binary.

For a function $f$ on faces write $`\Delta_Y f(X)=f(X)-f(Y)`$ when $`X\subseteq Y`$. In a **real** positive lift with $B$ physical inequalities, let $`t(X)`$ count rows tight throughout the preimage of $X$, again omitting globally tight rows. Let $`p(X)`$ be their rank on directions of the affine hull of the lift. Then $`p(R)=t(R)=0`$ and

```math
 \dim Y-\dim X\le\Delta_Y p(X)\le\Delta_Y t(X).
```

Indeed the directions of each lifted face are exactly the kernel of its tight rows on the lift directions, by local slack at a relative interior point. These directions map onto the face directions, so the drop upstairs dominates the drop downstairs. Inside the preimage of $Y$ the additional tight rows at $X$ have rank $`\Delta_Y p(X)`$.

There are at most $`\binom{\Delta_Y t(X)}{\Delta_Y p(X)}`$ index bases of those rows. Also, for fixed $`X\subseteq Y`$ and $j$,

```math
 \#\{Z:X\subseteq Z\subseteq Y,\ \Delta_Y p(Z)=j\}
 \le \binom{\Delta_Y t(X)}{j}.                                      \qquad (1)
```

In fact **all** the index bases for distinct such $Z$ are disjoint as lists of subsets. A basis determines the preimage of $Z$ inside the preimage of $Y$ by equality on its rows. Every other tight equality follows by linear dependence, with constants fixed by a point over $Z$. The whole preimage determines $Z$. Every basis here uses rows tight over $X$. Without a common lower endpoint, the right side becomes $`\binom{B-t(Y)}j`$. These facts permit free equations, repeated inequalities, affine outputs, arbitrary sharing and unbounded fibers.

### A stronger numerical test

Allow $`t,p`$ now to be integers subject to the stated drop inequalities and zero top values. Let $`m(X,Y)`$ be positive integers, multiplicative along nested intervals and one at equal endpoints. We impose both

```math
 N_R(X,Y)\le m(X,Y)\le\binom{\Delta_Y t(X)}{\Delta_Y p(X)}             \qquad (2)
```

and simultaneously for every $`X\subseteq Y`$ and $`j\ge0`$,

```math
 \boxed{\displaystyle
 \sum_{\substack{X\subseteq Z\subseteq Y\\[0pt]\Delta_Y p(Z)=j}}
      N_R(Z,Y)\,m(Z,Y)\le\binom{\Delta_Y t(X)}j.}                    \qquad (3)
```

Also require (3) with the lower endpoint omitted and $`B-t(Y)`$ in the binomial. Require $`B-t(X)\ge\dim X+1`$. Equation (3) reserves the full demand $`m(Z,Y)`$ separately for every chain of that interval, even chains omitting one or both ends. This covers the product of the demands for the successive steps of any such chain after adjoining the ends. This is deliberately more pressure than the distinct endpoint count (1). We do **not** assert a real lift has to pay this enhanced demand, or that passing it furnishes subsets of indices consistent across the tests.

**Claim.** All these scalar conditions hold simultaneously for some numbers with

```math
 B\le 9a+O(D\log(n+1)).
```

Moreover the endpoint losses can be taken to satisfy, for $`1\le h\le n`$,

```math
 t(X)+|A(X)|\le 10|A(X)|+O(hn\log^3(n+1))
 \quad\text{if }|\mathrm{vert}(C_X)|\ge2^{n-h}.                     \qquad (4)
```

They therefore leave room below cubic even when charged back to the same negative rows and compared with numerical record budgets, as detailed in Section 4.

## 2. Simultaneous chain counts for a fixed set of released rows

The difficulty with adding (1) to single-edge tests is that many starts $Z$ need different bases even when no two starts are comparable. We first control all their chain counts, using only the actual negative lift.

For a nonempty target face $G$ put

```math
 \begin{aligned}
 h(G)&=n-\lfloor\log|\mathrm{vert}(G)|\rfloor,\qquad
 \ell=\lceil\log(n+1)\rceil,\\[0pt]
 g(G)&=K\min\{D\ell,h(G)n\ell^3\},\\[0pt]
 W(F)&=\sum_{G\subseteq F}2^{-g(G)}\Phi_C(G,F).
 \end{aligned}
```

Here $F$ also denotes a nonempty target face. Take $K$ a sufficiently large absolute integer. Then $`1\le W(C)\le2`$. Indeed, $C$ contributes one. For each $`1\le h\le n`$ the [dense-face count](dense.md) at `a5371d666cdfcdf6e4cace8e818b730c90c6ab7b` bounds the log number of faces with $`h(G)=h`$ by $`O(\min\{D\ell,hn\ell^3\})`$. The same bound applies to $`\log\Phi_C(G,C)`$ by [the localized flag estimate, equation (3)](flags.md#2-localization-by-the-number-of-surviving-words) and the global volume bound. The minimum in $g$ is at least $h$, so the contribution of that group can be made at most $`2^{-h}`$.

For each fixed dimension $i$,

```math
 \sum_{\substack{G\subseteq F\\[0pt]\dim G=i}}W(G)\Phi_C(G,F)\le W(F).
```

Concatenation counts exactly the weighted flags starting at dimension at most $i$ when $`0\le i\le\dim F`$. Each visits a unique face at that dimension. In particular $W$ is nondecreasing. Put $`L(F)=\lceil\log(W(C)/W(F))\rceil`$. Then $`0\le L(F)\le 1+g(F)`$ and

```math
 \sum_{\substack{G\subseteq F\\[0pt]\dim G=i}}
    2^{L(F)-L(G)}\Phi_C(G,F)\le 2 .                                  \qquad (5)
```

Put $`l=\lceil\log(1+D)\rceil`$ and define nonnegative integers on the sum faces by

```math
 \begin{aligned}
 U(X)&=L(C_X)+(l+5)(D-\dim X)+(l+2)(D-\dim C_X),\\[0pt]
 S(X)&=2|A(X)|+U(X).
 \end{aligned}
```

Both decrease strictly along strict inclusions and vanish at $R$. Globally $`U(X)=O(D\ell)`$. At the starts of (4), $`U(X)=O(hn\ell^3)`$ by the bound on $L$, the codimension estimate $`D-\dim C_X\le6hn`$ in the flag note and $`\dim X\ge\dim C_X`$.

For each fixed $Y$ and fixed negative index set $J$ we have

```math
 \boxed{\displaystyle
 \sum_{\substack{Z\subsetneq Y\\[0pt]A(Z)\setminus A(Y)=J}}
      2^{-\Delta_Y S(Z)}N_R(Z,Y)\le 1 .}                              \qquad (6)
```

To see this, put $`k=\dim Y-\dim Z\ge1`$, $`d=\dim C_Y-\dim C_Z\ge0`$, $`s=|J|`$ and let $`c\le s`$ be the rank of the released negative rows inside the preimage of $`Q_Y`$. By [the flag bound, equation (1)](flags.md#1-the-incidence-bound),

```math
 N_R(Z,Y)\le 2^{2k}\binom{s}{c}(c+1)^k(k+1)^d\Phi_C(C_Z,C_Y).
```

Use $`\binom{s}{c}\le2^s`$ and $`(c+1)^k\le 2^s(k+1)^k`$. For the second inequality the only case needing a bound is $`c\gt k`$, when $`(c+1)/(k+1)\le c/k\le2^{c/k}`$. The individual term on the left of (6) is therefore at most

```math
 2^{-3k-2d}\,2^{L(C_Y)-L(C_Z)}\Phi_C(C_Z,C_Y).
```

Here $`A(Z)=A(Y)\cup J`$ determines the entire preimage of $`Q_Z`$ by the tight row equalities. Thus $`Q_Z`$ is fixed. Distinct $Z$ in this sum must have distinct $`C_Z`$, since $`Z=C_Z+Q_Z`$. For each $`k,d`$ apply (5) with $`F=C_Y`$ at dimension $`\dim C_Y-d`$. Summing gives at most $`2\sum_{k\ge1}2^{-3k}\sum_{d\ge0}2^{-2d}=8/21`$. This proves (6) including negative ties of arbitrary multiplicity. Equality of the two endpoints is handled separately.

## 3. Count ranks and nested demands

Use just the following numbers for every test at once, with $`S_*=\max_X S(X)`$,

```math
 \begin{aligned}
 t(X)&=|A(X)|+4S(X),& p(X)&=|A(X)|+S(X),\\[0pt]
 m(X,Y)&=2^{\Delta_Y S(X)},& B_0&=a+4S_*+2D+1 .
 \end{aligned}
```

The drops satisfy the conditions of Section 1. The demands multiply by telescoping. For strict intervals use the individual term of (6) to get $`N_R(X,Y)\le m(X,Y)`$. At equal endpoints both counts are one. Any $`B\ge B_0`$ leaves at least $`2D+1`$ rows above every $`t(X)`$. Taking $`B=B_0`$ proves the asserted size bound, since $`S_*\le2a+O(D\ell)`$. The local estimate for $U$ gives (4).

For the interval in (3) define $`M=A(X)\setminus A(Y)`$ and $`r=4\Delta_Y S(X)`$. With no lower endpoint use $M$ equal to all negative indices outside $`A(Y)`$ and $`r=B-t(Y)-|M|`$. In either case the binomial on the right is $`\binom{|M|+r}j`$. Each contributing $Z$ has

```math
 J=A(Z)\setminus A(Y)\subseteq M,\quad
 q=\Delta_Y S(Z),\quad |J|+q=j,\quad 4q\le r.
```

For each fixed $`J,q`$, (6) gives a total chain count at most $`2^q`$ for these $Z$. For $`q=0`$ only $Y$ can occur, giving the same bound. The total demand including the factor $`m(Z,Y)`$ is therefore at most $`4^q\le\binom{r}q`$, by choosing one element from each of $q$ disjoint blocks of four. Summing over sets and ranks gives at most

```math
 \sum_{s+q=j}\binom{|M|}s\binom{r}q=\binom{|M|+r}j .
```

This proves (3). Its term $`Z=X`$ at $`j=\Delta_Y p(X)`$ also gives the remaining inequality in (2). In particular, allowing different ranks on all starts and summing counts over arbitrary subsets of each rank cannot exceed this numerical budget.

### Edges chosen after the lifts

For a fixed target edge $e$, the reviewed inequality counts faces of a prescribed dimension through $e$, paying a binomial in the positive row count per active basis at each actual winning edge $f$ of $R$. The full price wall allows every projected negative winner. The following check shows why even the simultaneous tests above permit enough numerical multiplicity for every choice of $e$.

Consider a chain of target faces containing $e$. Adjoin $C$ and $e$ if needed. Starting at $R$, expose each next smaller target face inside the current target summand. Use the same price on the current sum face. This gives a strictly descending chain of sum faces with the prescribed target labels, regardless of the size of the negative ties. At the end the target summand is $e$. If necessary, refine within this last sum face by a price constant on $e$ and generic on the projection of its negative summand modulo the edge direction. This selects a projected vertex, with a whole fiber parallel to the edge or a point. The resulting sum face is an edge $f$ with $`C_f=e`$, hence is one of the actual winners. A face of a face is a face and summand labels are intrinsic.

Keep one sum face for each label in the original chain, omitting the added labels and using $f$ if the label $e$ was present. The summand labels recover the original chain, so

```math
 N_C(e,C)\le\sum_{f:C_f=e} N_R(f,R)\le\sum_{f:C_f=e}m(f,R),
```

where $f$ runs over edges. Moreover, for **every** such $f$ the demand $`m(f,R)`$ is at least $`2^{(l+5)(D-1)}`$ by its dimension alone. Thus even seeing all the scalar counts first cannot yield an edge with total allowed multiplicity $`2^{O(D)}`$. In the reviewed inequality the further binomial at the prescribed rank is at least one. Also, a sequence of face restrictions and affine images pulls chains injectively back to original intervals by [whole inverse images](flags.md#projected-walls). The same reasoning applies within a restricted sum and after projection, using the corresponding exposed summand images and then pulling back. Repeated tests of one original chain in different images do not give distinct original bases for free.

This comparison applies afresh to arbitrary separate lifts, including replacements on either side and the padded bodies $`(Q+R,2R)`$. There is no assumption of simplicity, common factors or a bound on the number of winners. It says nothing about how few actual bases might suffice to cover the relevant price cones.

## 4. Exact minima and the numerical gap

Let $`V(n)`$ denote the least total **separate** cost in the brief. The [shared launch observation](../../reports/2026-12-31-063034-startup.md) at `0d59c9391e62a2940e636c7e09af15873fcf95e4` is used here. At an attaining pair, if a common restriction at $X$ projects its target onto a translate of $`C_{n-h}`$, $`1\le h\lt n`$, the real tight row loss on both sides is at most $`V(n)-V(n-h)`$. The record condition gives $`V(n)-V(n-h)\le 3hV(n)/n`$. This uses exact total minimality. In particular the negative loss alone satisfies that cap. The target has at least $`2^{n-h}`$ vertices before projection. Thus the scale in (4) is $`o(hn^2)`$ uniformly on the hypothetical subcubic record sequence. A constant multiple of the cap is **not** necessarily the cap itself.

To test the exact numerical inequalities, distinguish a sequence of scalar budgets from true minima. Let $v$ be any nonnegative integer sequence. At the tested sizes retain any actual negative lifts with $`a\le v(n)`$ and
$`|A(X)|\le v(n)-v(n-h)`$ at every such restriction. No positive lift is assumed in this test. Set

```math
 \widehat v(n)=10v(n)+\lceil K' n^2\log^3(n+1)\rceil,\qquad
 B=\widehat v(n)-a ,
```

with $`K'`$ an absolute constant large enough that $`B\ge B_0`$. By (4),

```math
 t(X)+|A(X)|\le \widehat v(n)-\widehat v(n-h).
```

Indeed the difference of the two overheads is at least $`K'hn\log^3(n+1)-1`$. Thus one common scalar sequence pays the total budget and the exact difference tests for **all** these restrictions. The overhead divided by $`n^3`$ tends to zero and decreases eventually. Before rounding, its derivative is asymptotic to $`-K'\log^3(n+1)/n^2`$, so rounding errors of size at most $`1/n^3`$ preserve eventual decrease. All sufficiently large record sizes of $`v(n)/n^3`$ tending to zero remain records for $`\widehat v(n)/n^3`$, including comparison to the fixed finite initial segment. The same launch slope bound therefore holds for this numerical sequence.

For an unconditional test of the scalar inference alone, the point negative body, no active negative indices, and $`v(n)=D`$ meet the input assumptions at every size. The actual face poset being counted is then the correlation face poset itself. Equations (1)–(4) and the exact numerical record inequalities admit a sequence with total $`O(n^2\log^3(n+1))`$ on these data. **This does not assert $`\widehat v=V`$ or exhibit a positive lift.** It refutes a deduction of cubic growth from those counts and numerical record inequalities alone. The comparison for arbitrary negative data above is important when the point case can already be excluded by other geometry.

The [padding challenge](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8` rules out transferring the launch cap to arbitrary comparable-cost pairs. At the separate-lift minimum of [the normalization argument, Sections 1–3](../sf-normalize/normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1` the exact launch cap would still apply. The opposite signed support changes there are additional unreviewed constraints, absent from this scalar test. The joint-factor minimum may differ and does not supply those same exact budget losses.

### What would reopen the wall argument?

A real positive lift must use one indexed family of tight sets $`I(X)`$ with $`X\subseteq Y`$ **if and only if** $`I(Y)\subseteq I(X)`$, by recovery of preimages. A subset serving as a basis also has a specific span and cone of nonnegative combinations. Counts (1)–(3) forget these compatibility and coverage conditions. A sufficient reopening test is to force, for one edge chosen after both lifts of a hypothetical subcubic pair, at most $`2^{O(D)}`$ cones in total whose union equals its closed price wall, each described there by at most the positive row budget in homogeneous inequalities. The [reviewed rank argument, Sections 2–3](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-incidence/review.md) would then give $`\Omega(D^{3/2})`$ positive rows. The obstruction here leaves that geometric question open.

## Comparison, checks and limits

[Kaibel and Walter, Section 3, p. 7](https://arxiv.org/pdf/1311.3470#page=7) give the order embedding by whole inverse images. [Agnarsson, Definition 2.1 and Proposition 2.2](https://arxiv.org/pdf/1006.5928#page=3) use flag polynomials and the product identity. [Deza and Pournin, v1, Lemmas 3.7–3.8](https://arxiv.org/pdf/1806.07643v1#page=9) study vertex classes and adjacency in a Minkowski sum. The complete edges and one-rank positive argument here come from the cited local review. The [negative flag bound](flags.md) uses one negative basis along a chain on an actual sum interval. Its axis squares are instances of strong shattering in the sense of [Moran and Rashtchian, Definition 1.3](https://arxiv.org/pdf/1511.08245#page=3). The [large-fiber comparison](dense.md#comparison-and-scope) explains the sumset and box counts. The new use of these estimates here is the simultaneous summation (6) and consequent (3) with rank and record budgets.

I searched local program evidence, history and semantic paper matches for normal cones, active bases, flags, projection, shattering, large binary faces, quadratic concentration and sumsets. I compared primary texts with the offline academic graph, including both citation directions under preprint and publication identifiers where located. The sources included S2AG CS from 2026-11-10 with citing years from 2020, arXiv 316 with the metadata window through 2026-12-29 and the July 2026 Crossref selection with partial updates. Published identifiers checked include [Kaibel–Walter](https://doi.org/10.1007/s10107-015-0885-2), [Deza–Pournin](https://doi.org/10.4153/S0008439518000668), [Moran–Rashtchian](https://doi.org/10.4230/LIPIcs.MFCS.2016.70), [Agnarsson](https://doi.org/10.1007/s00026-013-0189-2), [Fleiner–Kaibel–Rote](https://doi.org/10.1006/eujc.1999.0326) and [Kwan–Sauermann](https://doi.org/10.1112/S0010437X25102789). Many reference lists were absent, some journal records unresolved locally and semantic coverage incomplete. I used the indicated preprints or report for locators and did not verify edition equivalence. The sumset comparison uses the cited 2026 preprint. Priority remains open.

[Ranks.lean](Ranks.lean) proves the block binomial estimate and (3) from the integer per-set bound derived from (6), including the summation over all negative index sets. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for both statements. The [earlier Lean coverage](flags.md#checks-and-comparison) is separate. The dense-face argument, geometric reductions, (5)–(6), estimates and interpretation at records remain hand proofs.

[ranks.py](ranks.py) uses the complete nonempty face poset of $`C_3`$. The eight displayed points have a unique affine dependence up to scale, the alternating parity sum, since their affine dimension is six. A proper face must omit a word of each parity. Conversely one can assign positive deficits to the omitted words with equal total on either parity, zero elsewhere. These values are affine on the display by the unique dependence. Thus every such nonempty subset is a simplex face. The script checks all 225 faces, 1,350 oriented splits including disjointness of the shifted integer lists and 4,225 intervals. It uses the small exponent $`g(G)=16h(G)`$ after directly checking the mass normalization. Three monotone patterns of omitted word indices, including the empty pattern, test (6) and (3) in 50,352 nonempty rank groups with and without a common lower endpoint. Those patterns are finite arithmetic tests with no realizability assumption. The check is exact and gives no asymptotic or independent validation.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-wall
python3 -B "$t/ranks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Ranks.lean")
node graph/github_math.cjs "$t/dense.md" "$t/ranks.md"
```
