# A fixed reception pattern can give the wrong sign

These are my statement-only controls for the [decoder obligation](../../../../../../OBLIGATIONS.md). I froze the four-position test and my prior exposure before consulting the evidence for this assignment. The question compares the probabilities **averaged over independent subsets with prescribed sizes**. The distinction is essential.

## The obstruction and its average

Take $`K=2`$. At four positions ask six receivers to use the six different pairs. An edge spans exactly if both endpoints carry different nonzero vectors. Four pairwise distinct nonzero colors cannot be chosen from three. No position is common to all receivers. With independent occurrences the success probability is $`(3/8)^6`$, strictly positive. Adding unused positions preserves this conditional counterexample for any $`N\ge4`$.

The obstruction also locates a failure of conditional association. Require all four cross edges between two pairs of vertices to succeed. There are 18 colorings under that condition. Six have the first pair distinct, six have the second pair distinct and six have neither pair distinct. The two remaining success events each have conditional probability $1/3$ but never occur together.

Return to the stated law with $`N=4`$ and six independent uniform pair choices. Let $`d(v)`$ count successful edges of a vector tuple $v$. Conditional on $v$, success in the original experiment has probability $`(d(v)/6)^6`$. Of the $`6^6`$ ordered choices of pairs exactly six have both vertices common. Exactly $`4(3^6-3)`$ have one common vertex. In the one-common case this vertex must be nonzero, after which each independent remaining occurrence succeeds with probability $1/2$. Thus the two probabilities are

```math
\begin{aligned}
A&=\frac{\sum_v d(v)^6}{4^4\,6^6}=\frac{1043}{18432},\\[0pt]
B&=\frac{6(3/8)+4(3^6-3)(3/4)2^{-6}+
  (6^6-6-4(3^6-3))(3/8)^6}{6^6}\\[0pt]
&=\frac{766699}{226492416}.
\end{aligned}
```

The difference $`A-B=12049685/226492416`$ is positive. The conditional obstruction gives no counterexample to the ticket even when extended by unused positions. That extension constrains the random subsets.

## Exact finite test

[exact.py](exact.py) evaluates the two experiments by different counts. It uses only integers and rational numbers. Put $`D=\prod_i\binom{N}{m_i}`$ and let $`F(k,m)=\prod_{j=0}^{k-1}(2^m-2^j)`$ count full row rank binary arrays of size $`k\times m`$, with value zero for $`m\lt k`$ and empty product one.

For $A$ put the $N$ original vectors in the columns of a matrix. Its row rank must be $K$. Every $K$-dimensional row space $W$ occurs exactly $`F(K,K)`$ times by counting ordered bases. A subset gives full rank just when it meets the support of every nonzero word of $W$. Count the good subsets of size $m$ by $`g_m(W)`$. Independent sampling now gives

```math
A=\frac{F(K,K)}{D\,2^{NK}}\sum_W \prod_i g_{m_i}(W).
```

The program visits each row space once by its reduced echelon basis and groups equal count vectors. It checks that the total multiplicity is $`F(K,N)`$.

For $B$, let $`D_c`$ count tuples with exactly $c$ positions in their total intersection. Choose those positions and exclude all additional ones by inclusion and exclusion.

```math
D_c=\binom{N}{c}\sum_{j=c}^{\min_i m_i}(-1)^{j-c}
   \binom{N-c}{j-c}\prod_i\binom{N-j}{m_i-j}.
```

Write $`R_c(r)`$ for the number of common arrays of rank $r$. It starts with $`R_0(0)=1`$. Each new column gives $`2^r`$ ways to keep rank $r$ and $`2^K-2^r`$ ways to raise it by one. For a given common array, work modulo its span and count the lifts independently for each occurrence. This gives

```math
B=\frac1D\sum_c D_c \sum_r \frac{R_c(r)}{2^{Kc}}
   \prod_i \frac{F(K-r,m_i-c)}{2^{(K-r)(m_i-c)}}.
```

Run `python3 -B exact.py` in this directory. For $`1\le N,L\le8`$, all $`1\le K\le N`$ and all sorted tuples with $`K\le m_i\le N`$, there were 43,713 cases, 1,170 equalities and 42,543 strict increases under the original sharing. Sorting removes only receiver permutations. The script checks both formulas independently on the four-position case above. These tests have no asymptotic force.

## Exact boundary cases

If any $`m_i\lt K`$ both probabilities vanish. If $`L\le2`$ the laws agree for every choice of subsets, since each occurrence outside the total intersection is private. They also agree if all sizes are $N$.

For $`K=1`$ one can condition on any fixed subset tuple. Start from the experiment with only the common positions shared. Take one position and merge all its occurrences. Given all other vectors, either both experiments fail already, or the only remaining requirement is for some number $d$ of receivers to see a one there. The probability changes from $`2^{-d}`$ to $1/2$ when $`d\ge1`$, and stays one for $`d=0`$. Iterating gives the comparison. The four-position example prevents extending this argument to higher dimension without further work.

## Dense control with at most one omission per receiver

Suppose each receiver misses at most one position. Here $`A\ge B`$ holds even for fixed subsets. This check includes arbitrarily many receivers and arbitrary dimension.

Remove the common positions and condition on their vectors. Write $h$ for the number of remaining positions, $d$ for the dimension modulo the common span, and

```math
P(d,h)=2^{-dh}F(d,h).
```

If $`h=0`$ the two experiments coincide. Otherwise every remaining position is omitted by at least one receiver. In the quotient, the original event is exactly that every single deletion from the $h$ shared vectors leaves a spanning tuple. Repeated omissions add no new condition, and a receiver with no omission imposes none either. With private occurrences, the receivers are independent conditional on the common vectors, and their joint probability is at most $`P(d,h-1)^h`$ by keeping one receiver for each omission.

For $`d=0`$ both experiments succeed, and for $`d\ge h`$ they fail. Dimension one follows from the merging argument above. Take $`2\le d\le h-1`$ and $`s=h-d`$. Conditional on full rank, the random $d$-dimensional row space is uniform. Deleting coordinate $j$ reduces rank precisely if the row space contains the $j$-th coordinate unit vector. Hence all deletions work if and only if the orthogonal complement has nonzero projection on every coordinate. That complement is a uniform $s$-dimensional space. Represent it by $s$ uniform independent binary rows of length $h$ conditioned on full row rank.

The probability of no zero column in this last matrix conditional on full row rank is at least $`(1-2^{-s})^h`$. Indeed replacing each zero column independently by a uniform nonzero one gives the law conditioned on having no zero column and cannot lower the rank. Reverse the conditioning by Bayes' formula. The original probability in the quotient is therefore at least $`P(d,h)(1-2^{-s})^h`$. The product formula gives

```math
P(d,h-1)=P(d,h)\frac{1-2^{-s}}{1-2^{-h}},\qquad
P(d,h)^{h-1}\le(1-2^{-h})^{2(h-1)}\le(1-2^{-h})^h.
```

The last bounds use at least two factors and $`h\ge2`$. Substitution proves the required lower bound $`P(d,h-1)^h`$, then averaging restores the result. This argument no longer gives a coordinatewise nonzero test for larger omissions.
