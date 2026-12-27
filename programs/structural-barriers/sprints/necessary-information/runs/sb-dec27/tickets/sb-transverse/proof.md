# The price of adding the transverse direction

**Candidate theorem.** The requested infimum of limiting upper report rates is

```math
\boxed{2^{-3/4}=0.5946035575\ldots}
```

The upper bound uses zero allowed mistakes on successful batches. The converse holds for every allowance $`b=o(D)`$, even on permutations of the letters. Thus half a table is insufficient.

More generally, fix required success probabilities $`s_H,s_V\in[0,1]`$ on the two types of batches, with $`s_H+s_V\gt0`$. Set the required singleton success to $`\max(s_H,s_V)`$. Then the optimal leading rate is

```math
R_*(s_H,s_V)=2^{-1/(s_H+s_V)} .
\qquad (1)
```

In particular at report length $`h/2+o(h)`$ the best common success probability to leading order is $1/2$. Taking $`s_H=2/3`$ and dropping the transverse requirements recovers $`2^{-3/2}`$ for the isolated layers.

## Model and geometry

Let $D$ run through primes tending to infinity, $`h=D^3`$, and $`v=(x,y)\in\mathbb F_D^2`$. A row is $`(v,c)`$, with layer $`c\in\mathbb F_D`$. The horizontal requests are

```math
H_{c,t,j}=\{((x,y),c):y-tx=j\},\qquad t\in\mathbb F_D\setminus\{0\}.
```

The transverse requests are $`V_v=\{(v,c):c\in\mathbb F_D\}`$. We also allow all singletons. There are $`D^2(D-1)`$ horizontal requests and $`D^2`$ transverse requests. Each direction partitions the rows. Each batch has size $D$, each row occurs in $D$ batches, and a pair of distinct points determines at most one of the given lines. This is the [transversal family](https://github.com/amcnamara/research-complexity/blob/e0e9dec9eb465aaeefa3b2a7d56d27dc7856f20a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-inverse-batches/controls.md#a-few-batches-can-obstruct-the-optimum) with layer coordinate last.

The supplier privately sends $h$ bits on an arbitrary word $`X\in[h]^h`$ before the request $S$ is known. The observer sees this message, the request and an arbitrary binary table $`Y\in\{0,1\}^h`$. The reader gets only the request, its addressed letters and a fixed report of $q$ bits including control. On the same draw of the public coins all answers for $`Y_{X_u}`$, $`u\in S`$, must be correct except on at most $b$ rows for a batch or none for a singleton. Success probability is required for every fixed input before the independent public coins. Computation and maps are free. The designs of the parties may change together.

## Achievability

Choose $`a=\lceil s_H D\rceil`$ uniform distinct layers and independently $`v_0=\lceil s_V D^2\rceil`$ uniform distinct transversals on the public tape before the demand. Use a list for each selected layer and each selected transversal. The total number of row occurrences charged to the lists, counting overlaps twice, is

```math
n=aD^2+v_0 D=(s_H+s_V+o(1))h.
```

Set

```math
p=2^{-(h-\log_2(1+h\ln h))/n},\qquad
\ell=\min\{h,\lceil ph\rceil+D^2\}.
```

For each selection we need a cover by $`2^h`$ tuples of lists. In a random candidate draw each list independently as a uniform $`\ell`$-subset of the alphabet. For a fixed word, a list requiring $k$ distinct letters succeeds with probability one if $`\ell=h`$, and otherwise with probability

```math
\prod_{j=0}^{k-1}\frac{\ell-j}{h-j}\ge p^k ,
\qquad k\le D^2.
```

Repetitions in a list can only help. Even a letter required by both types uses independent lists, so one candidate covers the entire word with probability at least $`p^n`$. A family of $`2^h`$ independent candidates misses some word with probability at most $`h^h\exp(-2^h p^n)=e^{-1}`$. Fix a cover separately for every selection. The supplier sends a covering name before the demand.

For a horizontal request use the selected layer list, and for a transversal use its own selected list. For a singleton use either available list according to a fixed order. With no required list available return a fixed default report. Where there is a list, the observer sends one name for a table agreeing with $Y$ on the list. A single array of $`2^q`$ tables works for every list when

```math
q=\ell+\lceil\log_2(1+h\ln3)\rceil .
```

Indeed there are at most $`3^h`$ partial assignments. For independent uniform tables the probability that any assignment on at most $`\ell`$ positions lacks an extension is at most $`3^h\exp(-2^{q-\ell})\lt1`$. This is the [common decoder argument](https://github.com/amcnamara/research-complexity/blob/e0e9dec9eb465aaeefa3b2a7d56d27dc7856f20a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-vanishing-loss/proof.md#finite-transfer). The reader simply uses the named table at its letters. The default is a name in the same array. There is no header or private-message disclosure.

Every selected request succeeds exactly on all its rows. The respective selection probabilities are at least $`s_H`$ and $`s_V`$, and each singleton is protected with probability at least their maximum. Since $`p\to R_*`$, this achieves (1).

## Converse for arbitrary redesigned codes

The relevant test is one uniformly random permutation $X$ of the $h$ letters assigned to the rows. Use a uniform independent binary table. Let $`P_H,P_V`$ denote the two success probabilities, each averaged over the test inputs, original tape and a uniform request **within its type**. In particular every protocol meeting the fixed-input conditions has $`P_H\ge s_H`$ and $`P_V\ge s_V`$.

Fix $`0\lt R\lt1`$ and a subsequence along which $`q/h\le R`$. We prove

```math
(P_H+P_V)\log_2(1/R)\le 1+o(1).
\qquad (2)
```

The two weights on the left do not reflect the relative counts of the two types. Although transversals are only a $1/D$ fraction of all batches, they form a partition of all rows.

### Extract lists with a short record

We use [the list argument of sb-inverse-batches](https://github.com/amcnamara/research-complexity/blob/e0e9dec9eb465aaeefa3b2a7d56d27dc7856f20a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-inverse-batches/proof.md#a-list-for-each-batch). Only its counting step is needed. In particular we allow list densities above one half here. Set

```math
K=\left\lfloor\sqrt{D/(b+1)}\right\rfloor,\qquad
k=Kb,\qquad r=\lceil Rh+8h/K\rceil,\qquad d=r/h .
```

We have $`K\to\infty`$, $`k=o(D)`$, $`K\log K=o(D)`$ and $`d\to R`$. For large sizes $`0\lt d\lt1`$. On an enlarged independent tape each tested batch has either an active list of size $r$ missing at most $k$ rows or the inactive full alphabet. Given the original supplier message, the tape and the request, $`\ell_0=o(D)`$ further bits specify the list and the missed rows. For every fixed word and request the probability of activity is at least the original success probability averaged over tables and coins, minus $`o(1)`$ uniformly.

Here are the details. Fix an original tape, private message and request. The report partitions tables into at most $`2^q`$ classes. Sample a class according to its uniform-table mass. Count a failure if its size is below $`2^{h-q-4h/K}`$, discarding mass at most $`2^{-4h/K}`$. Otherwise sample $K$ independent uniform tables in that class. For a fixed tuple of addressed letters, if its success fraction over uniform tables is at least $`1/K`$, all tests pass with probability at least $`(2K)^{-K}`$ for large sizes. This follows by convexity of the $K$th power on the conditional success fraction, set to zero on discarded classes.

In each retained class the chance of at least $r$ constant columns among those tables is at most

```math
\binom hr 2^r 2^{K(h-r)-K(h-q-4h/K)}\le2^{-2h}.
```

Choose the positions of constant columns, their values and the other bits to get the numerator. With fewer constant columns, extend them by a fixed rule to an $r$-set. On joint success this misses at most $k$ addressed rows. The common report fixes the answer at each row, so every nonconstant column addressed there used up at least one mistake in the tests.

Generate $`M=(2K)^{2K}`$ independent trials on the auxiliary tape for every possible message and tested request. Use the first resulting list missing at most $k$ rows, defaulting to the full alphabet. For a tuple of success fraction at least $`1/K`$ the default probability is at most $`\exp(-(2K)^K/2)`$ eventually. On other tuples the success fraction was below $`1/K`$. Averaging over the original tape proves the activity claim. The index or default and correction positions take at most

```math
\ell_0=\left\lceil\log_2\left(1+M\sum_{j=0}^k\binom Dj\right)\right\rceil=o(D)
```

bits by the binomial entropy estimate. All auxiliary trials are for the count alone.

Choose $`m\to\infty`$ with $`m\le D-1`$ and $`m\ell_0/D\to0`$. Test **all** transversals and all horizontal lines of $m$ slopes $T$ with the highest mean success among slopes. This fixed choice depends on the code and input law alone. For each enlarged tape, group permutations by the record $A$ consisting of the private message and these descriptions. There are at most

```math
2^{h+(m+1)D^2\ell_0}=2^{h+o(h)}
\qquad (3)
```

possible records. Write $`f_H,f_V`$ for the fractions of tested lists active within their respective types. Their expectations satisfy $`\mathbb E f_H\ge P_H-o(1)`$ and $`\mathbb E f_V\ge P_V-o(1)`$. Neither the lists nor the activity events are assumed independent.

### Weight each compatible permutation

Fix the enlarged tape and a nonempty record. For a tested line $S$ put

```math
w_S(i)=
\begin{cases}
1 & \text{if inactive},\\[0pt]
\mathbf1\{i\text{ in the list}\}/d & \text{if active}.
\end{cases}
```

The mean over letters is exactly one. Define $`w_{S,u}`$ to be identically one at any marked missed row $u$ of that line and $`w_S`$ otherwise. For $`u=(v,c)`$ let $`H_t(u)`$ be its line of slope $t$. Form the nonnegative matrix

```math
W_{u i}=w_{V_v,u}(i)\ \frac1m\sum_{t\in T} w_{H_t(u),u}(i).
\qquad (4)
```

Every permutation $X$ producing this record has

```math
\prod_u W_{u,X_u}\ge d^{-h(f_H+f_V-2k/D)} .
\qquad (5)
```

Indeed along that permutation each corrected factor is one or $`1/d`$. The vertical factors have at least $`hf_V-hk/D`$ occurrences of $`1/d`$. The horizontal factors have at least $`mhf_H-mhk/D`$ such occurrences. Apply arithmetic–geometric mean across the $m$ horizontal factors at each row. This argument charges both constraints on the same word even if the lists were designed to overlap.

### Control every column by the affine geometry

For letter $i$ define the uncorrected means

```math
a_i=\frac1{mD^2}\sum_{c}\sum_{t\in T}\sum_{j}w_{H_{c,t,j}}(i),
\qquad b_i=\frac1{D^2}\sum_v w_{V_v}(i),
```

where only the slope is restricted to $T$ and both $c$ and $j$ range over the field. Both sequences have mean one over $i$. For every column we have

```math
\frac1h\sum_u W_{ui}
\le a_i b_i+d^{-2}\left(\frac1{\sqrt m}+\frac{2k}{D}\right).
\qquad (6)
```

To prove this, first omit all corrections. Fix $i$ and $c$. For uniform $`v=(x,y)`$, put

```math
F_t(v)=w_{H_{c,t,y-tx}}(i),\qquad
G(v)=w_{V_v}(i),\qquad
F(v)=\frac1m\sum_{t\in T}F_t(v).
```

Distinct offsets $`y-tx,y-t'x`$ are independent uniform elements because the map from $v$ to this pair is a bijection. Consequently the $`F_t`$ are pairwise independent under uniform $v$ even though **all lists have been fixed arbitrarily**. Boundedness gives

```math
\mathbb E_v (F-\mathbb E_v F)^2\le \frac1{md^2},
\qquad
\mathbb E_v GF\le b_i\mathbb E_v F+\frac1{d^2\sqrt m}.
\qquad (7)
```

The latter inequality is Cauchy–Schwarz. The vertical function can depend on every detail of the horizontal lists. Averaging in $c$ gives $`a_i b_i`$ in the main term because the same $G$ occurs in every layer. In the average over all $`mh`$ row and slope pairs, corrections affect at most $`mhk/D`$ pairs of each type, with each product in $`[0,d^{-2}]`$. This proves (6).

### A permanent bound

For any $`h\times h`$ matrix $W$ with entries in $`[0,C]`$, $`C\gt0`$, and column means $`z_i`$,

```math
\frac{\mathrm{per}(W)}{h!}
\le \prod_{i=1}^h\left(z_i+\frac{2C(1+\ln h)}{h}\right).
\qquad (8)
```

Here the permanent sums the products along permutations. For completeness, let $U$ have independent binary entries with means $`W_{ui}/C`$. Then $`\mathrm{per}(W)=C^h\mathbb E\,\mathrm{per}(U)`$. If $`J_i`$ are its column sums, [Brégman's bound and the elementary factorial estimate](https://github.com/amcnamara/research-complexity/blob/e0e9dec9eb465aaeefa3b2a7d56d27dc7856f20a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-inverse-batches/proof.md#two-counts-for-the-same-descriptions) give

```math
\frac{\mathrm{per}(U)}{h!}
\le \prod_i \frac{B(J_i)}{B(h)},\qquad
\frac{B(j)}{B(h)}\le\frac{j+2(1+\ln h)}h,
\qquad B(j)=(j!)^{1/j}\ (j\ge1),\quad B(0)=0 .
```

For the first bound, if a compatible permutation exists, take one uniformly and expose it in random column order. In each column its conditional entropy is bounded by the expected log number of available choices. Given the permutation, the rank of the column among those using its $`J_i`$ permissible rows is uniform, giving $`\ln B(J_i)`$. For the second use $`B(h)\ge h/e`$, $`B(j)\le(j/e)\exp((1+\ln j)/j)`$ for positive $j$ by integral bounds and $`e^x\le1+2x`$ on the unit interval. Taking expectations and using independence across columns proves (8). Only this auxiliary binary matrix needs independence.

Apply (8) to (4) with $`C=d^{-2}`$. Put

```math
\eta=d^{-2}\left(m^{-1/2}+2k/D+2(1+\ln h)/h\right)=o(1).
```

By (6), nonnegativity, and the two separate mean-one identities,

```math
\frac{\mathrm{per}(W)}{h!}
\le\prod_i(a_i b_i+\eta)
\le\prod_i(a_i+\sqrt\eta)\prod_i(b_i+\sqrt\eta)
\le(1+\sqrt\eta)^{2h}=\exp(o(h)).
\qquad (9)
```

Bounding the mean of the products by the product of the means would have assumed unjustified independence over letters. The factorization in (9) avoids that step.

### Pay for the record once

Given the tape the input is a uniform permutation. Each producing the given record contributes at least (5) to the same permanent, so

```math
\Pr(A\mid\text{tape})\le
(1+\sqrt\eta)^{2h}d^{h(f_H+f_V-2k/D)}
```

at every realized record. Take the expectation of negative base-two logs. The entropy bound from (3) now yields

```math
(\mathbb E f_H+\mathbb E f_V-2k/D)\log_2(1/d)
\le 1+(m+1)\ell_0/D+2\log_2(1+\sqrt\eta).
\qquad (10)
```

Since $`d\to R`$, this proves (2). A subsequence bounded strictly below (1) would contradict (2) for some fixed positive $`R\lt R_*`$. Therefore the limit inferior is at least (1) for every allowance $`b=o(D)`$. The construction with $b=0$ gives the matching limit superior, settling the infimum. For $`q/h\to1/2`$, apply (2) at each fixed $`R\gt1/2`$ below one and let $R$ decrease to $1/2$. The sum of the two success probabilities is at most $`1+o(1)`$. Equal success $1/2$ follows from the upper construction at that rate.
