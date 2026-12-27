# The same supplier labels must behave differently across axes

**Candidate.** Take any [actual cover](upper.md) of width $w=k+c$ for fixed positive integer $c$. Duplicate labels to reach $M$ and pad sides arbitrarily to size $w$. Both operations are only for the geometric test. Write $E_{ji}$ for the side of label $j$ in axis $i$. Define

```math
d(i,i')=\min_{\pi}\frac{1}{2kM}\sum_{j=1}^M |E_{ji}\triangle \pi(E_{ji'})|.
```

Here $\pi$ is one permutation of the $h$ symbols, applied to every label in that axis. Label identities are kept fixed. This gives a pseudometric by composition of permutations. It measures how much one axis must change to reproduce the other, even allowing free renaming of its symbols.

* For each fixed $c$ there is $\delta_c\gt0$ such that more than $k/(64c+4)$ axes can be selected with all pairwise distances greater than $\delta_c$ for all sufficiently large $k$.
* For $c=1$ along any sequence with $\rho=M(3/4)^k\to1$, **more than nine tenths of the axes** can be selected with all pairwise distances greater than $1/1000$. Moreover the mean distance in every matching of $\lfloor k/2\rfloor$ pairs exceeds $0.219$ eventually. For scale, a random permutation gives expected distance $w(1-w/h)/k=1/4+o(1)$, hence the minimum is at most that much.

The sequences in the second test exist by [irrationality](geometry.md#a-necessary-density-condition-for-unrestricted-geometry). Neither conclusion assumes random supplier labels. Both apply before any decoder cost. The [single-axis rank condition](geometry.md#how-many-different-sides-and-membership-patterns) alone cannot force this variation, since copying the same incidence matrix in every axis preserves each individual rank.

## The slice requirement

For relative width $3/4$, start with $m_4=7$ from [the four-axis test](geometry.md#the-integer-slice-that-creates-pressure) and iterate $m_{d+1}=\lceil4m_d/3\rceil$. The first new step $m_5=10$ is sharp even with four equiprobable symbols. Use nine labels indexed by points $(x,y)$ of the plane over $\mathbb F_3$ and one singleton label. In each axis three symbols omit one line apiece from a fixed parallel class, the fourth omits the singleton. Take the directions given by $x,x,y,y,x+y$ in order. Every label survives three symbols per axis. To kill all labels requires the singleton choice and at most four lines. Among four lines in three directions some direction repeats, and it occurs at most twice. A parallel line in that direction remains unchosen, and the two other lines hit it in at most two points. Repetitions of the singleton choice can only hurt, as one can replace all but one by lines. Thus the products cover.

Reserve forty axes. For fixed $c$ and sufficiently large $k$, after **every** fixing of the other axes at least $m_{40}=266995$ labels survive. The initial four-axis inequality still holds since $w/h\lt7/9$ eventually. Each of the finitely many subsequent ceilings $\lceil m_d h/w\rceil$ agrees eventually with $\lceil4m_d/3\rceil$, by approaching the argument from below. Write

```math
D=m_{40}(3/4)^{40}\gt2.68505.
```

This slice count alone falls short of forcing a second extra bit at tight rounding. Even continuing this ceiling iteration forever adds at most $\sum_{j\gt40}(3/4)^j=3(3/4)^{40}$ to $D$, leaving a number below $2.7\lt e$. New structure would be needed.

## Sampling aligned inputs without replacement

Among the unreserved axes take disjoint blocks of a fixed size $b\ge2$, with arbitrary alignments of their symbols to a common alphabet within each block. Choose an ordered uniform sample of **distinct** symbols in each block, independently across blocks. Choose remaining unreserved inputs independently uniformly. For a given label, let $A_i$ denote its aligned sides and write $`u_{ii'}=|A_i\triangle A_{i'}|/(2k)`$ within a block.

The block success probability under this input law, divided by $(w/h)^b$, equals the probability of no collision under independent samples from the $A_i$, divided by that probability under independent samples from the whole alphabet. Any two different pair collisions have joint probability at most $1/w^2$ even if they share one index. Inclusion-exclusion through pairs of events and the logarithm near one therefore give the following uniform log ratio for fixed $b$.

```math
\sum_{i\lt i'}\left(\frac1h-\frac{|A_i\cap A_{i'}|}{w^2}\right)+O_b(k^{-2})
=\frac1k\sum_{i\lt i'}(u_{ii'}-1/4)+O_{b,c}(k^{-2}).
```

Let $\tau$ be the fraction of all $k$ axes in blocks and $U_j$ the mean of $u_{ii'}$ over all within-block pairs for label $j$. These values are between zero and $(h-w)/k\le1/3$. Write $a=\tau(b-1)/2$. Multiplying the block probabilities and taking the expected number of surviving labels under this law gives

```math
D\le \rho\exp(c-a/4+o(1))\,\frac1M\sum_{j=1}^M e^{a U_j}
\le \rho\exp(c-a/4+o(1))\left(1+3\overline U(e^{a/3}-1)\right). \qquad (1)
```

Here $\overline U$ is the mean over labels. The first inequality uses $(w/h)^{k-40}=(3/4)^{k-40}\exp(c+o(1))$. The last uses the chord of the exponential on $[0,1/3]$. This is a constraint on **one joint label list**. Independently reordering labels in every axis can change the conclusion of the test.

### Every fixed slack

Take $b=16c+1$ so that $2\exp(c-(b-1)/16)\lt D$ and put $a_0=(b-1)/4$. Choose $\delta_c\gt0$ so small that

```math
2e^{c-a_0/4}\left(1+6\delta_c(e^{a_0/3}-1)\right)\lt D.
```

Suppose a maximal subset with pairwise distances greater than $\delta_c$ has size at most $k/(4b)$. Assign each axis to a center in this subset at distance at most $\delta_c$, and align to that center using its own minimizing permutation. Discard the reserved axes and group the rest within each cluster into blocks of size $b$, losing fewer than $b$ axes per center. More than half of all axes are still available in blocks. Retain enough whole blocks that $\tau\to1/2$. The triangle inequality for the actual aligned sets gives $\overline U\le2\delta_c$. Since $\rho\lt2$, this contradicts (1). This gives a linear subset of size greater than $k/(4b)$.

### One extra bit at tight rounding

Take $b=2$ and align each pair by its minimizing permutation. Thus $\overline U$ is its matching's mean distance. For a matching of $\lfloor k/2\rfloor$ pairs discard at most forty pairs to reserve the slice. Then $\tau\to1$ and the mean changes by $o(1)$. If the original mean were at most $0.219$ infinitely often, (1) along this subsequence with $c=1$ and $\rho\to1$ would imply

```math
D\le e^{7/8}\left(1+3(0.219)(e^{1/6}-1)\right)\lt 2.68472,
```

a contradiction. Next take a maximal matching of pairs at distance at most $0.001$. If it covers at least one tenth of all axes, keep just enough pairs that $\tau\to1/10$. Again (1) gives a contradiction since

```math
D\le e^{79/80}\left(1+3(0.001)(e^{1/60}-1)\right)\lt 2.68466 .
```

The unmatched axes are pairwise separated as claimed.

## A finite restriction at twelve axes

At $k=12$, $h=16$, $M=32$ we have $14\le K\le Q\le15$. Indeed at width thirteen the [pair argument](geometry.md#the-integer-slice-that-creates-pressure) in five dimensions applies since $3/16\gt2/11$. It requires eight labels. Slicing up gives successively $10,13,16,20,25,31,39$. The upper bound uses the single-omission cover and parity reader as in [the small controls](geometry.md#exact-controls).

Consider designs using **the same sides on every axis up to symbol permutations that preserve the label order**. Width fourteen requires at least 35 labels in such a design even without a reader. Enlarge each side to fourteen in the common indexing. Its omitted pair gives an edge on sixteen vertices. Coverage requires that every four vertices contain an edge, since a word can use all twelve other vertices. The independence number is at least $16^2/(16+2m)$ for $m$ edges. Indeed take each vertex earlier than all its neighbors in a uniform random order, then use Cauchy on the sum of reciprocal closed neighborhood sizes. So $m\ge35$, attained by the three cliques of sizes five, five and six. This is a restriction on the template. Whether the general twelve-axis lower or upper bound is sharp remains open here.

There is a **separate decoder obstruction** even with unlimited labels if all those repeated sides have size exactly fourteen. More generally, at $h=4k/3$ suppose every side has the same size $w$ and repeats in all axes in this sense. Each set of $k$ distinct symbols must be contained in a side. If a common reader used only $w$ bits, its $2^w$ rows on any given axis would realize all patterns on each side exactly once. They would form a binary orthogonal array of strength $k$. The [Bierbrauer–Friedman bound as restated by Krotov, Özbudak and Potapov, v3, p. 2, (1)](https://arxiv.org/pdf/2411.16559v3#page=2) implies

```math
2^w\ge2^h\left(1-\frac{h}{2(k+1)}\right)\gt 2^h/3.
```

Hence $w\ge h-1$. Applying this bound requires uniformity on each specified side, supplied by exactly $2^w$ rows at full width. It need not hold for a reader paying additional bits or a cover using smaller sides. In the 35-label example fifteen bits suffice by parity. This isolates a real cost of the common reader on the fixed list, while the actual 32-label repeated design already fails on geometry.

**Checks.** [alignment.py](alignment.py) checks the five-axis example on 1024 words, the forty-axis recurrence, the two exponential comparisons using rational Taylor bounds, the two-axis counts at alphabet size eight and the 1820 four-sets in the twelve-axis control. The limiting argument, matching and repeated-side conclusions are hand deductions.
