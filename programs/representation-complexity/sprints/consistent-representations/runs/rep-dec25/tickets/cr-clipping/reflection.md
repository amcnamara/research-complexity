# A triple against an arbitrarily long count

SYNTH · `cr-clipping` · `reuse` · candidate hand proof

Let $x$ be $r$ signs with $`r=3`$ or $`4`$, and let $j$ count the negatives in a second block of $n$ signs. Prescribe both block parities, giving a cell $C$. For an arbitrary real quadratic $`p(x,j)`$ in these $`r+1`$ inputs and $`S=\{p\gt0\}`$, we have the sharp bound

```math
 |C\cap S|-|S\setminus C|\le B_r B_n,\qquad
 B_n=\binom n{\lfloor n/2\rfloor} . \qquad (1)
```

In particular we allow terms $`x_i j`$ for all $i$ and either sign of the quadratic coefficient on $j$. A fixed flip pattern before counting is harmless. The first block need have no permutation symmetry. The second enters only through its count, a substantive restriction. The [two-triple proof](triples.md) has no such restriction but requires both lengths at most four.

Fixing one spin and summing uses $`B_{2k}=2B_{2k-1}`$ for $`k\ge1`$. Thus take $`r=3`$ and $`n=2k+1`$. At $`n=0`$ the single-triple argument suffices. For the cell of the two central count levels, a positive constant below one minus the sum of squared deviations from those levels attains equality.

## One row charges one count

Let $`w(j)=\binom nj`$ with value zero outside the integer interval from zero through $n$. For any fixed $x$ of prescribed parity, write $D$ for the sum of the weights at selected counts of prescribed parity minus those at selected counts of the other parity. Whenever $`D\gt0`$ there is a selected count $j$ of prescribed parity with $`w(j)\ge D`$.

For a single interval of selected counts, decompose $w$ into its horizontal slices. Each nonempty slice of the intersection is an interval, so its alternating sum is at most one. Only slices meeting a selected count of the desired parity can contribute positively. This proves the claim, including empty and full selections.

The remaining strict quadratic events consist of two tails ending at $a$ on the left and starting at $b$ on the right, with $`a\lt b`$. By Pascal's identity the absolute alternating sums are $`\binom{n-1}{a}`$ and $`\binom{n-1}{b-1}`$, with signs determined by the two indicated endpoints. If only one tail is positive, that endpoint pays. If both are positive, the endpoints have the same parity. Since $n$ is odd, $`a+b\ne n`$. Reflect the axis and change the parity convention if needed so that $`a+b\gt n`$. Then $`b-1\ge\max(a,n-a)`$. Symmetry and monotonicity from the middle give

```math
 \binom{n-1}{a}+\binom{n-1}{b-1}
 \le \binom{n-1}{a}+\binom{n-1}{a-1} = w(a) .
```

This use of an exterior pair of tails goes beyond assuming convex superlevel sets.

## Reflect four positive rows

Let $`v_1,\ldots,v_4`$ be the four triples of the prescribed parity. Each of the three columns of spins sums to zero. Write $`D_i`$ for the signed sum in row $`v_i`$. If the sum of these four quantities is at most $`3B_n`$, subtracting all selected words in the remaining rows gives (1). Otherwise each $`D_i`$ is positive since each is at most $`B_n`$. Choose $`j_i`$ by the row lemma. Put

```math
 j'_i=\frac12\sum_{a=1}^4 j_a-j_i,\qquad
 \delta=\sum_i D_i-3B_n\gt0.
```

The new counts are integers because all four chosen counts have the same parity. We claim $`w(j'_i)\ge\delta`$ for every $i$, which in particular puts each new count in range.

To see this, measure the loss of weight as a function of squared distance from the middle. At any integer $j$,

```math
 s(j)=(j-n/2)^2-1/4,\qquad B_n-w(j)=F(s(j)) .
```

Interpolate $F$ linearly between the points $`s=t(t+1)`$ for nonnegative integers $t$, corresponding to $`j=k+1+t`$ and its reflection. It is increasing in the weak sense, starts at zero, and is concave. Indeed the consecutive slopes are $`w(k+1+t)/(k+2+t)`$ by the ratio of consecutive binomial coefficients. They decrease to zero, with the extension constant once the weight vanishes. Such an $F$ is subadditive by concavity along the segment from zero to the sum of its arguments.

The linear map $`R=\tfrac12{\bf1}{\bf1}^{\mathsf T}-I`$ on four entries is orthogonal and fixes constants. It sends the chosen counts to the new counts, so the sum of $`s(j_i)`$ is unchanged. Consequently

```math
 B_n-w(j'_i)\le F\left(\sum_a s(j_a)\right)
 \le\sum_a(B_n-w(j_a))\le B_n-\delta .
```

Finally apply $R$ to every column of the four rows $`(1,v_i,j_i)`$. It keeps the constant column and negates each spin column. The full column Gram matrix is unchanged. This preserves the sum of every quadratic, including all cross terms and fields. Thus

```math
 \sum_i p(-v_i,j'_i)=\sum_i p(v_i,j_i)\gt0 .
```

At least one reflected row scores positively. Its triple has the wrong parity and it costs at least $`\delta`$ words outside the cell. This pays the full excess over $`3B_n`$, proving (1).

## Why the pairing step still needs care

The following test in the same model distinguishes (1) from a shortcut via [the two-draw inequality (13)](../cr-two-marks/product.md#two-draws-and-cancellation-of-the-cross-interactions) at `6c8cbb8285bd7143e23ab6545c28192e712507d1`. Let $`i,j`$ count negatives in two triples, take $`p=2i(j-i)-1`$ and ask for odd then even parity. The four cells in even-even, even-odd, odd-even and odd-odd order have respectively

```math
 \begin{aligned}
 \#\{x:p(x)\gt0\}&=(0,3,9,3),\\[0pt]
 \#\{(x,y):p(x)+p(y)\gt0\}&=(0,33,81,69).
 \end{aligned}
```

The second row counts ordered pairs **in the same cell**. Neither test has ties there. The original excess is three, within (1). Its square is nine. But the paired excess is $`81-33-69=-21`$. Thus one cannot upper bound that square by replacing products of event indicators with the test of the summed score on both sides. On the subtracted side one very positive score can admit a partner that failed the original test. This failure already occurs on the convex region $`i\ge1,\ j\ge i+1`$ of counts.

[reflection.py](reflection.py) computes both rows directly from the 64 words, checks the reflection on all monomials through degree two for two examples, then checks 29,344 interval or exterior cases and 106,260 count quadruples up to permutation for odd lengths through 41. Run `python3 -B -W error reflection.py` in this directory. These are exact finite controls. The unrestricted sign-word problem still needs a way to replace a whole row by one compatible choice when no common count is available.
