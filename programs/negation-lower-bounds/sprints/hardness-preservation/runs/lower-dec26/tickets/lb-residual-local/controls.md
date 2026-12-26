# A shared circuit that also sees the raw word

This extension is separate from the [elementary score argument](line.md#applying-it-to-an-arbitrary-fixed-projected-subtree). It keeps the same fixed seed and the simultaneous test of incomparable functions. It allows an unrestricted polynomial positive computation on the source in addition to the local answers.

**Claim.** Fix $`t,b`$ and $`\alpha\gt0`$. Allow $t$ arbitrary Boolean functions $`F_j`$ of the word, each ignoring at least $`\alpha k`$ coordinates, and $b$ bits $`G_i`$ computed by any joint polynomial-size positive DAG on the entire word. At every sufficiently large length some winner and loser agree on **all** $`t+b`$ bits. No Boolean function of these bits computes $h$ exactly. More quantitatively, the same proof works with joint positive size at most $`2^{\epsilon c}`$ for a sufficiently small fixed $`\epsilon\gt0`$ depending on the fixed parameters.

In particular this covers a polynomial positive decoder with access to the raw input and the $t$ arbitrary answers. Take the at most $`2^t`$ positive cofactors obtained by setting those answers to constants. This replication has constant overhead in the proof. It places no restriction on sharing or redesign of the original circuit. It also suffices to freeze the cofactors of each successive control for a fixed finite adaptive list, provided that each unrestricted bit at every fixed earlier transcript ignores the required number of source coordinates. One can expand all transcripts because their number is fixed.

## Preserving long private sets over a background

Use $`a,L,\beta`$ exactly as in [the line argument](line.md#a-line-of-losing-words). Take an independent product background $R$ of density $`u\in[0,p]`$ with $`p\gt0`$ a sufficiently small fixed constant. Except with probability $`o(1)`$ every qualifying support meets $R$ in fewer than $`k/12`$ positions. Indeed a union bound gives at most $`m^c2^k p^{k/12}=o(1)`$. The estimate is uniform in $u$.

The [row proof](rows.md) applies on $`R\cup U`$ with the following changes. Now a support inside this set has at least $`k/(3L)`$ positions in some row. When bounding violations of (4) expose $R$ as well as $`Y_i`$, and require $c$ outside points of the support **outside both** $R$ and $`Y_i`$. Their conditional covering probability is unchanged, since the other rows are independent of both. Use (1) at $`\delta=1/(3L)`$. Thus except with probability $`o(1)`$ each qualifying support $S$ inside $`R\cup U`$ has

```math
|S\setminus(R\cup Y_i)|\lt c
```

for a unique $i$. Uniqueness follows from $`s\gt k/12+3c`$ and the row intersection bound. The original images still supply every type.

Minimize $X$ among sets containing $R$ with a witness $`S_i`$ for each row as before. For the private sets use

```math
K_i=(S_i\cap Y_i)\setminus\left(R\cup\bigcup_{j\ne i}S_j\right).
```

They have size at least $`s-k/12-c-2(L-1)c\ge k/3`$ eventually, since outside $R$ each $`S_j`$ for $`j\ne i`$ meets $`Y_i`$ in fewer than $`2c`$ points. Their necessity and sufficiency follow by the same minimality argument, as no private point belongs to $R$. All the words in (3) now contain $R$.

Relabel by an independent affine map $`\phi`$ as in [the hitting proof](hits.md). Write primes for transformed sets. By the probability bound in [the line construction](line.md#a-line-of-losing-words), with probability at least $`\kappa=\beta/16`$ for all large lengths we can find the required rows for the $t$ functions inside

```math
[R',R'\cup U']. \qquad (12)
```

This bound holds before conditioning on any value of the positive controls. In particular $`\kappa`$ does not depend on how small $p$ is. The transformed background and the transformed row union remain independent with their original laws, by conditioning on the affine map. We will ensure that with probability greater than $`1-\kappa`$ all the controls are constant on (12).

## Sparse unions and a positive test

For any fixed $`\rho,z\gt0`$ with $`z\lt1`$ and any positive Boolean circuit $g$ on one word, we need the estimate

```math
\Pr[g(U)=1]\le\Pr[g(R_z)=1]+\rho+o(1). \qquad (13)
```

Here $`R_z`$ is a product set of density $z$. The estimate is uniform up to positive size $`2^{\epsilon c}`$ for a sufficiently small $`\epsilon\gt0`$ depending on $`L,\rho,z`$ and the seed parameters.

Here are details of the approximation input, following [the pinned density proof](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#an-estimate-with-a-multiplicative-constant) and [the product sampling proof](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate), which adapt [Cavalar, Kumar and Rossman v2, Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=7). A prescribed $d$-set lies in $U$ with probability at most $`(Lk/m)^d`$ for $`d\le c`$, by the same position assignment used in (4). Choose

```math
w=\lfloor\eta k/\lceil\log_2 m\rceil\rfloor,\qquad
T_0=16w\lceil\log_2 m\rceil,\qquad A=64T_0/z.
```

Choose $`\eta\gt0`$ fixed so small that $`2w\le c`$ and $`v=ALk/m\le\min(1/4,\rho/2)`$. We have $`w=\Theta(c)`$. At each binary gate combine the two labels by the same gate, then add any missing term on $S$ of size at most $`2w`$ whenever the current function rejects $S$ but rejects $`R_z\cup S`$ with probability at most $`m^{-8w}`$. Repeat to closure. Retain only minterms of size at most $w$. Start with the same inputs and constants.

For clarity, the closure bound used here is at most $`A^d`$ minterms at size $`d\le2w`$, before trimming. If more, put uniform mass on those minterms $M$ and maximize $`A^{|C|}\Pr[C\subseteq M]`$ over sets of size at most $d$. A maximum has $`|C|\lt d`$ by comparison with the empty set. Given $`C\subseteq M`$, the law of $`M\setminus C`$ gives each containment of $j$ specified points probability at most $`A^{-j}`$. The cited product sampling calculation with $`T_0`$ masks gives probability at most $`4^{2w}2^{-T_0}\le m^{-8w}`$ that $`R_z`$ contains none of its support. Closure forces the term on $C$, contradicting minimality.

Each addition contributes at most $`m^{-8w}`$ error on $`R_z`$ by monotonicity of the current function, since an error requires $`S\subseteq R_z`$ and rejection of $`R_z\cup S`$. There are at most $`(m+1)^{2w}`$ additions per gate. All minterms before trimming have size at most $`2w`$. The probability of any discarded minterm being contained in $U$ at a gate is bounded by $`\sum_{d=w+1}^{2w}v^d`$. By induction over the DAG and a union bound, the output label misses an actual acceptance on $U$ or gives a false acceptance on $`R_z`$ with respective errors $`o(1)`$ in the two experiments. Indeed the second sum of geometric terms is at most $`2(1/4)^{w+1}`$ per gate, allowing the stated exponential size with small enough exponent. Inputs and constants satisfy the label count directly.

If the final label accepts the empty set then $`g(R_z)=1`$ with probability $`1-o(1)`$. Otherwise that label accepts $U$ with probability at most $`v/(1-v)\le\rho`$. This proves (13). The constants in (13) can be chosen afresh after the line length and the number of rows have been fixed.

## One interval on which every positive control is constant

Assume $`b\gt0`$, and take a fixed integer $T$ with $`b/T\lt\kappa/4`$. Choose $`b\rho\lt\kappa/4`$ with $`\rho\gt0`$. Compare successive densities $`u_j=jp/T`$ for $`0\le j\le T`$. Write $`\mu_i(u)=\Pr[G_i(R_u)=1]`$. There is a deterministic $`j\lt T`$ with

```math
\sum_{i=1}^b(\mu_i(u_{j+1})-\mu_i(u_j))\le b/T .
```

Use that $`u_j`$ as the background density. For each control, condition on $`R'`$ and apply (13) to $`g(x)=G_i(R'\cup x)`$ with $`z=(u_{j+1}-u_j)/(1-u_j)`$. The union of $`R'`$ and a fresh $z$-mask has density $`u_{j+1}`$ with independent coordinates. Integrating, and using monotonicity between the endpoints of (12), gives

```math
\Pr[G_i(R'\cup U')\ne G_i(R')]
 \le\mu_i(u_{j+1})-\mu_i(u_j)+\rho+o(1).
```

The finite list of densities permits a common positive exponent in (13). Summing gives probability below $`\kappa`$ of any change. Thus there is one interval (12) supporting the line and on which all $`G_i`$ are constant. The case $`b=0`$ uses (8) directly. The winner and loser of the line agree on every bit, proving the claim.

In the K3 application $`c=\omega(\log n)`$, so this result holds for each fixed polynomial size exponent in $n$. The positive score test $`[S\gt d]`$ is one possible control. The argument also applies if arbitrary positive data processing is used at a fixed subtree, **provided each high leaf answer still ignores at least $`\alpha k`$ source bits**. An arbitrary high word with positive gates may depend through its remaining slots on all $m$ source bits. No such case is included by counting its fixed ones alone.
