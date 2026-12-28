# Short lengths with three reception probabilities

**Candidate theorem.** At $13\le N\le159$ and $6\le K\le N-4$, the three-probability comparison holds for every receiver count. The finite part of the proof uses [ranges.cpp](ranges.cpp). It bounds a continuum of probabilities and unbounded multiplicities by inequalities. It does not enumerate row matrices or sample channel parameters.

Use [the reduction to nonfull masks](dense.md) and the notation of [the pair criterion](size.md). There are three groups, indexed from zero in order of increasing reception probability. Each has at least three members. Let $U=T/\prod a_i-1$ and $\nu=s(N,K)$. Write $`C_{ij}`$ for the normalized pair covariance before shortening, and $f(j)=2^j-1$. We bound the sum, over pairs, of the contributions in (2) of [the redraw estimate](pairs.md#an-upper-bound-from-pair-intersections) divided by $U$. A bound of one suffices.

## Two improvements used through length twenty

The first improvement uses the probability that the **whole matrix** spans. For fixed counts $a,b$ let $C(a,b)$ be the mean of $`c_{ab}(I)`$ under their uniform, independent masks. Then $C(a,b)$ is nonincreasing in both counts, and

```math
C(a,b)\ge C(N,N)=1/\nu-1 .
```

Here is a proof. With $`D_a(h)=\prod_{l=0}^{h-1} f(a-l)`$ and the [character calculation](pairs.md#an-upper-bound-from-pair-intersections), average the normalized indicator on a uniform $a$-subset. At a character matrix of rank $h$ with $d$ nonzero rows the coefficient is that for the full matrix times

```math
R_a(d)=\frac{D_N(h)}{D_a(h)}\frac{\binom ad}{\binom Nd}.
```

The subset must contain the support. At fixed rank $h\le K$ this ratio is nonincreasing in $d$ and has mean one among all character matrices of rank $h$. Indeed the proportion supported inside a given $a$-subset is $D_a(h)/D_N(h)$, by counting full column rank factors of height $a$ and $N$ in the rank factorization. Weighting by $R_a$ therefore gives the support size law at height $a$. It is proportional to $\binom ad$ times the number of rank $h$ matrices of height $d$ with no zero rows. This law increases stochastically with $a$, by the increasing binomial coefficient ratio on their common support and the upper endpoint. Hence the mean of $R_a R_b$ decreases with $a$ since $R_b$ is nonincreasing. Exchange the two counts for the other coordinate. Orthogonality sums these means for $h\ge1$ with nonnegative weights independent of $a,b$, proving the claim.

In particular all $`C_{ij}\ge1/\nu-1`$. Apply the cross-group lower bound in (1) of [the tangent argument](pairs.md#a-lower-bound-from-four-representatives) to obtain $U\ge\nu^{-5}-1$. In a probability box let $`B_{ij}`$ be an upper bound for $`C_{ij}/(\nu^{-5}-1)`$, capped at one. With the other bounds of [the pair criterion](size.md), the multiplier for each within-group ratio $`\beta_{ii}`$ can now be taken to be

```math
n_i(n_i-1)\min\left(\frac1{\min(6,n_i)},\frac{B_{ii}}2\right),
```

and for each cross-group ratio $`\beta_{ij}`$ it can be $`n_i n_j\min(1/3,B_{ij})`$. The cap does not change either minimum.

The second improvement uses a **uniform random order** in the telescope of [the pair criterion](size.md). Assign independent uniform priorities in $`[0,1]`$. For a given pair condition on the later priority $t$, of density $2t$. Only other receivers of priority below $t$ need a maximum factor. Their expected product, at fixed masks, is

```math
\prod_{\text{others}} (1+t(M_m(J)-1))
\le 1-t+t\prod_{\text{others}} M_m(J).
```

Indeed all coefficients in $t$ are nonnegative, so the chord is an upper bound. Integrate to give weight $1/3$ to the calculation with every maximum set to one and $2/3$ to the original calculation. In both calculations **all the masks still thin the intersection**.

## Probability boxes and two kinds of counts

Write $`[k,b]`$ for a band of possible dimensions. For $N\le20$ use $k=b=K$. For bin $x$ out of $g$, use the closed interval from $p(x)$ to $p(x+1)$ where

```math[0pt]
p(x)=\begin{cases}
2x/g-(x/g)^2 & N\le20,\\
x^2/(x^2+(g-x)^2) & N\gt20 .
\end{cases}
```

The endpoints zero and one denote the limiting conditional count laws, concentrated at the lower or upper allowed count. Use two laws on $m=k,\ldots,N-1$ at dimension $k$.

* $B_p(m)$ from (2) of [the pair criterion](size.md) reweights binomial masses by $m2^{-m}$.
* $\pi_p(m)$ reweights them by $s(m,k)$. To increase $m$ by one from $m-1\ge k$, the successive ratio of these weights is $f(m)/(f(m)-f(k))$.

Both laws increase stochastically in $p$ by the likelihood ratio. Both also increase with the dimension. For $B_p$ this is truncation. For $\pi_p$ the extra factor on increasing the dimension from $k$ to $k+1$ is $1-2^{k-m}$, nondecreasing.

`Grid::small` evaluates an upper bound on $`C_{ij}`$ at the **lower** probability endpoints using $\pi$, by count monotonicity above. At intersection size $j$ the rank $h$ term of $`c_{az}(j)`$ is the number of rank $h$ character matrices of size $j$ by $K$ divided by $D_a(h)D_z(h)$. Start with count one at rank zero. The ratio from rank $l$ to $l+1$ is

```math
\frac{(2^j-2^l)(2^K-2^l)}{2^l(2^{l+1}-1)}
```

by the same rank factorization. Sum the positive ranks, average over $j$ with its hypergeometric masses, then average the two counts. Divide by the rounded-down value of $\nu^{-5}-1$, with $\nu=D_N(K)/2^{NK-K(K-1)/2}$.

For the pair intersection itself we will have a nonincreasing bound $H(j)$, possibly already including the multiplicity factor. By [the two stochastic replacements](size.md#the-distribution-of-the-initial-intersection), average $H$ using independent $B$ counts at dimension $k$ and the two **lower** endpoints and then a hypergeometric overlap tilted by $f$ at those counts. This is `Grid::initial`. The zero overlap contributes zero to the original covariance and gets no tilted mass.
## Transitions for all remaining receivers

For a fixed pair with current intersection size $j$, let $X$ be its size after applying a further mask of size $m$. Thus $X$ has masses $\binom jx\binom{N-j}{m-x}/\binom Nm$. Start at the terminal function $F=f$ and work backwards over the other masks. At a step use

```math
(\mathcal T F)(j)=\mathbb E[M_m(X)F(X)]
```

with count law $\pi$. For the calculation without maxima take $M_m=1$. These operators preserve nonnegative nondecreasing functions vanishing at zero, by nesting the sets of $j$ positions. The result divided by $f(j)$ at the initial intersection bounds $A(j)$ in [the pair criterion](size.md). Each maximum is evaluated at an intersection at least as large as the terminal one. This step can drop all but three members of any group **outside** the chosen group or groups. In fact expose any dropped masks last. Conditional on the retained ones, their extra thinning ratio $f(J)/f(j')$ from the retained intersection size $j'\gt0$, times their own maxima, has expectation at most one by [the contraction for every length from thirteen](absolute.md#an-explicit-finite-reduction). Bound retained maxima at $j'$ before dropping those masks. If $j'=0$ the entire term vanishes.

Suppose the next channel has probability at most $p(x+1)$. The count law $\pi$ at that upper endpoint and dimension $b$ dominates its actual count law. A larger count may give a **smaller** maximum factor. We handle this by using weighted tails. For $1\le l\le j$ and upper count $m$, form

```math
W_m(j,l)=\max_{k\le z\le m}\mathbb E\left[
   M_z^{(b)}(X)\mathbf1_{\{X\ge l\}}\mid\text{count }z
\right],
\qquad M_z^{(b)}(X)=1/s(z,\min(b,X)).
```

This bounds the actual weighted tail under the increasing count coupling. The maximum factor for a given $z$ only grows when the dimension is raised to $b$. In the other calculation take the maximum factor to be one as before. For fixed $j,m$ the tails decrease in $l$, ending with zero at $l=j+1$. By summing against $F(l)-F(l-1)\ge0$ and averaging over the upper count we obtain an upper bound for $\mathcal T F$. Equivalently, the positive matrix of successive differences $W_m(j,l)-W_m(j,l+1)$, averaged over that count, majorizes the true step on this class of functions. The implementation takes the maximum also over smaller incoming $j$, which preserves the upper bound and the ordering of the tails.

The program stores the matrix acting on $F(j)/f(j)$ by multiplying each entry in row $j$, column $l$ by $f(l)/f(j)$. This gives the lower triangular matrix $T$ used by `Op`. The true terminal vector after normalization is one at every positive state. To justify a whole composition, first replace the outermost step on the exact increasing inner function. Its replacement is positive, so we can next upper bound the inner function. Repeat. No monotonicity of the rounded normalized vectors is needed.

## Multiplicities and order

Consider a pair from groups $i\le j$ in bins $x\le y$, using $x=y$ when $i=j$. Expose retained masks in group order. Use the upper probability of bin $x$ through group $i$, then that of bin $y$ through group $j$, then one. All these are valid upper endpoints by the ordering. Thus the following powers act on the starting vector of ones, rightmost first, with $`T_*`$ for upper endpoint one.

* For a within-group pair with $a=n_i$, use $`T_x^{3i+a-2}T_*^{3(2-i)}`$.
* For a cross-group pair with $a=n_i,c=n_j$, use $`T_x^{3i+a-1}T_y^{3(j-i-1)+c-1}T_*^{3(2-j)}`$.

At $N=13$ the check additionally fixes the smallest bin index $z$ of the three groups. If $i\gt0$, replace three leftmost $T_x$ by $T_z$, valid for the first three masks. If $i=0$, require $x=z$.

In `Op::reps` apply the fixed power at multiplicity three. For a variable multiplicity $a$, write $v_a$ for the vector after this group, and put $l_a=a v_a$, $q_a=a(a-1)v_a$. The recurrence is

```math
v_{a+1}=T v_a,\qquad l_{a+1}=T(l_a+v_a),\qquad q_{a+1}=T(q_a+2l_a).
```

Maximize entrywise through $a=24$. For the infinite remainder, `Op::bound` constructs $z\ge w$ satisfying $z\ge T(z+d)$ for given nonnegative $w,d$. In increasing state order take the maximum of $w_j$ and

```math
\frac{T_{jj}d_j+\sum_{l\lt j}T_{jl}(z_l+d_l)}{1-T_{jj}} .
```

The diagonal check is strict. Use successively $`w=v_{24},l_{24},q_{24}`$ with $d=0$, the bound just computed for $v$, and twice the bound for $l$, respectively. Induction bounds the infinite sequence. Use the quadratic with the within-group multiplier above, whose denominator is constant from size six onwards. For cross groups maximize the two linear factors successively, using positivity to pull an entrywise upper bound inside the earlier steps. Finally apply the constant cross-group multiplier. Without `small` set $`B_{ij}=1`$.

Take suffix maxima of the resulting vector to give the promised nonincreasing $H$. Integrate against `initial`. Combine the two calculations through length twenty with the indicated weights. For each ordered triple of bins sum the six bounds for its three within-group and three cross-group contributions. The maximum of those sums is the certificate for the whole band.

## Arithmetic and replay

Use a C++20 compiler with unsigned 128-bit arithmetic and Boost multiprecision. For example in this directory run

```sh
clang++ -std=c++20 -O3 -Wall -Wextra -I/opt/homebrew/include ranges.cpp -o "$TMPDIR/ranges"
"$TMPDIR/ranges"
```

The include path can be omitted if Boost is already on the compiler search path. Keep assertions enabled. Optional integer arguments give inclusive starting and ending lengths. The default is the full range.

* Binomial coefficients, rank counts, success products and normalization of count laws use arbitrary precision integers. `Q` is $2^{49}$ for weights and operator entries. `unit` is $2^{38}$ for iterates, costs and sums.
* Weight bounds round up entrywise, except for the positive lower bound on $\nu^{-5}-1$ which rounds down. In forming the operator, first round up probabilities and maximum factors, then form the upper tails. Difference **these same tails** exactly, yielding a nonnegative measure that dominates on increasing inputs by summation by parts. Only then multiply by upper count masses and scale by the $f$ ratios, rounding up. Powers and triangular inequalities round up.
* For a dot product, fewer than 160 terms each have a first operand below $2^{56}$ and a second below $2^{64}$. The sum fits in 128 bits. The triangular calculation uses row sums below $8Q$ and previously bounded entries below $2^{60}$ before doubling. Raw sums of up to 159 mass products in a matrix entry are bounded by $159(4Q+1)$ at scale $Q$. The products of multiplicities through 24 start below $2^{47}$ before multiplication by $24\cdot23$. The six final terms are each checked below $2^{60}$. Integer division helpers check the range or use arbitrary precision.
* `main` starts at dimension six for every length, proceeding in adjacent bands through $N-4$. If needed, `bands` subdivides an integer interval into its two halves or doubles the bin count at a singleton. Only successful bands count. A failure to bound a band stops the proof.

The full run accepted 678 bands. The largest upper bound rounded up to millionths was $989584/1000000$, at $N=32$. This completes the short-length argument subject to checking the integer computation.
[Tail.lean](Tail.lean) checks the summation-by-parts implication for dominated tails and the induction bounding the three weighted sequences under a monotone homogeneous operator with the stated supersolutions. It does not verify the matrix construction, executable or probability model.
