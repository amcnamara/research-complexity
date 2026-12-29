# Two columns can realize every requested pattern

The following finite-array lemma lets one set of private names serve many different successor prints simultaneously. Random sampling is used only to prove existence. All communications and the resulting input maps are deterministic.

## Statement

Use base-two logarithms. Let $n$ grow, let $`1\le k,h`$ with $`kh=p\le(\log(16n))/64`$, and let $`0\le e\le p`$. A fixed binary array $U$ with $e$ rows and $n$ columns is **balanced** if every $e$-bit column occurs $`n/2^e`$ times. The empty prefix is allowed. Let $`\mathcal A`$ be a family of $`h\times n`$ binary arrays satisfying

```math
              |\mathcal A|\ge 2^{nh-n/1024}.
```

For all sufficiently large $n$, some $`A^1,\ldots,A^k\in\mathcal A`$ have the following property. Put $U$ above these $k$ arrays in order. **Every** vector of $`e+kh`$ bits is the bitwise XOR of two distinct column positions of the resulting matrix. The pair may depend on the requested vector. No family membership or prefix conditions beyond those stated are needed.

## Conditioning a few positions

Treat one random array from $`\mathcal A`$ as $n$ random letters $`Z_i`$ of $h$ bits each. Take the uniform law. We first pass to a conditional distribution supported in the family. This is a use of [higher-order correlation rounding](https://drops.dagstuhl.de/storage/00lipics/lipics-vol080-icalp2017/LIPIcs.ICALP.2017.78/LIPIcs.ICALP.2017.78.pdf#page=11), with an additional requirement that the *individual* letters be nearly uniform on average. The argument follows directly.

For two probability laws $P,Q$ write $`\mathrm{TV}(P,Q)=\sum_x(P(x)-Q(x))_+`$ and $`D(P\Vert Q)`$ for relative entropy in bits. We use $`\mathrm{TV}^2\le D`$. Indeed grouping the points with $`P(x)\ge Q(x)`$ against the rest can only decrease relative entropy by convexity of $`t\log t`$. In the binary case the divergence as a function of its first probability has value and derivative zero at the second probability, with second derivative at least $`4/\ln 2`$. Take limits for boundary cases. For the uniform letter law the divergence equals the deficit from $h$ bits of entropy.

Set $`T=\lfloor\sqrt n\rfloor`$. Expose $t$ independent uniform coordinate indices with replacement and the values there. Let $`a_t`$ be the average conditional entropy of a new uniform coordinate, including the identity of the new coordinate in the conditioning. This sequence decreases weakly from at most $h$ to at least zero. For a particular exposure let $`\nu`$ be the resulting distribution. For four fresh uniform indices $`i_1,\ldots,i_4`$ put

```math
  G(\nu)=\mathbb E_{i_1,\ldots,i_4}
      D\left(\nu_{i_1,\ldots,i_4}\ \middle\Vert\space
        \nu_{i_1}\otimes\cdots\otimes\nu_{i_4}\right).
```

Here the expectation includes repeated indices, with the joint law respecting any repetitions. Expand the divergence as the sum of four marginal entropies less their joint entropy. The chain rule at fixed $t$ gives

```math
  \mathbb E G(\nu)
     =4a_t-\sum_{j=0}^3 a_{t+j}
     \le 3(a_t-a_{t+3}).
```

Average over $`0\le t\lt T`$ to get at most $`9h/T`$. On the other hand, the exposed symbols cost at most $th$ bits of entropy since their indices are independent of the array. The sum of the remaining marginal entropies including the fixed coordinates dominates the remaining joint entropy. Consequently

```math
 \mathbb E\left[\frac1n\sum_i(h-H(\nu_i))\right]
 \le 1/1024+Th/n\le1/512
```

for all sufficiently large $n$. By Markov's inequality for each estimate there is one exposure with $`G(\nu)\le36h/T`$ and average deficit at most $`1/128`$. Fix it. At least $`7n/8`$ positions are good, meaning their marginal laws have total variation distance at most $`1/4`$ from uniform. The average four-coordinate distance from the product of the four respective marginals is at most $`6\sqrt{h/T}`$ by the divergence bound and Cauchy–Schwarz.

## Pairs for one target

Draw $k$ independent arrays from this same conditional law. For a target $z$ let $`F_z`$ be the number of ordered pairs of distinct column positions yielding $z$ by XOR, divided by $`n^2`$. We use the normalization by all ordered pairs and simply assign a zero indicator to coincidences.

Define $`a_z`$ as the average success probability in a comparison experiment. Choose two positions independently and uniformly, check distinctness and the prescribed prefix XOR, and draw the two stacks of $k$ letters independently from their respective marginal laws. This experiment uses a fresh independent draw per occurrence of an index.

For any prefix target there are exactly $`n^2/2^e`$ ordered pairs giving that prefix XOR before discarding coincidences. Each bad position disqualifies at most $`n/2^e`$ pairs in each role. After also removing the diagonal at least $`n^2/2^{e+1}`$ pairs remain for large $n$.

For a good pair and one target letter, reindex the second distribution by XOR with that letter. Call the resulting two laws $f,g$ and put $`v=2^{-h}`$. Then

```math
 \sum_x f(x)g(x)
 \ge \sum_x\left(v^2-v(v-f(x))_+-v(v-g(x))_+\right)
 \ge v/2 .
```

For the first inequality truncate each factor to at most $v$ and discard the nonnegative product of the two deficits. Both deficits sum separately to at most $`1/4`$. Independence across samples gives

```math
              1\ge a_z\ge 2^{-1-e-k(h+1)}\ge b,\qquad b=2^{-1-3p}.
```

## One tuple works for all targets

For four independent positions, replacing their joint law inside each sample by the product of marginals changes the expectation of any indicator, averaged over the positions, by at most

```math
                 \eta=6k\sqrt{h/T}.
```

Replace one sample at a time, using independence across samples and the four-coordinate distance above. This applies also to an indicator that ignores the last two positions. Thus

```math
       \mathbb E F_z\ge a_z-\eta,\qquad
       \mathbb E F_z^2\le a_z^2+\eta .
```

Indeed the square is the experiment with two independent ordered pairs in the **same** sampled arrays. After replacement the two pair tests become independent, even for the contribution of overlapping pairs to the average, because the replacement uses independent occurrences. We have made no independence assumption about columns in an actual array.

Now $`\mathbb E(F_z-a_z)^2\le3\eta`$. Missing $z$ costs at least $`b^2`$ in this square. The total probability of missing any target is at most

```math
    2^{e+kh}\frac{3\eta}{b^2}
    \le 12\eta\,2^{8p}=o(1).
```

Here $`2^{8p}\le(16n)^{1/8}`$ and $`\eta\le n^{-1/4}(\log n)^{O(1)}`$. A single tuple therefore works. This proves the lemma uniformly in the allowed dimensions.

## Controls

The same claim for reading just one column, even allowing complementation, fails. Fix a nonconstant $h$-bit letter and exclude it and its complement from every column. For large $h$ the loss per position $`-\log(1-2^{1-h})`$ is below $`1/1024`$. No sample supplies that letter directly or by complementation. The two-column overlap estimate is what permits an arbitrary target despite missing symbols.

[Coverage.lean](Coverage.lean) checks the overlap bound and the simultaneous coverage argument from the two scalar moment estimates. The conditioning proof and the replacement of correlated marginals are hand arguments. [arraycheck.py](arraycheck.py) computes exact rational moments for finite distributions, including repeated positions, and tests the entropy telescoping numerically. On four binary coordinates the uniform even-parity family has uniform scalar marginals but none of its 64 ordered pairs covers all four two-bit targets using distinct columns. The hypotheses at large dimension are relevant.
