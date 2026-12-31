# Fixing both lists makes deletions less effective

**Supervisor result · faces · candidate.** For the exact signed test the [last open choice in the common-end example](common-ends.md#scope-and-checks) matters. With one dual per price and one lifted segment per contact, success on a tenth of uniform disjoint probes needs at least $`(2/3)d-o(d)`$ grouping positions under the small-width assumptions below. The earlier $`(13/24)d+o(d)`$ positions suffice with a linear list on either side of a given affordable pair. Here a nearly linear list product is necessary at that smaller budget for constant class count and polynomial width. This separates the tests. Neither supplies a small starting pair or an unconditional bound on the original minima.

## Test and result

Use the [projected pyramid and contact prices](exact-variation.md#resource-and-conclusion) of one prescribed list with $`d=n-2\lfloor\log_2 n\rfloor-1`$. The projection follows by eligible perturbations for any fixed admissible pair, with arbitrary real lifts, free equations, unbounded fibers and changing optimizers. Put $`T=2^{\lfloor d/8\rfloor}`$. Count the $b$ physical positive inequalities, and partition them once into groups of size at most $s$. Fix in advance

* at most $u$ optimal nonnegative duals at each nonempty measurement $A$,
* at most $v$ choices of lifted endpoint pairs at each hit $`(C,X)`$, $`|C\cap X|=1`$, over positive-rise segments of actual crossings of direction $`b_X`$ in the contact face at $`z_C`$.

Lists are nonempty and may repeat entries. At each disjoint nonempty probe $`(A,X)`$, delete fewer than $T$ contacts. At each survivor select any combination of indices, even depending on the full triple. Take the **signed** vector of grouped slack differences divided by rise and weighted by the chosen dual common to both ends. Require exact containment of the surviving vectors in a union of at most $L$ affine spaces of dimension at most $`h-1`$, chosen per probe. Put
```math
 l=hL,\qquad g=(b+1)^l,\qquad R=\binom{bv+Luv}{Luv}.
```

For any fixed $`0\lt p\lt7/8`$, let each coordinate of $X$ be present independently with probability $p$, and let $A$ be uniform on the complement. Empty probes fail. If $`\log_2(gR)=o(d)`$, then for every fixed $`\delta\gt0`$,
```math
 sl\le(1-p-\delta)d \quad\Longrightarrow\quad
                  \Pr(\mathrm{pass})\le 2^{-\Omega_{p,\delta}(d)}.          \qquad (1)
```
The same holds conditional on $`|X|=\lfloor pd\rfloor`$ since this event has inverse polynomial mass by the adjacent binomial ratios. For uniform disjoint probes use $`p=1/3`$. For **all** probes take any arbitrarily small fixed $p$, giving $`sl\ge d-o(d)`$. This last leading bound is attained on any supplied pair at $`sl\ge d`$ by [grouping the pivot positions](grouped-variation.md#paying-for-the-two-upper-estimates) with both choices fixed.

## One exceptional set per word

Fix $X$. Pad the lists by repetitions. For each contact let $`Y_C\in\mathbb R^{bv}`$ concatenate the $v$ vectors of raw slack differences divided by rise. These data are independent of the measurement. Each dual choice followed by grouping is a linear map on the selected copy. Its output has sum one for every contact on a disjoint probe by the price loss $`(1-|A\cap X|)^2`$.

For each passing $A$ fix witnessing classes and choices. In each nonempty class its actual selected vectors have linear span of dimension at most $h$. Some at most $h$ group coordinates read that span injectively by a full minor. Thus a linear combination of just these coordinates equals the coordinate sum on the span. It equals one on that class. Call the corresponding functional $`f_c`$ for class $c$. For each dual index $i$ and endpoint index $j$, let $`M_{Aij}`$ denote the linear map above. Consider
```math
              P_A(Y)=\prod_{c,i,j}\big(1-f_c(M_{Aij}Y)\big).
```
Omit empty classes. Every retained contact zeros a factor. Thus the vector of evaluations on all contacts has fewer than $T$ nonzero entries. Its degree is at most $Luv$, so the evaluation vectors over all passing rows span a space of dimension at most $R$ by counting monomials. Take a basis from the vectors themselves. Their combined supports form **one** set $`E_X`$ of size at most $`R(T-1)`$. All passing rows vanish outside this same set.

At each contact outside $`E_X`$ a selected group therefore reads a nonzero payment for some combination. This assertion suffices even if the original probe had deleted this contact. As in [the block certificates](contact-moment.md#lower-estimate), let $`I_A`$ be the union of all optimal dual supports at $A$. Both endpoints at a contact are tight throughout $`I_C`$. Record the at most $l$ groups used by the functionals as a padded sequence $D$, with at most $g$ possibilities. For fixed $D$ partition nonempty rows according to the exact intersection of $`I_A`$ with its union of groups. This gives at most $`2^{sl}`$ families. For the sequence witnessing a pass, every singleton hit in the family of $A$ belongs to $`E_X`$. Otherwise all recorded coordinates would vanish under every combination. The exceptional set is independent even of the sequence.

## A weighted moment with a penalty for singleton hits

The [published row moment](../../../../parity-of-optimization/runs/parity-dec31/reports/row-moments.md#proof-by-a-weighted-moment) zeroes a row upon any forbidden hit. We need a penalty in probability instead. On $N$ labels take independent word bits with probability $t$ off a row $A$ and zeros inside. For a word set $S$ write $D_S(A)$ for the probability of membership and $B_S(A)$ for the sum over $`i\in A`$ of the membership probabilities after forcing bit $i$ to one. For $`a=1-t`$, integer $`q\ge2`$, $`w=a-a^q`$,
```math
                \sum_A w^{|A|}(D_S(A)-B_S(A))_+^q\le1.                    \qquad (2)
```

Split $S$ by the leading word bit. For a fixed row tail let $x,y$ be the positive parts of the two tail differences. The leading-zero row scores at most $`ax+(1-a)y`$. The leading-one row scores at most $`(x-y)_+`$ because the new penalty subtracts the **full** disjoint mass of the second tail. Now
```math
        (ax+(1-a)y)^q+(a-a^q)(x-y)_+^q\le ax^q+(1-a)y^q.
```
Use convexity if $`x\le y`$. Otherwise put $`x=y+z`$ and expand. In the Jensen gap, the term of degree $q$ in $z$ is exactly the second summand and every lower term is nonnegative since $`a^j\le a`$ for positive $j$. Induct from length zero. This proves (2).

## Count the exceptional hits just once per sequence

Use the [conditional law of dense contacts](dense-contacts.md#reveal-part-of-the-word-before-applying-the-moment). Take $`t=\ln(q)/q`$ and $q$ a sufficiently large constant. Keep coordinates independently at rate $`\mu=(1-p)(1+a)/(2a)`$, putting the rest into a revealed part $Y$ of $X$. On the $N$ retained coordinates use row inclusion probability $`a/(1+a)`$ followed by the residual word law above. This gives exactly the stated joint law. Fix $Y$, restricting row families to rows disjoint from $Y$.

For each sequence and family $F$ let $S_F$ contain the residual words $Z$ such that every singleton hit from $F$ on $`X=Y\cup Z`$ belongs to $`E_X`$. Take empty exceptional sets when there are no passing rows. The passing probability at each row is at most the sum of the $g$ disjoint masses of the corresponding sets. Bound each by its positive difference in (2) plus its penalty. Put $`K=(1+a)w/a`$. The row mass is $`a^{|A|}/(1+a)^N\le w^{|A|}K^{-N}`$. Hence for each sequence the total expected positive difference is at most $`(2^{sl}K^{-N})^{1/q}`$ by (2) and Jensen, summing over the partition of rows.

For the penalty, if $A$ hits $Z$ once and $`Z\in S_F`$ for its own family, then $`A\in E_{Y\cup Z}`$. For that one forced bit the row probability times word probability is exactly
```math
             \frac{a}{t}\,\frac{a^{N-|Z|}t^{|Z|}}{(1+a)^N}.
```
This is independent of the row. Each row has just one family per sequence. Summing first over at most $`R(T-1)`$ exceptional rows for each word and then over all words gives
```math
 \Pr(\mathrm{pass}\mid Y)
 \le g\left[(2^{sl}K^{-N})^{1/q}+
        \frac{a}{t}\frac{R(T-1)}{(1+a)^N}\right].                       \qquad (3)
```
In particular the penalty has **no factor** $`2^{sl}`$. As $q$ grows, $`K,1+a\to2`$ and $`\mu\to1-p`$. Choose $q$ and then a small fixed $`\epsilon\gt0`$ so $`(\mu-\epsilon)\log_2 K\gt1-p-\delta/2`$ and $`(\mu-\epsilon)\log_2(1+a)\gt1/8`$. Outside the exponentially small lower tail $`N\lt(\mu-\epsilon)d`$, both terms decay exponentially under the hypotheses. This proves (1).

## What clipping permits

There is a limited extension to taking the positive part of each group sum. Suppose the affine hull of the selected **clipped** vectors in each nonempty class avoids zero. A linear functional on their span then takes the value one throughout the class. Indeed prescribe zero on the direction space and one on a translate point outside it. Read this functional from at most $h$ group coordinates by the same minor argument. In the polynomial take a factor for each of the at most $`2^h`$ masks on those coordinates, zeroing the omitted inputs of the functional. On a retained vector the actual positive mask zeros a factor. When all the recorded raw entries vanish every mask gives functional value zero, as required for the exceptional-set argument. Thus (1) holds with $`Luv`$ replaced by $`2^h Luv`$ in both places in the binomial coefficient. The list lower bound below also follows for fixed $h,L$.

This hypothesis is automatic for $`h=1`$ since each clipped vector has sum at least one. It cannot be deduced just from the sums for larger $h$. Signed vectors $`(1,0),(2,-1)`$ both sum to one, but their clipped vectors span an affine line through zero. No linear functional takes the value one on both. This tests the inference from affine dimension alone.

## What changes

For polynomial $b$, $`l\log d=o(d)`$ and constant $L$, passing a tenth at $`sl\le(2/3-\delta)d`$ requires $`uv=\Omega_\delta(d/\log d)`$. Indeed if the product is at most $d$, then $`\log_2 R=O(Luv\log d)`$, and (3) requires a linear log cost in $R$ since $`\log_2 g=o(d)`$. Constants can depend on the polynomial degree and $L$. The [linear product example](common-ends.md) leaves only a logarithmic factor in this resource for polynomial supplied budgets. There is no assumption that such budgets exist. For simultaneous singleton lists the earlier claimed leading budget of $`13d/24`$ with adaptive choices is insufficient here. The dense singleton threshold between $`2d/3`$ and $d$ remains open.

The product test uses exact signed identities. General clipping without the stated affine condition, approximation and unrestricted lists are outside (1). The [earlier deletion test](../../../../price-of-reuse/runs/reuse-dec31/reports/2026-12-31-150600-earlier-rows.md#2-simultaneous-deletion-test-on-a-failed-cut) removes physical groups from a fixed stage. Here a basis of low-degree evaluations shares the exceptional contact rows across a whole word. The [row moment](../../../../parity-of-optimization/runs/parity-dec31/reports/row-moments.md) and [conditional law](dense-contacts.md) are the direct comparisons on published main `79fb5245a62735f6d25d20fcf3fa0a942ad39715`. Priority and independent review open.

[Lean](SharedDeletions.lean) checks the power inequality and the union count given basis coverage, four declarations using standard axioms. [Exact replay](shared_deletions.py) tests 196,608 weighted moments on four labels, 24,604 singleton probability identities, 729 small products and 255 clipped mask tests. The geometry, basis argument, induction and asymptotics are by hand. Both unrestricted minima remain **Open**. Reopen for a physical bound only if geometry forces such an exact grouping and short lists after affordable redesign.
