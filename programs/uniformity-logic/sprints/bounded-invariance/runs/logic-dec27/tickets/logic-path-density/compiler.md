# A uniform two-query compiler

Write $X$ for the labelled digraphs on $u\ge2$ vertices with loops allowed, $N=2^{u^2}$ and $`k=k(u)=\min\{l:l!\ge N\}`$. The table $`f=E|_X`$ has distance $`\delta=\sum_O m_O/N`$ from invariance, where $m_O$ is the smaller bit count on each relabelling orbit. There is **one** path program using only two fixed calls per valid input and $v=k+3$ vertices, with exchange probability

```math
\frac{\delta}{2DB}\le p\le4\delta .
```

Here $D,B$ are the absolute constants in [the indexed list bound](generators.md#the-interface). The probability refers to a directed path in the order `1,2` followed by a uniform permutation of the other labels. The mate exchanges just the first two names. Both depend on the same suffix. All computation apart from the calls has fixed polynomial bit cost in $u$. The tests are independent of the table and its description.

## Comparisons and their multiplicity

Use a list of $S$ comparison slots, repetitions and self-pairs allowed. For the simple compiler choose $`S=N d_u`$. Each graph $G$ in integer order has one comparison for each entry $\sigma$ of $L_u$. Compare $f(G)$ and $`f(G^\sigma)`$, returning XOR. Write $`G^\sigma_{ij}=G_{\sigma(i),\sigma(j)}`$. The displacement count is unchanged by replacing a permutation by its inverse, so either group action convention gives the same estimate.

Let $A$ count all differing pairs in these slots. The group-average displacement dominates $N\delta$. Each individual permutation changes at most $2N\delta$ entries by the minority bound. Applying (2) of [the list bound](generators.md) to this action yields

```math
N\delta/B\le A\le 2d_u N\delta.
```

The path has $M=(v-2)!=(k+1)!$ suffixes and $M\ge S$ since $d_u\le u\lt k$. In general for **any** $1\le S\le M$, assign rank $z$ to slot $z\bmod S$ to use every suffix. Each slot gets either $\lfloor M/S\rfloor$ or $\lceil M/S\rceil$ copies. Each multiplicity lies between $M/(2S)$ and $2M/S$. Thus

```math
\frac{A}{2S}\le p\le\frac{2A}{S}. \qquad (3)
```

This proves the stated bounds. Unused slots in a padded list may compare the same graph twice. The two indices have already been computed before either answer arrives.

**Mass among all orders.** The program always returns zero off the ordered prefix `1,2` and off exact paths. Thus $p$ also equals conditional acceptance probability. Among all $v!$ orders, acceptance has probability $`p/(v(v-1))`$. If the experiment starts from a uniform order and applies the transposition of names 1 and 2, the change probability is $`2p/(v(v-1))`$. Each positive suffix contributes both orientations. No other prefix can produce a change. The unconditional probabilities lose a factor growing quadratically with $v$.

## Inclusive bounds and the clock

The following also permits choosing between $k+2$ and $k+3$ at each size by a fixed polynomial-time rule whenever the comparison list fits. For $u\ge2$ we have $`u\lt k\le u^2+u`$ from $`u!\le u^u\lt N`$ and the next $u^2$ factors being at least two. In fact $k(u+1)\ge k(u)+2$ because

```math
(k+1)!\lt k(k+1)N\lt 2^{2u+1}N=2^{(u+1)^2}.
```

The first inequality is minimality. Check $k=4,6$ at $u=2,3$. At $u=4$ even $`(u^2+u)(u^2+u+1)`$ is below $2^{2u+1}$ and its successive ratio is at most $`((u+2)/u)^2\lt4`$ thereafter. Thus any such size map $V$ is strictly increasing. Set $V(1)=2$ and use no tests for sizes zero or one, where disagreement is impossible.

On input with $v$ vertices reject unless the arcs form one directed spanning path beginning with `1,2`. Check the arc count $v-1$, follow unique successors from 1, and require all vertices exactly once. Scan $2\le u\le v$ for $V(u)=v$ and reject gaps. Rank the suffix lexicographically by counting blocks of permutations according to the next unused label. Dividing by $d_u$ after slot reduction gives the graph and generator index in the simple list. Index the generator and permute both coordinates. Even full factorials for the scan have $`O(v^2\log(v+1))`$ bits. See the [prior rank and path code](../logic-path/encoding.py) at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1`.

For any unary bound $n\ge1$ the following are equivalent.

1. There is a source disagreement through $n$.
2. There are two path orders with different outputs through $V(n)$.
3. Such orders can be the prescribed mates through $V(n)$.

Indeed a positive distance gives a positive suffix probability, hence a witness whose mate is zero. Every target disagreement contains a true answer. Its two queries exhibit an actual source disagreement at $u\le n$ by strict increase. The same reasoning transfers the complementary invariance decision.

The compiler contains no size bound. Writing $1^{V(n)}$ costs polynomial time in $n$. Calls on matrices of $u^2$ bits are charged. In the clocked program model one can compose a fixed wrapper with two invocations under the given clock, using a monotone majorant at input length $v^2$ with polynomial simulation overhead. The clock per fixed description remains polynomial and no inspection of source code is needed to choose tests. As in [the reverse transfer](../logic-path/path.md#reverse-inspection-and-limits) at that revision, arbitrary path disagreement reduces back at the same unary bound by masking nonpaths. For the designated exchange question on arbitrary path evaluators, mask all but `1,2` paths and there return the XOR with the swapped copy. Every true answer has a zero mate. These translations need no effective inspector exponent.

## Controls

Run `python3 -B compiler.py`. [The code](compiler.py) checks every suffix and mate at $u=2,3$, malformed paths, size gaps and every Boolean assignment separately on each orbit at those sizes (32 and 4,720 assignments). Checks use exact integer multiplicity. The greatest within-orbit spread for singleton flips in this implementation is as follows, identifying the orbit by its least row-major integer.

| $u$ | least graph | orbit size | low | high | total suffixes |
|---|---|---|---|---|---|
| 2 | 1 | 2 | 16 | 16 | 120 |
| 3 | 63 | 3 | 9 | 20 | 5,040 |
| 4 | 1,397 | 12 | 54 | 112 | 3,628,800 |

The singleton checks cover all points of nonsingleton orbits at these sizes. For the flip at integer 1 at size 2, all 5,040 orders give 16 acceptances and 32 changes. The counts illustrate the different probability spaces. Uniform expansion in larger sizes is supplied by the cited mathematical bounds.
