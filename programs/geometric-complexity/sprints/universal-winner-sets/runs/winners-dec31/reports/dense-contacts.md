# The sharp leading cost of grouping on a fraction of contacts

**Supervisor candidate · faces.** The [hour-four estimate](contact-moment.md) for all disjoint probes has leading constant one. For success on a tenth of uniformly sampled disjoint probes the constant is **two thirds**. More generally it is $`1-p`$ if the word occupies a fraction $p$ of the labels and the remaining labels independently enter the measurement with probability one half. The upper direction is a change of presentation starting from any given valid pair. There is no assertion of a cheap starting pair.

## Statement

Use the [contact model and fixed grouping](contact-moment.md#lower-estimate) unchanged. On a prescribed list put $`d=n-2\lfloor\log_2 n\rfloor-1`$. The first positive face projects to the correlation pyramid plus the projected negative face by [eligible perturbations](../tickets/uw-cones/cones.md). On a disjoint probe $`(A,X)`$, both nonempty, delete fewer than $T$ contacts $C$ with $`|C\cap X|=1`$. Use any crossing in that contact face in the word direction, a segment of positive rise, two preimages and an optimal measuring dual common to its ends, fresh for each contact and probe. Group the weighted slack differences divided by rise by **one fixed partition** of the $b$ positive inequalities into blocks of size at most $s$. Use the sums or their positive parts. Allow $L$ classes per probe with affine dimension at most $`h-1`$ per class up to a shared coordinate error envelope of sum below half in each class. Put $`l=hL`$.

Take fixed $`0\lt p\lt1`$. Draw independent coordinate pairs with probabilities $`(1-p)/2,(1-p)/2,p`$ for $`(0,0),(1,0),(0,1)`$. Score empty probes as failures. For every fixed $`\delta\gt0`$,
```math
 sl+\log_2 T\le (1-p-\delta)d
 \quad\Longrightarrow\quad
 \Pr(\mathrm{pass})\le 2^{-\Omega_{p,\delta}(d)}(1+(b+1)^l).                \qquad (1)
```
The same exponential estimate, with a possible change of constant, holds conditional on $`|X|=\lfloor pd\rfloor`$. In particular if $`l\log_2(b+1)=o(d)`$, success on a constant fraction requires
```math
                         sl+\log_2 T\ge(1-p)d-o(d).
```
At $`p=1/3`$ and $`T=2^{\lfloor d/8\rfloor}`$ this gives $`sl\ge(13/24)d-o(d)`$, improving the [previous estimate](grouped-variation.md) for fixed partitions.

For the other direction, fix any $`1\le j\le d`$. On **every** input pair of total cost $B$ with negative cost $a$ there is a replacement of cost $`B+a+O(d^3)`$ passing **every** nonempty disjoint probe with $`|X|\ge j`$ provided
```math
 sl\ge m+\lceil\log_2(m+1)\rceil,\qquad
 m=\max\{1,\lceil d-j-\log_2 T+\log_2(4d)\rceil\}.                       \qquad (2)
```
It uses one optimal dual per measurement, with fresh preimages per probe and no approximation. Taking $j=1$ also reduces the overhead in grouping positions in the all-probe upper estimate to logarithmic order. Take $`j=\lfloor pd-d^{2/3}\rfloor`$ for success with probability tending to one by the variance bound. Take $`j=\lfloor pd\rfloor`$ for the entire indicated layer. Thus the thresholds agree to lower order for a polynomial supplied budget. All costs count inequalities, with arbitrary reals, affine outputs, equations free and unbounded fibers allowed. The replacement preserves both eligible inclusions on the same pair, and preserves a full sum if given.

## Reveal part of the word before applying the moment

The difficulty in using [the published weighted moment](../../../../parity-of-optimization/runs/parity-dec31/reports/row-moments.md#proof-by-a-weighted-moment) is that it needs a small word bias to approach the full exponent. The desired law has large typical words. Fix a large integer $q$, and write
```math
 t=\ln(q)/q,\quad v=1-t,\quad w=v-v^q,\quad
 \mu=\frac{(1-p)(1+v)}{2v},\quad K=(1+v)w/v.
```
Take $q$ large enough that $`0\lt\mu\lt1`$ and $`K\gt1`$. Independently keep each coordinate with probability $`\mu`$. Put all others in a revealed word $Y$. Among the retained coordinates choose row bits with probability $`v/(1+v)`$, then residual word bits with probability $t$ independently outside the row. Adjoin $Y$ to obtain $X$. A row bit and a vacant bit each have probability $`\mu v/(1+v)=(1-p)/2`$. This is exactly the law of (1).

Fix $Y$ and put $`N=d-|Y|`$. Use only rows disjoint from $Y$ in the [block certificates](contact-moment.md#lower-estimate). To recall the argument, let $`I_A`$ be the union of optimal dual supports at measurement $A$. Each surviving vector has raw sum one and vanishes on $`I_C`$ by tightness at both contact endpoints. Helly applied to the affine approximants and the coordinate error slabs selects at most $h$ blocks per class meeting every surviving support in that class. There are $`g=(b+1)^l`$ possible padded sequences of blocks. For each sequence group rows by the intersection of $`I_A`$ with the union of its blocks. This gives at most $`2^{sl}`$ families and a unique family per nonempty row per sequence. On a passing probe, in the family selected by this certificate fewer than $T$ rows hit $X$ once. Otherwise a surviving contact would be tight on all selected active positions. Restricting these families to rows disjoint from $Y$ can only decrease the hit count. For those rows a hit on $X$ is exactly a hit on the residual word.

Let $`f(A)`$ be the conditional passing probability at row $A$, zero at the empty row. It is bounded by the sum of the $g$ probabilities of fewer than $T$ hits in the corresponding families. For each family the [joint thinning bound (2)](contact-moment.md#lower-estimate) gives weighted sum of their powers of order $q$ at most $`4qT`$ with weights $`w^{|A|}`$. Convexity gives
```math
 \sum_A w^{|A|} f(A)^q \le 4qT g^q 2^{sl}.
```
Indeed the power of a sum costs $`g^{q-1}`$ and the families range over at most $`g2^{sl}`$ choices. The row law gives each $A$ mass $`v^{|A|}/(1+v)^N\le w^{|A|}K^{-N}`$. Jensen therefore gives
```math
                 \Pr(\mathrm{pass}\mid Y)^q\le 4qT g^q 2^{sl} K^{-N}.       \qquad (3)
```

As $q$ grows, $`\mu\to1-p`$ and $`K\to2`$. Fix $q$ and then a small positive $u$ with $`(\mu-u)\log_2 K\gt1-p-\delta/2`$. The event $`N\lt(\mu-u)d`$ has exponentially small probability. For small positive $c$ the bound $`(2^{c(\mu-u)}(1-\mu+\mu2^{-c}))^d`$ follows by taking the mean of $`2^{-cN}`$, and the base has negative derivative at zero. On the remaining event use (3). This proves (1). The binomial mass at $`\lfloor pd\rfloor`$ is at least a constant times $`1/(d+1)`$ since a mode is at most one position away and the ratio there stays bounded. Conditioning costs only that polynomial factor.

## Why a single partition can pass the whole upper range

Use $d$ independent tables of $m$ fair binary linear forms on the row indicators, over the two-element field. They only specify labels of rows in the proof. For a fixed disjoint probe and one table, let $Z$ count singleton contacts with the same label as $A$. Every such $C$ differs from $A$. In each form an independent fair coefficient at one differing position makes equality equiprobable with inequality. Thus
```math
             \mathbb E Z=|X|2^{d-|X|-m}\le T/4 \qquad (|X|\ge j).
```
By Markov the chance all $d$ tables have at least $T$ collisions is at most $`4^{-d}`$. There are at most $`3^d`$ probes. Fix tables good simultaneously in the sense that every tested probe has some table with fewer than $T$ collisions. Choose that table per probe and delete just those collisions. The partition throughout the proof contains separate permanent groups for each table.

Append to each label the $`g_0=\lceil\log_2(m+1)\rceil`$ binary digits of $m$ minus its weight. For distinct original labels there is now always a position one at $A$ and zero at $C$. Indeed a strict subset on the original bits has larger appended integer. This one-sided separation is needed by the payment identity.

## Accounting for every extra inequality

We must pay for label differences with polynomially many slots, even though the number of labels can be exponential. Start with the [reserve modification of the pivot equation](contact-moment.md#a-matching-adverse-test-on-real-pairs). For one table write $H$ for Hamming distance between $A,C$, $P$ for distance between their raw labels and $Q$ for distance between their appended digits. Let $`L_A(C)`$ be the [binary mismatch loss](block-contacts.md#restricted-requirements), at least $H$ for nonempty $A$. Use one reserve of $`dm(1+g_0)L_A(C)`$ per table. Its exact split is
```math
 dm(1+g_0)(L_A(C)-H)
 +d(1+g_0)(mH-P)+d(g_0P-Q)+d(P+Q).                                  \qquad (4)
```
Increase the box coefficient and the left side of (C) by the summed reserve coefficients as in the linked modification. Here (C) refers to the equation in [block contacts](block-contacts.md#the-lift-and-the-shared-coordinates). Keep the original residual interval loss. Each term of (4) has the following nonnegative products of a measurement coefficient and a corner value.

* For the first, subtract one from each corresponding mismatch weight. Split by position and orientation.
* For the second use the [published parity accounting](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-080827-partial-pairs.md#one-nonnegative-factorization) on each of the $m$ forms. At each bit add the previous parity disagreement plus the input disagreement minus the new parity disagreement. This is nonnegative and sums along one form to $H$ minus its output disagreement. Conditioning on the measurement parity and bit costs four products per step.
* For the third apply the same rule to the running count of zero raw bits. This costs at most $`2(m+1)`$ products per step. Multiply by $`g_0`$. At the end add $`g_0`$ times disagreement of the two counts minus distance of their binary digits. This residual is nonnegative and costs at most $`m+1`$ products by conditioning on the first count. Together these contributions give $`g_0 P-Q`$ before multiplying by $d$.
* For the last, repeat for each position $r$ of the extended label and each original bit $i$. With $`a=\alpha_r(A), b'=\alpha_r(C), x=A_i`$, use
```math
                 (1-a)b'+(1-x)a(1-b')+xa(1-b').
```
  This is the corresponding digit disagreement. The last product supplies the separate reserve slot of weight $xa$ and corner value $`1-b'`$.

Use bounded nonnegative slots for all these products, choosing upper bounds above their finite corner values. Set their default values at both endpoints as displayed. Add main slots of weight $a$ per table position and helper slots of weight $`(1-x)(1-a)`$ per table position and $i$, initially zero. For a surviving hit use the unique pivot $i$ and a separating position in the table chosen for this probe. Replace the top pivot by zero, raise the chosen main and helper to one, and lower that reserve slot to zero. For **every** measurement the change replaces $`1-x`$ by $`a+(1-x)(1-a)-xa=1-x`$. At this probe $`x=0,a=1`$, so only the main slot pays. No other table changes. There are $`O(d^2)`$ slots per table since $`m=O(d)`$, and both bounds cost inequalities. Equations are free.

As in [the genuine-pair argument](exact-variation.md#proof-on-the-true-sum), the default witnesses include every pyramid vertex at every enlarged box corner and certify the exact measured supports. Add the box by a section on both ambient bodies. Attach the auxiliary description plus the projected negative face to the true projected sum, with output equality there and the [finite vertex gap allowance](exact-variation.md#paying-in-the-original-coordinates) elsewhere. This keeps the true outputs after addition. Use its auxiliary dual at each measurement, with no payments on the true sum rows. A unit-rise segment of the crossing admits the chosen corner and a stationary lifted negative component. Thus the changes are on actual segments and the geometric cost is as in (2). No condition was imposed at an ineligible limit.

Group the main rows within each table once into at most $l$ blocks of size at most $s$, leaving every other row single. Within a probe only its chosen table contributes. Allocate its groups to $L$ classes with at most $h$ groups each. The resulting coordinate units in each class have affine dimension at most $`h-1`$, also after clipping. This proves (2).

## Consequence and verification

A common grouping from [two short lists](agreement.md#how-often-can-two-lists-agree) on the uniform probes has probability at most $`\sqrt{uv}\rho^{1/4}`$ for list lengths $u,v$ and a common upper bound $`\rho`$ for a single partition. With (1), if $`sl+\log_2 T\le(2/3-\delta)d`$ and $`l\log_2(b+1)=o(d)`$, constant success requires $`uv=2^{\Omega_\delta(d)}`$. This allows fresh choices within the test because the agreement argument only uses the event bound for a fixed partition. The positive side of (2) even allows lists consisting of the same one partition.

The new ingredient on the lower side is the conditional law before the moment. The upper side adapts the [local accounting rule (13)](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/translation-arrays/box.md#a-nonnegative-accounting-rule-for-shared-boolean-gates) and the parity comparison above, with their published scopes checked at `e2364529adc6eccde4ccd80857a6807cacda0c58`. [Exact checks](dense_contacts.py) cover 9,720 row bounds, 98,304 pairs of table corners and 575 collision counts. [Lean](DenseContacts.lean) checks seven local claims including the conditional law, change of weight, disagreement step and reserve identities. Only standard axioms were used. The moment application, existence, asymptotics and full geometry are hand arguments. Priority and independent review remain open.

The missing premise remains a reason for **every** small admissible input to permit a polynomial-cost presentation below the threshold with $`l\le d^{1-\alpha}`$ for fixed positive $`\alpha`$. The test above that threshold cannot supply the missing charge. Both unrestricted minima remain Open.
