# Two short observations can force the original word

**SOURCE · obstruction at [source](../../../../../../OBLIGATIONS.md).** The [previous exchange](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md) extends the same replacement to several machines by fixing their local histories at the boundaries of tiles. A proposed extension to the full scale would let many different donors supply parts of one large interval. The following observations together leave **no different nearby word**, even if one discards all conditions on donors and uses just the indicated values. One observation uses a short list of sums on a fresh strip. The others use an integer sum of squares on each of several folded strips.

## Addressing

Use the [same field marginal](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md#a-larger-read-allowance-at-fixed-exponents). Write

```math
\begin{aligned}
&N=2^n,\quad B=N/2,\quad F=0^B,\quad 0\lt\mu\lt1/8,\quad S=\lfloor N^\mu\rfloor,\quad L=\lceil\log_2 S\rceil,\\[0pt]
&Z=SL,\qquad q=\lfloor(\log_2 Z)/2\rfloor-8,\qquad Q=2^q,\qquad D=Q^2,\qquad 2^{16}D\le Z\lt 2^{18}D.
\end{aligned}
```

Here $\mu$ is fixed rational. All assertions are for sufficiently large $n$. The argument is pointwise in the $D$ independent fair seed bits. No conditioning or change in the source is made. Each $Fy$ is a genuine YES. In the binary AND, OR and unary NOT basis with free inputs, fan-out and output selection, the [packed lookup](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes) costs at most $`S/4096+o(S)`$ gates. Field evaluation costs $`O_\mu(n^2)`$ and one high-bit gate imposes the prefix. Propagating constants gives the same decision here for free or unit-cost constants, including either constant output for these large thresholds. The two full-domain decider conventions can each be used below.

Divide $y$ into consecutive **slabs** of $D$ entries. An address has slab number $u$, then $q$ bits $v$, then $q$ argument bits $x$. Use vector addition over the binary field for all address translations. A symbol is

```math
y(u,v,x)=U_{x,P_{u,v}(x)} .
```

The high word gives padded coefficient groups of the field polynomial of degree at most $`d=\lceil4/\mu\rceil`$. The argument only needs three properties of this convention.

1. At fixed $x$, evaluation is affine in the high bits. A nonzero difference of high words gives a nonzero polynomial, hence at most $d$ roots.
2. Varying the lowest $2q$ high bits varies at least one complete coefficient. For $`x\ne0`$ the possible evaluations therefore fill the field, with any other bits fixed.
3. The low argument $0$ can be handled separately.

In particular the order of the coefficients does not matter. The computation below does not need a supplied table of field multipliers.

## Folds and periods

Fix a power of two $`g=2^\ell\ge4`$. Take

```math
p=g^5,\qquad k=32\ell,\qquad m=2^k=g^{32},\qquad r=\sqrt m=g^{16}.
```

These are constants while the length grows. Require $`pk\le q`$. In the lowest $q$ bits of the slab number use $p$ disjoint bands of $k$ consecutive bits. Let $`A_j`$ be the subspace of slab differences supported on band $j$. A fold in direction $j$ puts the $m$ letters at slabs in one coset $G$ of $`A_j`$ on the same work cell for each fixed $v,x$. Its column sum and single integer observation are

```math
b_j(y;G,v,x)=\sum_{u\in G}y(u,v,x),\qquad
E_j(y)=\sum_{G,v,x} b_j(y;G,v,x)^2 .
```

Symbols in sums are ordinary integers. There are $B/m$ columns and $`E_j\le mB`$.

For each direction and each $`x\ne0`$, use just the **first $Q$ slabs** to find all period pairs $`(h,a)`$, with $h$ any $q$-bit vector and $`a\in A_j`$, satisfying

```math
y(u+a,v+h,x)=y(u,v,x)\qquad(0\le u\lt Q,\ \text{all }v). \qquad (1)
```

This is a binary subspace, as the sample is closed under the translations. Every such pair is a period on the **whole** reference word at this $x$. Indeed the field argument in the second seed index changes by the same additive difference at every address. On the sample it visits all starting values by property 2, so the entire row of the seed is invariant under that difference. This reasoning includes accidental symmetries of the seed.

Project the period space onto $h$. Whenever its dimension is at least $k$, choose a deterministic $k$-dimensional subspace $`H_{j,x}`$ of the projection and record its basis. Use an exceptional flag instead at $x=0$ or if the dimension is too small. At most $`1+d(m-1)`$ arguments per direction need the flag. To see this, take the linear map from the $`q+k`$ translation bits to the $q$ bits of evaluation difference. Its kernel has dimension at least $k$ and consists of period pairs. The projection of this kernel is injective unless some $`a\ne0`$ alone has evaluation difference zero. Apply property 1 to each of the $m-1$ choices.

For any ordinary $x$ the planted column sums are **constant** on each coset of $`H_{j,x}`$. Given $h$ in it, pair with a suitable $a$ in (1). The translation by $a$ permutes the slabs of $G$. Summing (1) across $G$ proves the assertion.

## What the fresh strip supplies

For direction $j$ partition $v$ by its highest $`\log_2 r`$ bits. Let $V$ consist of differences zero on these bits. Its intersection with $`H_{j,x}`$ has dimension at least $`k-\log_2 r=\log_2 r`$. Choose a deterministic subspace $`K_{j,x}`$ of that dimension inside the intersection. For every ordinary $x$ and each slab $u$, send the sums of the letters on each coset $C$ of $`K_{j,x}`$,

```math
s_j(y;u,C,x)=\sum_{v\in C}y(u,v,x).
```

These are $r$-element subsets entirely inside single contiguous blocks of $D/r$ entries. At flagged arguments send all the bits instead. The basis descriptions and all flags are included once for the word. Fix all orders deterministically. A candidate word is tested with its **own** periods on the same sample. Agreement requires matching the basis descriptions and flags, so the same sums are used. If a candidate has too many flags, a special failure bit separates it from every reference.

There is one more observation for each slab. Choose a binary Toeplitz matrix with $`a_0=D/g^2`$ rows and $D$ columns such that every nonzero vector in its kernel has Hamming weight greater than $`D/g^4`$. Send the binary product with the slab. All divisibilities hold eventually.

For existence choose independent fair bits $`t_h`$ on diagonals, with entry $`t_{b-c}`$ at row $b$ and column $c$, starting at zero. For any fixed nonzero vector whose first one is at $`c_0`$, the successive output bits expose fresh bits $`t_{b-c_0}`$ in increasing order. Other contributions use smaller indices. Thus the chance of zero product is $`2^{-a_0}`$. With $`\delta=g^{-4}`$, the number of vectors of weight at most $`\delta D`$ is bounded by

```math
2^{D H_2(\delta)}\le 2^{D\delta\log_2(e/\delta)}\lt 2^{D/g^2} .
```

Here $`H_2`$ is binary entropy. The first inequality follows by summing the Bernoulli weights at bias $\delta$, using the smallest weight in that range. The last follows from $`\log_2(e g^4)\lt g^2`$ for the stated $g$. A union bound gives the matrix. This is the parity-check version of the classical [random Toeplitz code construction, problem 3(d)](https://people.csail.mit.edu/madhu/FT04/psets/ps2.pdf#page=2).

Apart from the $`O_g(Qq)`$ common description, the fresh strip sends per slab at most

```math
D/g^2+p(k+1)D/r+O_{g,\mu}(Q) \qquad (2)
```

bits. Here $k+1$ suffices even at sum $r$. The fraction in (2) goes to zero by taking $g$ large and then the length large. The costs of assembling and transmitting the bits are separate issues.

## A quantitative intersection bound

**Claim.** For every planted $y$, a binary word $z$ with the same fresh observations and the same $p$ folded integers must satisfy

```math
z=y\qquad\text{or}\qquad
\mathrm{dist}(z,y)\gt (p+1)D/g^4\gt gD . \qquad (3)
```

Fix $j,G,x$ and an ordinary coset $C$. Summing the fresh observations across $u$ gives equal totals of the old and new column sums on $C$. The old sum $b$ is constant there. Writing $`b'_v=b_j(z;G,v,x)`$, the increase of energy on this piece is

```math
\sum_{v\in C}\big((b'_v)^2-b^2\big)
=\sum_{v\in C}(b'_v-b)^2+2b\sum_{v\in C}(b'_v-b)
=\sum_{v\in C}(b'_v-b)^2 .
```

The flagged pieces are identical. Therefore equality of the **one** integer $`E_j`$ forces every column sum in direction $j$ to be unchanged. In particular, a changed position in slab $u$ needs a second changed position at the same $v,x$ in a different slab of $`u+A_j`$. For distinct directions these other slabs are necessarily distinct because the bands are disjoint. At least $p+1$ slabs change. By the Toeplitz products, each changes in more than $`D/g^4`$ places. This proves (3).

In fact, for one fixed changed $v,x$ the support on the slab indices has at least $`2^p`$ points. Partition by the first band. At least two slices are nonempty. Each nonempty slice still has a partner for every point along each remaining band, so induction gives $`2^{p-1}`$ points per nonempty slice. Thus $p+1$ in (3) can be replaced by $`2^p`$. The weaker estimate already suffices.

For every fixed $`C_0\gt0`$, choosing $`g\gt 2^{18}C_0`$ rules out every other word within $`C_0 Z`$, with no restriction at all on the shape of the changed set. In particular no nearby NO survives. This conclusion is about the intersection. The algebra imposes no limit on how many donors a proposed exchange uses, or whether its replacements come from the field law at all.
