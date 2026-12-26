# Matching the leading row cost for few extra residuals

Let $`s=2q+r`$, $`p=\ell+2`$ and $`h=2^{\ell+1}-1`$. For the [same graph and mixed decoder](proof.md#exact-model), every pair of positive integers $a,b$ satisfies

```math
ab\gt s \quad\Longrightarrow\quad
t\lt (a+p)(b+h). \qquad (3)
```

This complements the [linear bound](proof.md) by matching the leading row cost in a range where residual queries are scarce. Taking $`a=s+1,b=1`$ recovers the [earlier bound](../ge-parity-extra/proof.md#dependence-on-the-number-of-observations) at `36e1f09bba4e43c1ffc0ef63d00f2d0d2d7410d5`, including $`t\le8q+4r+15`$ when $`\ell=1`$. Other factorizations can be much stronger.

Choose

```math
a=\left\lfloor\sqrt{s(p+1)/(h+1)}\right\rfloor+1,\qquad
b=\left\lfloor\sqrt{s(h+1)/(p+1)}\right\rfloor+1 .
```

Then $`ab\gt s`$. Using the real upper bounds obtained by dropping the floors in (3) gives

```math
\sqrt t\lt\sqrt{2q+r}+\sqrt{(\ell+3)2^{\ell+1}} .
```

Thus $`2q+r\ge t-o(t)`$ whenever $`(\ell+3)2^{\ell+1}=o(t)`$, including $`\ell\le(1-\epsilon)\log_2 t`$ for any fixed $`0\lt\epsilon\lt1`$. For fixed $`\ell`$ the deficit is at most $`O(\sqrt t)`$. The nonuniform table works at $`2q+r\ge t`$. For larger $`\ell`$ the exponential term can make (3) vacuous even as the linear bound continues to apply.

## Proof of (3)

Use the same integer identity but now split the imbalance by **decoder answer**. At label $v$ with fixed tag $w$ and answer $y$ let

```math
f=[\text{decoder at }v\text{ returns }y] F_v .
```

This is supported on inputs where $y$ is valid. The sum over all nonroot labels and all answers is identically one. Decompose $f$ by incidence, ordered extra tags and the union $S$ of the two edge pointer logs and the decoder log. Pad short branches with repeated queries. As in the [parent decomposition](../ge-parity-extra/proof.md#signed-grouping-survives-adaptation), each term depends on at most $s$ block rows and $p$ residuals at $w$, its neighbor's tag and its extra tags. Matching these observations replays the pointers and every decoder query in order, including rows after residuals and residuals after rows. Conversely a transcript failing the specified refinement cannot agree in those observations with one passing it. The span $C$ of the observations can differ across terms, always contains $w$ and has at most $`h+1`$ members.

Suppose $`t\ge(a+p)(b+h)`$. Take $`b+h`$ disjoint groups of $`a+p`$ rows. Use the [same weight](proof.md#a-signed-count-with-jointly-charged-row-sets) $D$. On the support of $f$, insertion of $y$ leaves only full injections avoiding $y$. For a group $A$ assigned $w$, multiply its factor by $`H_A(y)`$, which is one on this support. Keep $`H_A(w)`$ as an extra multiplier. If $`w=y`$ this case does not arise. Both transformations are made **before** expanding into individual signed terms. A term can be nonzero on its own even at an input where $f$ vanishes.

Each full injection now has distinct tested tags avoiding $w$. Its only possible extra multiplier depends on $`R(w)`$. For each summand, at most $h$ tested tags lie in its $C$. At least $b$ groups therefore have outside tags. Since $`|S|\le s\lt ab`$, one such group has fewer than $a$ rows in $S$ and retains at least $`p+1`$ unread rows. The [affine separation argument](proof.md#a-count-that-retains-nonzero-imbalance) excludes at most $p$ sites. Averaging a remaining row centers that factor and preserves both the term and the extra multiplier. Thus $`\sum_x D(x) f(x)=0`$ for each answer and label. The pointwise unit identity contradicts nonzero mass of $D$.

The two tests require different information. For (3) stability of the completed transcript suffices. The linear argument uses the causal choice of each query and groups answers before considering any decoder path. Both apply to the same deterministic mixed tree, as verified by [Comparison.lean](Comparison.lean) and [Joint.lean](Joint.lean).

## Common upper comparison

At $`2q+r\ge t`$ the [parent construction](../ge-parity-decoding/proof.md#existence-comparison-with-separate-budgets) at `4f31bc47216ac094fa61529db4e689c61ef7fbdd` ignores the extra observations. Put $`m=2+6(t-1)`$. Split the full rows into three parts $`A,B',C'`$ of lengths $`i=\min(q,t)`$, $`j=\min(q,t-i)`$ and $`t-i-j\le r`$. All tags used for observations are zero, so targets are available. The distinguished source selects the middle label indexed by $A$. A middle label indexed by $u$ points back to the source precisely if $`u=A`$ and forward to the terminal indexed by $`(u,B')`$. A terminal indexed by $`(u,v)`$ accepts that middle predecessor precisely if $`u=A`$. Remaining pointers are null. Checking the first part on both levels rejects every incorrect prefix. Mutuality leaves exactly one two-edge path. Its terminal reads $`C'`$ and returns the fixed valid entry at $`(A,B',C')`$.

This comparison uses $`1+2^{im}+2^{(i+j)m}`$ labels and allows $`3t\,2^{tm}`$ bits for the valid table whose existence follows from oddness. The statement concerns existence without an efficiency requirement. Constructing the table is outside the comparison.
