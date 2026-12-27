# When the logarithmic cost is necessary

[All-pair upper bound](endpoint.md) · [Translation restrictions](orbits.md)

The upper bound pays separately to replace squared differences of integer scores by bit disagreements. Can the logarithm be removed by changing the scores, reusing parity intermediates, or combining small groups of these payments?

For a uniform random binary $N$ by $N$ matrix the following two obstructions hold with high probability. They concern different restrictions. All ranks count nonnegative real products on all ordered pairs, and all logarithms in this note are binary.

* Allow a DAG of parities with any reuse. Each new mask may be an arbitrary function of a real affine score of the earlier bits. Paying separately for the loss on each new mask costs at least $`(1-o(1))N\log N`$ terms.
* Alternatively use integer linear lifts of the output rows on the input bits. Allow **any** factorization within each group of at most $k=o(N)$ rows, with separate payments across groups. The total cost is at least $`N(\log(N/k)-O(1))`$ up to an $O(1)$ loss in the number of rows charged. This applies after column complementation and even on any input block of fixed positive relative size.

The first restriction allows interdependencies between successive parities. The second permits arbitrary mixing of contributions within a group. Neither is assumed of the minimum nonnegative rank of $H-\delta H_A$. In particular a factorization of the entire sum need not split into separate products at the same width.

## A support test

Take a set of words with labels from a set of size $s$. If a width $r$ product is zero on the diagonal and strictly positive for every ordered pair of distinct words with equal labels, then there are at most $s 2^r$ words. Encode each word by its label and the subset of row factors that are positive at it. If two encodings coincide, every term vanishes on that ordered pair since it vanishes on the second word paired with itself.

We apply this to one word per distinct score, where a score may be vector valued. The tested product may have arbitrary additional nonnegative contributions as long as the diagonal stays zero. This is the elementary support argument underlying the logarithmic lower bound for distance matrices, compare [Hrubeš, introduction and reference 1](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=1).

## Scalar losses with shared parity intermediates

Start with the input masks and zero. Allow complements, repeated use and affine offsets without charge. Each step introduces a bit with a **new** parity mask $a$, obtained by applying any function to a real affine combination $L$ of the available bits. Demand a separate zero-diagonal nonnegative product at this step which is positive whenever $L(x)\ne L(y)$ and the new bits agree. The product may be scaled arbitrarily by a positive number. This covers a nonnegative loss such as

```math
 \alpha (L(x)-L(y))^2-\beta [a(x)\ne a(y)],\qquad \alpha,\beta\gt0,
```

or any positively weighted sum of such losses onto this bit, by choosing one of the scores. For the displayed loss nonnegativity already forces the bit to be determined by the score. We may discard duplicate masks since all future affine combinations can use an earlier copy.

Let $q$ be the number of different scores on reachable words, and $r$ the number of products charged to this step. Then

```math
 q\le 2^{r+1},\qquad
 a\text{ is the XOR of at most }q-1\text{ earlier masks}. \qquad (4)
```

The first bound uses the support test with two labels. For the second interpolate the sign of the bit on the $q$ score values by a real polynomial of degree at most $q-1$. The score itself is a linear combination of the constant and the earlier Walsh characters. A product of characters is the character of their XOR. The coefficient at $a$ in the interpolated sign is nonzero, so some monomial of degree at most $q-1$ generates $a$. This uses only identities on actual words, even when predecessor bits obey many relations. A genuinely new mask therefore needs $q\ge3$ and $r\ge1$.

**Counting proof.** Put $K=\lfloor N/(\log N)^3\rfloor$ and consider large enough $N$. Suppose the total payment is at most $R\le N\log N$. There are at most $R$ new masks. Encode the sequence in topological order, allowing a stop symbol and one flag per gate.

* If $q\le K$, use (4) and at most $K$ names of preceding masks, padded with zero. This takes $O(K\log(N+R))$ bits per step.
* If $q\gt K$, name the mask directly in $N$ bits. There are at most $R/(\log K-1)$ such steps by (4).

Naming the $N$ selected outputs takes $O(N\log(N+R))$ more bits. The small steps, flags, termination and outputs together take $o(N^2)$ bits. The large steps cost at most $NR/(\log K-1)$. The decoder needs only masks, so arbitrary real descriptions never enter the count. For $R=(1-\varepsilon)N\log N$ with fixed $\varepsilon\gt0$ this yields at most $`2^{(1-\varepsilon+o(1))N^2}`$ possible matrices. One may also take $`\varepsilon=10\log\log N/\log N`$ for large $N$ since the small-step cost is $O(N^2/\log N)$ and $`\log K=\log N-3\log\log N-o(1)`$. This proves the first claim. Each constant number of additional freely specified masks only adds $O(N)$ bits.

The order is sharp by lifting each of the original rows directly and folding, then collecting a sufficiently large common input price. The argument allows arbitrarily high precision, correlated predecessors and changes of intermediate parity basis. A gate with arbitrary nonlinear **intermediate** bits lies outside this argument.

## Many distinct scores in a group

Let $P$ consist of $t$ rows on $n$ input bits, and let $B$ be any integer matrix of the same shape with $B\bmod 2=P$. Include any constant score offsets if desired. Consider one group payment, a zero-diagonal nonnegative product of width $r$, required to be positive on pairs with

```math
 Px=Py,\qquad Bx\ne By,\qquad c(x)=c(y). \qquad (5)
```

The first equality is binary, the inequality is over the integers and $c$ is any single control bit, possibly constant. A sum of separately nonnegative lifted losses inside the group satisfies (5) even with multiple signed lifts per output, by retaining one positively weighted lift per row. Condition (5) still holds if only the equal-control branch is charged, or if other nonnegative zero-diagonal terms are absorbed into the same payment.

Let $I(P)$ be the number of independent subsets of the **labeled columns** of $P$ over the binary field, including the empty set. Then

```math
 r\ge\log|\{Bx:x\in\{0,1\}^n\}|-t-1\ge\log I(P)-t-1. \qquad (6)
```

For the first bound take one representative per score and apply the support test with labels $(Px,c(x))$. To prove the second, any binary independent set of columns remains real independent in $B$ because some minor has odd determinant.

Here is a direct proof that the number of distinct subset sums of a finite list of real vectors dominates the number of its independent subsets. Induct on list length in every dimension, starting with one empty sum. A zero final vector can be removed. For a nonzero final vector $v$, write $S$ for the previous sums. The new sumset is $S\cup(S+v)$. On each occupied line parallel to $v$, translating the last point in direction $v$ adds at least one point. The number of such lines is exactly the number of distinct previous sums in the quotient by the line spanned by $v$. Apply induction first to the original shorter list and then to its quotient. The two independent-set counts cover respectively the subsets omitting $v$ and those containing $v$, since independence after projecting is equivalent to independence with $v$ adjoined. This proves (6).

If every nonempty XOR of these $t$ rows has weight at least $d\gt0$, every proper subspace of the binary $t$-space misses at least $d$ column positions. Indeed a nonzero linear functional annihilates that subspace. Greedily choosing ordered independent columns gives at least $d^t$ ordered bases. Hence

```math
 r\ge\log(d^t/t!)-t-1\ge t\log(d/t)-t-1 . \qquad (7)
```

## Uniformity under blocking and choices of sign

Fix any constant $0\lt\gamma\le1$. With high probability over the square matrix $A$, the following holds simultaneously for **every** choice of at least $\gamma N$ input positions and every choice of columns to complement. On this restriction one may discard $O_\gamma(1)$ output rows so every nonempty XOR of at most $\rho N$ remaining rows has weight at least $\rho N$, for some constant $\rho\gt0$ depending only on $\gamma$.

To see this choose $0\lt\rho\lt\min(\gamma,1/2)$ small enough that $2h(\rho)\lt\gamma/2$, where $h$ is binary entropy. Fix the retained columns and complements. For fixed linearly independent masks choosing $s$ combinations of rows, the resulting $s$ words are independent uniform on the retained bits, since the column map onto $s$ bits is surjective and the complement choice is fixed. There are at most $2^{Nh(\rho)}$ binary words of length $N$ with at most $\rho N$ ones by the binomial theorem with weights $\rho,1-\rho$. The same bound applies to shorter words by padding. Allowing all $s$ masks of weight at most $\rho N$, the chance that some independent $s$ of them all give words of weight less than $\rho N$ is at most

```math
 2^{sN(2h(\rho)-\gamma)}.
```

Even multiplying by $4^N$ for column choices this tends to zero for any fixed integer $s\gt4/\gamma$. Thus the span of all bad masks has dimension less than $s$. Discard a set of fewer than $s$ row positions on which coordinate projection is injective on that span, obtained from pivot columns of a basis. No bad nonzero mask is supported on the remaining positions.

Now partition the output positions into groups of size at most $k=o(N)$ after any of these choices. Apply (7) in every group avoiding the discarded rows, with $d=\rho N$. For groups containing exceptions one can still use the good rows to bound the number of scores from below while charging all label bits of the group in (6). Writing $t_g$ for the number of good rows in group $g$, with the empty subset contributing one if $t_g=0$, gives

```math
 \sum_g r_g
 \ge \sum_{g:t_g\gt0} t_g\log(\rho N/k)-N-\#\{\text{groups}\}
 \ge (N-O_\gamma(1))\log(\rho N/k)-2N .
```

The same argument covers overlapping groups of at most $k$ with total label count $O(N)$ by assigning each output to one occurrence for counting bases and charging all labels in every group. The support premise must hold on that input block, with other bits fixed. This applies to a bounded number of blocks in [the endpoint construction](endpoint.md#join-the-blocks) by taking a largest one. An unbounded number of blocks already incurs a superlinear **listed** merge price there if every output is charged at each merge. The latter observation is only about that price. A new way of merging or factoring the entire loss jointly is unconstrained.

## Checks and limits

[Exact tests](prices.py) enumerate the interpolation implication on 9,622 attainable parity readouts, including 2,672 new masks. They compare real and binary subset counts for 6,561 two-row lifts, check 19,683 control partitions and verify the basis count on 2,520 positive-distance examples. [Lean](Support.lean) proves the support bound for real factors given diagonal zeros and positivity on distinct same-label pairs. The interpolation, counting, quotient and probability arguments are hand proofs.

These are restrictions on how products are assembled. A single full matrix can have a factorization with no separate payment for any prescribed score, or mix all its rows in one payment. Condition (5) alone with one group gives no superlinear lower bound. The unrestricted linear-width question and independent priority checks remain open.
