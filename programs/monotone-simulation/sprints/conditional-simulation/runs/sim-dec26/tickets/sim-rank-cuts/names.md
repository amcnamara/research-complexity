# A layer name without a visible completion

Keep the one-hot **weight** and the correct scalar answer. Require only existence of a valid completion in the sense of [the word rule](proof.md#the-completion-rule). Remove the word wires. The minimum number of common ranks in the worst case is now logarithmic if positive size is unrestricted. A linear rank lower bound based on order alone cannot work here. A family with polynomial positive circuits already needs logarithmically many ranks. A separate sufficient hypothesis prices all cuts for a general target.

## Intervals and whole-cube tests

For a no input the legal weights are all integers from $`|x|`$ to the largest weight of a no superset. For a yes input they run from the smallest weight of a yes subset through $`|x|`$. This follows by interpolating on a chain to an extremum and using monotonicity. Put

```math
N_j(x)=[\exists y\ge x,\ |y|=j,\ f(y)=0],\qquad
Y_j(x)=[\exists y\le x,\ |y|=j,\ f(y)=1].
```

The $`N_j`$ decrease and the $`Y_j`$ increase. Thus $`A_j=\neg N_j`$ and $`B_j=Y_j`$ always have finite positive circuits, possibly enormous.

In the ordered weights $`0,\ldots,n`$, give the middle element depth zero, then recurse on the two remaining intervals, increasing depth by one. Use the lower median on ties. There are $`p=\lceil\log_2(n+2)\rceil`$ depths starting at zero. Each interval has a unique shallowest element since the same-depth competitors have a shallower ancestor between them. This is the path ranking from [Even and Smorodinsky, Propositions 5–6](https://arxiv.org/pdf/1207.2598v1#page=7), with colors reversed. Use that element as the layer name and let $e$ denote its depth.

Take rank $e$ on a no and $`2p-1-e`$ on a yes. On either side this is nondecreasing because the no intervals shrink and the yes intervals expand with the input. Comparable points at equal rank choose the same element. All cuts are therefore increasing. For ranks on the no side the cut $`[r\ge k]`$ for $`0\le k\le p`$ is AND of $`A_j`$ over depths below $k$ (numerically less than $k$). For $`p\le k\le 2p`$ it is OR of $`B_j`$ over depths at most $`2p-1-k`$. Both expressions at $`k=p`$ give $f$. At a known no depth the indicator for its chosen element $j$ is the AND of $`A_\ell`$ over all **other** elements at that depth. At a yes depth it is $`B_j`$. Set other names to zero. Clip these bits and the answer as in [the rank test](proof.md#what-has-to-share-the-rank). Thus polynomial whole-cube tests yield polynomial cost and at most $`\lceil\log_2(2p)\rceil`$ NOTs.

## When only one side of each test is available

One need not assume that the tests themselves solve the target on the entire cube. Suppose the scalar rank $r$ has $L$ values and positive score cuts, and suppose **total positive** circuits $`A'_j,B'_j`$ agree with $`\neg N_j`$ on no inputs and $`Y_j`$ on yes inputs respectively. Values elsewhere can be arbitrary subject to positivity. Assume all these circuits together cost $S$.

For $`0\le i\lt p`$ form the positive bits

```math
U_i=\bigwedge_{\mathrm{depth}(j)\le i} A'_j,\qquad
V_i=\bigvee_{\mathrm{depth}(j)\le i} B'_j .
```

Use the single rank $`R=2r+f+\sum_i(U_i+V_i)`$, with at most $`2L+2p`$ values. Regard the $`2L-1`$ unary score cuts and these $`2p`$ bits as a list. Positive counting gives all thresholds of $R$. At a fixed value of $R$, the comparison on the list omitting one entry recovers its complement as in [the coordinate test](coordinate.md#common-ranks-and-their-price). Thus at this rank the scalar answer and either depth can be recovered by positive circuits. The answer is the parity of the unary score count. On a no the depth equals the number of initial zeros of $U$, and on a yes it is the number of initial zeros of $V$. Recover those depths by adjacent tests with complemented predecessors. Use the same within-depth indicators as above with the primed circuits, gate them by the recovered answer sign and depth, then clip. No complement of any individual primed test has been assumed. Counting prefixes and the lists omitting one entry, and even copying the depth and name decoders for each rank, costs at most $`S+O((n+L+p)^4)`$ positive gates. The first note prices final selection separately.

Consequently this additional hypothesis preserves a growing scalar saving. It does not follow here from the hypothetical small ordinary circuit. For example on HC the yes tests need only compare $j$ with $`\binom{\lceil v/2\rceil}{2}`$ and $`|x|`$, since a yes graph contains that many edges of a clique. The [extremal no-side test](extreme.md) requires superpolynomial positive size on both benchmarks, even if it can err everywhere on the yes side. This does not preclude skipping tests that cannot affect the chosen label. Even a correct layer name need not let the original scalar circuit evaluate an unseen word.

## Lower bound with a cheap answer

For $`h\ge1`$ take $`2h`$ markers in pairs and $`(h+1)(2^h-1)`$ padding coordinates. Index leaves by the integers $`0\le j\lt 2^h`$. Word $`X_j`$ has one marker per pair according to the $h$-bit expansion of $j$ in most-significant-first order, plus the first $`(h+1)j`$ padding bits. Make the no set the union of all their down-sets. Thus $f$ is AND over $j$ of the OR of coordinates outside $`X_j`$, a polynomial positive circuit.

A binary prefix of length $k$ specifies a consecutive leaf range $`[l,r]`$. At this node set the $k$ indicated markers and the first $`(h+1)l`$ padding bits. Descending either child increases the word. Exactly the leaves with that prefix dominate the node. Its legal no weights form the interval

```math
[k+(h+1)l,\ h+(h+1)r].
```

At siblings the left interval ends at most at $`h+(h+1)m`$ and the right interval starts at least at $`(h+1)(m+1)`$, where $m$ is the last leaf of the left child. Whatever the name at their parent, some child must change it. Follow that child at every step. Comparable inputs with different one-hot names require strictly increasing rank, forcing $`h+1`$ ranks. This is $`\Omega(\log n)`$ at the stated lengths. To cover intervening lengths one may add extra **essential** bits by OR with their disjunction. All no completions keep those bits zero. Consecutive displayed lengths have bounded ratio.

All tests above are polynomial for this example. For $`N_j`$ to hold one needs $`|x|\le j`$ and containment in a leaf of weight at least $j$. Its complement uses a weight threshold OR the AND of the corresponding outside-coordinate tests. For the yes tests, every minimal yes word has at most one padding bit. Among two present padding bits, removing the earlier one leaves containment in every leaf unchanged. Thus there are at most $`2^{2h}(n+1)`$ candidate minimal yes words before any extra OR bits. Each extra bit adds just a singleton. For $`Y_j`$ test $`|x|\ge j`$ and containment of one of the minimal yes words of weight at most $j$. This proves the matching order at polynomial size for this family, including one-hot outputs. No priority or independent verification is claimed.
