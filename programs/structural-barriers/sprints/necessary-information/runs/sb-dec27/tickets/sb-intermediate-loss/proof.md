# Counting disputed requests at each row

**Candidate theorem.** On the [regular linear families used for one mistake](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-miss/proof.md), allowing $`m^2`$ wrong rows still forces a report of $`h-o(h)`$ bits. For every integer cap $`s(h)\to\infty`$ this holds at every sufficiently large $h$. In fact the same conclusion holds for every nonnegative integer allowance $`b=o(e^m)`$. Any fixed fractional saving makes average success tend to zero, even on permutations.

Use the exact same [lift, switches and completion](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#a-regular-lift). Take $m$ maximal with $`n=2^{m^3}\le s(h)`$ and $`n^8\le h`$. There are all singletons and $h$ distinct nonsingletons, called slots. Each slot contains $`D=\sum_{j=0}^{m^2}\binom{m^3}{j}`$ rows, each row occurs in $D$ slots, and each pair occurs at most once. In particular $`D\to\infty`$ and $`D\le s(h)`$. The separately optimized exact deterministic pair and singleton cost remains [half the table to leading order](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#one-common-decoder-for-the-pairs).

The supplier sees a word $`x\in[h]^h`$ and privately sends $h$ bits before the request. The observer sees these bits, the request $S$ and a table $`V\in\{0,1\}^h`$. It sends one fixed-length $q$-bit report including all control. The reader sees the report, $S$ and $`(x_u)_{u\in S}`$. All parties see the same independent public tape. For each word, table and request fixed before the draw, compare all late answers on that draw with $`V_{x_u}`$ at the corresponding rows. Success means at most $b$ mistakes on a slot or none on a singleton. Count repeated letters by row. Require probability at least $2/3$ of success. Descriptions and computation are free and all maps can be redesigned.

## Finite converse from a neighborhood bound

Let $`S_1,\ldots,S_h`$ be any slots on $h$ rows. For some integer $`1\le k\lt h`$, suppose **each** set of $k$ rows misses at most $M$ slots. Equivalently these rows have at least $`h-M`$ distinct neighbors in the incidence graph. No regularity is needed for the following step.

Let $`\alpha`$ be success averaged over an independent uniform permutation word $X$, uniform slot, uniform binary table and the public tape. Put

```math
B(h,L)=\sum_{r=0}^{L-1}\binom hr,\qquad
C=1+3\ln2,\qquad \beta=\frac Mh+\frac C{\ln(h/k)} .
```

For each integer $`2bk\lt L\le h`$,

```math
\boxed{\displaystyle
\alpha^2\le 2^{q-h}B(h,L)+\frac{h\beta}{L-2bk}.}
\qquad (1)
```

Thus a sequence of such incidence graphs with $`k=o(h)`$, $`M=o(h)`$ and $`bk=o(h)`$ suffices. The tolerance enters through the product of the allowed mistakes and the number of rows in the neighborhood test. We prove (1) even when the reader knows the whole word.

## Select pairs without discarding disputed indices

Fix the tape. Denote by $`a(x)`$ the supplier message and by $`p_{aj}`$ the success probability on an independent uniform table and uniform permutation of message $a$ at slot $j$, for nonempty message cells. Let $`\alpha_0`$ be the fixed-tape average with the original message weights.

Use [the equal-report pair argument](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/proof.md#two-tables-giving-the-same-report). For $a,j$, take a uniform table and independently resample within its report class, using the same permutation for both tests. Conditional on the word and class, both tables are independently uniform there. The joint success probability averaged over words and classes is at least $`p_{aj}^2`$ by convexity. In a class of size $c$, distance below $L$ has probability at most $`B(h,L)/c`$. Weighting each class by $`c/2^h`$ and summing over at most $`2^q`$ classes bounds the total near-pair probability by $`2^{q-h}B(h,L)`$.

Choose for each $a,j$ one equal-report pair of distance at least $L$ maximizing joint success on the cell. Let $`\Delta_{aj}`$ be the set of disputed table indices. Flag $j$ for a word of that cell exactly when both tests pass. If no pair qualifies, set no flag and take the empty dispute set there. These choices only witness counts inside the fixed-tape analysis. They do not change the input distribution. Writing $`G(x)`$ for the set of flags, we get

```math
\frac{\mathbb E_X |G(X)|}{h}
\ge\mathbb E_{a,j}p_{aj}^2-2^{q-h}B(h,L)
\ge\alpha_0^2-2^{q-h}B(h,L).
\qquad (2)
```

For each flagged slot the two tables have the same reader observations at this word. Each row hitting a disagreement is wrong in at least one test. With $`u_i(x)=x^{-1}(i)`$, we therefore have both

```math
|\Delta_{a(x)j}|\ge L,\qquad
\sum_{i\in\Delta_{a(x)j}}\mathbf 1\{u_i(x)\in S_j\}\le 2b
\qquad(j\in G(x)).
\qquad (3)
```

## Count actual multiplicities

Fix a message $a$ and flag set $G$. For each table index $i$ define

```math
J_i=\{j\in G:i\in\Delta_{aj}\},\qquad
d_i(u)=|\{j\in J_i:u\in S_j\}|.
```

Here $`d_i(u)`$ counts **all** occurrences of row $u$ among these slots. It can be positive even when the word passes both tests. Summing (3) over slots gives for every word with these labels

```math
L|G|\le\sum_i |J_i|,\qquad
\sum_i d_i(u_i(x))\le 2b|G|.
\qquad (4)
```

Define the exceptional row set $`R_i=\{u:|J_i|\gt M+k d_i(u)\}`$. Then

```math
|R_i|\lt k .
\qquad (5)
```

Indeed, if $k$ exceptional rows formed $A$, at least $`|J_i|-M`$ slots of $`J_i`$ would hit $A$. Yet the sum of $`d_i(u)`$ over those rows would be strictly smaller than $`|J_i|-M`$. This is impossible since each hit contributes at least once. The set $`R_i`$ depends only on $a,G,i$ and the fixed tape.

Give each word one more label $`I(x)=\{i:u_i(x)\in R_i\}`$. For an ordinary index we have $`|J_i|\le M+k d_i(u_i(x))`$. For an exceptional index use $`|J_i|\le h`$. Consequently (4) gives

```math
(L-2bk)|G(x)|\le hM+h|I(x)|.
\qquad (6)
```

This uses every flag and every disputed index. No list of the wrong rows per slot is needed.

## Pay for the private message once

For fixed tape the label $`(a(x),G(x),I(x))`$ has at most $`8^h`$ values. Only the supplier message is sent. In any nonempty class $F$ with these labels, each inverse position indexed by $`i\in I`$ lies in the same set $`R_i`$ of fewer than $k$ rows. Other positions have at most $h$ choices. The inverse tuple determines a permutation. Hence

```math
|F|\le k^{|I|}h^{h-|I|},\qquad
|I|\ln(h/k)\le \ln(h^h/|F|).
```

Let $`F(X)`$ denote the class containing a uniform permutation. Each nonempty class contributes $`1/h!`$ to $`\mathbb E[1/|F(X)|]`$. By concavity of the logarithm and $`h!\ge(h/e)^h`$,

```math
\mathbb E|I(X)|\ln(h/k)
\le \ln(h^h 8^h/h!)\le Ch .
\qquad (7)
```

This covers arbitrary supplier partitions, including many tiny classes. Equations (6) and (7) give $`(L-2bk)\mathbb E|G(X)|\le h^2\beta`$. Combine with (2) and then average over the public tape, using $`\alpha^2\le\mathbb E[\alpha_0^2]`$. This proves (1).

## Use the lift before weakening the estimate

The [power inequality immediately before (7) in the lift proof](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#charge-the-full-supplier-budget) is important here. Set

```math
\gamma=e^{m-1},\qquad t=2n^3+(h\bmod n),\qquad
H=h-t,\qquad E=4n^4+t .
```

For any $k$ rows, let $`M_0`$ count core slots missing their core part before switches. The pinned choice of lift ensures $`(\gamma k/h)^{M_0}\le 2\cdot4^H`$. Indeed the potential bounds the corresponding term with base $`1+\gamma f_0`$, where $`f_0`$ is the core density, and $`\gamma k/h\le 1+\gamma f_0`$ because $`\gamma t/h\le1`$. Switching changes at most $`4n^4`$ slots and the remainder adds $t$. Thus whenever $`\gamma k/h\gt1`$ we can take

```math
\frac{M}{h}=\frac Eh+\frac{\ln4+(\ln2)/h}{\ln(\gamma k/h)} .
\qquad (8)
```

This applies on the very same final family, including every admissible choice of switches. In particular no union bound over redesigned codes and no new random lift are needed.

For $`b=o(e^m)`$ choose

```math
w=\tfrac12\ln\!\frac{\gamma}{b+1},\qquad
k=\left\lceil h e^w/\gamma\right\rceil .
```

Then $`w\to\infty`$ and $`w\le(m-1)/2`$. Since $`h\ge n^8\ge\gamma`$, eventually $`1\le k\lt h`$ and $`k/h\le2e^w/\gamma`$. We obtain

```math
\ln(\gamma k/h)\ge w,\qquad
\ln(h/k)\ge m-1-w-\ln2\ge w-\ln2,\qquad
2bk/h\le 4e^{-w}.
\qquad (9)
```

In particular $`E/h\le4/n^4+3/n^5`$ and $`\beta=O(1/w)`$.

## Report lengths and success

Write $`H_2`$ for binary entropy in bits. If $`0\lt z\lt1/2`$ and $`L-1\le zh`$ then $`B(h,L)\le2^{hH_2(z)}`$. Each string of weight at most $zh$ has product Bernoulli probability at least $`2^{-hH_2(z)}`$ for parameter $z$.

Suppose $`q\le(1-\epsilon)h`$ for fixed $`0\lt\epsilon\lt1`$. Take $z$ fixed as above with $`H_2(z)\lt\epsilon`$ and $`L=\lceil zh\rceil`$. By (9) eventually $`L-2bk\ge zh/2`$. Equation (1) yields

```math
\alpha^2\le 2^{-h(\epsilon-H_2(z))}+2\beta/z=o(1).
\qquad (10)
```

For the required pointwise guarantee, $`\alpha\ge2/3`$ since all tested inputs are legal and independent of the tape. Instead take $`z=2bk/h+9\beta/2`$ and $`L=\lceil zh\rceil`$. Eventually $`z\lt1/2`$ and the second term of (1) is at most $2/9$. Thus

```math
q\ge h(1-H_2(z))-\log_2(9/2).
\qquad (11)
```

At $`b=m^2`$ we have $`w\sim m/2`$ and $`z=O(1/m)`$. Equation (11) gives $`q\ge h-O(h\log m/m)`$. A constant padded supplier message and a report of the entire table use exactly $h$ report bits. They answer all rows, including repetitions and singletons, with zero error. This settles the claimed optimum to first order.

## Where the two earlier estimates stop

* The [one-error proof](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-miss/proof.md#keep-one-group-of-disputed-indices) keeps a common avoided group of size at most $`h/(4b)`$. Even at that size its error term in (3) is at least $`8b(1+\ln16)/(m-1)`$, already vacuous at $`b=m^2`$. This loss is in that bound. Counting (4) retains the full distance $L$.
* At our $k$ for $`b=m^2`$, the weakened [estimate (7)](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#charge-the-full-supplier-budget) gives an upper bound tending to $1/2$ for the missed fraction. It replaced $`M_0\ln(h/k)`$ by $`h\ln(h/k)`$. Equation (8) keeps the actual multiplier and gives $`O(1/m)`$. Even the weakened estimate would suffice for the qualitative ticket answer with $`k=\lceil h e^{-\sqrt m}\rceil`$, giving $`\beta=O(1/\sqrt m)`$ and $`bk=o(h)`$.
* In the [fixed-fraction regime](https://github.com/amcnamara/research-complexity/blob/51ff5a97f9727a85d2dce8303fa0671a7e9ed85d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-loss/proof.md), $`\lfloor D/16\rfloor`$ errors suffice for a positive saving. Here $`D\ge\binom{m^3}{m^2}\ge m^{m^2}`$. At that allowance the conditions $`bk=o(h)`$ and $`\gamma k/h\gt1`$ cannot both hold. The argument leaves a gap between the two error scales.
