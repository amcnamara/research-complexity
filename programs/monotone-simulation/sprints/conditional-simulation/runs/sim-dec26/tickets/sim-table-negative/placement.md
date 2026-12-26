# Realizing the hidden positions inside native HALF-CLIQUE

Use the [two endpoint test and notation](slots.md). All orders and graph choices below are fixed before the input. The cost is the physical circuit size. Larger graphs require the hypotheses at their own lengths.

## A separate pair of parts for each input

Start with a multipartite graph whose transversal cliques are the possible certificates. Each certificate demands some subset of $r$ inputs. For each $i$ there is a fixed list of ways to waive this demand, each expressed by forbidding specified vertices of the certificate graph. A way is available if the transversal uses none of its forbidden vertices. The input is demanded exactly if no way is available. Require
$`f(x)=1`$ exactly when some transversal demands only members of $x$. Count the certificate vertices plus all waiver alternatives as $L$.

For $`V\ge\max(256,128L,512r)`$ set

```math
b=\left\lfloor\frac{V}{256r}\right\rfloor,\qquad B=b^2\ge\frac{N}{2^{17}r^2},\qquad N=\binom V2 . \qquad (3)
```

For each input $i$ use two new independent parts. Both have $b$ ordinary vertices. Between them leave $B$ data positions $`U_i`$, one per cross pair. In the left part add a vertex for each waiver of $i$. Connect that vertex to all certificate vertices except its forbidden set. Complete all remaining pairs between distinct parts involving a new vertex, except for the reserved data positions. In particular every waiver sees all vertices of the right part. Inside every part put no edges.

For any assignment to the data positions, transversal existence now equals $f$ of the $r$ separate ORs of the sets $`U_i`$. Indeed a demanded input needs both ordinary vertices of a high cross pair. For a waived one use a compatible alternative and any ordinary right vertex. Choices for distinct inputs use disjoint parts and hence are simultaneous. Only one edge per set will actually be wired to a variable. The other $`B-1`$ are constants. No OR gate or encoding of the number of the live edge is needed.

Here are two concrete certificate systems.

* For HC of order $v$ take $`r=\binom v2`$ and $`k=\lceil v/2\rceil`$. Use $k$ parts listing the $v$ vertices. Cross pairs are compatible if the names differ. Each old edge has two ways of being unnecessary, one for each endpoint omitted from the selection. Forbid all records naming that endpoint. This has $`L=kv+2r`$. It tests precisely all edges inside a single $k$-set.
* For a fixed bipartite host with equal shores and $r$ edges, use one part per left vertex listing its incident edges, forbidding equal right endpoints across parts. There is one alternative for each edge, forbidding just its own record. Thus $`L=2r`$. A transversal is a perfect matching. We use hosts with no isolated vertices.

The general increasing-function construction of [LIMIT](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) also works. For a source of $s_0$ ordinary gates on $r$ inputs take local records for a possible accepting word with consistent shared wires. Waive $i$ by forbidding its value-one input record. There are $`L\le4s_0+3r+2`$ vertices and alternatives before adding ordinary pairs. Increasingness justifies accepting some subword.

## Fit the order, start and reserve simultaneously

Before completing the graph, the number of vertices is $`L+2br\le V/64`$. Let $p$ count the parts and $e$ the excess of vertices over parts. Put $`K=\lceil V/2\rceil`$. Add $`K-p`$ fully joined singleton parts, and $`z=V-K-e`$ independent spare vertices. Allow each spare to link to one fixed representative in each of $`K-2`$ parts, omitting two new singleton parts. It cannot occur in a $K$-clique even with all allowed links. Every $K$-clique is a transversal. This uses the spare capacity in [LIMIT (2)](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#native-hc) and the variable placements of [NATIVE](https://github.com/amcnamara/research-complexity/blob/40c762b637e78de85665fb318bb23b2915c68e86/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md#adjusting-both-length-and-weight).

Write $c$ for the fixed ones before choosing spare links, and $`Q=z(K-2)`$. Then

```math
c+r\le\binom{K+e}2\le N/3,\qquad
c+Q\ge\binom{K-p}2+z(K-2)\ge 2N/3+N/64. \qquad (4)
```

Indeed $`K+e\le13V/25`$, while $`K-p-1,z,K-2\ge12V/25`$ for $`V\ge256`$. The first bound counts even a placement with all $r$ bits high. The latter bounds give $`c+Q\ge(3/2)(12V/25)^2`$. Fix $`w-a-c`$ of the spare links high and let **all remaining** optional links form $P$. This leaves $`F\ge N/64`$. In particular the template works for every central $w$ and any $`0\le a\le r`$. The reserve does not disclose which position in a data set is live.

## One degree for a growing band

Assume eventual ordinary size $`N^A`$ for native HC. Suppose in addition that for some fixed $`0\lt\delta\le1`$ and $C$ at **every sufficiently large order** $V$, one signed source of size at most $`N^C`$ has a central start $w$ with

1. some proof with at most $`t\le N^{1-\delta}`$ distinct negative labels on every true input at $w$,
2. genuine rejection of every false input at weights $`w,\ldots,w+D(V)-1`$, with $`D(V)\to\infty`$.

Both properties concern the same source, which may be a paid OR. A central jump ending in a frozen answer correct throughout the interval meets the second condition. No deduction of the first from ordinary size is known here. The conversion itself only uses these two properties.

At old order $v$ choose $`r=\binom v2`$ and, for instance, $`V=\lceil r^{2/\delta} \rceil`$ at all sufficiently large lengths. Then $`N=\Theta(r^{4/\delta})`$, $`N^\delta/r^2\to\infty`$, so $`2t\lt B`$ and $`4rt\le F`$. Thus (1) uses $`h=0`$. Put $`d=\min(D(V),r)`$. Take any block of at most $d$ consecutive old positive weights. Below $`q_0=\binom k2`$ the answer is zero. If any weights remain, take $a$ to be the first remaining weight and $g$ the distance to the last. Use (1) with the rejection weight $`w+g`$. It rejects also below $a$ on every no input. Any true input at the remaining weights contains a true $a$-subset by keeping one clique. Therefore the positive answer is correct on the entire original block. There is a **single** circuit for the block, of size at most $`4(r+1)(N^C+1)`$, independent of how the proofs vary. This supplies a positive continuation on growing central bands at old native lengths.

For the whole native family split the positive weights into $`M=\lceil r/d\rceil`$ blocks, shortening the last. With $`q=\lceil\log_2 M\rceil`$, [NATIVE's selector](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) gives the bounds

```math
4M(r+1)(N^C+1)+2r^2+4(2^q-1)+q+2M+1,\qquad q\text{ NOTs}. \qquad (5)
```

Tabulate all weight thresholds by the prefix recurrence. Pad to $`2^q`$ leaves with empty blocks. At each depth the OR of the active nodes' right-half tests gives one decision to invert. Distribute its two signs through ANDs with the active flags. Gate each answer by the resulting leaf and mask the OR by weight at least one. This proves the selector charge with free wires, constants and fan-out. At nontriangular lengths use zero. The degree in (5) is fixed for fixed $`C,\delta`$. The saving diverges since $`d\to\infty`$. For a bound expressed only in $A$, the extra constants must themselves be supplied as functions of $A$.

Conversely, a polynomial positive HC answer on some growing central band at every large order supplies the extra conditions with $`t=0`$. If a jump is required, attach the two retained gates and the ordinary circuit as in [the frozen construction](https://github.com/amcnamara/research-complexity/blob/be4a0946f74eabec37c5389c3c8f9fdd5d38fe98/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-implicit/controls.md). The existence conditions are thus equivalent allowing changes of polynomial degree. This equivalence does not convert an arbitrary supplied answer at its original length or prove an improvement under ordinary size alone.
