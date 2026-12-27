# A power saving in mean prefix error is equivalent to exact unary decision

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · candidate under the [exact clock premise](https://github.com/amcnamara/research-complexity/blob/8b7400f5906de1ee05cdee68c5c5966b0268f87f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/statement.md)

**What is being counted.** Use the [size-only model and machine quantifiers](controls.md) of the sprint. There is one fixed complete sentence, specified below, with bit $`B(n)=B_\theta(n)`$. For a cutoff $N$ let

```math
C(N)=\sum_{n=1}^N B(n).
```

A size contributes one if successful, regardless of how many graphs work. This retains much more information than a single inclusive yes. Each size uses its own existence test, and each test requires the same graph across all its marks.

**Claim.** Write $`p=2d`$ for the degree of the fixed size map, $`\rho=1/p`$ for the final data field used here. The [direct proof for the published CLOCK sentence](fields.md) uses its own degree $p$ and $`\rho=1/(2p)`$ because of the length headers. With the indicated choice for each fixed sentence, the following are equivalent.

1. One deterministic machine decides $`B(n)`$ in polynomial unary time.
2. One deterministic machine, on $`1^X`$, writes integer estimates $`H_X(N)`$ for $`0\le N\lt X`$ in total time polynomial in $X$. For some fixed $`\epsilon\gt0`$ and all sufficiently large powers of two $X$ it achieves

```math
\frac1X\sum_{0\le N\lt X}|H_X(N)-C(N)|=O(X^{\rho-\epsilon}).
\qquad (1)
```

3. For such a machine and some fixed $`\epsilon,\delta\gt0`$, fewer than $`X^{1-\delta}`$ entries have absolute error at least $`X^{\rho-\epsilon}`$ at all sufficiently large powers of two.

The machine can share all work, including preprocessing and arithmetic. It can change earlier estimates at every new horizon. Charge binary output and prohibit advice. Uniform polynomial access to individual entries suffices by iteration. For the final data field below trivial zero estimates give $`O(X^\rho)`$ because at most that many clock positions occur. For CLOCK use the [syntactic bound](fields.md#why-the-power-changes) with an extra logarithmic factor. The claim concerns an improvement in the **power**. The proof supplies no estimator with that improvement.

**Consequence for every representation.** If decision fails, for each estimator and every positive $`\epsilon,\delta`$ there are infinitely many dyadic horizons with at least $`X^{1-\delta}`$ bad entries at that threshold. These errors concern raw arguments, including sizes between clock positions. The [common core argument](core.md) strengthens the frequency, proves simultaneous slowness on entire blocks for arbitrary correct deciders and specifies how much sharing the conclusion covers.

## The fixed sentence and its indexing

Use the [single-isolate square construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) and [timer](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md#prescribed-sizes). The [earlier review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) covers the square image and language-by-language criterion. The present use additionally requires a specified universal encoding. Arbitrary linear-length reductions need not preserve consecutive integers.

For a bit string $w$ put $`s(w)=1^{|w|}0w`$. Write $`\beta`$ for canonical binary numerals of positive integers. Fix the following self-delimiting coding of the universal triples, putting the data word last.

```math
Y(e,a,w)=s(e)\,1^a0\,s(\beta(|w|+1))\,w .
```

Take $`a\ge0`$. The explicit finite table $e$ describes a one-sided multitape nondeterministic machine with initial input $w$. Use the transition and stop conventions of the premise. Use an ordinary explicit listing with declared tapes, states and symbols listed individually, so the number of tapes and instruction lengths are bounded by $`|e|+1`$. Reject ill-formed tables, malformed codes, noncanonical lengths and any extra bits. Let $U$ ask whether a branch can accept within $`2^a`$ transitions. Even scanning all visited cells, the finite table and a counter on every simulated step costs polynomial time in $`|Y|+2^a+1`$ per branch. Thus $`U\in\mathrm{NE}`$. Every NE language has a fixed witnessing table and deadline exponent linear in input length plus one. Substitution gives a polynomial-time many-one map of linear output length.

On a generated positive unary index $j$, test $`U(y)`$ for $`\beta(j)=1y`$. The known simulation bound for this one fixed test is polynomial in $j+1$. Use the fixed parallel timer with power $`d\ge1`$ large enough to dominate that test including preparation. It takes $`2j+3`$ joint transitions to prepare and return, then exactly $`(j+2)^d`$ parallel timer steps, storing any early success until the final relay. No accepting stop is allowed elsewhere. The square premise for this blank machine gives $c$ and the **one** sentence used throughout, independently of every requested accuracy, machine, block and input. Precisely,

```math
S(j)=2c\big(2j+4+(j+2)^d\big)^2,\quad
B(S(j))=U(y)\quad (\beta(j)=1y),\qquad
B(n)=0\ \text{off the image of positive indices}.
\qquad (2)
```

Strict increase excludes collisions. This handles the empty $y$ as an invalid triple. The formula on $`j=0`$ is only a convenient extension for arithmetic. For any $y$ the output $`S(j)`$ has $`O(|y|+1)`$ bits. Pullback of unary polynomial decision therefore puts $U$ in E, charging unary writing. Conversely, from $`U\in\mathrm E`$ one inverts the fixed $S$ as in [the easy controls](controls.md) and runs that decider in unary polynomial time. This also gives the E versus NE comparison for this encoding. All implications below can be read solely as statements about (2).

## Blocks that expose all the low bits

Take one fixed machine $e_0$ which reads a prefix $`s(x)`$ of its input and runs the fixed test $`U(x)`$ on a copy. Stop scanning the input after this prefix, even when $x$ is empty. Choose a fixed positive integer $K$ so all these branches finish within $`2^{K(m+1)}`$ for $`m=|x|`$, independently of the remaining bits. This machine is an interpreter for $U$ on a finite string, without any self-reference in its definition.

For every sufficiently large $`\ell\ge L(m+1)`$ with one absolute constant $L$ for this construction, let $`J=2^\ell`$. Fit the following words to **exactly** $`\ell`$ bits.

```math
Y(e_0,a,s(x)z),\qquad |z|=r,\qquad
K(m+1)\le a\le K(m+1)+2 .
```

At the lowest $a$, choose the largest $`r\ge2`$ fitting in $`\ell`$ bits. Each increment of $r$ increases length by one or three, since the encoded length field can gain two bits. Fill the remaining zero, one or two bits by increasing $a$. Choosing $L$ large enough guarantees the initial fit at $r=2$. The prefix before $z$ has length $`O(m+1+\log(\ell+1))`$. Prefix the numeral with 1. As $z$ runs through all $r$ bits, including leading zeros, the indices are consecutive,

```math
[A,A+W)\subseteq[J,2J),\qquad
W=2^r=4q,\qquad
r=\ell-O(m+1+\log(\ell+1)).
\qquad (3)
```

Every one of these $W$ image points has the same answer $`b=U(x)`$. Both labels are possible. The free suffix is an explicit promise of this subfamily only. The seed $x$ retains every one of its bits, and the decider still gets only its unary size.

## Recovering a block label from distorted prefix counts

Set $`G=J^{p-1}`$. Consecutive image gaps on this block are at least $G$. Indeed the two factors in the difference of the squares are bounded below by $`J^{d-1}`$ and $`2J^d`$, respectively, before multiplication by $2c$. Use any horizon $`X\ge S(2J)`$. For $`0\le i\lt 2q`$ and $`0\le t\lt G`$, form a pair

```math
u=S(A+i)+t,\qquad v=S(A+i+2q)+t .
```

All $`4qG`$ endpoints are distinct and below $X$. Each lies in its own designated tick interval, with a unique offset there. The exact difference $`C(v)-C(u)=2qb`$ counts the right tick and excludes the left. Emit a one vote exactly when $`H_X(v)-H_X(u)\ge q`$, then take a majority of the $`2qG`$ votes, breaking ties in favor of one.

If the majority is wrong, at least $`qG`$ pairs vote incorrectly. Each has absolute error at least $`q/2`$ at one endpoint. In fact the two absolute errors must sum to at least $q$. Splitting the error equally shows why a threshold of $q$ at one endpoint would fail. Disjointness gives **at least** $`qG`$ **distinct** entries at absolute error at least $`q/2`$. The mean error is then at least $`q^2G/(2X)`$. This is a deterministic statement about a single table, without probabilistic independence. [Pairs.lean](Pairs.lean) proves the endpoint and cardinality bounds.

## Exponents and uniformity

Choose an integer $`h_0`$ such that $`S(2J)\le 2^{h_0}J^p`$ for all $`J\ge1`$. Use $`X=2^h`$ with $`p\ell+h_0\le h\lt p(\ell+1)+h_0`$. Thus $`X=\Theta(J^p)`$. For any fixed $`\eta\gt0`$, choosing $`\ell=R(m+1)`$ for a sufficiently large **fixed** integer $R$ makes $`q\ge J^{1-\eta}`$ for all large $m$, by (3). A wrong majority gives

```math
\frac q2=\Omega(X^{\rho-\rho\eta}),\qquad
qG=\Omega(X^{1-\rho\eta}),\qquad
\frac{q^2G}{2X}=\Omega(X^{\rho-2\rho\eta}).
```

Take $`2\rho\eta\lt\epsilon`$ for (1), or $`\rho\eta\lt\min(\epsilon,\delta)`$ for statement 3. Either guarantee forces the correct label. For fixed $R$, writing the horizon in unary, computing the whole batch, indexing it even by repeated scans, comparing the binary entries and voting take $`X^{O(1)}=2^{O(m+1)}`$ steps. Finitely many exceptions can be hardwired. This puts $U$ in E and gives statement 1 by inversion. No exponent is supplied at runtime. Conversely, statement 1 permits $X$ calls and exact accumulation with polynomial total cost, giving both other statements.

## What survives recoding

Let $D'$ decide any fixed binary NE-complete exact balance spectrum under the same linear-output, polynomial-time reductions, with the decision time of $D'$ measured on unary sizes. Fix one reduction $f$ from (2) to that spectrum. Replace any malformed reduction output by size one, a known no for exact half. The answer sequence in the order

```math
0,\quad D'(1^{f(1)}),\quad D'(1^{f(2)}),\quad \ldots
```

is exactly $B$, interpreting $f$ on canonical binary numerals with its output read numerically. A unary polynomial decider in **any** such representation gives the exact tables here by evaluating the sequence up to $X$. Even repeated entries count by index. Writing each query costs polynomial in $X$ because the reduced numerals have $`O(\log(X+2))`$ bits. Conversely the power saving here puts $U$ in E and hence places every such unary spectrum in P. For the [common core](core.md), any sound fast partial responses to the translated queries pull back to sound fast responses on the original sizes.

The order in this statement matters. For example, require every formerly valid triple $Y$ to be followed by $`|Y|`$ extra zeros. This is still self-delimiting and has linear output length. With the new fixed timer degree giving size degree $`p'`$, at most $`O(X^{1/(2p')})`$ accepted sizes occur below $X$. Indeed there are at most $`O(\sqrt J)`$ valid indices up to $J$ by summing over the first halves of the codes. The zero table already beats $`X^{1/p'}`$ by a power in this new natural order. Completeness alone does not supply the block calculation. Applying the statistic in the specified order removes that dependence on an implementation's internal choices.

Outputting no on every size already has mean pointwise bit error $`O(X^{\rho-1})`$ for (2). That statistic misses the accumulated discrepancy. An easy deterministic source substituted into (2) gives exact counts by direct iteration, however irregular its accepted indices. The argument neither derives a new decision algorithm for the universal source nor rules one out. The [source comparison and replay](checks.md) distinguish the arithmetic checks from the remaining hand arguments.
