# Full Index rectangle lifting without a certificate bound

**Candidate for the gadget obligation.** Let $S$ be a total search relation on $n$ Boolean letters, of minimum subcube DAG width $w$. Let $D$ count all physical vertices, including sinks, in any exact binary rectangle DAG solving its full $m$-address Index lift. For an absolute constant $C$ and integers $`1\le t\le w`$ and $`d\ge1`$,

```math
m\ge C(t+d)2^{d/t}\quad\Longrightarrow\quad D\gt 2^d . \qquad (1)
```

There is no condition on how many bits certify an answer invalid. For $`m\to\infty`$ with $`w=\Omega(m)`$, take $`t=d=\lfloor c m\rfloor`$ for a sufficiently small constant $c$. Then $`D\ge 2^{\Omega(m)}`$, even for $`m=o(\log n)`$. For example $`m=\lceil\sqrt{\log_2 n}\rceil`$ works with logarithmic or linear width. The bound saturates as a function of $w$ for fixed $m$.

## Model and reduction

A vertex is a rectangle, the root is the whole input product and the two children of every internal vertex cover their parent. Overlap, enlargement and reuse are allowed. A sink has one answer valid for every pair in it. All valid answers in $S$ are permitted. The same rules for subcubes on the entire Boolean cube define source width, measured by the maximum number of fixed letters, counting the sinks. Alice has one address per letter and Bob has arbitrary Boolean tables, a total of $`n\lceil\log_2 m\rceil`$ address bits and $nm$ table bits.

Use the supervisor's balanced-table suggestion with **fixed opposite pairs**. Write $`M=\lfloor m/2\rfloor`$. Keep $`2M`$ addresses labeled $`(j,b)\in[M]\times\{0,1\}`$. Restrict Bob to the tables that give $`y_{ij}\oplus b`$ at letter $i$ and address $`(j,b)`$, with all $nM$ orientation bits $`y_{ij}`$ arbitrary. Fix the unused entry if $m$ is odd. This is a product restriction of the given full graph, implementable by local input maps. Pull back each rectangle, preserving the root, edges, covers, sink answers and the upper bound $D$ on vertices. Empty vertices cause no problem. All densities below refer to the uniform product on the corresponding new side.

A row law is $r$-spread off $J$ if prescribing addresses on any $a$ distinct letters outside $J$ costs probability at most $`r^{-a}`$. Forgetting the sign of each address gives spread $`r/2`$ on pair indices. This is enough for short requests. For a sink we will also use **density on the free letters** to realize each fixed target word. The realizing row may depend on the word.

## Three tools

**Small demands.** We use [de Rezende and Vinyals, CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7), **EXTERNAL-PUBLISHED**, with an absolute $`K\ge1`$ for binary logarithms. Let a uniform list of sets, repetitions allowed, have sizes at most $`L-1`$, with $`L\ge2`$. Suppose the chance of containing any prescribed set of $a$ elements is at most $`R^{-a}`$. A sample including each element independently with probability $p$ misses all sets with probability at most $`\epsilon`$ when

```math
0\lt p,\epsilon\le1/2,\qquad R\ge (K/p)\log_2(L/\epsilon).
```

To apply the published distinct-family version, make $`\lceil R\rceil`$ copies of each list entry and attach a different private element to each copy, as in [SYNTH's row-specific lemma](../lift-synth/range.md). For a list of length $N$, any $a$ real elements co-occurring with a specified private element already co-occur with probability at least $`1/N`$ in the list. The new joint probability is $`1/(N\lceil R\rceil)\le R^{-a-1}`$. Two private elements cannot co-occur. Forgetting private elements only helps.

**Exceptional columns.** On the independent orientation cube, for any common domain $V$ the union of all cells $`V\cap C'`$ of ambient mass below $`\eta`$, where $C'$ specifies fewer than $t$ bits, has mass at most $`8^t\eta^{1/3}`$. This is [the ambient first-hit estimate (2)](../lift-localize/bound.md), proved by counting in [the checks](../lift-localize/checks.md). In brief, order the cylinders without intersecting with $V$. If $`p_i`$ is the ambient mass first matching rule $i$ and $`q_i`$ its chance to remain possible under a half-free random restriction, then $`p_i^2\le q_i^3`$ and $`\sum_i q_i\le8^t`$. The first-hit masses inside $V$ satisfy $`a_i^3\le\eta p_i^2`$. Summing gives the estimate for all groups at once.

**Many required agreements.** On any finite product law with all one-coordinate atom masses at most $`1/4`$, a family whose members pairwise agree in at least $k$ positions, counting equal pairs too, has probability at most $`2^{-k}`$.

To see this, express each marginal as a mixture of uniform distributions on four distinct symbols. Partition the unit circle into half-open intervals of the given lengths. Take four equally spaced points with a common uniform random offset, then choose one of the four uniformly. The four intervals hit are distinct because their lengths are at most $`1/4`$. Independent offsets give the reduction to the uniform four-symbol cube.

Let $f$ be the family indicator there, of mean $a$. In each coordinate let the transition matrix $`T(z)`$ have diagonal $`z/4`$ and each off-diagonal entry $`(4-z)/12`$. It has eigenvalue one on constants and $`(z-1)/3`$ on their orthogonal complement. With $N$ coordinates the polynomial

```math
H(z)=\langle f,T(z)^{\otimes N} f\rangle
=\sum_{j=0}^{N} W_j\left(\frac{z-1}{3}\right)^j
=\sum_{\ell=0}^{N} c_\ell z^\ell
```

uses the uniform inner product. Here $`W_j\ge0`$ is the sum of squared coefficients on products with $j$ nonconstant factors in an orthonormal tensor basis. Hence $`\sum_j W_j=a`$. Each contributing pair in the matrix expression has at least $k$ diagonal factors. Thus $`c_\ell=0`$ for $`\ell\lt k`$. At $`z=1`$ the two words are independent. The binomial theorem now gives

```math
2^k a^2 = 2^k H(1)
\le \sum_\ell 2^\ell |c_\ell|
\le \sum_j W_j \left(\frac{2+1}{3}\right)^j = a .
```

This weak anticode bound suffices. The dimension and the alphabet sizes have disappeared.

## The terminal lemma

Take any number of free letters. Let $A$ be a set of rows on them of density $`\alpha\gt0`$ and suppose the pair indices under the uniform law on $A$ are $`r/2`$-spread. Let $`M\ge16`$, $`k\ge2`$ and $`0\lt\epsilon\le1/2`$, with

```math
r/4\ge 3K\log_2(k/\epsilon).
```

For any **one fixed Boolean word** $z$, the ambient probability of orientations on which no row of $A$ decodes to $z$ is at most

```math
2^{1-k}/\alpha+\epsilon . \qquad (2)
```

No simultaneous choice of a row for different words is asserted.

**Step 1. Turn missing words into positive demands.** Translate all orientations in letter $i$ by $`z_i`$, so a row $`(j,b)`$ succeeds exactly when the translated bits on its pair tuple $j$ equal $b$. Write $B$ for the orientations missed by all rows, $`A_j`$ for the available sign strings at tuple $j$, and $`\pi_j`$ for projection to its cells. Then $`A_j\cap\pi_j B=\varnothing`$ for every $j$.

Compress $B$ downward in each bit. On a two-point fiber with just one member retain the lower point. Size is unchanged, earlier downward closure persists by inclusion of the paired sections, and no projection grows. Indeed projections omitting the bit are unchanged. For any projection retaining the bit, over each assignment to the other retained bits at most the old number of values remains, since a surviving one requires an old pair. Call the final down-set $`B'`$.

For each $j$ choose exactly $`|A_j|`$ strings outside $`\pi_j B'`$. This defines a new row set $`A'`$ of density $`\alpha`$ with **exactly the same distribution on pair tuples**. For a new row $x$ define

```math
P(x)=\{(i,j_i): b_i=1\}.
```

No member of $`B'`$ contains any $`P(x)`$ for $`x\in A'`$. Otherwise downward closure would realize its whole sign string. Thus it suffices to bound the probability a uniform half-set misses all positive demands. This compression is local to the estimate of $`|B|`$. No communication vertex or answer has been edited.

**Step 2. Plant an ambient row.** Take a uniform row $X$ from the **entire** row product and independently include each cell in $W$ with probability $`1/4`$. Observe

```math
Q=W\cup P(X).
```

Given $Q$, the law of $X$ is a product across letters. For block $`Q_i`$ it gives weight one to every negative letter $`(j,0)`$, weight four to $`(j,1)`$ with $`j\in Q_i`$, and zero to other letters, with denominator $`M+4|Q_i|`$. This follows by dividing the likelihood of $`Q_i`$ after planting by its likelihood without planting. The largest atom is at most $`4/M\le1/4`$.

For each $Q$ put $`A'_Q=\{x\in A':P(x)\subseteq Q\}`$. Call a row there bad if it shares at least $k$ positive cells with **every** member of $`A'_Q`$. Any two bad rows agree in at least $k$ letters. The agreement estimate bounds their conditional probability by $`2^{-k}`$. Average over $Q$, then condition on $`X\in A'`$. The chance of badness is at most $`2^{-k}/\alpha`$. The conditional experiment now has a uniform row of $`A'`$ and the original independent draw $W$. We have used density only once.

**Step 3. Finish with a short remainder.** Except on $W$ of probability at most $`2^{1-k}/\alpha`$, at least half of $`A'`$ is good by Markov's inequality. Fix such a $W$. For each good $x$, use $`Q=W\cup P(x)`$ and choose a witness $`u(x)\in A'_Q`$ sharing fewer than $k$ positive cells with $x$. Then

```math
T_x=P(u(x))\setminus W\subseteq P(x),\qquad |T_x|\lt k.
```

Over uniform good rows the list of these remainders is $`r/4`$-spread. Any $a$ prescribed cells require their pair indices in $x$, impossible for conflicting indices and otherwise of probability at most $`2(2/r)^a\le(4/r)^a`$ for $`a\ge1`$. A fresh independent draw with inclusion probability $`1/3`$ contains some remainder except with probability $`\epsilon`$, by the small-demands estimate. Its union with $W$ is an independent half-set and contains the corresponding full demand. This proves (2). With no free letters the only word is attained.

The distinction from sampling another typical posterior row matters. The witness may depend on the planted row and $W$. Only the small family for which **no** such witness exists needs a probability bound.

## Complete the simulation

Use $`C=4096K`$ and set

```math
\delta=2^{-d-2},\qquad
\eta=(\delta/8^t)^3=2^{-9t-3d-6},\qquad
k=9t+4d+10,\qquad r=384K(t+d).
```

Under (1)'s address hypothesis, $`2M\ge m/2\ge4r\,2^{d/t}`$, $`M\ge16`$ and $`(r/(2M))^t\le\delta`$. Also $`k\ge t+1`$, $`k\le14(t+d)`$, and $`\log_2(4k/\eta)\le27(t+d)`$. Hence $`r/4\ge3K\log_2(4k/\eta)`$. With $`\epsilon=\eta/4`$ and $`\alpha\ge\delta`$ the right side of (2) is at most $`3\eta/4`$.

Suppose $`D\le2^d`$. Process all nonroot vertices once with children before parents, starting with both sides live. At a vertex intersect its rectangle with the live product to get $`U\times V`$. Use the [stopped selection and common column deletion](../lift-localize/bound.md).

* While the residual rows of $U$ have ambient density greater than $`\delta`$, take a largest position set $I$ with some address pattern of conditional mass at least $`r^{-|I|}`$ in that residue. Extract the entire matching group $A$. Its ambient mass exceeds $`\delta r^{-|I|}`$ and is at most $`(2M)^{-|I|}`$. Therefore $`|I|\lt t`$. Its rows are $r$-spread off $I$ by maximality. On projecting away $I$, its density **exceeds** $`\delta(2M/r)^{|I|}\ge\delta`$ because all addresses on $I$ are fixed. Delete only the final residue from the live rows.
* For each group and each decoded pattern on $I$ take its cell in the same $V$. This tests fewer than $t$ orientation bits. Store the product of $A$ with the cell if its column mass is at least $`\eta`$. Delete the union of the smaller cells from all live columns. The exceptional-column estimate bounds this loss by $`\delta`$. Store rectangles as originally formed, including points that are deleted later.

Thus every surviving pair inside that vertex can enter its stored rectangle, with the remembered position set determined by its row alone. Deletions over all vertices cost at most $`D\delta\le1/4`$ per side. At the root take the final live product with empty memory. It satisfies the same density and spread requirements since a half-sized subset of the full row product is at least $M$-spread.

At a stored rectangle or the root let the remembered positions be $J$. The current source state is the entire subcube with the given decoded values on $J$.

* **Leaf.** For any extension, apply (2) on the remaining letters to its specified word. The projected row density is at least $`\delta`$. The projected column density is at least $`\eta`$ because projection cannot decrease relative density. Hence some pair realizes that extension. The leaf answer works throughout the subcube. The pair can depend on the extension.
* **Internal vertex.** One child contains a subrectangle retaining at least half of each current side. If the first child misses more than half of one side, that missed part crossed with the entire other side lies in the second child. Otherwise intersect with the first. These pairs were live after processing that child. Let $I(x)$ be its group positions at entering row $x$. For each retained row request $`I(x)\setminus J`$, of size less than $t$.
* One retained row realizes every bit pattern on its own request as the retained column varies. Otherwise choose one omitted pattern per row. These signed orientation cylinders have union missing a set of mass at least $`\eta/2`$. Replacing all signs by ones can only shrink the union. Holding the other cells fixed, either a cylinder ignores the changed bit and already applies, or all surviving demands there coalesce. The unsigned sets form an $`r/4`$-spread list by the half-row loss and forgetting address signs. Apply the small-demands estimate with $`p=1/2`$, $`L=k`$, $`\epsilon=\eta/4`$ for a contradiction.
* At that row take $`I=I(x)`$. Forget $`J\setminus I`$ and query $`I\setminus J`$. Each resulting memory on $I$ agreeing on the overlap has a witness in the child subrectangle, so its corresponding cell is stored. Enter that state. Its continuation handles all completions, including forgotten bits.

The last two steps use [SYNTH's row-dependent request](../lift-synth/range.md) and [TRACE's short-demand accounting](../lift-sparse/spread.md). Forgetting enlarges a cube, and each query gives a binary cover. The resulting source derivation is finite and has maximum width below $t$, even at equality $`t=w`$. It may repeat a source subderivation without increasing width. Communication costs were charged once per physical vertex. This contradicts $`w\ge t`$.

## Status and attribution

Hand proof. The only external estimate needed beyond the elementary first-hit proof is the published spread lemma. The supervisor proposed balanced blocks and the use of projected row density. The supervisor and GADGET independently reached the same key step, bounding the family with no short remainder by its required pairwise agreements after planting. The supervisor's separate single-word argument uses uniform balanced blocks, shifting and hypergeometric sampling. The GADGET proof here uses fixed opposite pairs, compression to positive demands and a four-symbol estimate. The paired law keeps the earlier independent-bit estimate applicable at every vertex. The terminal estimate removes the dependence on ambient length. No priority or independent-review claim.

The prior [full-product estimate](../lift-localize/bound.md) is pinned at `4b97a4a662721f65f5d7e658a887d7d958346c74`, [SYNTH's argument](../lift-synth/range.md) at `412e90d8004438097c85b921a4df031c72dffaf4` and [TRACE's truncated spread proof](../lift-sparse/spread.md) at `151d41e3f1d019c5b9806af7c352762ab8c7d56a`. The planting calculation is related to [Mossel, Niles-Weed, Sun and Zadik](https://arxiv.org/pdf/2209.11347#page=3). The four-letter estimate is a weak instance of the [diametric theorem in Hamming spaces](https://www.math.uni-bielefeld.de/ahlswede/homepage/public/132.pdf#page=1) and is proved here for clarity.
