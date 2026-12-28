# A fixed background hides almost the entire literal block

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · [Finite comparison](masks.md) · [Checked geometry](Shield.lean) · candidate for review

**Result for the published questions.** Use exactly the [one-round array at (8)–(19)](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#machine-quantifiers), with its fixed rational parameters and layout. There is a uniformly computable set $R$ of at most $`O(N^{3/5}\log N)`$ labels such that, if the word fractions there are immediately below $`2/3`$, the remaining labels can carry **arbitrary** word populations behind one and the same legal answer array. No corrupted positions are needed. Two fixed short deterministic sources already force opposite decisions on one label. This result applies also to the [shrinking gaps (28)–(30)](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/scope.md#how-much-of-the-middle-has-to-be-sparse) for each fixed allowed exponent.

The claim is about the **indexed replies**. The compiled descriptions supplied to the simultaneous procedure can differ. We price the construction inside an actual source and allow direct access to the printed source separately.

## Literal question and layout

Use the [CLOCK binary input and row syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Let $`D_\zeta(r)=2^{\lfloor(1+\zeta)\log_2(r+1)\rfloor}`$. At length $r$ the fraction counts distinct words with some legal path from time zero through this inclusive deadline, even with multiple accepting histories. Take

```math
 N=2^n,\quad X=\{0,\ldots,N-1\},\quad
 \eta=1/2,\quad \xi=\sigma=1/8,\quad \beta=1/32,\quad
 12/25\lt\gamma\lt1/2,\quad 9/16\lt\kappa\lt3519/6250 .
 \qquad (7)
```

One source $e$ of at most $`\beta n`$ bits gives the sets at $`r_i=N+i`$ under $`D_\xi`$. The proposed task asks for (1) of [the comparison](masks.md#which-task-is-addressed) with $`|H|\le N^\kappa`$ alone. Under the simultaneous premise $`G^{\rm all}_{\eta,\gamma}`$, one deterministic procedure on separated $`1^\ell,v`$ has common time $`2^{O(\ell+1)}`$. In every sufficiently large dyadic block $`W\le\ell\lt 2W`$ there are at most $`C W^{1-\gamma}`$ exceptional lengths across all valid tables of length $`|v|\le\eta\log_2 W`$. Elsewhere it must reply zero at fractions at most $`1/3`$ and one at fractions at least $`2/3`$ under $`D_\eta`$. Other replies are free. Here $`W=8N`$, $`m=2^{\lceil n/8\rceil}`$ and the $mW$ cells denote all calls from the parent. No new reports will be added.

Recall the [questions](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/grades.md#finite-hypotheses). There are $`h=2^{\lceil 3n/125\rceil}`$ maps $g$ with $`b=p^{24}`$ buckets, $`h\lt p\le2h`$ prime. In a bucket each name side asks for a passing label of one specified bit value. The flag asks for two distinct passing labels in the bucket. For a residual pool $P$ the independent map field of the external word chooses $g$. Ask for a pair of distinct passing labels in one bucket of $g$, with the **first** in $P$. Only the three empirical thresholds deciding passage differ. In the original layout they descend as $`11/18,1/2,7/18`$. All these tests act on the same sampled prefixes within one counted word.

Write $`v=v_0`$ for the fixed exponent in (13) of the parent and $q$ for its prime, so $`1/2\lt v\lt9/16`$, $`q=\Theta(N^v)`$. For large $N$, $`q^2\gt N`$. Identify each label $i$ with its slope $`s=\lfloor i/q\rfloor`$ and intercept $`u=i\bmod q`$. The distinct residual pools have the form

```math
 P_{x,y}=\{i\in X:u+sx=y\bmod q\},\qquad x,y\in\mathbb F_q.
 \qquad (8)
```

All copies are covered at once. We only use the number of buckets and this last incidence geometry. No expansion inequality on a dense population is assumed.

## Permanent labels

Mark the least label in each nonempty name side, and the first two in each bucket, taking all if there are fewer than two. Write $U$ for the union. Thus

```math
 |U|\le(2n+2)hb=O(nN^{3/5}).
 \qquad (9)
```

For **every** map, a label outside $U$ belongs to a bucket with two different representatives in $U$. In particular all singletons are marked. Every name side and flag already has its full-population Boolean value on $U$.

There are $`s_0=\lfloor N/q\rfloor`$ complete slopes. Choose the two least loaded distinct full slopes $d,e_0$ in order of marked counts, breaking ties by index. Each has at most

```math
 L=\left\lfloor 2|U|/s_0\right\rfloor+1
 =O(nN^{v-2/5})
 \qquad (10)
```

marks by averaging. Denote their sets of **originally** marked intercepts by $A,B$. Include both complete slopes in $R$ along with $U$.

A pool misses all originally unmarked points on these two slopes only when $`y-dx\in A`$ and $`y-e_0 x\in B`$. Each pair $`(a,b')\in A\times B`$ specifies just one such pool, since

```math
 x=(b'-a)/(d-e_0),\qquad y=a+dx
 \qquad (11)
```

in the prime field. For each of these at most $`L^2`$ exceptional pools, add to $R$ its least member outside $U$ if one exists. This completes the set, with

```math
 |R|\le |U|+2q+L^2
 = O(nN^{3/5})=o(N),
 \qquad (12)
```

since $`2v-4/5\lt13/40`$. Every pool containing a label of $`X\setminus R`$ now has a member of $`R\setminus U`$.

**Preservation for all maps.** For any set of passing labels $`R\subseteq Z\subseteq X`$, any pool $P$ and map $g$, every true residual on $X$ stays true on $Z$. Indeed take the first label of a witnessing pair. If it stays in $R$, it has another representative there from its nonsingleton bucket. If it lies outside $R$, use instead the member of $`P\cap(R\setminus U)`$ just secured. This member has a partner in $U$ for every map. The reverse follows by inclusion. The partner may be outside $P$. This proof allows $Z$ to vary freely by threshold and by external word. [Shield.lean](Shield.lean) checks the light slopes, exceptional-pool count and avoidance, and preservation from the stated representatives.

## Legal replies on actual words

At labels in $R$ prescribe the common fraction

```math
 p_i=2^{-r_i}\left\lfloor 2^{r_i}\frac23\right\rfloor
 \in (2/3-2^{-r_i},2/3).
 \qquad (13)
```

The **floor** gives a genuine intermediate label independently of the parity of the length. At other labels impose no condition at all for the present calculation.

For $`T=5184n`$ observations, the distance from (13) to the highest threshold is at least $`1/36`$ eventually. By [the walk comparison (10)](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#amplifying-three-comparisons-on-the-same-word) the chance that a particular retained label fails the highest test is at most $`e^{-n}+O(n^8/N^2)`$. The sum over all $N$ labels tends to zero, since $`N=2^n`$. On the shrinking version take $`Z_0=2^{\lceil\delta n\rceil}`$, $`0\lt\delta\lt1/16`$, $`T_*=192nZ_0^2`$. The highest threshold is $`2/3-1/(2Z_0)`$, so the margin is at least $`1/(4Z_0)`$. The single-label failure is bounded by $`e^{-3n}+O(T_*^8/N^2)=o(1/N)`$. The same $4N$ seed is used, including the restart for the second label. Thus on at least $`11/12`$ of the seeds all three passing sets contain $R$ simultaneously. This uses no accuracy for any label outside $R$.

Use the full population $X$ to compute a bit for every position and column. For names and flags take the literal nonemptiness and double-occupancy bits. For each residual set

```math
 a(P)=\frac1h\#\{g:\exists i\in P,\ \exists j\in X,\ i\ne j,\ g(i)=g(j)\},\qquad y(P)={\bf1}\{a(P)\ge1/2\}.
 \qquad (14)
```

Take zero on padding. At good seeds the preservation argument applies to the actual experiment, map by map. The map field is independent and uniform. Thus the realized probability is within $`1/12`$ of the full Boolean value for a name or flag, and of $`a(P)`$ for a residual. For a reported one the test has probability at least $`5/12\gt1/3`$ and for a reported zero the test has probability at most $`7/12\lt2/3`$. These are valid **clean** replies. Positivity is represented by the [same inclusive path tests and costs (18)–(19)](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#paying-for-descriptions-paths-and-readout). Each indexed array is computable in polynomial time in $N$ by direct enumeration of cells, labels and maps. Its entries are independent of the hidden populations and of the literal source.

## Finding the permanent set on a source tape

For a fixed choice of parent parameters, the following uses a fixed number of work tapes. All record fields and counters have $`O(n+1)`$ bits. All order and tie conventions above are deterministic.

1. Generate the exact parent maps. Use its [trial divisions and irreducibility tests](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/maps.md#deterministic-tape-construction) and its lexicographic order. Even trial of every possible smaller divisor for each candidate for $q$ takes $`O(N^{2v}n^{O(1)})`$ time. The first prime $p$ and degree-42 irreducible cost $`O((h^2+p^{42})n^{O(1)})`$. Computing one map value after setup takes polynomial time in $n$.
2. For each map form the $N$ bucket records. By stable binary radix passes on a constant number of tapes, sort for each bit and sign, select representatives, then sort and deduplicate the resulting label list. Bucket double representatives can use the same procedure. Each pass distributes to two tapes and concatenates back with rewinds. This costs $`O(hNn^{O(1)})`$. A scan in slope order, including empty slope counts, finds the two light full slopes and their intercept lists.
3. Enumerate (11), rescanning one intercept list per member of the other. For each exceptional pool list each slope once, including a last partial block if present. The intercept is $`y-sx\bmod q`$. Drop labels at least $N$. At most $`L^2(s_0+1)=O(n^2N^{1/5+v})`$ records result. Sort by label, merge with $U$ to discard originally marked members, then sort by pool and label to take the first surviving member per pool. No linear search of $U$ is charged as a constant-time lookup.
4. Combine the lists, sort and deduplicate. A scan of the labels yields membership and rank in $`X\setminus R`$, or the first such label. Including input length, resets and head travel the bound is

```math
 O\!\left((N+hN+p^{42}+N^{2v}+L^2(s_0+1))n^{O(1)}\right)
 =o(N^{9/8}).
 \qquad (15)
```

Indeed the exponents besides $1$ are at most $`128/125`$, $`126/125`$, $`2v\lt9/8`$ and $`1/5+v\lt9/8`$. This is a source-time calculation. The outer computation of the full report array can spend a larger polynomial.

## Two fixed short sources

For every large block let $z$ be the first label outside $R$. There is no advice. On length $`r_i`$ interpret the word in binary, retaining leading zeros. The integer cutoff in (13) is the first $`r_i`$ binary digits of $`2/3=0.101010\ldots`$. Use a strict comparison against that alternating string at every label other than $z$. At $z$ reject every word in the first source, and use a **nonstrict** comparison in the second. This includes exactly one more word than the background and makes the special fraction strictly above $`2/3`$. Thus $`H=\varnothing`$ or $`H=\{z\}`$ while the first population is low at $z$.

Both sources can count length, retain the comparison result during the scan, compute (15) and branch on the result. Use a dummy rule on failed early size checks. The finite deterministic tapes give fixed valid CLOCK descriptions with the original input convention. Eventually they fit $`n/32`$ bits and even the smaller deadline $`D_{1/8}(N)\ge(N+1)^{9/8}/2`$. For the shrinking tests the same two sources work. Formula (14) and the other full replies are legal for both, yet every decoder of these indexed answers alone fails for one of them.

Even the quantifier **one simultaneous procedure** permits this example if the premise holds. Starting with any such procedure, reconstruct the two lists of compiled columns at the inferred block and on matches give the full replies above, leaving all other calls unchanged. The [literal loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md) is lossless on the source and index. Use distinct encodings for the two deterministic sources. Reports on matching inputs are legal at every sufficiently large length and cost polynomial time there. Check eligibility by a bounded description scan and preserve the original common time bound. No common exceptional set grows. This argument is separate from taking two possibly different adverse error sets in the finite comparison.
