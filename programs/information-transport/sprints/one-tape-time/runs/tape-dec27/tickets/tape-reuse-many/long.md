# Permutation slots nearly filling the truth table

**REUSE · second construction.** Here the slot number can have many more bits than the within-slot offset. The cost of addressing all the orders still fits in the slack for **one** lookup. In the [model and packing](base.md#model-and-shared-packing) use the following integers.

```math
\begin{aligned}
s&=\lceil\log(rm)\rceil,\qquad
w_0=\lceil\log(2^{14}s^3)\rceil,\qquad l=2w_0,\\[0pt]
d&=2l^2(1+\lceil\log s\rceil),\qquad
a=2^d,\qquad f=\log m-d .
\end{aligned}
```

Assume $`b+rm\le N`$, $`r/s^3\to\infty`$ and $`d=o(\log m)`$. Then $`a=m^{o(1)}`$ dominates every fixed power of $`s`$. In particular $`f\ge1`$ eventually. There are fixed orders, chosen independently of the decider, preparation and data, such that for **every** fixed prefix $`P`$ of the prescribed form and every valid common preparation,

```math
\Pr_U\left[T\lt c_M r m^2/a\right]\le 2^{-\lfloor m/64\rfloor} . \qquad (8)
```

Here $`T`$ is actual suffix movement through the answer. Thus the ratio to $`m^2+rm`$ is at least a constant times $`\min(r,m)/a`$ on the stated runs. To conclude divergence from this expression require $`\min(r,m)/a\to\infty`$.

In particular take **any** fixed $`0\lt\mu\lt1`$, $`S=\lfloor N^\mu\rfloor`$, $`r=N/m-1`$. Then $`b+rm\le N`$ and the slots occupy $`N-m`$ bits. Both $`r`$ and $`m`$ dominate $`a=2^{O((\log n)^3)}`$. Equation (8) gives movement at least

```math
\Omega_M(Nm/a)=N^{1+\mu-o(1)}
```

on the stated fraction, since $`\log m=\mu n+O(\log n)`$. The same bound holds for sound accepting paths from blank, counting guesses and preparation, since $`s=n`$ eventually in this example. This is a restriction on the **source** of hard accepted tables. Its numerical time bound lies below the December $`NS`$ benchmark. The conclusion at $`S=n^2`$ can instead use $`r=m`$ with $`a=2^{O((\log\log m)^3)}`$, or the [elementary line family](lines.md). I do not claim (8) for $`S=n^2`$ and $`r=N/m-1`$.

## From a linear family to permutations

Put $`e=\lceil\log r\rceil`$ and $`p=e+f\le s`$. A physical chunk is the sequence of $`a`$ low offsets $`z`$ at fixed slot $`j`$ and high offset $`v`$. Identify these strings with binary vectors of lengths $`d,e,f`$, respectively. There are $`B=r2^f`$ chunks. Set

```math
K=2^{f+20}s^3,\qquad \delta=1/64 .
```

Eventually $`B/K\to\infty`$. Use binary linear maps $`F_z`$ from $`p`$ to $`f`$ bits such that for every set $`E`$ of at least $`K`$ vectors in $`\mathbb F_2^p`$, independent uniform $`x\in E`$ and $`z\in\mathbb F_2^d`$ give

```math
\left|\Pr[(z,F_z x)\in A]-|A|/2^{d+f}\right|\le\delta \qquad (9)
```

for every subset $`A`$ of pairs. A self-contained weak-design proof follows. The auxiliary randomness in (9) proves a deterministic covering property.

On the whole domain, at most $`2\delta`$ of the maps fail surjectivity. Indeed use the test consisting of all pairs $`(z,y)`$ with $`y`$ outside the image of $`F_z`$. It has probability zero and uniform mass at least half the failure fraction. Choose a random binary $`p`$ by $`f`$ matrix $`V`$ with independent uniform columns. For each surjective $`F_z`$, the probability that $`F_z V`$ is invertible is

```math
\prod_{i=1}^f(1-2^{-i})\ge 1/4 .
```

For the bound keep the factor $`1/2`$ and lower-bound the remaining product by one minus the sum of the omitted probabilities. Fix **one** $`V`$ for which more than $`1/5`$ of all $`z`$ have $`F_z V`$ invertible, by expectation. Call these $`z`$ good. The columns of $`V`$ are independent, so extend them to a basis $`[V\ J]`$ of $`\mathbb F_2^p`$. Use the following seed coordinate, written high bits first.

```math
(v,z)\text{ in slot }j\quad\longmapsto\quad\begin{cases}(F_z(Vv+Jj),z)&z\text{ good},\\[0pt] (v,z)&\text{otherwise}.\end{cases}
```

Every slot is a permutation, by fixing $`z`$ first. For any $`K`$ chunks, the corresponding vectors $`Vv+Jj`$ are distinct, also when some slot numbers are unused. Take them as $`E`$ in (9). Take $`A`$ to be the union of their routed seed coordinates, swapping the order of the two components for the test. For every good $`z`$ the test accepts all these $`x`$ **on the original maps**. Thus $`|A|/m\gt1/5-\delta\gt1/8`$. This tolerates all the replacements at the other $`z`$.

Hardwire the composed binary matrices for each $`z`$, using projection onto $`v`$ in the replacement cases. An $`f`$ by $`p`$ binary matrix uses $`O(s^2)`$ gates via parity trees. Selection and slot-index calculation fit the total $`O(as^2+n)=o(SH/L)`$. The maps, basis and choices may depend on the length. This is a nonuniform circuit bound at the exact threshold. No family of advice matrices is supplied to the tape machine. Since every $`K`$ chunks see at least $`h=m/8`$ seed indices and $`K\lambda/m=O(s^4/a)=o(1)`$ for $`\lambda=\lceil\log(2+rm)\rceil`$, [grouping inequality (2)](groups.md) gives (8).

## Proof of the linear family

This part uses Trevisan's construction with the weak designs of [Raz, Reingold and Vadhan](https://doi.org/10.1006/jcss.2002.1824). Compare [Vadhan, MIT-LCS-TM-585, Lemmas 8–9 and Proposition 15](https://publications.csail.mit.edu/lcs/pubs/pdf/MIT-LCS-TM-585.pdf#page=8) and [De, Portmann, Vidick and Renner, Definitions 4.1–4.2, Lemma 5.1 and Corollary 5.3](https://arxiv.org/pdf/0912.5514v3#page=12). We give the short classical argument to make linearity, the arbitrary set test and all parameter losses explicit.

**One bit.** For an index of length $`l`$ use the first half as $`\alpha`$ in the field of order $`2^{w_0}`$ and the second as a binary vector $`\beta`$ of length $`w_0`$. Treat $`x`$ as the coefficient list of a polynomial of degree below $`p`$ with binary coefficients in that field. Evaluate it at $`\alpha`$, write the result in a fixed binary basis and take the inner product with $`\beta`$ modulo two. Denote this bit by $`C(x,\alpha,\beta)`$. It is linear in $`x`$. For distinct $`x,x'`$ the sign functions $`c_x=(-1)^{C(x,\cdot)}`$ and $`c_{x'}`$ have normalized inner product at most

```math
\eta=p/2^{w_0}\le 2^{-14}/s^2.
```

Indeed the average over $`\beta`$ vanishes unless the two polynomials agree at $`\alpha`$, which happens at fewer than $`p`$ points.

**Design.** Choose $`f`$ subsets $`D_i`$ of $`[d]`$, each of size $`l`$, such that

```math
\sum_{j\lt i}2^{|D_i\cap D_j|}\le f \qquad (1\le i\le f).
```

With $`u`$ sets left to choose, put the next $`\lceil u/2\rceil`$ in a fresh universe of $`l`$ rows, each of size $`2l`$. Use one position in each row. For any earlier set of this batch a random such choice gives expected weight $`(1+1/(2l))^l\lt2`$. Choose successive sets whose total within-batch weight is at most twice the number already in this batch, by averaging. Earlier batches contribute $`f-u`$. The new weight is at most $`f-u+2(\lceil u/2\rceil-1)\le f`$. At most $`1+\lceil\log s\rceil`$ batches suffice, as required by $`d`$.

Set bit $`i`$ of $`F_zx`$ equal to $`C(x,z|_{D_i})`$ using a fixed order within each subset. Suppose a test violates (9). Complement it if necessary to have positive excess on the actual output. Replace the bits of a uniform string by the actual bits in order. At some step $`i`$ the acceptance probability increases by more than $`\delta/f`$.

Fix the seed positions outside $`D_i`$ and the remaining uniform suffix bits so this advantage persists, averaging only over $`x`$ and the uniform $`l`$-bit string $`y=z|_{D_i}`$. For each $`x`$, tabulate the first $`i-1`$ output bits as functions of their respective overlaps with $`D_i`$. The complete list uses at most $`f`$ bits by the design. For any fixed list define $`g(y)`$ as the test at bit zero minus the test at bit one, using the reconstructed prefix and fixed suffix. It lies in $`[-1,1]`$. Compared with a fresh uniform bit, the increase at $`x,y`$ equals $`c_x(y)g(y)/2`$. Thus a fraction at least $`\tau=\delta/s`$ of $`E`$ has normalized inner product $`\langle c_x,g\rangle\gt\tau`$ with the function specified by its own list. Indeed the average exceeds $`2\delta/f\ge2\tau`$ and every term after averaging over $`y`$ is at most one.

For one list shared by $`M'`$ such inputs, sum the signs. Cauchy–Schwarz with normalized counting measure and the pair bound give

```math
(M'\tau)^2\le\left\|\sum_x c_x\right\|_2^2
\le M'+(M')^2\eta.
```

Consequently $`M'\le 2/\tau^2`$ as $`\eta\le\tau^2/2`$. The list layout is fixed, so there are at most $`2^f`$ choices even if fewer bits are needed. It follows that $`|E|\le 2^{f+1}/\tau^3=2^{f+19}s^3\lt K`$, a contradiction. This proves (9) without an independence hypothesis on repeated seed coordinates.

## Checks and limits

Run `python3 -B maps.py` in this directory. It checks 128 weak designs by fixing transversal entries one row at a time. With all 64 binary maps from three bits to two as a separate toy family, it checks every ordered basis and all 255 nonempty sets of eight chunk labels. In 42,840 cases it verifies the slot permutations and the bound on coverage by the fraction retained minus the actual statistical distance before replacement. In 27,384 cases that numerical lower bound is positive. This small family tests the conversion even with singular maps and a large error. It is a separate test from the asymptotic construction. The general sampler and conversion are hand proofs.
