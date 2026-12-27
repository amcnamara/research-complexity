# Small error for testing a linear restriction

**Supervisor staffing supplement · [chain](../../../../../OBLIGATIONS.md) · candidate.** Consider the [ordered-pair task](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md#task) at pointwise error $`\epsilon`$ for the first separate message. Set $`K=N^4`$, $`d=10N^3`$, $`L=\log_2(1/\epsilon)`$. As $N$ grows through the specified powers of two and $`\epsilon`$ tends to zero at **any** rate, the minimum number of bits is

```math
(1+o(1))\left(\min(d,L)+\min((K-1)d,L)\right).
\qquad (1)
```

This is uniform over the balanced colorings. The two terms reflect the part left undetermined by a single restriction and the restriction itself. For example, while $`L\le d`$ the leading cost is $2L$. The lower bound uses one singleton observer set and two slots. The upper bound allows every observer set, including dependent normals.

The cost is a fixed maximum length including control. The input is fixed before public coins, work and descriptions are free and only the one message reaches the decoder besides its own inputs and the public tape. All logarithms below are binary. This addresses a different regime from [one erased symbol at constant error](six_values.md).

## An information bound for a sequence of tests

Let $X$ be a random supplier, $M$ its message, and $U$ the independent tape. Give a sequence of deterministic views $`Y_i=Y_i(X)`$ of the supplier. Suppose the decoder can test equality of each view to **any** proposed value with error at most $`0\lt\epsilon\le1/3`$ on each input. It need not answer several proposals correctly on the same tape. Put $`A_i=(Y_j)_{j\lt i}`$ and define the mean conditional collision probability

```math
c_i=\mathbb E_{A_i}\sum_y\Pr[Y_i=y\mid A_i]^2.
```

For $`D_2`$ the binary relative entropy in bits put

```math
F_\epsilon(t)=D_2\left(1-\epsilon\ \middle\|\ \epsilon+(1-2\epsilon)2^{-t}\right).
```

For any $`0\le t_i\le-\log c_i`$, a message of $b$ bits obeys

```math
b\ \ge\ I((Y_i)_i;M,U)
=\sum_i I(Y_i;M,U\mid A_i)
\ \ge\ \sum_i F_\epsilon(t_i).
\qquad (2)
```

To see this, fix $i$. Compare the joint law of $`(A_i,M,U,Y_i)`$ with the law keeping $`(A_i,M,U)`$ and resampling the last entry independently given $`A_i`$. Their relative entropy is the indicated conditional information. For this comparison only, give the test the previous views. For each fixed history and proposed value of positive conditional probability, let $p$ be the mean acceptance on truth conditional on that history and value. Retain a positive answer with probability $`(1-\epsilon)/p`$. This is a common randomized postprocessing in the two experiments since $`p\ge1-\epsilon`$ and it depends only on the history and proposal.

In the first experiment the resulting acceptance is exactly $`1-\epsilon`$. In the second, equality has probability $`c_i`$. Given a history and a match at any one proposal, the supplier and tape have their original law conditional on that history and true value. Thus conditional acceptance there is also $`1-\epsilon`$. On a mismatch the proposal was sampled independently of the tape and the acceptance is at most $`\epsilon`$. The second acceptance is therefore at most $`\epsilon+(1-2\epsilon)c_i`$. Applying the log-sum inequality to the two outcomes and using monotonicity in the second argument up to $`1-\epsilon`$ gives (2). The first inequality uses independence of $U$ and the message length bound.

For $`t\ge1`$ and $`u=\min(t,L)`$, this estimate is sharp from below to relative error tending to zero, uniformly in $t$. Indeed,

```math
F_\epsilon(t)\ge
(1-\epsilon)\left(u-\log(1+\epsilon 2^u)\right)-H_2(\epsilon).
```

The convex function $`\log(1+\epsilon 2^u)`$ lies below its chord on $[0,L]$, hence is at most $`\log(1+\epsilon)+u/L`$. Divide by $`u\ge1`$ to get the uniform claim.

## A general comparison with several missing dimensions

Let a supplier have an arbitrary linear map $`R:\mathbb F_2^K\to\mathbb F_2^d`$. A receiver proposes a map on any allowed subspace of codimension $s$, $`0\le s\lt K`$, and tests whether it is the restriction. Take $`a=\lceil L+1\rceil`$ and $`t=\min(d,a)`$. Send at most

```math
\min(Kd,st+a)\quad\text{bits}.
\qquad (3)
```

One option sends the whole matrix. Otherwise publicly project the output to $t$ bits by independent uniform binary linear forms, using the identity if $t=d$. For a false proposal some fixed vector has a nonzero difference. The projection erases that difference with probability at most $`2^{-a}`$, including the identity case where the probability is zero.

Assign independent uniform public $a+st$ bit labels to all projected ambient maps. Send the label of the projected supplier. Accept if any extension of the projected proposal has this label. There are exactly $`2^{st}`$ extensions since a basis of the subspace needs $s$ more vectors. Truth always passes. Conditional on a surviving discrepancy the supplier map is outside the extension set, so the union bound costs at most another $`2^{-a}`$. This finite protocol works regardless of how the subspaces intersect.

For the converse take uniform $R$. In any ordered list of allowed subspaces let $`g_i`$ be the increase in the dimension of their span at step $i$. Conditional on the earlier restrictions, the next view has $`dg_i`$ independent fresh bits by extending a basis. Thus (2) gives $`\sum_i F_\epsilon(dg_i)`$. If one can start with one subspace and add a dimension at a time to reach the whole space, then the optimal length as $`\epsilon\to0`$ is uniformly

```math
(1+o(1))\left(s\min(d,L)+\min((K-s)d,L)\right).
\qquad (4)
```

For the upper estimate, send the full matrix when $`(K-s)d\le L`$. Otherwise replacing $L$ by $a$ increases each term by a factor at most $1+2/L$. All coordinate erasures of size $s$ suffice for the lower bound, by exchanging one visible vector for each initially hidden one in turn. For hyperplanes, just two distinct ones suffice.

## The coloring constraint in the ordered-pair task

Use the parameters in (1) and write $`j=N^2`$ for the number of ordered labels. Fix a legal supplier set $S$, a position $`i\in S`$, the singleton observer set $`\{i\}`$, and the all-ones table. The observer gate is vacuous. Choose two distinct slots. The resulting hyperplanes have distinct normals supported on disjoint slots, hence together span the full domain. On these legal inputs the answers are exactly the two restriction tests, even for false proposals.

Choose the supplier map uniformly among the $`T=2^{Kd-j}`$ compatible matrices. The count is exact since each of the $j$ disjoint diagonal tuples is constrained by one balanced color and every remaining bit is free. Group the maps by their first restriction. Each occupied group of size $`n_z`$ has at most $`2^d`$ members, and there are at most $`2^{(K-1)d}`$ groups. Within each group the second restriction identifies the member, since the two hyperplanes span. Consequently

```math
c_1=\sum_z(n_z/T)^2\le 2^d/T,\qquad
c_2=\sum_z(n_z/T)(1/n_z)\le 2^{(K-1)d}/T.
```

Even highly unequal groups obey both estimates. By (2) the lower bound is

```math
F_\epsilon((K-1)d-j)+F_\epsilon(d-j).
```

Subtracting $j$ before either minimum with $L$ loses at most a relative $j/d=1/(10N)$. The bound (3) with $s=1$ applies to the full task by using the prescribed gate and reader bit on acceptance, zero otherwise. This proves (1). No independence assumption on the full family of normals, or compatibility assumption on false proposals, is needed. This comparison does not settle the optimal constant-error message alphabet, an optimal chain, or an unrestricted computation bound.

## Checks and status

[Python](restriction_precision.py) enumerates all balanced colorings of three bits in a toy model with two color constraints, all ordered pairs of distinct planes in three dimensions, and all public tapes for a small projection and label test on every line and plane. The rate comparisons are numerical illustrations. [Lean](RestrictionPrecision.lean) checks the finite group-size inequalities and the acceptance normalization given the conditional bounds. The information argument, dimension counts, model transfer and limits are hand proofs. Independent review and priority are open.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$D/restriction_precision.py"
F="$PWD/$D/RestrictionPrecision.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```
