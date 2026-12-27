# Two reception probabilities with unrestricted dimensions and group sizes

**Candidate theorem.** Take arbitrary $N\ge K\ge1$ and $L\ge3$ in the [binary erasure problem](fibers.md). Suppose the reception probabilities strictly between zero and one take at most two different values. Then $T\ge R$. The comparison is strict precisely if $N\gt K$, all $p_i\gt0$ and at least two $p_i\lt1$. In particular an identical channel law suffices with the actual intersection retained. Neither the intersection size nor the individual counts are held constant in this argument.

More generally the masks may be independent with arbitrary laws, provided their laws take at most two distinct values besides the deterministic full set. The rows must still be independent and uniform, independent of the masks. In this generalization we assert the weak inequality only. We do not require exchangeability of positions within a mask.

## Choose a center without destroying identical laws

Give every receiver an independent auxiliary mark uniform on the unit interval. Pick the receiver with smallest count, breaking ties with the smallest mark. This only randomizes the choice of the intermediate experiment. It does not change the true law or the redraw. Use [the center comparison](center.md#the-center-comparison-for-fixed-masks) for every realization. Namely, the intermediate experiment shares all occurrences of the rows at the chosen center and redraws the occurrences outside it independently. Its joint success $S$ satisfies $S\ge R$ after averaging the masks and the choice of center.

For $T\ge S$, fix one possible center and its set $A$, of size $a$, with mark $u$. Its selection requires, for each other receiver, a count greater than $a$ or a count equal to $a$ and a mark above $u$. These are separate conditions on independent receivers. The other masks are therefore still independent, each with its original law weighted by

```math
w_{a,u}(m)=\mathbf1_{\{m\gt a\}}+(1-u)\mathbf1_{\{m=a\}}
```


and renormalized. Only centers of positive conditional weight matter. The weight is the same function for every receiver. In particular identical laws stay identical, even if the count distribution has large atoms. A fixed priority order for ties could split a single group into two different conditional laws.

Equivalently one can integrate unnormalized products over $u$ directly. On a given mask tuple with $b$ other receivers tied for minimum the product of the weights integrates to $1/(b+1)$ for each minimizing center. Summing over centers gives one. This also proves the decomposition without conditioning on a particular real-valued mark.

## Joint success versus the center experiment

Fix the center row values and assume they span, since otherwise both joint probabilities are zero. For each remaining mask law define $H(X)$ to be its probability of selecting a spanning set from the full matrix $X$ with those center rows fixed. Full-set receivers contribute one. Write $H,J$ for the other two possible functions with multiplicities $r,s$, omitting absent groups. The other matrix rows are still independent uniform. The actual conditional joint probability and the intermediate one respectively are

```math
\mathbb E[H^r J^s],\qquad (\mathbb E H)^r(\mathbb E J)^s.
```


We have $`\mathbb E[HJ]\ge\mathbb E H\,\mathbb E J`$. To see this, reveal the matrix rows outside the center successively. For a current uniform row $y$, each conditional mean as a function of $y$ is a mixture of constants and indicators of avoiding a hyperplane. Indeed fix a mask and all other rows when computing a single term of that mean. Any two such indicators have nonnegative covariance because two distinct binary normals give independent bits and equal normals give identical bits. Bilinearity gives nonnegative covariance of the means. Thus the expected product of the two conditional means never decreases, proving the claim. This pair argument applies to arbitrary fixed mask distributions independent of the rows.

If either mean vanishes, the desired lower bound is zero. Otherwise normalize by the respective means, writing $f,g$ for the results. For $r\ge s\ge1$ use

```math
rfg\le f^r g^s+(r-s)g+s-1 .
```


This is [the arithmetic-geometric mean step](responses.md#two-different-counts-suffice-for-the-covariance-step) and holds also at zeros by continuity. It gives $`\mathbb E[f^r g^s]\ge1`$ from $`\mathbb E[fg]\ge1`$. Swap groups if needed. One group uses Jensen. This proves $T\ge S$ upon averaging. Both the factorization after selection and the separation of $S$ from $R$ are needed to justify comparison with the common-row redraw.

## Strictness under the assigned independent erasures

The equality cases follow as in [the plane argument](ordered.md#strictness-and-equality). Otherwise take different receivers $i,j$ with $p_i,p_j\lt1$. Require one row missed only by $i$, another missed only by $j$ and every other row common. Write $P_{ij}$ for the probability of this particular ordered pattern. The two tied minimum centers give the same comparison. Condition on the $N-2$ common rows having rank $K-1$ and write $\rho$ for the probability of that rank, positive since $N\gt K$. In the remaining line, $i$ and $j$ each need one specified nonzero bit. Under the intermediate law one of those bits, which goes to the center, suffices for everyone except the other minimum receiver. Thus $S$ on this conditioning is $1/4$ whereas the redraw gives $(3/4)^{L-2}/4$. The fixed-mask center bound holds on every other common rank as well. Therefore

```math
T-R\ge P_{ij}\,\rho\,\frac{1-(3/4)^{L-2}}4 \gt0 .
```


For example this strict case includes two imperfect receivers of different probabilities plus an arbitrary number of perfect receivers. Under three or more different interior probabilities the mark decomposition still holds, but pair covariance alone does not prove the required product inequality for the extra types.

## Exact replay

[channels.py](channels.py) integrates the tie weights by multiplying linear polynomials and dividing the coefficient of degree $j$ by $j+1$. It enumerates matrices for $T$, averages over completions of each successful center separately for $S$, and enumerates mask tuples with the rank formula for $R$. At $N=4,K=2$ let the six masks be the pairs in lexicographic order. Give three receivers probability proportional to the index from one to six and give three the reverse weights, independently. All receivers tie for the minimum. The probabilities are

```math
T=\frac{99808603}{1829677248},\qquad S=\frac{18614256209}{936794750976},\qquad R=\frac{24351243571}{7494358007808}.
```

The script also checks $1/3,2/3,1/3,1$ as independent Bernoulli probabilities with the same $N,K$, including the strict lower bound, and four identical probabilities $2/5$ with $N=3,K=2$. These are direct checks of the decomposition. The general conclusion uses the proof above.
