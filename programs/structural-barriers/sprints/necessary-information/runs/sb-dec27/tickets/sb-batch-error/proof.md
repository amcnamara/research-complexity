# Nearly the whole table is necessary with simultaneous batch success

**Candidate theorem.** Take the [regular linear family of sb-linear-batches](https://github.com/amcnamara/research-complexity/blob/0d8d6c9b51ad2d2a7eb083e44a423a5013a25ebd/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md) for any integer cap $`s(h)\to\infty`$, on every sufficiently large $h$. Keep every singleton and exactly $h$ distinct nonsingletons. Their common size and every row's nonsingleton degree are the same $`D\to\infty`$ with $`D\le s(h)`$. No pair occurs twice. The optimal public-coin report for the full family and the independently optimized exact deterministic report for its pairs and singletons satisfy

```math
Q_B^{\mathrm{pub}}=h-o(h),\qquad Q_P^{\mathrm{det}}=h/2+o(h).
\qquad (1)
```

In fact for every fixed $`\eta\in(0,1)`$, a report of at most $`(1-\eta)h`$ bits has **vanishing average simultaneous success** on the independent uniform inputs below.

The word $`x\in[h]^h`$, binary table $`V\in\{0,1\}^h`$ and legal request $S$ are fixed before an independent public tape is drawn. The supplier, knowing only $x$ and the tape, sends $h$ private bits to the observer. The observer sees those bits, the tape, $S$ and $V$, then sends a fixed $q$-bit report. The reader sees the tape, $S$, the addressed entries $`(x_u)_{u\in S}`$ and the report. Success means that for **every** choice $`u\in S`$ after the report it returns $`V_{x_u}`$ correctly on that same tape. The required probability is at least $2/3$ on every fixed input. Descriptions and computation are free.

## A finite bound from missed requests

Write $`S_1,\ldots,S_h`$ for the nonsingletons and $M(A)$ for the number disjoint from a set $A$ of rows. Assume that for every nonempty $A$ we have

```math
M(A)/h\le u+v\ln(h/|A|),\qquad u,v\ge0 .
\qquad (2)
```

Use independent uniform choices of a permutation word $X$ of $`[h]`$, a slot $`J\in[h]`$ and a table $V$, all independent of the tape. Let $`\alpha`$ be the probability of simultaneous success, averaging over these inputs and the tape. Put

```math
\beta=u+v(1+2\ln2),\qquad
B(h,L)=\sum_{r=0}^{L-1}\binom hr .
```

For every integer $`1\le L\le h`$,

```math
\boxed{\displaystyle
\alpha^2\le 2^{q-h}B(h,L)+\frac{h}{L}\beta .}
\qquad (3)
```

The first term is a Hamming ball estimate on tables. The second uses only the request family. We prove (3) for each fixed tape with its own average success. The right side is tape independent, so averaging the resulting upper bound on success proves the displayed statement.

## Two tables giving the same report

Fix the tape. For a private message $a$ with a nonempty cell of permutation words, and slot $j$, write $`p_{aj}`$ for average simultaneous success on a uniform word in the cell and an independent uniform table. The observer's report partitions the tables into at most $`2^q`$ classes for this $a,j$.

Draw a uniform table $V$, and resample $`V'`$ uniformly from the same report class. Conditional on the report, the tables are independent uniform members of the class. Use the **same** independently sampled word in the cell for both. Conditional on the word and the report, if the success probability is $z$, the probability of success on both tables is $`z^2`$. Hence the unconditional probability of this joint event is at least $`p_{aj}^2`$ by averaging squares.

A class of size $b$ is selected with probability $`b/2^h`$. Within it the probability that the two tables have Hamming distance less than $L$ is at most $`B(h,L)/b`$, by fixing the first table. Summing over nonempty report classes yields

```math
\Pr\{\text{both successful and distance at least }L\}
\ge p_{aj}^2-2^{q-h}B(h,L).
\qquad (4)
```

The pair draw depends on $a,j$ and the tape only. Thus for each $a,j$ one can fix two tables of distance at least $L$ giving the same report, with simultaneous success on both for at least the fraction on the right of (4) of the cell. Indeed maximize that fraction over eligible pairs. If none exist take a null choice with fraction zero. These pairs are proof witnesses only. No input depends on the tape in the success requirement.

For a word $x$ giving message $a$, let $G(x)$ consist of the slots whose chosen pair is non-null and on which $x$ succeeds simultaneously for both tables. Denote the fixed-tape average success by $`\alpha_0`$. Average (4) over messages with their permutation probabilities and over uniform slots. Since $`\mathbb E p_{aJ}^2\ge\alpha_0^2`$,

```math
\alpha_0^2-2^{q-h}B(h,L)\le\mathbb E_X |G(X)|/h .
\qquad (5)
```

## One refinement for every slot

Refine the permutation words by the label $`Y(x)=(a(x),G(x))`$, where $a(x)$ is the private supplier message. There are at most $`2^h\cdot2^h=4^h`$ such labels. Only $a(x)$ is communicated. The extra set records one success flag per slot for counting purposes.

In a nonempty refined cell $F$ let $G$ be its common set of slots and let $`A_i=\{w:\exists x\in F,\ x_w=i\}`$ be the row support of table index $i$. For $`j\in G`$, the two tables chosen for its message and slot must agree on every index hit by $`S_j`$ in this cell. For such an index choose one witnessing word and row. The same tape, report, request and word entries are seen by the reader for both tables. Simultaneous success requires its answer on this row to be correct for both. Thus every differing index has support disjoint from $`S_j`$. Each flagged slot misses at least $L$ indices. Counting missed incidences and applying (2) gives

```math
L|G|\le\sum_{i=1}^h M(A_i)
\le h^2u+hv\sum_{i=1}^h\ln(h/|A_i|).
\qquad (6)
```

Every permutation in $F$ gives a distinct tuple of inverse rows from $`\prod_i A_i`$. In particular each support is nonempty, and $`\prod_i|A_i|\ge|F|`$. Hence the sum of logarithms is at most $`\ln(h^h/|F|)`$. For a uniform permutation $X$ let $F(X)$ denote its refined cell. If there are $K$ nonempty refined cells, then $`\mathbb E[1/|F(X)|]=K/h!`$. By concavity of the logarithm,

```math
\mathbb E\ln(h^h/|F(X)|)
\le\ln(h^h K/h!)\le h(1+2\ln2)
\qquad (7)
```

using $`K\le4^h`$ and $`h!\ge(h/e)^h`$. This pays for the entire private message and the success flags once. Averaging (6) and dividing by $`h^2`$ gives $`(L/h)\mathbb E[|G(X)|/h]\le\beta`$. Combining with (5) proves (3).

## Apply the regular family

Take $m$ maximal with $`n=2^{m^3}\le s(h)`$ and $`n^8\le h`$. Put $`t=2n^3+(h\bmod n)`$ and $`E=4n^4+t`$. We use three conclusions of the pinned construction.

* Its [lift, switches and cyclic completion](https://github.com/amcnamara/research-complexity/blob/0d8d6c9b51ad2d2a7eb083e44a423a5013a25ebd/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#a-regular-lift) give exactly $h$ distinct nonsingletons, both degrees $`D=\sum_{b=0}^{m^2}\binom{m^3}{b}`$ and no repeated pair. In particular $`m^3+1\le D\le n\le s(h)`$.
* The [miss estimate (7)](https://github.com/amcnamara/research-complexity/blob/0d8d6c9b51ad2d2a7eb083e44a423a5013a25ebd/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#charge-the-full-supplier-budget) applies to **every** nonempty set of rows after the switches and completion. It is independent of any code. This is precisely (2) with

```math
u=\frac{E}{h}+\frac{\ln4+(\ln2)/h}{m-1},\qquad
v=\frac{1}{m-1},\qquad
\beta=\frac{E}{h}+\frac{1+\ln16+(\ln2)/h}{m-1}.
\qquad (8)
```

* Its [exact deterministic pair code and singleton lower bound](https://github.com/amcnamara/research-complexity/blob/0d8d6c9b51ad2d2a7eb083e44a423a5013a25ebd/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#one-common-decoder-for-the-pairs) give $`Q_P^{\mathrm{det}}=h/2+o(h)`$ with the full private budget and one common decoder. No randomized claim about the pair optimum is needed.

Here $`m\to\infty`$ and $`E/h\le4/n^4+3/n^5`$, so $`\beta=O(1/m)`$. For $`0\le z\le1/2`$ and $`L-1\le zh`$ the Hamming ball bound is $`B(h,L)\le 2^{hH_2(z)}`$, where $`H_2`$ is binary entropy in bits. For $`z\gt0`$ this follows by giving each string of weight at most $`zh`$ its product Bernoulli probability, at least $`z^{zh}(1-z)^{h-zh}`$. At zero the ball contains just the origin.

For fixed $`\eta\in(0,1)`$ and $`q\le(1-\eta)h`$, choose a fixed $`z\in(0,1/2)`$ with $`H_2(z)\lt\eta`$ and take $`L=\lceil zh\rceil`$. Equation (3) gives

```math
\alpha^2\le 2^{-h(\eta-H_2(z))}+\beta/z=o(1).
\qquad (9)
```

For the required pointwise success, averaging inputs fixed independently of the public tape gives $`\alpha\ge2/3`$. Taking $`z=9\beta/2\lt1/2`$ eventually and $`L=\lceil zh\rceil`$ instead in (3) gives

```math
q\ge h\bigl(1-H_2(9\beta/2)\bigr)-\log_2(9/2)
=h-O\left(\frac{h\log m}{m}\right).
\qquad (10)
```

Reporting the whole table costs $h$ bits. This proves (1) and the stronger converse (9).

## Why one fixed row is different

If correctness were required for each single row fixed in advance, a protocol for any family could ignore the supplier, use the tape to sample $`k=\lceil h/3\rceil`$ table positions uniformly without replacement, report those bits in order and use public fair guesses for unseen positions. Every fixed row is correct with probability $`1/2+k/(2h)\ge2/3`$.

For a permutation word and a batch of size $D$ the addressed indices are distinct. With independent guesses per unseen index the simultaneous success probability is at most $`((1+k/h)/2)^D`$. Indeed expand the product of the $D$ terms $`(1+\mathbf1\{\text{index sampled}\})/2`$. Any specified $b$ distinct indices all belong to the sample with probability at most $`(k/h)^b`$ by sampling without replacement. The bound on simultaneous success tends to zero for the growing batches in (1). In (6) the witness row can differ for each disputed index. The common success event is what makes all these tests valid.
