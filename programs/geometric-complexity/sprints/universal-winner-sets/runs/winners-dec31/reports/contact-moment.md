# How many labels can deleted contacts hide?

**Supervisor candidate · faces.** With one fixed grouping and success on **all** nonempty disjoint probes, deleting fewer than $T$ contacts per probe can save about $`\log_2 T`$ positions. A lower estimate allows fresh optimal duals. A matching adverse test uses one dual per price but fresh endpoint lifts per probe. It preserves the genuine pair requirements on every ambient price where they apply. It assumes a supplied pair and gives no small initial pair.

## Lower estimate

Use [grouped variation](grouped-variation.md#measurements-and-claims) on one prescribed list with $`d=n-2\lfloor\log_2 n\rfloor-1`$. The projected first face is $`H=K+J`$ with $K$ the pyramid over the correlation polytope and $J$ the projected negative face. Measure at $`z_A`$ of height price minus one, singles one on $A$ and pairs minus two inside $A$, other prices zero. Along $`b_X=(1,c_d(X))`$ the loss is $`(1-|A\cap X|)^2`$. For each nonempty disjoint $A,X$ use singleton contacts $C$ with $`|C\cap X|=1`$. Discard fewer than $T$ of these per probe, for integer $`T\ge1`$. Allow a fresh crossing in the contact face, a positive-rise subsegment, preimages and a fresh optimal measuring dual for each survivor. Sum the dual-weighted slack differences divided by rise in blocks of at most $s$ physical inequalities, fixed globally. Use those sums or their positive parts. Allow $L$ classes per probe, with approximants in one affine space of dimension at most $`h-1`$ per class and a common absolute coordinate error envelope of sum below half in each class.

Put $`l=hL`$, let $b$ count positive rows, and suppose every probe passes. For integer $`q\ge2`$, $`0\lt t\lt1`$ and $`w=1-t-(1-t)^q`$,

```math
 (1+w)^d-1 \le 4qT (b+1)^{ql} 2^{sl}.                              \qquad (1)
```

**Counting the choices.** Let $`I_A`$ be the union of supports of optimal duals at $`z_A`$. On every contact the raw entries sum to one at the disjoint probe, are supported on $`I_A`$ and vanish on $`I_C`$. Every optimal certificate at the contact forces tightness at both ends, including with free equations and unbounded fibers. By the [Helly argument](grouped-variation.md#which-rows-must-be-identified) choose at most $h$ blocks per class so every surviving vector has a nonzero selected block. Indeed the approximant hull has coordinate sum above half, so the coordinate slabs about zero of the allowed errors miss it jointly. At most $h$ suffice within its affine span. This works for either readout.

Name the selected blocks by a padded sequence $D$ of length $l$, at most $`g=(b+1)^l`$ possibilities. Write $E$ for the intersection of their union with $`I_A`$. For fixed $D$ there are at most $`2^{sl}`$ such sets, and just one per row $A$. Group the nonempty rows by this exact value into families $F$. No surviving contact belongs to the family of $A$, since then $`E\subseteq I_C`$. Consequently at most $`T-1`$ rows of that family hit $X$ exactly once.

**Moment with deletions.** For a family $F$ and row $`A\in F`$, sample a word $X$ with independent probability $t$ outside $A$ and zero inside. Let $`m_F(A)`$ be the probability of fewer than $T$ singleton hits from $F$. Then
```math
                 \sum_{A\in F} w^{|A|} m_F(A)^q\le 4qT .             \qquad (2)
```

Use the [published weighted moment (2)](../../../../parity-of-optimization/runs/parity-dec31/reports/row-moments.md#proof-by-a-weighted-moment) at `a26e48e62af5f5ad6736d319aa60dae345e6cdfc`. For any word set $S$, put $`p_S(A)=\Pr_A(X\in S)`$, zeroed if any word of $S$ hits $A$ once. Its weighted sum of powers $q$ over all rows is at most one. To recall the proof, let $u,v$ be the two corresponding tail scores of the word sections at leading zero and one. The leading zero row scores at most $`(1-t)u+tv`$. A permissible leading one row scores $u$ and forces $`v=0`$. Thus the weighted pair of powers is at most $`(1-t)u^q+tv^q`$, by convexity for a forbidden row and $`w+(1-t)^q=1-t`$ otherwise. Induct from length zero.

Sample rows of $F$ independently at rate $`p=1/(2qT)`$. Let $S$ be the words with no singleton hit from this sample. Every sampled row is permissible. For each $A$, draw $q$ independent words under its law. With probability $`m_F(A)^q`$ each has fewer than $T$ hits. Their combined rivals number at most $`q(T-1)`$, excluding $A$ itself. Independently of sampling $A$, the probability of missing all rivals is at least half by the union bound. Thus the expected contribution with $A$ sampled is at least $`w^{|A|}p\,m_F(A)^q/2`$. Summing proves (2). Thinning once for the whole tuple keeps the cost linear in $T$.

For each $A$ the probabilities for its $g$ families sum to at least one by coverage, including the empty word which has no hits. Their powers therefore sum to at least $`g^{1-q}`$. Sum with row weights and apply (2) to at most $`g2^{sl}`$ families. This proves (1). This argument uses all probes. It does not upgrade a guarantee on a tenth of probes.

Taking $`t=\ln(q)/q`$ and $q$ tending slowly to infinity shows that $`l\log_2(b+1)=o(d)`$ requires $`sl+\log_2 T\ge d-o(d)`$. If the latter left side is at most $`(1-\delta)d`$ for fixed positive $`\delta`$, a sufficiently large constant $q$ forces $`\log_2(b+1)=\Omega_\delta(d/l)`$.

## A matching adverse test on real pairs

Omit $`e=\min(d,\lfloor\log_2 T\rfloor)`$ labels. Divide the rest into blocks of length at most $`\lfloor\log_2 d\rfloor`$, filling all but possibly the last. Encode patterns on each block of length $m$ by distinct equal-size subsets of $`m+O(\log(m+1))`$ positions, possible by the central binomial coefficient being at least the average. Write $`\alpha_r(A)`$ for their incidence bits and $`N=d-e+o(d)`$ for the total number of positions. Whenever retained labels differ, some position is one at $A$ and zero at $C$. For each disjoint probe discard precisely the contacts agreeing on all retained labels. If $j$ labels of $X$ were omitted, this discards $`j2^{e-j}\lt T`$ contacts, since retained labels cannot hit and $`j\lt2^j`$.

Here are the details ensuring those positions are real inequalities. Use [(C) and (D) before the block substitution](block-contacts.md#the-lift-and-the-shared-coordinates), with its nonnegative bounded slots, adding a reserve. Replace the horizontal box coefficient $2$ by $`2+dN`$ and the term $`L_A(u)`$ in (C) by $`(1+dN)L_A(u)`$. The remaining copy on interval bounds is unchanged. At a binary corner $C$ write $`L_{A,D}(C)`$ for the contribution of label block $D$ to the displayed mismatch loss, including omitted labels as uncoded singleton blocks. It is at least one when patterns differ since $A$ is nonempty.

Use additional slots bounded between zero and one. Each has a fixed nonnegative coefficient at every measurement $A$. The following are default corner values at **both** ends.

* For each label $i$ and position $r$ use coefficient $`A_i\alpha_r(A)`$ and value $`1-\alpha_r(C)`$.
* For each block $D$ and pattern $B$ use value $`[C\cap D=B]`$ and coefficient
```math
   dN L_{A,D}(B) -
       \sum_{i=1}^d\sum_{r\text{ in }D} A_i\alpha_r(A)(1-\alpha_r(B)).
```
  A positive debit requires differing patterns and is at most $dN$. These two sets of slots therefore supply exactly the added reserve.
* For each $r$ use one main slot with coefficient $`\alpha_r(A)`$. For each $i,r$ also use a helper with coefficient $`(1-A_i)(1-\alpha_r(A))`$. Set these to zero.

For a surviving contact let $i$ be its unique pivot and choose a differing position $r$ as above. Keep the bottom unchanged. At the top replace the old unit pivot slot by zero, raise the chosen main and helper slots to one and lower the chosen reserve slot for $i,r$ from one to zero. At **every** measurement, writing $x$ for its bit $i$ and $a$ for its code bit $r$, this replaces the old contribution by
```math
                     a+(1-x)(1-a)-xa=1-x .
```
Thus all equations hold simultaneously. At the probe $`x=0,\ a=1`$, so only the main slot pays. The other old terms give zero change by (D), since $A$ misses $X$. The upper bounds on slots have zero dual weights. Both readouts give the same unit. Choices of top lifts may depend on the probe.

The default witnesses at every word and apex and every binary corner preserve containment of the pyramid plus the enlarged box. The same residual interval certificate proves support equality at every measurement. The [true sum attachment and section](exact-variation.md#proof-on-the-true-sum) therefore apply unchanged. Add the box by a section to both bodies, equate the auxiliary output plus $J$ to the true projected output on the first face and use the finite vertex gap allowance off that face. The true output is unchanged after the common addition. A unit segment on an actual crossing has the chosen corner and a stationary lift in $J$ by (3) there. Take the auxiliary dual alone on the face. Both ambient inclusions and a supplied full sum survive. There are $`O(d^2)`$ extra slots and rows since each block has at most $d$ patterns. The total cost is at most the supplied cost plus one negative lift and $`O(d^2)`$. No bit bound is assumed.

If $`shL\ge N`$, partition the main slots once into at most $hL$ groups of size at most $s$, leaving other rows as singletons. Divide these groups among $L$ classes with at most $h$ per class. At most $h$ coordinate units in a class have affine dimension at most $`h-1`$. With no retained labels all contacts were deleted. This attains the stated threshold to lower order, without approximation.

## Scope and checks

The [prior counting comparison](../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/count.md) and weighted moment concern row incidence. Only that combinatorial premise is used. The joint thinning and the lift with reserves above are supervisor arguments. [Exact replay](contact_moment.py) checks 2,208 moment inequalities, 5,598 probes, 101,287 surviving contacts and 6,045,412 measurement identities. [Lean](ContactMoment.lean) checks six local arithmetic steps with standard axioms. Sampling, incidence, geometry and asymptotics are hand arguments. Priority and independent review remain open.

A lower bound still needs a reason for every small pair to admit a small presentation meeting the test **below** the threshold. Neither grouping a supplied lift nor showing its failure gives that implication. Both unrestricted minima remain open.
