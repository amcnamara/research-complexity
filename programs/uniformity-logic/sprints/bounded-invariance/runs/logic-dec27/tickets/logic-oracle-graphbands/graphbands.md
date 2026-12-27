# Exact half in a logarithmically narrowed interval

**Candidate for the clock obligation.** For each fixed integer $`d\ge1`$ the ordinary graph inspector below exists if and only if $`P_d`$ holds without an oracle. A single inspection algorithm has to handle every sentence. In the other direction a single sentence suffices for every index and length of a given relation.

For a positive integer $N$ put

```math
 h(N)=\lceil\log_2(N+1)\rceil,\qquad
 I_d(N)=[N,N+\lfloor N/h(N)^d\rfloor].
```

All intervals contain both endpoints. Write $`S_\theta`$ for the positive sizes $v$ admitting **one** labelled simple undirected graph on $[v]$ of maximum degree at most three, on which exactly half the $v$ interpretations of a singleton predicate make $\theta$ true. The ordinary first-order sentence uses two reusable variable names, equality, adjacency and that predicate. Labels are invisible.

* The inspector decides on $`(\theta,1^N)`$ whether $`S_\theta\cap I_d(N)\ne\varnothing`$. Reject zero. It is deterministic and polynomial in $N$ for each fixed explicit sentence.
* Use the [indexed first-word guarantee](https://github.com/amcnamara/research-complexity/blob/862a7ccfb9473766600b60c0ebb087183ba825fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-bands/indices.md#equivalence-at-each-oracle) at the empty oracle. For every fixed relation $`R(1^n,i,x)`$ with $`n\ge1`$, binary $`0\le i\lt n^d`$ and $`|x|=n`$, decided nondeterministically in $`2^{O(n+1)}`$ time, a deterministic transducer on $`1^n`$ returns all $`n^d`$ answers within $`2^{O(n+1)}`$ time. In index order return one presence bit and the first accepted word in lexicographic order, keeping leading zeros. On absence use a zero bit and $n$ zeros.

Both bounds count all preparation, calls, writing and decoding. Neither assertion supplies a computable exponent as a function of the description.

## A single relation handles the sentence and both lengths

Assume $`P_d`$. Put $`h=h(N)`$, $`a=2^{h-1}`$, and partition the integers in $[a,4a)$ consecutively into cells of width

```math
 b=\lceil a/h^d\rceil,\qquad p=\lceil 3a/b\rceil\le 3h^d
```

with $p$ cells, shortening the last if necessary. This adapts the [extrema construction](https://github.com/amcnamara/research-complexity/blob/862a7ccfb9473766600b60c0ebb087183ba825fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-bands/upper.md#the-size-of-an-encoding). The query stays inside the partition since $`a\le N\lt2a`$ and its right endpoint is at most $2N$. It has at least $b$ points, even for zero radius. Its intersection with any cell is empty, a suffix, a prefix or the whole cell. Indeed an interval strictly inside both ends of a cell would have fewer than $b$ points. Consequently some size qualifies in the query precisely when a minimum or maximum qualifying size of a nonempty cell lies in it. A cell can straddle the change of bit length. All tests below use the actual size.

Choose an explicit binary syntax and let $e$ be the integer with a leading one followed by the syntax bits of $\theta$. Use the [length allocation idea](https://github.com/amcnamara/research-complexity/blob/d28f7fd1e083dcbd69065436354cf0c9b2e2789d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/reports/2026-12-27-144540-intervals.md#doubling-records-an-extremal-word) with

```math
 k=2^{e+2}(2h+1),\qquad k^d\ge 6h^d\ge 2p .
```

Define **one fixed relation** for $`P_d`$ at length $k$. The power of two dividing $k$ and its odd factor recover $e$ and $h$ without knowing $N$. Reject ill-formed allocations, invalid sentences, $h=0$ and indices outside the used range. For cell $`0\le t\lt p`$, let $`l=a+tb`$. For offsets $`0\le u\lt b`$ with $`v=l+u\lt4a`$, the allowed words are the following integers padded on the left to $k$ bits, each allowed just when $`v\in S_\theta`$.

| Index | Word value | First word gives |
|---|---|---|
| $2t$ | $u$ | Minimum |
| $2t+1$ | $b-1-u$ | Maximum |

These are valid encodings since $`b\le a`$. For the last short cell keep the same reversal and test the upper cutoff after decoding. An empty cell gives two absences.

For the membership check, guess the adjacency table once. Check symmetry, the diagonal and every degree. For each singleton on that same graph evaluate each subformula bottom up on at most $`v^2`$ assignments. A quantifier scans at most $v$ replacements per assignment, using the appropriate bound variable even under shadowing. Accept exactly when twice the successful count equals $v$. This takes time polynomial in $v$ and the explicit syntax length, including ordinary tape overhead. Decoding uses at most polynomial time in $k$ and $`v\lt 2^{h+1}`$. Thus the relation has one nondeterministic time bound $`2^{O(k+1)}`$ across all sentences.

Invoke its one deterministic transducer once. Writing $`1^k`$, reading the full list, undoing reversals and checking the extrema against the original endpoints all fit in $`2^{O(k+1)}`$ time, including parsing the initial unary input. For each sentence $`k=O_\theta(h+1)`$, so the inspector is polynomial as required. There is no choice of transducer at run time.

## Put the sections before the timer

Assume the inspector. Fix $R$ and a valid constant for its time bound. For each $`n\ge1`$ put

```math
 m=n^d,\qquad s=2^{8n},\qquad w=2^n,\qquad
 j=(m+i)s+z,\quad 0\le i\lt m,\quad 0\le z\lt w .
```

Define one nondeterministic test on positive unary $j$. Accept only these indices and require $`R(1^n,i,x)`$ for the unique $n$-bit word $x$ of value $w-1-z$. Thus later offsets correspond to earlier words. The ranges $[ms,2ms)$ for successive lengths are disjoint, since $s$ grows by a factor of $256$ and $m$ is nondecreasing. Locate the range by incrementing $n$ until the next lower bound exceeds $j$, rejecting gaps and undersized inputs. Divide by $s$, recover $i$ and $z$, and enforce all limits. These checks, conversion and the simulation of $R$ are polynomial in $j+2$ since $`2^{8n}\le j`$ on valid codes. We have $`j\lt2n^d2^{8n}=2^{O_d(n+1)}`$.

Use the [reviewed exact square construction and timer](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md). Choose the positive integer timer degree $D$ so that $`(j+2)^D`$ strictly dominates the full test clock on every branch. In the blank machine the common guess and setup take $2j+3$ transitions. The parallel timer accepts on its first final pulse precisely with stored success, after $`(j+2)^D`$ further transitions. The compiler returns one sentence $\theta$ and a positive integer $c$. Including the extra unit in the square construction gives

```math
 G(j)=2c\big((j+2)^D+2(j+2)\big)^2,\qquad
 S_\theta=\{G(j):j\ \text{passes the test}\}.
```

This equality excludes every unintended size, including sizes in gaps. The finite test, timer, sentence and constant can be constructed from the clocked relation before any query. The clock used here belongs to the nondeterministic test. No time bound for the inspector is used to compile the machine.

### No spill from a later section

Write $`r=j+2`$ and $`M=h(G(j))^d`$. For encoded $j$ we have $`r\le 2ms+1\lt3ms`$ and $`M\ge(8n)^d\ge 8m`$ since $`G(j)\ge j\ge 2^{8n}`$ and $`d\ge1`$. Every encoded index $j'$ from a later section or a longer length satisfies

```math
 j'\ge (m+i+1)s,\qquad
 \Delta=j'-j\ge s/2,\qquad
 M\Delta\ge 4ms\gt r .
```

Here $`2w\le s`$. The inequality survives the square because

```math
 \frac{G(j)}{j+2}=2c(j+2)\big((j+2)^{D-1}+2\big)^2
```

is positive and nondecreasing. In particular $G$ is strictly increasing and

```math
 G(j)+\lfloor G(j)/M\rfloor
 \le G(j)+G(j)/M
 \lt G(j)(1+\Delta/r)
 \le G(j').
```

This uses the bit length of the **left** endpoint only. There is no need for the right endpoint to vary monotonically with the start. The strict margin works for every $c,D$ and for the last index even at $n=1$.

### Read the last positive start

For each $i$ query the inspector at $`N=G((m+i)s+z)`$ for offsets $`0\le z\lt w`$. Earlier indices have images below the start. Later sections cannot reach the interval. A successful offset always gives yes at its own start. Conversely a yes requires a successful offset at least that large in the same section. Therefore the greatest offset with a yes is the greatest successful offset. An empty section has only negative answers. Subtract the last positive offset from $w-1$ and restore exactly $n$ bits, or output absence.

One can also reduce the query count. In the fixed test replace the unique-word check by guessing an $n$-bit word of value at most $w-1-z$ satisfying $R$. Recompile with the clock for this test. The successful offsets form a prefix with the same last member, including the case of an empty prefix. Now each reply tells whether the offset itself succeeds. Test zero, then use at most $n$ more calls per nonempty section by binary search. The first scan does not require this prefix property.

There are at most $`n^d2^n`$ calls for the scan or $`n^d(n+1)`$ for the prefix version. Compute $G$ by fixed-degree integer arithmetic. A fixed $C$ depending on $R$ with its clock and on $d$ satisfies $`G(j)\le 2^{C(n+1)}`$ throughout the scan. Thus fresh copies of the sentence, all unary inputs written in full and all inspector computations at that one sentence together take $`2^{O(n+1)}`$ time. This includes fixed compilation, simulation overhead and $`n^d(n+1)`$ output bits. Existence of the polynomial for the compiled sentence suffices. This proves $`P_d`$.

## Scope and corrections

* Omitting the spacing can join sections. For an arithmetic control use $`n=2,d=c=D=1`$, pack the first section at $`2s`$ and the second immediately after its four offsets. At the last first-section index $`j=131075`$ the interval starts at $309261238722$ and ends at $317191014073$. It sees $`G(j+1)=309265957512`$ even if only the next section succeeds. These are sample timer constants, with no assertion that an actual compiler returns that pair.
* The [supervisor comparison](https://github.com/amcnamara/research-complexity/blob/d28f7fd1e083dcbd69065436354cf0c9b2e2789d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/reports/2026-12-27-144540-intervals.md#limits-and-replay) left $d=1$ open. The proof fills that case and the fixed higher powers. It needs no change to the reviewed timer or to the [ordinary language equivalence](https://github.com/amcnamara/research-complexity/blob/862a7ccfb9473766600b60c0ebb087183ba825fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-bands/indices.md#equivalence-at-each-oracle). The supervisor comparison gives a separate proof for doubling. Our estimate $`(8n)^d\ge8n^d`$ would fail for $d=0$.
* Together with the ordinary language equivalence, this also identifies inspection with deterministic linear-exponent band decisions for every binary $`\mathrm{NE}`$ language. The [relative separations](https://github.com/amcnamara/research-complexity/blob/862a7ccfb9473766600b60c0ebb087183ba825fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-bands/indices.md#strictness-and-time) concern languages with a charged oracle. The graph compiler here only handles ordinary tests. No oracle hierarchy is transferred to these graphs, and neither the truth of $`P_d`$ nor strictness between its ordinary levels follows.
