# Relative fidelity on a single path

At size $u\ge2$ let $X$ consist of all $N=2^{u^2}$ labelled binary relations, including loops. Let $t=u!$ and $k$ be least with $k!\ge N$. Sample $G$ uniformly in $X$ and $\pi$ uniformly in $S_u$, independently. For any Boolean table $`f=E|_X`$ define

```math
\Delta=\Pr[f(G)\ne f(G^\pi)],\qquad
G^\pi_{ij}=G_{\pi(i),\pi(j)}.
```

There is a single compiler using $v=k+3$ vertices. It returns zero off exact directed paths and off prefix `1,2`. Given a uniform suffix after this prefix, let $p$ denote the chance that swapping those two names changes the output. Write $`M=(k+1)!`$ for the suffix count and $r=M/N$ for suffixes per graph. The compiler has a computable bound $0\le\epsilon_u\lt1$ with

```math
|p-\Delta|\le\epsilon_u\Delta,\qquad
\epsilon_u\le r^{-1/2+O((\log\log r/\log r)^{1/3})}. \qquad (6)
```

The last inequality is asymptotic. See (8) for the explicit finite bound. The error holds simultaneously for all tables, including the sparsest disagreements. There are at most two fixed nonadaptive table calls per labelling, with polynomial bit cost in $u$ apart from those charged calls. There is no source code, external randomness or advice in the choice of comparisons.

## Why an operator bound gives relative error

For each orbit $O$ with $s_O$ ones, the output of a uniform relabelling is a uniform member of $O$. Set $w$ equal to $f$ minus its mean on each orbit. With counting inner product,

```math
\Delta=\frac1N\sum_O\frac{2s_O(|O|-s_O)}{|O|}
       =\frac{2}{N}\|w\|^2.
```

An average $P$ of permutation operators $`U_\sigma f(G)=f(G^\sigma)`$ fixes all orbit constants. Sample the first graph uniformly and use the corresponding list instead of a uniform permutation. The resulting probability $p_P$ is the mean squared difference of two bits. Subtracting the common orbit mean preserves each difference. Expanding the square gives

```math
p_P=\frac{2}{N}(\|w\|^2-\langle w,Pw\rangle).
\qquad (7)
```

Thus a norm bound $e$ on the zero-orbit-mean space gives $`|p_P-\Delta|\le e\Delta`$. The norm of the symmetric part of $P$ is sufficient since the vectors are real. This argument also covers $\Delta=0$ without dividing by it.

## Integer allocation of suffixes

Let $`R_0=\lfloor r\rfloor`$ and $`L=M-NR_0`$, so $0\le L\lt N$. In order of suffix rank use the following parts.

1. Take as many complete copies of [the exact half-list](exact.md) of length $Nt/2$ as fit. These incur no error. Let $R$ be $R_0$ modulo $t/2$.
2. Use $R$ complete blocks of $N$ graphs each. One permutation per block is chosen before consulting the source. The guaranteed construction writes $R$ as a sum of distinct powers $2^q$. In the part for $q$, a rank relative to that part gives the binary seed by quotient on division by $N$ and the padded graph integer by remainder. Apply [the indexed list](walk.md) with bound $e_q$ with the modification below. Set $`B_{\rm bin}=\sum_{q:\,\mathrm{bit}_q(R)=1}2^q e_q`$. When the finite test below proves a smaller loss, it supplies this part instead.
3. The $L$ final suffixes each compare a graph with itself. They contribute zero. Their total cost in relative error is exactly $L/M$ when $\Delta\gt0$.

Every active comparison returns XOR. All remaining labellings are zero. With $B$ the selected loss in part 2, (7) and the triangle inequality give the explicit bound

```math
\epsilon_u=\frac{L+NB}{M},\qquad 0\le B\le B_{\rm bin}\le R. \qquad (8)
```

**Strictness at every size.** If there is an exact copy the claim follows immediately. Otherwise $`R=R_0\ge k+1`$. We have $k\ge2u$ from $k(2)=4$ and [the spacing lemma](../logic-path-density/compiler.md#inclusive-bounds-and-the-clock) at `c19951696a22f903c88b2ed672190cfbea6974ee`. The initial alphabet size $A$ in (5) satisfies $`A\le2d\le2u`$. Hence the highest set bit of $R$ selects a block with at least one complete base letter and norm strictly below one. So $B\lt R$ and again $\epsilon_u\lt1$.

**Asymptotic error.** Write $b=\lfloor\log_2 r\rfloor$. By (4) from [the walk proof](walk.md), each $2^q e_q$ is bounded by $2^{q/2}$ times $`2^{O((b+1)^{2/3}\log^{1/3}(b+2))}`$. Summing this geometric bound over $0\le q\le b$ costs $`O(\sqrt r)`$ times that same factor. Dividing by $r$ and adding at most $1/r$ gives (6). In particular $r\ge k+1\to\infty$. The [cut lower bound](lower.md) shows the exponent $1/2$ is optimal. The subpolynomial loss is not shown necessary.

**Why a single remainder cannot be ignored.** As a control, take the exact full list of $Nt$ records in graph-major order and reuse it by rank modulo $Nt$ with $3Nt/2$ outcomes. Flip just one table entry at a loopless directed path. Every record witnessing disagreement starts on that same loopless orbit, so the first bit of its graph is zero. All hits therefore occur in the repeated half. The probability is $`4\Delta/3`$, despite exact sampling by one complete copy. This illustrates the mechanism for a general rank count. Formula (8) uses the actual factorial $M$.

## Improving finite lists

The direct powers used at small $q$ can repeat short words many times. We use two changes that preserve (8). Both use the sequence of permutations $\tau_i$ obtained by lexicographically unranking

```math
\left\lfloor (i+1)t\sqrt2\right\rfloor\bmod t,\qquad i\ge0.
```

An integer square root computes the floor exactly. We chose this sequence to spread ranks across the list. No mixing estimate about those ranks is assumed.

**Fixed permutations between letters.** In the direct branch only, insert $\tau_j$ before letter $j$, starting at zero. After $l=\lfloor q/c\rfloor$ letters use $\tau_{l+z}$ where $z$ is the integer from the unused high bits. Conditioned on those high bits we still have independent base letters. The norm of the average product is at most $`(1-1/J)^l`$ by (5), since the intervening fixed factors are isometries. Removing the conditioning preserves this bound. Leave the cyclic construction unchanged.

**Finite test on the group.** If $`t\le2R^2`$, also consider the $R$ permutations $\tau_0,\ldots,\tau_{R-1}$ alone. The following exact test is charged to each evaluation even if cached. Let $Z$ be the uniform walk on the group by these permutations and their inverses, with all repetitions. This is the symmetric part needed in (7). An orbit function lifts to a function of a group element by $`g\mapsto f(G^g)`$. The lift scales squared norms by a constant fibre size, takes mean zero to mean zero and intertwines right multiplication with relabelling. Thus the mean-zero norm on the group bounds the relevant norm on every orbit.

Start at the identity. For $j=12$ let $n_g$ count walks of length $j$ ending at $g$, with labels distinguished. Symmetry, translation of the starting vertex and the trace of an even power give

```math
\left\| Z\big|_{\mathbf 1^\perp}\right\|^{2j}
 \le \mathop{\mathrm{tr}}(Z^{2j})-1
 =\frac{t\sum_g n_g^2}{(2R)^{2j}}-1 .
```

Indeed the squared row norm of $Z^j$ is independent of the starting vertex. The subtraction removes one constant eigenvector and all remaining even powers are nonnegative. Take the root of degree $2j$ rounded **up** to a multiple of $2^{-20}$ and cap at one. Call this rational $\beta$. Use the new list only when $R\beta\lt B_{\rm bin}$, setting $B=R\beta$. Otherwise use the binary list and $B=B_{\rm bin}$. There is no test of a source answer or eigenvalue approximation in this choice.

[The finite test](moment.py) uses only $O(jRt)$ transitions on permutations when enabled. The counts have $`O(j\log(2R))`$ bits and the root comparison uses integers. Since $`t\le2R^2`$ in this branch and $`R\le r\lt k(k+1)\le(u^2+u)(u^2+u+1)`$, the entire cost is polynomial in $u$, including construction of all group elements in this branch. For sufficiently large $u$ the branch is always disabled. The general algorithm never needs to list the $N$ graphs.

## Path interface and inclusive transfer

[The implementation](fidelity.py) provides `evaluate_path(v, arcs, E)` for a callback `E(u, g)` on the $u^2$-bit integer $g$, using the [path wrapper](../logic-path-density/compiler.py) at `c19951696a22f903c88b2ed672190cfbea6974ee` and [ranking code](../logic-path/encoding.py) at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1`. Check for exactly $v-1$ arcs, distinct successors at their starting vertices, a first step $1\to2$ and full traversal with no repeats. Reject all other inputs. Scan $2\le u\le v$ for $v=V(u)=k(u)+3$ and reject gaps. Lexicographic rank of the unused labels gives the sole index. Compute the two matrices before making either call. Full factorials for this scan have polynomial bit length in $v$, and $v$ is polynomial in $u$ at legal lengths. The word calculation has $q\le\log_2 r=O(\log u)$ on these inputs.

Set $V(1)=2$ with no test. A one-vertex or empty graph has no disagreement. By strict increase and (8), for every unary $n\ge1$ a source disagreement through $n$ exists exactly when a path disagreement exists through $V(n)$, equivalently one by the designated swap. Any positive target answer supplies a genuine pair at the unique corresponding source size. Conversely $\Delta\gt0$ forces $p\gt0$, and the mate is always zero. Neither the wrapper nor its clock depends on $n$. Writing the new unary bound takes polynomial time. Compose the two charged calls with the supplied polynomial clock per fixed source, using its monotone majorant for inputs of at most $v^2$ bits and fixed polynomial simulation overhead. The choice of queries never inspects that description. The complementary invariance decision transfers too.

The probability $p$ in (6) conditions on the ordered prefix. Over **all** $v!$ path orders the accepting fraction is $`p/(v(v-1))`$. The fraction changed by swapping names 1 and 2 is $`2p/(v(v-1))`$, because both orientations count and no other starting positions can lead to acceptance.

## Reproduction and coverage

Run `python3 -B checks.py`. [The controls](checks.py) check suffix boundaries through size 15, strict increase and the rational certificate through size 64, invalid graphs and gaps. Every suffix, swapped mate and orbit-local Boolean assignment was tested at $u=2,3$. The worst relative errors there were $1/15$ and $3/35$. In the size-two single-flip example $p=7/120$ while only 14 of the 5,040 unconditioned orders change.

The finite test supplies the following **upper bounds** from (8), rounded up to four decimal places. The last column concerns one balanced cut on the orbit of all orderings of a directed path. The table is one when the first label is less than the second on that orbit and zero elsewhere. The figures in that column are measured signed errors $`p/\Delta-1`$, rounded to four places.

| $u$ | bound for every table | balanced cut |
|---|---|---|
| 4 | 0.0709 | — |
| 5 | 0.3647 | +0.0648 |
| 6 | 0.4019 | +0.0720 |
| 7 | 0.1289 | — |

For a single entry, a pair directly compared and a pair never directly compared on that orbit, the measured signed errors at size five were $-0.0110$, $-0.0383$ and $-0.0027$. The analogous size-six errors were $-0.0001$, $-0.0514$ and $+0.0012$. Positive disagreements can be either overcounted or undercounted.

For the separate orbit of a graph with one loop and no other arcs, exhaustive Boolean tables at $u=8,9,10,11$ give the following worst relative errors. The finite test is disabled there. These numbers only compare the direct-power implementations on this orbit. The fixed permutations need not help every cut.

| $u$ | unmodified | with fixed permutations |
|---|---|---|
| 8 | 0.7784 | 0.3654 |
| 9 | 0.6951 | 0.2372 |
| 10 | 0.7094 | 0.2763 |
| 11 | 0.7788 | 0.2943 |

**Formal coverage.** From `lean/` run `lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-fidelity/Budget.lean` with pinned Lean 4.19.0. [Budget.lean](Budget.lean) checks `Fidelity.energy`, the per-orbit expansion in (7) scaled by orbit size squared, and `combine`, `residual` and `zero_iff` for the integer arithmetic behind (8). In those statements write $\Delta=D/H$ with $H=Nt$ and $D$ the full hits. Scale each batch loss in slots by a common positive denominator $K$. The last $L$ slots charge exactly $KL$ scaled units. All four reports use only `propext` and `Quot.sound`. The hypotheses on batch validity and total loss, operator estimates and resource analysis are hand deductions.
