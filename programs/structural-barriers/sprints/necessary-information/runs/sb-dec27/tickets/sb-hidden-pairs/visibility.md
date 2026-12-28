# How much of the matching must be visible?

This consequence of the hidden comparison sharpens the scheduling decision. It was derived after the [forecast](prediction.md).

Suppose an early label $Z$ arrives with the first replies. It is generated from the uniform matching $M$ alone by an arbitrary specified channel, with its own independent randomness. The observer still gets the entire matching after commitment. If $`H(Z)=o(n\ln n)`$ at every fixed slack, the limiting cost is unchanged from [equation (7)](limits.md). Entropies here are in nats. Thus even a linear number of bits describing the matching cannot change this price. The order is sharp for a strict leading saving since sending the full matching uses $`\ln((n-1)!!)+O(1)=\tfrac12 n\ln n+O(n)`$ nats and attains the visible coefficient by [the comparison after (12)](limits.md#evaluation-at-the-assigned-crossover).

The label restriction matters. For example, disclosing the actual flips would take at most $n$ bits and would turn every early hint into truth. The theorem concerns information about the matching itself.

## Conditioning the simulation

First allow a finite label based on matching and flips, independent of the word, coins and paid noise given these variables. For $`P_z=\mathcal L(F\mid Z=z)`$ and product reference $Q$ set

```math
\bar d=\sum_z\Pr(Z=z)D(P_z\Vert Q)=d+I(F;Z). \qquad (13)
```

To run a labelled protocol in the product experiment, sample the **virtual** label independently according to its marginal, revealing it to the virtual selector with the first records. At label $z$ apply [the coupling](transport.md#a-coupling-with-the-right-conditional-marginals) and [simulation](simulation.md) with $`P_z,Q`$. The real product experiment is independent of that label. In virtual coordinates the permutation and mask still give the required uniform law for every permutation, even if the label names specific ladders. Sample the late virtual matching conditional on the label and the virtual flips. Its law may now be nonuniform among compatible matchings. It has no further dependence on the words or paid data. All steps of (6) therefore still apply.

The excess pointwise error is at most $`\sqrt{\bar d/n}`$ by averaging (5) and concavity of the square root. In particular the total number of flipped ladders can be disclosed at selection without changing (7), since it uses at most $`\ln(n+1)`$ nats and (1) bounds $d$. For any $`\bar d=o(n)`$, in (9) use an even remainder at least $`\sqrt{n\bar d}/\gamma`$, tending to infinity and still $`o(n)`$. This proves the same lower bound. The matching upper bound ignores the label.

## Matching labels and alternating cycles

Now impose the matching-only label hypothesis. Write $`n=2N`$, $`q(1)=p`$, $`q(0)=1-p`$. For a fixed matching $m'$ the likelihood of its flips relative to $Q$ is

```math
L_{m'}(f)=\prod_{\{i,j\}\in m'}
\frac{\mathbf 1\{f_i=f_j\}}{q(f_i)}.
\qquad (14)
```

For two matchings $`m',m''`$ let $C$ count components of the multigraph given by their union, retaining doubled edges as two-cycles. In each alternating cycle all bits must be equal. For either bit value the product probability cancels all denominators, since there are as many edge occurrences as vertices. This proves the first identity below. For the second, take independent posterior matchings given $z$, and put $`L_z=\mathbb E[L_M\mid z]`$. This is the density of $`P_z`$ because the label depends only on the matching.

```math
\mathbb E_Q L_{m'}L_{m''}=2^{C(m',m'')},\qquad
D(P_z\Vert Q)\le\ln\mathbb E_Q L_z^2
=\ln\mathbb E_{M',M''\mid z}2^{C(M',M'')}. \qquad (15)
```

The inequality is Jensen applied to $`\mathbb E_{P_z}\ln L_z`$. We need to control the effect of restricting the matching law. With one fixed matching and an independent uniform matching $U$, for $`t\ge1`$,

```math
\mathbb E t^{C(m',U)}
=\prod_{j=0}^{N-1}\frac{t+2j}{1+2j},
\qquad
\mathbb E n^{C(m',U)}\le (4\mathrm e)^N. \qquad (16)
```

Remove a fixed edge of $m'$. The uniform matching also has that edge with probability $`1/(2N-1)`$, giving one component. Otherwise connect the two remaining partners on deletion, preserving the component count. The residual matching is uniform in each case by symmetry. This gives the recurrence including the empty base. At $`t=n`$, bound the numerator by $`(2n)^N`$ and the denominator below by $`N!\ge(N/\mathrm e)^N`$.

Write $`p_z=\Pr(Z=z)\gt0`$. The posterior density of $`M''`$ relative to uniform is at most $`1/p_z`$. Condition on $`M'`$ in (16) and use concavity of the power $`\ln2/\ln n`$ to bound (15). Averaging yields

```math
\bar d\le\frac{\ln2}{\ln n}
\left(N\ln(4\mathrm e)+H(Z)\right). \qquad (17)
```

This is sublinear under the stated entropy condition. Equations (13)–(17) prove the claim. The argument uses the matching posterior only to price its influence on the **early** law. Giving the selector the full matching and arguing from a typical conditional schedule would bypass the information constraint.

The conclusion concerns the order of early description length for a change of limiting price. It gives no exact tradeoff at positive fractions of full matching entropy and makes no assertion about labels computed from paid replies or from the observer's unknown word.
