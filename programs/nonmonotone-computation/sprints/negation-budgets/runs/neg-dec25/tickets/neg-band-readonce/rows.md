# Unequal conjunctions at depth three

Consider the assigned AND of disjoint ORs of conjunctions of positive literals. The following statements apply also to its dual. After simplifying constants we work in the dual orientation

```math
G=\bigvee_i R_i,\qquad
R_i=\bigwedge_{j=1}^{b_i} C_{ij},\qquad
C_{ij}=\bigvee_{k=1}^{r_{ij}}x_{ijk}. \qquad (4)
```

All row and clause lengths are positive integers. For the lower bounds all ports are distinct. There may be additional data bits. Throughout $n$ counts all independent bits, and $s$ the whole one-NOT source. The application to the original orientation exchanges AND and OR, zero and one, and the roles of the two frozen branches. In particular it uses $`B^*,A^*`$ where $`K^*(x)=\neg K(\neg x)`$ is implemented by exchanging gates and constants. This also dualizes the two implications in [the composition rule](compose.md) after exchanging insertion and deletion slots.

## The criterion

Use base-two logarithms. Define

```math
\ell_{ij}=\log_2 r_{ij},\qquad W_i=\sum_j\ell_{ij},\qquad
L(d)=\sum_i\log_2\max\{1,W_i/d\},\qquad
\tau=\max_{d\in\mathbb Z_{\ge1}}\min\{d,L(d)\}. \qquad (5)
```

Each $W_i$ is the logarithm of the number of minimal ways to fill that row. A one-port clause contributes zero even if it is one of many such clauses. With all widths two, (5) is exactly [SIGN's row-length parameter](https://github.com/amcnamara/research-complexity/blob/c113d262ec3b2848ba59da2e69b7088e9d5d231a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/mixed.md). Here widths can vary even inside one row.

**Upper bound.** One fixed positive circuit on the raw inputs and modified branch evaluations satisfies (2), with both slot counts and the number of combining gates bounded by $`n^{O(1)}2^{O(\tau)}`$ for $`n\ge2`$. Thus every compatible source has an exact positive DAG of size $`(s+1)n^{O(1)}2^{O(\tau)}`$. The circuit works with repeated labels as well if the formula leaf count replaces $n$ in this upper bound.

**Common-query converse.** In a common construction the wiring, or its distribution, may depend on $G$ but is fixed for every admissible branch pair. It receives raw inputs and may send arbitrary words computed positively from these and earlier answers to sites returning both frozen branches. Even with free positive processing and unrestricted sharing, a per-draw cap $Q$ and pointwise error $`\epsilon\lt1/2`$ require

```math
Q\ge(1-2\epsilon)2^{\tau/2-1}
\quad\text{if }\tau\ge 2\max_{ij}\ell_{ij}\text{ and }\tau\gt0 . \qquad (6)
```

Thus a polynomial common construction exists **exactly** for $`\tau=O(\log(n+2))`$ at any fixed advantage. This also characterizes existence of polynomial-size circuits of type (2), whose formal reply guarantees could have made them more restrictive. Since $`\sum W_i\le n`$, we have $`L(d)\le n/(\exp(1)d\ln 2)`$ by $`\ln r\le r/\exp(1)`$. Hence $`\tau=O(\sqrt n)`$. The square example with two ports already gives the matching worst exponent by SIGN. The lower bound does not apply to a different circuit designed by inspecting each pair.

## Constructing a composable piece

Call $j$ a hole in row $i$ when $`C_{ij}(x)=0`$. Choose row budgets $`\delta_i\ge0`$. Let $`\mathcal T_i`$ contain the sets of columns including every one-port column and of total weight at most $`\delta_i`$. For $T$ in that list, let $`U_{i,T,\sigma}`$ insert one named port per member, with every possible choice $`\sigma`$ represented. On the formal insertion replies of (2) compute

```math
H_i=\bigvee_{T\in\mathcal T_i}\left(
\bigwedge_{j\notin T} C_{ij}(x)
\ \land\space
\bigwedge_\sigma a_{U_{i,T,\sigma}}\right).
```

Under the first hypothesis of (2), $H_i$ passes whenever the sum of hole weights is at most $`\delta_i`$. Use the holes together with the singleton columns. Every forced word makes that row full. Under the second hypothesis $H_i$ fails on a full row, since every $T$ permits choosing present ports and that reply must vanish.

A pattern $w$ skips some rows $`I(w)`$ and names one column in each remaining row. Let $`D_w`$ contain every port of each named column. A list of patterns must cover all low words, meaning that one pattern names only holes and skips only rows with hole weight at most their budget. Return

```math
a_\varnothing\ \lor\space
\bigvee_w\left(b_{D_w}\land\bigwedge_{i\in I(w)} H_i\right). \qquad (7)
```

For the first hypothesis in (2), a high word passes the empty insertion. A low word uses its covering pattern, whose deletion fixes it. For the second hypothesis the empty insertion fails. Each deletion either makes the guard low, killing its reply, or leaves a full row. A surviving full row must have been skipped, killing the corresponding $H_i$. This proof uses no assertion about the meanings of the formal replies beyond (2).

Let $`d_0=\lfloor\tau\rfloor+1`$. Then $`L(d_0)\le\tau`$. If $`W_i\le2d_0`$, set $`\delta_i=W_i`$, take only the entire row as $T$ and always skip the row. This costs at most $`2^{2d_0}`$ insertion slots for it. Otherwise put

```math
r=W_i/d_0\gt 2,\qquad \delta_i=d_0^2/W_i=d_0/r.
```

In a random pattern skip this row with probability one half. Otherwise choose one column proportionally to its weight. Zero weights need never be sampled. In either case of small or large hole weight, the probability of a good choice is at least $`1/(2r^2)`$. Use independent choices. The sum of the logarithms of the reciprocal lower bounds is at most $`3L(d_0)\le3\tau`$. Taking $`\lceil(n+1)2^{3\tau}\rceil`$ independent patterns and applying a union bound over all words shows that a single deterministic list suffices. For a repeated-label formula it suffices to count assignments on the labeled variables, even if extra unrelated data bits are available.

There are at most $`\lfloor W_i\rfloor`$ positive-weight columns in a long row. For $`u=\lfloor\delta_i\rfloor`$ the number of insertion slots is bounded by

```math
2^{\delta_i}\sum_{j=0}^u\binom{\lfloor W_i\rfloor}j.
```

For $`u=0`$ just the singleton positions are forced. Otherwise the logarithm is at most $`\delta_i+u\log_2(\exp(1)W_i/u)`$. This follows by weighting the binomial sum by powers of $`u/\lfloor W_i\rfloor`$. The second term increases with $u$ up to $W_i$, so the bound is at most $`(d_0/r)(1+\log_2(\exp(1)r^2))=O(d_0)`$. This proves the insertion bound independent of the largest clause width.

For explicit accounting let $p$ count all insertion slots including the identity and $q$ all patterns. Each $T$ requires at least one insertion slot. The raw clauses, outside conjunctions, insertion tests, row disjunctions, skipped-row conjunctions and outer gates cost $`O(n(p+q+1))`$ binary gates altogether, calculating each $H_i$ once. A root use additionally costs at most $`(p+q)(s-1)`$ for the frozen copies. In a larger tree use [equation (3)](compose.md#charge).

## The lower test with unequal choices

Take an optimizing $d$ in (5) and suppose the hypothesis of (6). Use exactly the rows with $`W_i\gt d`$. Leave all other bits empty. In each used row pick a uniform independent port in every clause to obtain $Y$. To get $X$ arrange the positive-weight columns of that row as consecutive arcs of lengths $`\ell_{ij}`$ on a circle of circumference $W_i$. Choose a uniform starting point and erase each column meeting a window of length $`\tau/2`$ in positive length. Sample the windows independently across rows, independently of all ports. This gives a finite law on inputs even though the description uses a circle.

The erased weight per row is at least $`\tau/2`$. Each individual column is erased with probability at most

```math
\frac{\ell_{ij}+\tau/2}{W_i}\le\frac{\tau}{W_i}\le\frac d{W_i}.
```

Thus $`X\subseteq Y`$, $X$ low, $Y$ high. As in [SIGN's ordered comparison](https://github.com/amcnamara/research-complexity/blob/77c773cf3b3473c8a9b6161e58d933cd1cc54521/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/calls.md#the-first-drop), use targets $`h_X(w)=[X\subseteq w]`$ and $`g_Y(w)=[w\not\subseteq Y]`$. For either target $f$ the positive branches are $`G\land f,G\lor f`$, giving legal linear-size sources. For each incident pair use the same random seed for both experiments. With probability at least $`1-2\epsilon`$ some reply must drop. At the first such site the two input words are ordered since all intervening computations are positive.

* A drop on the first branch requires the lower query to be high and contained in $Y$. Fix the seed and condition on $X$. The lower query is then fixed, even for adaptive sites. Choose any of its full rows by a fixed rule. Only used rows can fit. All erased port choices in that row remain conditionally independent and uniform. Guessing even one present port in each erased column succeeds with probability at most $`2^{-\tau/2}`$.
* A drop on the second branch requires the upper query to be low and contain $X$. Given $Y$ and the seed choose one empty column of that query in each used row. Each must have been erased. The conditional probability is at most $`\prod_{W_i\gt d}d/W_i=2^{-L(d)}\le2^{-\tau}`$.

Averaging and summing over sites proves (6). When its numerical hypothesis fails we already have $`\tau\le 2\log_2 n`$ or zero. For the dual direction one can either complement and exchange the two runs, or dualize every gate of a common simulator with its branch answers swapped. Each queried word becomes the complement of the old word at complemented inputs and previous replies. This transformation keeps every site positive and preserves the pointwise guarantee.
