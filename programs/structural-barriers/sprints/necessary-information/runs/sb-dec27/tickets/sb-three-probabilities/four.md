# Spanning prefixes and dimension four

**Candidate theorem.** With three reception probabilities the comparison $T\ge R$ holds in binary dimension $K\le4$ for every transmission and receiver count. More generally each receiver may independently draw a count according to one of three distributions, then sample a uniform subset of that size. We keep all-receiver rows shared in $R$.

Use [the result for at most two selected receivers](double.md) whenever one type has multiplicity one or two, and the [two-type result](../sb-erasure-mean/channels.md) if a type is absent. Otherwise use the [minimum-count center](moment.md#conditional-laws) with continuous tie marks. Conditional on its successful rows the other three types have multiplicities at least $2,3,3$ in that order, putting the center's type first. Their mask laws are still mixtures of uniform counts.

Expose each fresh row $y$ in turn. The fixed prefix $X$ includes the successful center and spans. The remaining tail rows are fresh and averaged inside each score. For each score the mean is positive and the value at zero is positive because one can include the whole center in a mask of any allowed count. Success for each score is averaged over the mask.

## Remove directions common to all bases

A coloop of $X$ is a row whose deletion lowers rank. Complete the coloops to a row basis using rows of $X$. Every other row of $X$ has zero entries in all coloop coordinates in this basis. Each score is nondecreasing in each coloop bit of $y$ for fixed other bits. Indeed if the coloop is sampled, its bit does not matter. If omitted, changing this bit to one cannot decrease the rank of the sampled fixed rows together with $y$. Fresh completion probability is nondecreasing in this rank. Conditional on the remaining coordinates we may factor all these scores as a lower bound over the independent bits, by successive scalar covariance for nonnegative increasing functions. This step works with repetitions. It suffices to compare the products of the **averages** over the coloop bits.

Write $k$ for the remaining dimension. In each normalized Fourier expansion as in [the change of measure](tilt.md), retain just the normals with zero coloop coordinates. This is exactly averaging over the coloop bits, and leaves the means unchanged. When $k=0$ the comparison is immediate.

## Bounding the mass on a set of normals

For a nonzero remaining normal $v$ write $d_v$ for the Hamming weight of $Xv$. We have $d_v\ge2$. Indeed if only one row detects $v$, this row is a coloop. For any set $A$ of such normals put

```math
\alpha(A)=\max_{B\subseteq A\ \mathrm{independent}}\sum_{v\in B}\frac1{d_v}.
```

Then every averaged score with normalized array $F$ satisfies

```math
\sum_{v\in A}F(v)\ \le\ \frac{\alpha(A)}{2}\left(1-\sum_v F(v)\right)
\ \le\ \frac{\alpha(A)}2\left(1-\sum_{v\in A}F(v)\right). \qquad (1)
```

To prove it, first fix the whole tail and a count $m$, without normalizing. Count subsets of size $m$. A nonconstant term using $y$ chooses $m-1$ other rows spanning exactly the hyperplane with some normal $v$. Its contribution to the magnitude is $1/2$. Extend that subset by any one of the $d_v$ positions of the fixed prefix detected by $v$, giving this extension weight $1/d_v$. The resulting $m$-set spans without $y$. For each such spanning set, a contributing $v$ detects exactly one of its rows, which determines the deletion uniquely. Distinct such $v$ map to distinct unit vectors on the spanning set. They are independent. Hence the summed extension weights for $v\in A$ at that spanning set are at most $\alpha(A)$.

The spanning sets without $y$ contribute to the constant success at $y=0$, together with the sets that span even with a zero row. This proves the unnormalized inequality. Average over the tail and counts using the respective subset probabilities and divide by the total mean. Averaging coloop bits can only increase the value at zero, since it drops nonpositive character terms there. This proves (1). In particular the total mass satisfies

```math
s\le\frac{k}{4+k}.
```

## Distribute the weight-two directions

For any two positions $j,l$ in the support of a weight-two word $Xv$, the transposition of those positions preserves the image of $X$ on the remaining normal space. Swapping bits on any word changes it by zero or by that weight-two word. It is induced by an invertible linear change of normal coordinates since $X$ is injective. Extend by identity on the removed coordinates. The corresponding change of row basis permutes fixed positions, and preserves the fresh uniform law. Each array $F$ is invariant under the induced permutation of normals, by uniform sampling within counts.

The graph of these pairs is a union of cliques, by adding weight-two words with one position in common. Within a clique all pairs are equivalent under these swaps. The subspaces spanned by the pairs from different cliques are independent of each other by disjoint supports. Write $r$ for the rank of all the weight-two words.

Use the weights $\lambda_1=9/10,\lambda_2=\lambda_3=2/3$ in [the common density](tilt.md). Partition normals into $A_1,A_2,A_3$ by an index attaining the maximum $\lambda_i F_i(v)$, breaking ties in index order. All pairs of a clique go to the same index. Thus, writing $r_i$ for the rank of the weight-two words assigned to $i$, we have $\sum_i r_i=r$.

Put $\alpha_i=\alpha(A_i)$ and $z_i=\sum_{v\in A_i}F_i(v)$. If $r\lt k$, independent normals in $A_i$ give $\alpha_i\le k/3+r_i/6$. Hence $\sum_i\alpha_i\le4+3/6=9/2$. If $r=k$, every word in the image is even, so $\alpha_i\le k/4+r_i/4$ and $\sum_i\alpha_i\le4$. By (1) and concavity,

```math
z_i\le\frac12,\qquad
\sum_i z_i\le\sum_i\frac{\alpha_i}{2+\alpha_i}\le\frac97,\qquad
\sum_i\lambda_i z_i\le\frac23\frac97+\left(\frac9{10}-\frac23\right)\frac12\lt1 .
```

This is the needed mass bound even though different normals may have different maximizing types.

## Finish

For $k\le4$ the cost constant in [the change of measure](tilt.md#the-cost) is at most $15\log(16/15)\lt97/100$. At $s_i\le1/2$ the bounds (3) there give

```math
2B(9/10,s_i)\gt(97/100)(9/10)^2,\qquad
3B(2/3,s_i)\gt(97/100)(2/3)^2 .
```

Thus each exposure increases weakly the expected product of the three conditional scores raised to their respective multiplicities. The initial product is the conditional success of the experiment sharing just the center positions. The final one, averaged, gives actual joint success. Integrate the center values, masks and tie marks. The [fixed-mask center comparison](../sb-erasure-mean/center.md#the-center-comparison-for-fixed-masks) gives the theorem. The arithmetic can be checked by rational bounds in [tilt.py](tilt.py).

## Checks

[CommonTilt.lean](CommonTilt.lean) checks the finite variational implication including zeros of the density, the sum-of-squares comparison for the maximizing array, the tangent inequality and the final mass estimate. [tilt.py](tilt.py) checks the two series bounds with a geometric remainder and independently tests selected subsets of normals, transposition invariance and the maximum mass on $80568$ ordered triples of counts for prefixes at $N=9,K=4$. It uses [the parent enumeration](../sb-erasure-mean/finite.py) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece`. The structural bound (1), Fourier series argument and erasure comparison are hand proofs.
