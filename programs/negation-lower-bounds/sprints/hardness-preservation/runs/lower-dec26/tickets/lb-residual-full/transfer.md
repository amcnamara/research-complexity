# A growing number of positive outputs on the full source

The embedding permits the output of each shorter word to be used alongside some unrestricted positive signals that see every source bit. Here we quantify how many. This part uses the seed's positive circuit approximation. It imposes no bound on the number of essential variables in any of the extra signals.

Fix the number $L$ of sampled images. Write $U$ for their union and $`R_z`$ for a product mask of density $z$. Use the [same parameters](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/result.md#the-claim-and-its-witnesses), in particular $`c=\Theta(k/\log m)`$ and $`k=\Theta(\sqrt m)`$. Logs are binary. Let $N$ bound positive binary circuit size, and write

```math
e=\lceil\log m\rceil,\qquad
w=\lceil\log(N+2)\rceil+4e .
```

There is a constant $`C_L`$ such that for $`0\lt z\lt1`$ and

```math
z\ge C_L\max\{w/c,\sqrt{e/c}\} \qquad (11)
```

we have uniformly for every such circuit $g$,

```math
\Pr[g(U)=1]\le \Pr[g(R_z)=1]+O(m^{-2}). \qquad (12)
```

The useful feature is the **first power** of $`w/c`$ in the density. Using the final minterm count at width $w$ directly would instead require $`z^2`$ of order $`w/c`$. We close only the output again at a much smaller width.

## First approximation at every gate

We record the parameters of the [approximation proof](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#sparse-unions-and-a-positive-test) since the density here may go to zero. At width $v$ set

```math
T_v=16ve,\qquad A_v=64T_v/z,\qquad a_v=A_v Lk/m .
```

The following facts apply at $`v=w`$ and $`v=e`$ with the same density $z$.

* Starting with any monotone label whose minterms have size at most $`2v`$, add the term on $S$ whenever $`|S|\le2v`$, the current label rejects $S$ and the probability of rejecting $`R_z\cup S`$ is at most $`m^{-8v}`$. At most $`(m+1)^{2v}`$ additions are possible. Each costs at most $`m^{-8v}`$ probability of new acceptance on $`R_z`$.
* At closure, the number of minterms of size $`d\le 2v`$ is at most $`A_v^d`$. Otherwise let $M$ be a uniform such minterm and maximize $`A_v^{|C|}\Pr[C\subseteq M]`$ over $`|C|\le d`$. A maximizing $C$ is a proper subset of a minterm by comparison with the empty set. Conditional on $`C\subseteq M`$, every specified $i$-set is contained in $`M\setminus C`$ with probability at most $`A_v^{-i}`$. The [product sampling argument](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate) gives failure probability at most $`4^{2v}2^{-T_v}\le m^{-8v}`$ for $`R_z`$ to contain some member of that support. This forces acceptance of $C$, a contradiction. In that calculation the $`T_v`$ masks have density $`z/T_v`$ and the per-step loss estimate at current size $j$ uses $`(T_v/z)^j A_v^{-j}=64^{-j}`$. No positive lower bound on $z$ was used.
* A fixed $d$-set lies in $U$ with probability at most $`(Lk/m)^d`$ when $`d\le c`$ by interpolation. Thus removing every term above size $v$ costs at most $`\sum_{d=v+1}^{2v}a_v^d`$ probability of lost acceptance on $U$.

Choose $`C_L`$ sufficiently large. Then (11) implies $`2w\le c`$, $`a_w\le 1/4`$ and $`a_e\le z/2`$, since $`a_v=O_L(v/(zc))`$.

Apply the binary gates to their child labels starting with the original inputs and constants. Close and trim to width $w$ at each gate. Before closure each AND or OR has witnesses of size at most $`2w`$. By monotonicity, if no gate makes a local error of one sign then neither does the output. Sum each sign separately over the DAG. For the resulting label $H$,

```math
\begin{aligned}
\Pr[g(U)=1,\ H(U)=0]&\le 2N(1/4)^{w+1},\\[0pt]
\Pr[g(R_z)=0,\ H(R_z)=1]&\le N(m+1)^{2w}m^{-8w}.
\end{aligned}
```

Both are $`O(m^{-4})`$ by the choice of $w$. Shared gates are counted once. Labels consisting of an input or a constant satisfy the counting bounds directly.

## A second closure only at the output

Trim $H$ further to terms of size at most $e$. The **total** new error on $U$ is at most $`\sum_{d=e+1}^{w}a_w^d=O(m^{-2})`$, with no multiplier $N$. Trimming retains a subset of the previous minterms. Close this one label at width parameter $e$, producing $`H_*`$. The extra error on $`R_z`$ is at most $`(m+1)^{2e}m^{-8e}`$. The second closure needs no further trimming.

If $`H_*`$ is constant, its acceptance probabilities agree under both laws. Otherwise, for shortest term size $`d\ge1`$,

```math
\Pr[H_*(U)=1]\le\sum_{i=d}^{2e}a_e^i
 \le \frac{(z/2)^d}{1-z/2}
 \le z^d\le\Pr[H_*(R_z)=1].
```

This proves (12) by the two error comparisons. The large and small widths serve different purposes. Only the first approximation must withstand a union over all the gates.

## One interval for all outputs

Use the [embedding](embedding.md) with a small fixed upper density $`p_*`$, uniformly for $`u\in[p_*/2,p_*]`$. Its constants, including $L$ and the success lower bound $`\kappa`$, can be chosen for this entire range by [the masking proof](groups.md). The lists themselves can be selected after choosing $u$. For a sufficiently small constant $`\gamma\gt0`$, allow $b$ positive outputs $`G_i`$ on the full source word from a joint circuit of size $N$, where

```math
1\le b\le\gamma\min\{c/w,\sqrt{c/e}\}. \qquad (13)
```

Divide the density range into $`T=\lceil4b/\kappa\rceil`$ equal steps. With $`\mu_i(u)=\Pr[G_i(R_u)=1]`$, some successive pair $`u,u'`$ satisfies

```math
\sum_{i=1}^b(\mu_i(u')-\mu_i(u))\le b/T\le \kappa/4.
```

Choose this $u$ and $`z=(u'-u)/(1-u)`$. Then $`z\ge p_*\kappa/(10b)`$, so (11) follows by choosing $`\gamma`$ small enough. In the embedding experiment $`R',U'`$ still have independent product and image-union laws. Conditional on $`R'`$ use (12) on the positive circuit $`x\mapsto G_i(R'\cup x)`$. Integrating, the union with a fresh $z$-mask has density $`u'`$. Monotonicity therefore gives

```math
\Pr[G_i(R'\cup U')\ne G_i(R')]
 \le\mu_i(u')-\mu_i(u)+O(m^{-2}).
```

Summing costs at most $`\kappa/4+o(1)`$. Thus some interval supporting (5) has all $b$ outputs constant throughout. For zero outputs (5) suffices directly. The cost is the actual joint size, even though the probability estimate can be applied separately to each output.

At $`N=n^A`$ with any fixed $`A\gt0`$, the right side of (13) has order $`c/\log n=\Theta(\sqrt{\log\log n})`$. In particular a growing number of arbitrary positive controls is covered at the ambient polynomial price. The proof is a size argument. It makes no uniformity or depth assumption.
