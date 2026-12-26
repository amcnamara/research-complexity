# Pricing probes of individual input bits

A separate tree **producing one bit of a name** can still read a full residual or a full row in the [assigned model](proof.md#exact-encoding). What if a tree also reads single bits of the original input? The following comparison keeps the relation, public labels, root and reporting rule fixed.

Allow the single decoder at a label to mix its initial view, $r$ block rows, $`\ell`$ additional residuals and $d$ individual input-bit probes, with arbitrary adaptive choices. We may even give the entire target $b$ to every decoder. Keep pointer functions unrestricted. For $`t\ge384`$ and $`L=|W|`$ the following is necessary.

```math
\log_2(L-1)+\ell+2+\frac{2}{5}r+\frac{256}{5}\frac{d}{t}
\ \ge\ \frac{39}{160}t . \qquad (6)
```

In particular, if $`\log_2 L+r+\ell=o(t)`$, the depth in individual input bits is $`\Omega(t^2)`$. With only individual bit queries, the requirement is of order the full input length even for a polynomial number of labels. This is a decoder bound. It charges the **depth of one tree returning the entire answer**.

## Why the linear span needs a neighborhood

Even when a direction is outside the current span, a previously observed raw bit can determine one of the two new residual bits. For example, with targets known and no directions observed, consider a tag supported on one bit at one site. At any other row a single matrix entry determines the corresponding coordinate of its residual. Two entries determine the whole pair. One can lose rows much faster than the number of full row queries.

Let $`H\ge3`$ be an integer. At each prefix let $S$ be the linear span of the tags whose residuals have been obtained. The initial observation counts here, since the affine offset $b$ is already free. Track the set

```math
U(S)=S+\{e:\mathop{\mathrm{wt}}\nolimits(e)\le H\},\qquad
V=\sum_{j=0}^{H}\binom{3t}{j},
```

where weight counts **bits**. Initially, before the observation at the label's tag, $`S=\{0\}`$. Under the uniform input, the probability that any tag of this initial ball is valid is at most $`V\rho^t`$ with $`\rho=3/4`$. This counts the **same event once across all labels**, before conditioning on $b$.

Fix $b$ and the prefix of one label. Each previous full residual fixes a linear evaluation in every row. Each raw block bit fixes an individual entry. Use the original independent row distribution conditioned on exactly these equalities, justified by replay. For a fixed tag $`z\notin U(S)`$ chosen at this prefix, discard the paid full rows and every row with at least $`H-2`$ raw block bit probes. At least

```math
G=\left(t-r-\left\lfloor\frac{d}{H-2}\right\rfloor\right)_+
```

rows remain. In such a row $i$, for either output coordinate let $J$ be the set of raw entry positions seen in that coordinate. Write $`p_i`$ for deletion of the three diagonal coordinates. The observation vectors for this coordinate span

```math
p_i S+\mathop{\mathrm{span}}\nolimits\{e_j:j\in J\},
```

where $`e_j`$ are coordinate vectors. If $`p_i z`$ belonged to that span, $z$ would differ from some element of $S$ on at most $`|J|+3\le H`$ bits. This contradicts the choice of $z$. Thus both coordinate values of $`B_i z`$ are fresh uniform bits. They remain independent because the prefix imposes separate equalities on each coordinate and each row. Again the conditional probability that $z$ is valid is at most $`\rho^G`$.

Each of the $`\ell+1`$ residual queries, counting the label's own view, adds at most $`2^{j-1}V`$ new tags to the neighborhood at observation number $j$. Indeed the new part lies in a translate of the old neighborhood. Before the reply all these tags are fixed and outside the old neighborhood. As in [the prefix count](proof.md#charge-a-direction-at-its-first-appearance), sum over the disjoint events of reaching this observation. Raw probes and full row queries do not change the neighborhood. At a leaf add one candidate if the actual answer is still outside it.

Sum over the labels only after integrating over the initial target. We obtain the finite inequality

```math
1\le V\rho^t+(L-1)\big((2^{\ell+1}-1)V+1\big)\rho^G
\le (L-1)(2^{\ell+1}+1)V\rho^G . \qquad (7)
```

If even the initial residual is absent and no residual is allowed, the first upper bound is simply $`V\rho^t+(L-1)\rho^G`$. Repeated probes, unused branches and labels sharing the same observation cause no change.

## Numerical bound

Set $`H=\lfloor t/64\rfloor`$. Then $`H-2\ge t/128`$ for $`t\ge384`$. Weighting binomial coefficients by powers of $`1/128`$ gives

```math
V\le 128^H(129/128)^{3t},
\qquad V^{64}\le\big(128(129/128)^{192}\big)^t\lt 2^{10t}.
```

The strict comparison is integer arithmetic. Also $`\log_2(4/3)\gt2/5`$ by raising to the fifth power. Taking logarithms in (7),

```math
\frac25(t-r-128d/t)\le \frac25 G
\le\log_2(L-1)+\ell+2+\frac{5}{32}t.
```

Rearranging proves (6). In particular the linear charged bound cannot be evaded by replacing the decoder’s full replies by a subquadratic total of individual bit probes when the other charges are sublinear. The proof uses neither a small certificate assumption for validity nor an identification of a full reply with one input bit.
