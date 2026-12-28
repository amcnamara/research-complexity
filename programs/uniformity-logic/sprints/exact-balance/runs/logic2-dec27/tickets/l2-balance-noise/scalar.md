# The designated vote square with deletion error

Use the [same ordered model and level](fixed.md) without prescribed winners beyond the isolate. Define the designated score on the supplied tables $q$,

```math
 Q_0=n^2-4n\sum_i q_i(B_i=1)
       +4\sum_{i,j}q_{\{i,j\}}(B_i=B_j=1).
```

Here $`q_i`$ is the singleton law and the diagonal also uses that law. Assume only an **upper** bound on $`Q_0`$. Inconsistent tables need not make a formal square nonnegative.

At $k=n$ use the full designated law directly. Every atom has a joint graph extension realizing its ballots. Rejection gives squared deficit at least four on each graph by integrality and even order. Project to any singleton or pair by at most $`n-1`$ prescribed deletions. TV contracts under each subsequent projection, so the projected full law differs by at most $`(n-1)\epsilon`$ from the corresponding table. Thus

```math
 Q_0\ge4-8n^3\epsilon
```

on rejection, impossible when $`\epsilon,Q_0\le2^{-n^{40}}`$. No estimate at a smaller level was needed here.

## Lift the score

In the large-size proof use the [partial laws](lift.md) and [incidences (1)](fixed.md#count-before-weighting). Assign vote zero on erasure. Write $L$ for termwise integration in the lift and $`[T]_E`$ for the integral with $E$ retained. Throughout the strip use absolute errors $`O_*(\alpha)`$, independent of the retained mass $b$. Put

```math
 \Delta=D-1,\quad Q_D=L[\Delta^2],\quad P_D=L[D(D-1)],\quad g_D=L[\Delta].
```

By (1) of the lift, $`|L[(n-2B)^2]-Q_0|\le8n^2\alpha`$. Apply the last incidence under each unary term of $`\Delta+n-2B`$ and the constant. The difference of the two squares is their product with $`\Delta-(n-2B)`$, so

```math
 Q_D\simeq Q_0,\qquad P_D=Q_D+g_D\ge0 . \qquad (1)
```

The nonnegativity is exact. Index every unit of $D$ separately, with two copies of each failure. Products of distinct labelled units are nonnegative joint masses and repeated indicators are idempotent. The target is

```math
 \tfrac12 g_D\le Q_D+O_*(\alpha). \qquad (2)
```

We use [the good-source calculation](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#charge-failed-steps-explicitly) and [CHECK's three functions](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/potential.md#three-fixed-functions) with explicit absolute losses. This avoids any assumption of a relative bound on a rare ordered observation.

## Partial steps and the row experiment

A test for goodness inspects the eligible tail of a checked root. Success somewhere makes it good. A checked root with a **fully tested** tail and no success is bad. Let $H$ count bad roots. A missing answer gives neither classification. Similarly, missing-step, broken-strip, start, end and inverse-failure indicators below require a complete execution of their defining tests. At an erasure return zero for that test. For counting equalities insert the readings for both sides in a joint comparison and pay the mass of an erasure on either side. For the initial adaptive experiment make a separate stopped leaf. These conventions prevent a missing answer from supplying evidence of an actual defect.

The following estimates all allow one additional multiplier test at a time. For each definite list of readings all inserted comparisons project exactly. A needed live centre, including a new cross-comparison endpoint or a tail in an inverse test, costs at most $`\alpha`$ per union on failure to be active. Multiply by the fixed coefficient and sum over the labels, as in [the accounting](history.md#costs). This gives the following details of the [partial-step count](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/potential.md#partial-steps-and-their-charges).

* From each good source both forward steps have checked targets with reciprocal ports, even at a bad target. For each direction insert the target starting from the source, then the reverse candidate from each checked target and test its source. Erasures are the only extra omissions. Thus missing good incoming counts satisfy $`[N_v]_E\simeq[N_h]_E\simeq[H]_E`$. Goodness is required only at the source of a used edge.
* For a retained root $a$ let $T$ count first-column roots tied to it, $`H_f`$ bad first-column roots strictly before it and $`N_g`$ missing vertical targets with first-column flag weakly before it outside the first row. On good sources subtract the strict source prefix from the weak target prefix excluding the first row, both weighted by the first-column flag. Immediacy and wrap give equality. Restoring omitted terms yields $`[T]_E\simeq[A-H_f+N_g]_E`$. The unweighted tied mass is at most $`[W_Y+H]_E+O_*(\alpha)`$. Restricting either move to good sources with good targets omits at most $`2[H]_E+O_*(\alpha)`$ mass at either end by the inverse count. The two sign identities compare each flag total with the same zero-sign mass to within $`4[H]_E+O_*(\alpha)`$, since at most two bits occur per omitted endpoint and both omitted sums are nonnegative. Thus $`[W_Y]_E\le[W_X+8H]_E+O_*(\alpha)`$.
* A bad root has at least $`c-1\ge2`$ failed positions. Counting by owner as in the slot test, with the whole tail added, gives $`[A+H]_E\le[D]_E+O_*(\alpha)`$. A fully witnessed bad root gives two actual defect units on its leaf.

Set $`l=2\lceil\log_2(2^{15}n)\rceil`$ and require $`n-1\ge3(2c((2l)^2+9(2l))+1)`$. Follow [the trial paths](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#choose-the-row). Start with name two. If uncovered, test a neighbour and if covered there, its owner and tail. An uncovered neighbour or a bad owner witnesses two units, and a good owner contradicts the edge to the uncovered name. Otherwise begin at the owner of name two. Check goodness at visited roots. Try $l$ forward vertical steps before wrap, then if needed $l$ backward from the original owner stopping at the first row. Stop at a bad root or at an erasure.

1. For erasure leaves the whole contribution to (2) costs $`O_*(\alpha)`$ by summing their masses times the sum of absolute coefficients in the linear and quadratic tests. Every extension of that leaf, including its signed multipliers, uses the same erasure event.
2. With two known units, write $`D=2+D'`$ by deleting just those copies on this reading. The remaining unary indicators and all their joint products are nonnegative in expectation. Expanding $`(1+D')^2`$ proves (2) on that leaf.
3. If neither direction gives a full strip, the complete ordered list has $`r\le2l`$ classes, from the first to a wrapping source. Any further live root must tie one of them. Applying the tied bounds at each class gives $`[W_X]_E\le r[A+H]_E+O_*(\alpha)`$ and $`[M]_E\le(r^2+9r)[D]_E+O_*(\alpha)`$. The unsigned incidence and the size inequality give $`3b\le[D]_E+O_*(\alpha)`$. This holds also with each unary term of $D$ retained. Sum those inequalities to get $`3[D]_E\le[D^2]_E+O_*(\alpha)`$, which proves (2) here.
4. The remaining case retains the ascending strip of good roots through height $l$. Call its bottom $a$. We next prove (2) on this leaf.

## Long leaf and missing incoming edges

On the row of $a$, a strip is intact if all its roots through height $l$ are good. Until a first bad root the steps exist, and the reached root at each height ties the corresponding retained root by the ordered successor tests. Keep horizontal edges between intact strips avoiding a first-column target. Write $S$ for starts without such incoming edges and use the analogous ends. Suppress brackets in identities below, which hold in unnormalized mass with any indicated multiplier retained.

Split starts into intact first-column roots and two possibilities at other targets. Let $`B_0`$ count the latter targets with no good incoming horizontal step. Let $`B_1`$ count those with a good horizontal predecessor whose strip breaks. Write $`I_X`$ for nonintact first-column roots tied to $a$. Then $`S\simeq T-I_X+B_0+B_1`$. Here an incomplete test, including a missing predecessor answer, is paid as an erasure instead of being classified by negation.

For $`B_1`$ follow the predecessor strip to its first bad root. That root ties exactly one retained height, strictly positive. Reverse that many vertical steps using good incoming sources, take the horizontal edge, and test the recovered target and first failure. The [mutual inverse](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#count-starts-even-at-a-broken-strip) works on the union with all answers active. Summing these pairs in either order costs only the dropped erasure terms. In particular $`H-B_1`$ equals the mass of **completed** bad-root tests failing this inverse up to absolute error. A failure to tie a positive height counts as such a completed failure. This is why the coefficient of $H$ is one in this difference.

Use the following nonnegative expansion $J_0$, giving its terms by their counts up to absolute errors.

```math
 \begin{aligned}
 D-S&\simeq J_0,\\[0pt]
 J_0&\simeq U+(2F-3H)+H_f+(N_v-N_g)+I_X+(N_h-B_0)+(H-B_1). \qquad (3)
 \end{aligned}
```

For the first bracket on the right count twice the failures at each fully read owner, less three if bad. This is nonnegative, since a bad owner pays at least four. The slot sums agree with these tests up to erasure errors by the same incidence argument. For the missing-target differences use completed tests of the set differences. For the last use the completed inverse failures above. This defines $`J_0`$ by actual nonnegative terms on partial readings. Substituting the weak cut for $T$, the start partition and both missing-step counts proves (3). Every comparison still holds against another fixed term, since the relevant endpoints and their comparisons are inserted before reindexing. We do not need to multiply approximate numerical equalities.

## Three functions with absolute errors

Use the [carry intervals](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#coverage-on-a-large-circle) of the word of the retained strip. The modulus $m$ is the larger of the two products of multipliers, so $`2^{15}n\le2^{l/2}\le m\le3^l`$. On kept joins the word is preserved and the beginning of the next interval is exactly the residue after the current interval. This follows from the carry equations on the two strips with commuting diamonds at each height. The earlier proof applies to every such joint live reading because the strips were tested for goodness. Omitted diamonds are charged by inserting their readings. Write $`p_*`$ for the retained beginning.

For an interval of this word starting at $v$ with length $`d_0\in\{1,\ldots,6\}`$ put

```math
 x=\frac{3((p_*-v)\bmod m)}m,\quad h_0=\frac{3d_0}m,\quad
 I={\bf1}_{x\lt h_0},\quad y=x-h_0+3I.
```

Thus $y$ is the scaled backward distance to the residue just after the interval. At equality $`x=h_0`$ there is no hit. For $`i=0,1,2`$ put $`f_i(x)=\min(1,\max(0,x-i))`$ and let $`Z_i`$ sum $`f_i(x)-f_i(y)+I`$ over these intervals. Each summand is between zero and $`18/m`$ by monotonicity and slope one on the two pieces at a wrap, using $`f_i(3)-f_i(0)=1`$. In particular for any further term $E$,

```math
 0\le [Z_i]_E\le (18n/m)p(E). \qquad (4)
```

There are at most $n$ candidate roots, each tested by a path with erasure contributing zero. Thus (4) has **no additive loss**. It uses exact projection on the enlarged alphabet and holds also at zero mass.

Define $`R_i`$ as the sum of $`J_0`$, starts of other words, additional hits at $`p_*`$ of this word excluding the retained interval, and on this word the weights $`f_i(x)`$ on starts and $`1-f_i(y)`$ on ends. All terms are nonnegative. Each kept edge cancels a beginning against the previous endpoint and pairs one nonstart with one nonend. Expand over both endpoints, checking their two strips. Omitted terms project to missing answers on these tests. Thus starts and ends of this word agree in mass up to error. Summing the residual formula and using (3) gives

```math
 \Delta\simeq R_i-Z_i\qquad(i=0,1,2). \qquad (5)
```

The retained interval contributes exactly one hit on the retained leaf. In (5) allow multiplication by one unary term, one weighted residual term, or one indicator of any $`R_i`$, recomputing the identity on the joint readings.

For clarity keep the leaf implicit in all integrals below. Write $`R_1=\sum_a w_a E_a`$ with indicators split by the observed residues and constant nonnegative weights, expanding any integer multiplicities. For $`w_a\gt0`$ choose $`i(a)=0`$ on common terms and starts, and $`i(a)=2`$ on ends. The same indicator then occurs with coefficient one in $`R_{i(a)}`$. A positive middle start weight implies $`x\gt1`$ and a positive middle end weight implies $`y\lt2`$. Thus by the [diagonal test](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/potential.md#testing-the-diagonal) and (4),

```math
 \begin{aligned}
 [E_a R_{i(a)}]&\ge [E_a],\\[0pt]
 [E_a(Z_1+Z_{i(a)})]&\le(36n/m)[E_a]\le [E_a]/2,\\[0pt]
 [E_a(\Delta-Z_1)]&\ge [E_a]/2-O_*(\alpha).
 \end{aligned}
```

A repeated indicator uses the identical names and paths. The last line uses (5) on that reading. Applying the middle identity in (5) against $`\Delta`$ and against $`Z_1`$ separately, then summing the weighted last inequalities, gives

```math
 [\Delta^2]\simeq\sum_a w_a[E_a(\Delta-Z_1)]+[Z_1^2]
 \ \ge\ \tfrac12[R_1]-O_*(\alpha)
 \ \ge\ \tfrac12[\Delta]-O_*(\alpha).
```

Only the square of a sum of nonnegative terms was used as nonnegative. The two residual tests in a product use their joint law, including all comparisons.

## Return to the supplied tables

The [strip allowance](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#budget-and-quantifiers) of $`10^5(c+2)(l+2)`$ suffices. A path including all tail tests takes at most $`(2l+3)(c+1)`$ names. Allow two initial trials and twenty further paths per charge or interval test, also for the reverse direction. One multiplier and both orders of reindexing fit even with ten such copies. Erasures add no names. All terms, including possible paths, cuts, residues and first erasures, have the bounded labels in [the cost estimate](history.md#costs). The displayed substitutions only sum errors or multiply them by fixed bounded coefficients. Summing over the initial adaptive experiment against each pair of unary terms recovers its integral exactly by partial restriction. This proves (2).

In particular (1) and (2) give

```math
 \begin{aligned}
 0\le P_D&\le3\max(Q_0,0)+O_*(\alpha),\\[0pt]
 |g_D|&\le2\max(Q_0,0)+O_*(\alpha),\qquad
 Q_0\ge-O_*(\alpha).
 \end{aligned}
```

In detail if the errors in (2) and the score comparison are bounded by $a$ and $b$ respectively, then $`P_D\le3(Q_0+b)+2a`$ and $`Q_0\ge-2a/3-b`$. This avoids assuming a lower bound on the supplied score.

Now take $`e=\max(Q_0,0)+\alpha`$. Distinct defect pairs have total mass $`P_D=O_*(e)`$. They include both orders of the two units on a failed ballot, and all pairs of distinct corners. The uncovered-neighbour test of [the prescribed case](fixed.md#count-before-weighting) gives $`L[U]\simeq0`$ at scale $e$, using the paid failures and pairs. Hence $`L[A]\simeq1`$ by the estimate on $`g_D`$. All three [inputs to the computation](fixed.md#interface-to-the-computation) follow. The shared history estimate now proves the result for the scalar test as well.

[Square.lean](Square.lean) checks the signed charge algebra, the diagonal and its weighted summation with absolute errors, the short-order inequality and the final conversion. The graph, budget and partial-observation arguments are by hand.
