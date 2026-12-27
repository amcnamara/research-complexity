# One wrong row still costs nearly the whole table

**Candidate theorem.** There is no universal positive fractional saving. In fact, for every integer cap $`s(h)\to\infty`$ the [regular linear family of sb-linear-batches](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md) on every sufficiently large $h$ satisfies

```math
Q_{\mathrm{one}}=h-o(h),\qquad Q_{\mathrm{pairs}}^{\mathrm{det}}=h/2+o(h).
\qquad (1)
```

There are all singletons and exactly $h$ distinct nonsingleton requests, called slots below. Their common size and every row's nonsingleton degree are $`D\to\infty`$ with $`D\le s(h)`$. Each pair of distinct rows belongs to at most one slot. The pair cost refers to all co-occurring pairs and singletons with exact deterministic answers. Optimize the two codes separately.

Keep the [information channels of sb-batch-loss](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-loss/proof.md). Fix a word $`x\in[h]^h`$, a binary table $`V\in\{0,1\}^h`$ and an allowed request $S$ before drawing the independent public tape. Knowing only the word and tape, the supplier sends $h$ private bits to the observer. The observer sees the private message, tape, table and request, and sends one fixed $q$-bit report including all control. The reader knows the report, tape, request and addressed entries $`(x_w)_{w\in S}`$. Its answers to the possible late choices of $`w\in S`$ are evaluated together against $`V_{x_w}`$ on this draw. Require probability at least $2/3$ of at most **one** wrong row on a slot and no wrong row on a singleton. Repeated letters count by row. All maps can be redesigned and work and descriptions are free.

We prove more. On the same family, any fixed fractional saving forces the average success probability to vanish, even with a growing allowance in the range below. The test already works on permutations.

## A finite error bound

Let $`S_1,\ldots,S_h`$ be the slots. Suppose their miss count satisfies, for every nonempty row set $A$,

```math
M(A)=|\{j:S_j\cap A=\varnothing\}|
\le h\bigl(u+v\ln(h/|A|)\bigr),\qquad u,v\ge0 .
\qquad (2)
```

Here $`\ln`$ denotes the natural logarithm. Allow up to $b$ wrong rows per slot for any integer $`b\ge1`$. Let $`\alpha`$ be average success on a uniform permutation word $X$, a uniform slot and a uniform table, mutually independent and independent of the public tape. Put

```math
\beta=u+v(1+2\ln 2),\qquad B(h,L)=\sum_{r=0}^{L-1}\binom hr .
```

For any positive integer $k$ with $`L=4bk\le h`$, every code satisfies

```math
\boxed{\displaystyle
\alpha^2\le 2^{q-h}B(h,4bk)+\frac{2h}{k}\beta .}
\qquad (3)
```

The proof interposes a choice of disputed indices between the [table-pair selection](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/proof.md#two-tables-giving-the-same-report) and the [support count](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-error/proof.md#one-refinement-for-every-slot) of the zero-loss argument. The new choice depends on the message and slot and is common to all retained words.

## Select two tables

Fix the public tape. For a nonempty supplier cell of permutations of message $a$ and slot $j$, let $`p_{aj}`$ be the success probability over an independent uniform member of that cell and uniform table. The report partitions the tables into at most $`2^q`$ classes. Draw a class with probability equal to its size divided by $`2^h`$, then two independent uniform tables in that class. Test the same word on both.

Conditioned on the word and the class the joint success probability is the square of the conditional success probability. Hence the average joint success is at least $`p_{aj}^2`$. In a class of size $c$, the chance that the tables differ in fewer than $L$ positions is at most $`B(h,L)/c`$. Weighting by class size and summing gives an unconditional bound of $`2^{q-h}B(h,L)`$ on such near pairs.

For each $a,j$ choose two tables with equal reports and distance at least $L$ maximizing the fraction of the cell successful on both. Write $`F_{aj}`$ for those words and $`\Delta_{aj}`$ for the disputed table indices. If no such pair exists take an empty success set. The chosen fraction is at least $`p_{aj}^2-2^{q-h}B(h,L)`$. These choices are counting witnesses. Inputs in the success test are still drawn independently before the tape.

## Keep one group of disputed indices

Each $`x\in F_{aj}`$ sees the same report, request, addressed entries and tape for the two tables. At every row whose letter lies in $`\Delta_{aj}`$, its answer must be wrong for at least one table. Thus at most $2b$ rows hit the disputed indices. The words may disagree completely about **which** rows these are. In particular the union of disputed indices hit over the whole cell need not be small.

Take any $`4bk`$ disputed indices and split them into $4b$ disjoint groups of size $k$. Each jointly successful word avoids at least $2b$ groups with all its requested entries. Count avoiding pairs of a word and a group. Some **one** group $`K_{aj}`$ is avoided by at least half of $`F_{aj}`$. Retain exactly those avoiding words, denoted by $`F'_{aj}`$. For empty $`F_{aj}`$ retain nothing. In the one-error case four groups suffice.

For each permutation $x$ let $`a(x)`$ be its message and $`G(x)=\{j:x\in F'_{a(x)j}\}`$. If $`\alpha_0`$ is the fixed-tape average success, averaging over messages with their true probabilities and over slots gives

```math
\mathbb E_X |G(X)|/h
\ge \tfrac12\bigl(\mathbb E_{a,j} p_{aj}^2-2^{q-h}B(h,L)\bigr)
\ge \tfrac12\bigl(\alpha_0^2-2^{q-h}B(h,L)\bigr).
\qquad (4)
```

The group choice is fixed before refining by flags. No word-specific error locations are stored. Repeated entries would only decrease the number of groups hit by a word. Permutations are used in the next step to ensure all inverse positions exist.

## Count all supplier partitions

Label a permutation by $`(a(x),G(x))`$, giving at most $`4^h`$ possibilities. Only the first part is communicated. On a nonempty label class $F$ write $G$ for its flag set and $`A_i=\{x^{-1}(i):x\in F\}`$ for each index's row support. For $`j\in G`$ the slot misses every $`A_i`$ for $`i\in K_{aj}`$. All words in the label class avoided the same $k$ indices on that slot. Counting the resulting incidences and using (2) yields

```math
k|G|\le\sum_i M(A_i)
\le h^2u+hv\sum_i\ln(h/|A_i|)
\le h^2u+hv\ln(h^h/|F|).
\qquad (5)
```

The last inequality uses injectivity of the inverse-position tuple, which gives $`|F|\le\prod_i|A_i|`$. Write $`F(X)`$ for the random class of a uniform permutation. Each nonempty class contributes $`1/h!`$ to $`\mathbb E[1/|F(X)|]`$. Thus concavity of the logarithm and $`h!\ge(h/e)^h`$ give

```math
\mathbb E\ln(h^h/|F(X)|)\le\ln(h^h4^h/h!)\le h(1+2\ln2).
```

Averaging (5) gives $`k\,\mathbb E|G(X)|\le h^2\beta`$. Together with (4) this proves (3) for each fixed tape. The right side is independent of the tape, so the same bound follows for the square of the public average. This accounts for arbitrary supplier maps and even allows the reader the entire word in the lower bound. No assumption is made that different requests use a common table encoding.

## Apply the regular linear family

Take $m$ maximal with $`n=2^{m^3}\le s(h)`$ and $`n^8\le h`$. Set $`t=2n^3+(h\bmod n)`$ and $`E=4n^4+t`$. We use the following pinned facts.

* The [lift, switches and remainder](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#a-regular-lift) on all $h$ rows give all the required incidence properties with $`D=\sum_{i=0}^{m^2}\binom{m^3}{i}`$ and $`m^3+1\le D\le n`$.
* The [uniform support estimate (7)](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#charge-the-full-supplier-budget) is exactly (2) with

```math
u=\frac Eh+\frac{\ln4+(\ln2)/h}{m-1},\qquad
v=\frac1{m-1},\qquad
\beta=\frac Eh+\frac{1+\ln16+(\ln2)/h}{m-1}.
\qquad (6)
```

* The [common pair decoder and singleton lower bound](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-linear-batches/proof.md#one-common-decoder-for-the-pairs) give the second equality in (1) independently of the code challenged in (3).

Since $`m\to\infty`$ and $`E/h\le4/n^4+3/n^5`$, we have $`\beta=O(1/m)`$. Take any integer allowance $`1\le b=o(m)`$. For $`0\lt z\lt1/2`$ and $`L-1\le zh`$, the standard binary ball estimate is $`B(h,L)\le2^{hH_2(z)}`$ for binary entropy $`H_2`$ in bits. Indeed under the product Bernoulli law with parameter $z$, every string of weight at most $zh$ has mass at least $`2^{-hH_2(z)}`$.

For a fixed $`0\lt\epsilon\lt1`$ and $`q\le(1-\epsilon)h`$, choose a fixed $z$ as above with $`H_2(z)\lt\epsilon`$. Set $`k=\lfloor zh/(4b)\rfloor\ge zh/(8b)`$ eventually. Then (3) gives

```math
\alpha^2\le2^{-h(\epsilon-H_2(z))}+\frac{16b\beta}{z}=o(1).
\qquad (7)
```

For a pointwise guarantee of $2/3$, all tested inputs are legal and fixed independently of the tape, so $`\alpha\ge2/3`$. Use $`k=\lceil9\beta h\rceil`$ and $`z=4b(9\beta+1/h)`$. Eventually $`4bk\le zh\lt h/2`$ and the last term of (3) is at most $2/9$. Therefore

```math
q\ge h(1-H_2(z))-\log_2(9/2)=h-o(h).
\qquad (8)
```

In particular for $b=1$ the deficit is $`O(h\log m/m)`$. Sending the whole table uses exactly $h$ report bits without a control field and answers every request including all singletons on every word. A padded constant supplier message suffices. This proves (1).

The fixed positive allowance of [sb-batch-loss](https://github.com/amcnamara/research-complexity/blob/81b1c4a8b50342c12f5ab42e696bda5bfd9c8d1f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batch-loss/proof.md#a-code-for-every-fixed-input) is outside this range. Even if the expected fraction of requested rows outside the pivot block tends to zero, this need not make the probability of **two** outside rows small. For the pinned projection, a center row and the $m^3$ rows differing from the center in one base coordinate are present in a core slot. Already $`\lceil\log_2 m\rceil`$ of those neighbors are outside the center block on every projection. This observation tests a particular construction. The lower bound (3) also covers arbitrary redesigns.
