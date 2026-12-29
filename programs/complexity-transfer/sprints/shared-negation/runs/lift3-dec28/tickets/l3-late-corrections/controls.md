# The remaining promise after many shared local corrections

**GUARD · reuse · candidate.** Even augmenting the reviewed pair with polynomially many arbitrary increasing tests on as many as $`\eta P/\ell^2`$ raw ports each leaves a complete sparse span problem. The combining network may use **every raw port** and share all of its AND and OR gates. The proof produces one placement surviving both outputs at once and every setting of the data and padding. It also strengthens [the test for reusing altered inputs](reread.md) at `a2dbdf3822f09ff194223e714831f829ca919262`. A new control at the end solves that earlier test's entire matrix with unrestricted access to the original inputs.

## Claim and order of choice

Keep the [fixed graph, first-core charge, both full closures, gate convention and reviewed pair](receiver.md#comparison-and-goal) of [the brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Use $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and the remaining set $`Z=\{F_-=0,F_+=1\}`$. Retain the [three lower premises and physical core placement](reread.md#objects-and-price) and [the sparse embedding](reread.md#one-simultaneous-residual-cube) with the same review boundary. All answers are exact. No auxiliary observations, certificates or randomness are inputs to the decision.

Fix an exponent $`a_*\ge8`$ and $`0\lt\epsilon\lt1/4`$. There are constants $`\eta,c\gt0`$ such that at all sufficiently large orders the following holds.

* Give a positive circuit at most $`P^{a_*}`$ binary gates and all raw ports. Additionally offer it at most $`P^{a_*}`$ arbitrary increasing Boolean functions, each supported on at most $`\eta P/\ell^2`$ raw ports. The functions can overlap. Their interior costs are waived for this obstruction. Their list and all wiring can depend on the host. A bound on the **raw support** matters, even for gates receiving computed values.
* Let its two outputs be $H,J$. Require $`H=0`$ on $`V\cap Z`$ and $`J=1`$ on $`U\cap Z`$. It can accept via $H$ or reject via failure of $J$. There can be any fixed polynomial number of intermediate one-sided tests within these budgets. Combining acceptances by OR and continuing tests by AND just requires those additional gates. Either original reviewed answer may be available too if its known value on $Z$ is substituted there.
* For **every** binary span instance on $n$ permissions with $h$ matrix ones, $`n+h\le cP/\ell^2`$, there is a wire placement with distinct physical data ports and linearly many adjustable padding ports. For every data and padding assignment it lands in
```math
 Z'=Z\cap\{H=0,\ J=1\}. \qquad (18)
```
On success the image is in $U$, on failure it is in $V$. Its weight is a fixed baseline plus the number of enabled data and padding ports. The baseline is below $`v+\epsilon P`$ by a linear margin, and filling the padding raises it above $`P-\epsilon P`$ by a linear margin. The placement can depend on the two outputs. It is fixed **before** the permissions, their weights, the interval and any subsequent correction calls.

These hypotheses concern the Boolean functions realized, even if signed circuits using a common selector implement them. They allow arbitrary raw-dependent positive processing outside the local computations. They do not allow arbitrary dependence on a range index when it changes the **function** away from this form.

## Protecting the data by repeated control columns

Use an independent target bit $z$, control spaces with unit targets $`b_L,b_R`$ and the data space with target $`b_X`$. The control tasks are the hard logarithmic direct spans of [the earlier construction](reread.md#one-simultaneous-residual-cube). Include the following two permanently enabled columns in addition to the original control and data columns in their own spaces.

```math
 z+b_R,\qquad z+b_L+b_X .
```

Exactly one has coefficient one in any representation of $z$. The predicate is therefore

```math
 R_0\lor(L_0\land X) . \qquad (19)
```

Here $`R_0,L_0`$ are the control answers and $X$ is the data answer. The target of a nonconstant data instance lives on at most $h$ nonzero rows. For a constant answer one may replace the data matrix by zero columns with a zero or nonzero target, respectively for true or false, preserving its $n$ independent ports.

Choose the right control with monotone price above $`P^{a_*+5}`$. If its permission count is at most $`C_R\ell`$, choose the left control with monotone price above $`P^{a_*+C_R+6}`$. As before, increasing the fixed logarithmic piece coefficients suffices. Control columns have bounded weight and the two systems together have $`O(\ell)`$ independent permissions.

For each original control column make

```math
 D=\lfloor\kappa P/\ell^3\rfloor
```

identical copies with **distinct** permissions. The copies collectively act by OR on availability of that column. Choose $`\kappa`$ and $c$ small, after the control degrees are fixed, so that the number of columns plus nonzero entries remains within the sparse placement allowance. The data columns themselves are not duplicated.

Use the [physical installation](reread.md#one-simultaneous-residual-cube) with exterior padding. Each copy has a single distinct port, independent of all data and padding. For clarity about the margins, use the connected core placement with used vertex count $`z_0`$ a sufficiently small fixed fraction of $v$. At minimum padding all variable inputs off have weight at most $`v+15z_0`$. At maximum padding the exterior alone has $`16(v-z_0)`$ ports. Adjust the fraction so $`16z_0\lt\epsilon P/2`$. The variable control ports already lie in the used part. Thus even after fixing controls either way, the claimed margins hold. Under the optional [shared parity placement](../../reports/2026-12-29-011629-shared-parity.md#weights-size-and-applications) at `618e30dba95f7821e2d2a1b4a6e68f1fcbaa7f43` one can instead retain its consistency property with a padding margin around any **one** chosen interior interval start. That version need not give the two simultaneous full-span padding margins above.

### Choose one copy of each control

Choose independently and uniformly one representative per original control column. Leave those permissions live and pin all other copies off. Write $`l=\lceil\ell\rceil`$. For any one of the additional functions of support size $s$, the probability it sees at least $l$ live control ports is at most

```math
 \binom sl D^{-l}\le (es/(lD))^l .
```

A choice of $l$ named ports involving two representatives from one group has probability zero. For distinct groups it has probability $`D^{-l}`$. This proof does not need independent events for different supports. Since $`s\le\eta P/\ell^2`$, the last base is at most $`2e\eta/\kappa`$ eventually. Choose it below $`2^{-a_*-2}`$. A union bound gives one choice for **all** tested functions, before fixing any data, controls or padding. This existence argument uses no random gates.

When data and padding are fixed, each helper is now an increasing function on at most $l$ bits. Use the OR of its minimal accepting terms with positive inputs at cost at most $`(l+1)2^l`$. This includes both constant cases with free constants. Thus on every such restriction both outputs can be evaluated by a monotone DAG of size at most $`P^{a_*+3}`$ eventually. This price includes the untouched raw combining gates. No evaluation on free data at that reduced monotone cost has been assumed.

### Fix controls once

At full data and maximum padding OR the accepting output over all failing right words. It rejects every failing left word by (19) and the guarantee for $H$. Its physical gate price is at most $`2^{C_R\ell}(P^{a_*+3}+1)`$, below the left hardness. Keep a successful left word it misses. At empty data and minimum padding the continuing output must accept every successful right word. By right hardness keep a failing right word it accepts. These two choices are compatible because the first miss was simultaneous over all failing right words.

The two outputs are increasing in **all** data and padding. Therefore throughout the remaining cube $H$ never passes and $J$ always does. Equation (19) equals $X$ there. Every word of this cube was already in $Z$ by placement. This proves (18). The direct sparse reverse comparison puts no correctness requirement on images outside the embedded task. The two one-sided requirements used here are checked on actual positive and negative host inputs throughout the argument.

## Consequences

**No complete decision by such corrections.** Both required signs remain, even if only one actual interior weight is kept. Use one data bit controlling a target column, compensating its change with a padding port. Thus a semantic decision of this form is impossible even at any higher fixed polynomial degree. This excludes, for example, assembling a polynomial collection of new local tests with arbitrary monotone raw circuitry under a common selector if the selector merely implements those fixed increasing functions. Repeating this with positive combinations and a polynomial total list still falls under (18). An arbitrary monotone decision designed only for a single interval need not obey the global one-sided promises used to prove (18).

**The call lower bound after these tests.** Take as the data instance the entire two-mode matrix of [the reread test](reread.md#one-simultaneous-residual-cube), reducing its constant in $M$ to fit. On the resulting placement every early correction defers on every setting of that matrix, including the inputs used to force signed literal calls. The hard-mode proof on the remaining signed cores now needs no wrapper for these tests. Further early monotone guards of polynomial gate cost with both global promises can be included before the choice of representatives. Consequently [the same bound (15)](reread.md#result) holds with these additional tests. The stock of physically accessible outputs must still be counted there. Oracle *interiors* used as free list wires are not included. If a signed core gets internal helper values, the hard-mode test requires that those values be accounted for by its stated bounded signed implementation on literal inputs, as in the original expansion rule.

**One residual interval is still enough for a full receiver.** At length $P$ suppose a monotone DAG of size $S$ decides the two required signs on $Z'$ in any one interval of $w$ consecutive interior weights starting at $a$. Take a receiving length $`p=16v_0`$ with $`6p\le cP/\ell^2`$. For the receiving host use the column for every port in [the full guard](receiver.md#a-concrete-positive-circuit-for-the-remaining-input), with at most $`5p`$ ones altogether. Embed it by (18). Give that same supplied DAG the projected data and set the number of enabled padding ports to

```math
 a-b-w\lfloor |x|/w\rfloor ,
```

where $b$ is the weight with its data and padding off after controls are fixed. Use $`1\le w\le p`$ by shortening a longer interval if necessary. The margins guarantee this fits. Every receiving word has supplied weight between $a$ and $`a+w-1`$ and its required sign is preserved. The answer is valid even below the minimum row weight because the supplied problem computes the particular span data task there.

For completeness put $`K=2^{\lceil\log_2\lceil(p+1)/w\rceil\rceil}`$. Use the [reviewed complementary padding idea](../l3-review-band/review.md#one-receiving-circuit). The selector of [the joint receiver](receiver.md#use-the-same-rank-at-a-chosen-width) yields both rails of the bucket number. Pin $`a-b-w(K-1)`$ options high and wire another $`w2^i`$ options to the complement of digit $i$, numbered from the low end. The largest slot count fits since $`wK=O(p)=o(P)`$. These are wires, and every choice of the options works. Therefore **one copy** suffices with

```math
 \log_2 K\ \text{ NOTs},\qquad S+p(p+1)+4(K-1)\ \text{ total gates}. \qquad (20)
```

In particular take $`P=\Theta(p\log_2^2 p)`$ with a sufficiently large fixed multiplier. At $`w=\Theta(\sqrt{\log_2 P})`$ this would achieve the midpoint within an additive constant, and $`w=\Theta(\log_2 P)`$ would achieve the rival upper target. More generally any diverging width gives a growing saving. A gate bound $`S=O(P^{8-\epsilon'})`$ with fixed positive $`\epsilon'`$ fits at the receiving eighth power eventually. A sufficient weaker condition is $`S=o(P^8/\ell^{16})`$. A bound $`S\le P^8`$ alone gives $`O(p^8\log_2^{16}p)`$, fitting any fixed higher degree eventually. Along a supplying subsequence choose $p$ by rounding down a sufficiently small constant times $`P/\ell^2`$ to a multiple of sixteen. This gives a receiving subsequence only. At all sufficiently large supplying orders use the forward size choice for every sufficiently large receiving order. As in the earlier reductions, the missing upper premise is an actual cheap decision on the narrow residual interval.

## Full access on the previous two-mode example

The information restriction in (15) matters even away from pure intersection mode. Take the actual matrix of [the reread test](reread.md#one-simultaneous-residual-cube), with **all** its transfers and permission bits free. No mode flag is supplied. The following exact decision works on every setting, including mixtures, and all its padding. Use the primary physical placement of that matrix as a cube of distinct free ports and constants. The same argument applies to the data copy inside (18) with the controls fixed.

Take the common subspace $`I=\langle z,b_L,b_R\rangle`$ of dimension at most three. The rest of the coordinates can be split into disjoint private subspaces, using one per hard block, one per control and a trivial one for the right transfer. For a hard block include all its $`e_i`$ and its hard coordinate space. Each control has a complement of its target line in its own space. Thus every column belongs to $I$ plus one private subspace. Each group uses $`O(\ell)`$ raw ports.

For each group and each of the at most eight vectors of $I$, test membership in the span of that group's enabled columns with all private coordinates zero. This is an increasing predicate of the group's raw permissions, with signed cost $`O(\ell^3)`$. Use the [local unary test](receiver.md#use-the-same-rank-at-a-chosen-width), shifting by $`w=\lfloor\delta\ell\rfloor`$ for a sufficiently small fixed $`\delta\gt0`$ depending on the largest group. It uses the actual complete physical weight, even if many outside ports are free. Combine the resulting subsets of $I$ by adding one group at a time. For a desired vector OR over all pairs summing to it, ANDing their two membership bits. Initialize with just zero. A global representation has zero private components independently in every group, so the final membership of $z$ is exactly the decision. This costs $`O(P^3)`$ gates for all groups, their combinations and the common selector. The NOT count is $`\ell-L+O(1)`$ on all sufficiently large orders at the literal cap. No saving on the full residual is inferred from this restricted decision.

On a fixed weight interval the resulting positive wire can serve every altered set's demands (14) by rereading the full original word. No new evaluation is needed. This illustrates the permission to use all the original information at once. The argument uses (14) alone and does not impose the full syntax of a literal substitution on this fast control.

### Add whole cubes to the two one-sided outputs

In fact any polynomial list of such placements with a uniform constant in the logarithmic group bound can be added to the original pair at the semantic level. For a cube $C$ let $`g_C`$ be its span answer on the free data, ignoring the fixed positions. This is an increasing function on arbitrary port inputs, implemented using the actual population as above. Write $`D_C`$ for the AND of the ports pinned high by the placement, and $`E_C`$ for the OR of those pinned low. Use

```math
 F_-'\ =F_-\lor\bigvee_C(D_C\land g_C),\qquad\space
 F_+'\ =F_+\land\bigwedge_C(E_C\lor g_C) .
```

On a negative, a passing extra acceptance would give a successful cube word below it by keeping all free values and restoring the pins. This is impossible. On a positive, a failed extra continuing test would give a failing cube word above it, also impossible. The new outputs decide every word of every listed cube with both implications, and the corresponding generated closures. One selector serves all local tasks. At $`O(P^b)`$ placements, fixed $b$, the total cost is $`O(P^{7/2}+P^{3+b})`$, so for $`b\lt5`$ this fits at eight with slack. Other fixed $b$ give a fixed polynomial degree, with the literal gate count to be checked at equality.

Even this extension leaves a new untouched sparse cube by (18). Each $`g_C`$ has a positive representation from logarithmic raw supports via the interface combinations, even though the implementation uses shared negations. The pin checks are allowed raw gates. This conclusion permits a list chosen using the original physical layout and the earlier placements. No claim requires the next data matrix or its placement to have been on the list.

## Checks and prior scope

[Controls.lean](Controls.lean) checks the two-control quantifier order, the two transfer choices of (19) and the weight calculation for (20). Lean 4.19.0 at trust zero with warnings as errors reports `propext` alone for `combine` and `propext`, `Classical.choice` and `Quot.sound` for the others. [controls.py](controls.py) checks 128 control settings, all 2,048 mixed settings of a two-block matrix, 1,879 support bounds and 11,968 padding calculations. The placement, probability argument, global circuit construction, oracle elimination, raw support estimate and asymptotic claims are hand deductions.

The [earlier full restriction](../l3-short-bands/whole.md) at `5c2c1ef862ee7c0b47fe59baf73d16b01e5bced5` already demonstrates why a large family of proof supports need not force many gates. The new control covers every simultaneous transfer of the present matrix by a constant-dimensional common subspace. The [reviewed one-interval transfer](../l3-review-band/review.md) and [shared parity transfer](../../reports/2026-12-29-011629-shared-parity.md) already supply the sparse scale and padding arithmetic. The extra assertion of (18) is survival against both arbitrary monotone outer networks even with the stated large increasing helpers, followed by use of the *same* surviving family for all weight translations.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-late-corrections
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Controls.lean")
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d/controls.md"
```
