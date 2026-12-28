# A one-bit equality test at unit cover weight

This is the independent calculation for the three statements of `sb-check-unit`, written before opening the linked evidence. It uses the frozen gated table and also tests whether unrestricted, unbalanced one-bit decoders could evade the proposed threshold. The three conclusions from the statement are a finite bound below the threshold, logarithmic growth on approach from below, and unbounded cost at the threshold even on total tasks.

The domain is finite, nonempty and exactly $`P(x,z)\land Q(y,z)`$. Every target is Boolean. The minimum fractional weight covering every pair of $P$ by rectangles contained in $P$ is one. The first separate procedure sends at most two bits from $x$ to a decoder with $`(y,z)`$ and has error at most $`1/3`$. The second sends at most one bit from $`(x,y)`$ to a decoder with $z$ and has error at most $e$. The chain sends $p$ bits from $x$, then $q$ bits from the first field and $y$ to a reader with $z$. Its error budget is $`1/3`$. Each input is fixed before the public fair coins. All guarantees are pointwise. Binary fields include all control and are padded to fixed maxima. Descriptions and local computation are free.

Let $`C(e)`$ be the supremum, over the eligible tasks, of the minimum of $`\max(p,q)`$. Use the constants

```math
c=1-\frac{\sqrt{2}}2,\qquad
\lambda=2c,\qquad E=\frac{3+\sqrt{2}}{14},\qquad
\Delta=E-e.
```

In particular $`1/4\lt c\lt 1/2`$, $`E\lt 19/60`$ and $`\lambda-c^2=(1+\lambda)E=1/2`$.

## 1. An obstruction for one-bit equality

Suppose the second procedure can distinguish equality on $n$ labels, with $`n\ge 2`$. On each tape, let the two message cells have masses $`p_0,p_1`$ under a uniform label. Let $`a_j`$ be the mass in cell $j$ on which the diagonal is accepted. The decoder given $j$ accepts at least those labels. If $t$ is the diagonal hit rate, $u$ the off-diagonal acceptance rate and $h$ the acceptance rate on independent uniform labels, then

```math
t=a_0+a_1,\qquad
h=\frac{t}{n}+\left(1-\frac1n\right)u
\ \ge\ p_0a_0+p_1a_1.
```

Use $`0\le a_j\le p_j`$. The supporting line is

```math
\lambda t-h\le
\sum_{j=0}^1 p_j\max(0,\lambda-p_j)\le c^2.
\qquad (1)
```

A single positive term is at most $`c^2`$ by completing the square. With two positive terms the sum is $`\lambda-p_0^2-p_1^2\le\lambda-1/2=c^2`$. This covers unused messages and arbitrary asymmetric acceptance sets.

Average (1) over tapes. The coefficient of $t$ is $`\lambda-1/n\gt 0`$, the mean of $t$ is at least $`1-e`$ and the mean of $u$ is at most $e$. Rearrangement gives

```math
(1+\lambda)\Delta\le\frac{1-2e}{n}.
\qquad (2)
```

For $`0\le e\lt E`$ this implies $`n\le 1/\Delta`$. The same restriction applies to any submatrix equivalent to equality by column flips. A reader knows the column and can invert the output for free.

## 2. Uniform control of the number of rows

An optimal fractional cover exists by finiteness. As its weights sum to one, every positive-weight rectangle contains every pair of $P$. Hence $`P=X_0\times Z_0`$. For each fixed $y$, all suppliers $`x\in X_0`$ have exactly the common question set $`Z_y=\{z\in Z_0:Q(y,z)\}`$. Count distinct answer rows on that set, with a single empty row if needed.

### A complete test tree has depth at most five

In a complete test tree of depth $d$, a question is assigned to each binary prefix of length less than $d$. Every length-$d$ path is realized by a row answering those questions with the path bits. At depth six, fix one supplier for each path and then fix the second procedure's tape. The two possible messages define two deterministic predictors on prefixes. For either predictor, its six mistake bits determine the path by recursion. Under the uniform path the mistake word is therefore uniform. Each predictor's mistake count $`M_j`$ has mean three and

```math
\mathbb E|M_j-3|=2^{-6}\sum_{i=0}^6\binom6i|i-3|=\frac{15}{16}.
```

The supplier can choose the better message for a path, but must use that same message for all six questions. By the triangle inequality,

```math
\mathbb E\min(M_0,M_1)
=3-\frac12\mathbb E|M_0-M_1|\ge\frac{33}{16}.
```

Averaging also over tapes and a uniform step gives error at least $`11/32\gt 1/3`$. Every path and step specified a legal fixed input independently of the tape. Thus pointwise error at most $`E`$ precludes depth six. It also precludes the matrix $`[i\le j]`$ of size 64, up to column flips. On an interval of 64 ordered indices one can repeatedly ask the last index of the lower half and then restrict to the half selected by the answer.

### Long paths force one of two submatrices

Make a binary tree separating the distinct rows. At each nonsingleton node split on any question where two surviving rows differ, keeping both nonempty children. Each leaf is a single row. On a path of length $H$, take one row from the discarded side of every split. The splitting columns are distinct, as are the chosen rows. Flip columns so the continued side at each split has answer zero. In order of selection this square submatrix has ones on its diagonal and zeros below.

Color each pair $`i\lt j`$ by the entry in row $i$, column $j$. A homogeneous set of color zero yields equality. A homogeneous set of color one yields the triangular matrix just excluded. Put $`k=\lfloor 1/\Delta\rfloor+1`$. The two-color Ramsey recurrence gives

```math
H\lt R(k,64)\le\binom{k+62}{63}.
```

Indeed, examining the neighbors of a vertex in each color gives $`R(a,b)\le R(a-1,b)+R(a,b-1)`$ with boundary value one, and Pascal's rule gives the binomial bound. By (2) an equality of size $k$ is impossible.

For a separating tree of height at most $H$ on a row set supporting complete test trees of depth at most $d$, the number of leaves is at most $`\sum_{i=0}^d\binom Hi`$. This follows by induction on height. At a split, both children have depth bound $d$, and one has bound $`d-1`$ since two complete depth-$d$ tests could be joined at the split. At height zero or depth bound zero there is just one row. Apply Pascal's rule again. Taking the maximum over $y$ gives a row count

```math
M=O(1+\Delta^{-315}).
\qquad (3)
```

### Recovering a row and sending one bit

Use the least odd $`T\ge18\ln(60M^2)`$. The supplier sends $T$ independent runs of the first message, padded to $`2T`$ bits in total. The observer with $y$ has a public separating question for each pair of distinct rows of that $y$. On each such question, run the first decoder on the corresponding tapes and take a majority. For one fixed input and question, if $W$ counts mistakes then $`\mathbb E2^W\le(4/3)^T`$. Hence

```math
\Pr(W\ge T/2)\le(2\sqrt{2}/3)^T
=(1-1/9)^{T/2}\le\exp(-T/18).
```

By a union bound the probability that any chosen answer is wrong is at most $`1/60`$. No independence across questions is required. All correct answers identify the unique row. For inconsistent results choose any row. Use a fixed representative supplier of the selected row and $y$ to send the second message on independent fresh coins. The reader runs its decoder with that bit and $z$ alone. On correct selection the representative gives the true answer on every legal question. Fresh randomness preserves the pointwise bound even conditional on selection. Empty question sets and inactive suppliers can use defaults.

Thus $`q=1`$, $`p=2T`$ and error is at most $`e+1/60\lt 1/3`$. By (3) this proves finiteness throughout the stated range and the claimed logarithmic upper bound. All choices of questions and representatives are local to the observer. The supplier never has to identify $y$.

## 3. A strict finite saving with fair coins

For even $`m\ge16`$, consider equality on $m$ labels. In each of the following rules the sender transmits the membership bit of its label in a public subset. A uniform subset of a specified cardinality makes $t$ and $u$ exact probabilities for each fixed diagonal and off-diagonal input respectively.

* For rule zero choose the nearest integer $k$ to $`cm`$, set $`v=k/m`$ and take a uniform subset of size $k$. Accept exactly when both labels are in the set. Here $`1/4\le v\le 1/2`$ since $`|v-c|\le1/(2m)`$ and $`9/32\lt c\lt 3/8`$.
* For rule one take a uniform half and accept exactly when both labels are in the same half.

Their coordinates are

```math
\begin{aligned}
t_0&=v, & u_0&=\frac{k(k-1)}{m(m-1)}
=v^2-\frac{v(1-v)}{m-1},\\[0pt]
t_1&=1, & u_1&=\frac{m-2}{2(m-1)}
=\frac12-\frac1{2(m-1)}.
\end{aligned}
```

Since $`v^2-\lambda v+c^2=(v-c)^2`$ and $`v(1-v)\ge 3/16`$, each rule satisfies

```math
u_i\le\lambda t_i-c^2+\frac{1}{4m^2}-\frac{3}{16m}.
\qquad (4)
```

The first rule has $`1-t_0\gt u_0`$ and the second has $`1-t_1\lt u_1`$. Mix with weight $`w=(1-v-u_0)/(1-v+u_1-u_0)`$ on the second. Both errors now equal $`r=u=1-t`$. By (4),

```math
(1+\lambda)r\le\frac12+\frac{1}{4m^2}-\frac{3}{16m}
\le\frac12-\frac{11}{64m},
\qquad r\le E-\frac1{16m}.
```

There are finitely many deterministic rules in the support, say $N$, counting each particular subset with its rule. Take a power of two $`L\gt 32mN`$. Assign each atom of mass $a$ exactly $`\lfloor La\rfloor`$ slots and fill all remaining slots by a fixed rule. This adds at most $`N/L\lt 1/(32m)`$ error on any input. Uniform slot selection uses a fixed number of independent fair bits. We have obtained a genuine one-bit procedure with pointwise error at most

```math
E-\frac1{32m}.
\qquad (5)
```

No exact sampling at an irrational probability is required.

## 4. Gates, tables and unrestricted final lengths

Put $`n=m-1`$. For $`x,z\in[n]`$ and $`y\in\{0,1\}^n`$ use the total task

```math
f(x,y,z)=[x=z]\,y_z.
```

Both domain predicates are full, so the minimum cover weight is one. The first message sends the two public random bits assigned to label $x$, independently assigned for different labels. The decoder tests agreement with the bits of $z$ and gates on $`y_z`$. Error is at most $`1/4`$. For the second message replace $x$ by the extra label $m$ if $`y_x=0`$, then use (5) against $z$. Only the sender needs the gate in this second procedure.

For any chain of lengths $`p,q`$, fix its tape and concatenate $`B(a,y)`$ for all $`2^p`$ fields $a$, defining arbitrary reports on unused fields. These $`q2^p`$ bits determine a reconstruction $`V(y)`$ of $y$. For coordinate $z$, compute $`A(z)`$ on that same tape, look up the corresponding report, and run the reader at $z$. This simulates exactly the legal input $`x=z`$. Thus for uniform $Y$ independent of the tape and Hamming distance $d$, the joint expectation of $`d(Y,V(Y))`$ is at most $`n/3`$.

For each tape there are at most $`2^{q2^p}`$ reconstructions. For each fixed word $v$ the sum of $`2^{-d(y,v)}`$ over all $y$ is $`(3/2)^n`$ by multiplying the two choices per coordinate. Summing over all reconstructions bounds the contribution of the chosen one. Average over tapes and apply Jensen's inequality to obtain

```math
2^{-n/3}\le\mathbb E\,2^{-d(Y,V(Y))}
\le 2^{q2^p}(3/4)^n,\qquad
q2^p\ge\frac{n}{3}\log_2(32/27).
\qquad (6)
```

This holds even with arbitrary final length. For $`b=\max(p,q)`$, the left side of the last inequality is at most $`b2^b\le 2^{2b}`$. As $`\Delta\downarrow 0`$ take the largest even $`m\le 1/(32\Delta)`$. Eventually $`m\ge16`$, $`n=\Theta(1/\Delta)`$ and (5) is at most $e$. Consequently (6) gives the reverse logarithmic bound. At $`e=E`$ all even $`m\ge16`$ qualify, so the costs are unbounded on total tasks.

The logarithmic estimate concerns growth on approach from below. No optimal leading constant or exact formula for each finite alphabet is inferred.
