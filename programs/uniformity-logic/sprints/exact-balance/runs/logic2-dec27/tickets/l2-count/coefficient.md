# How much does counting marked tuples recover?

COUNT · [Exact balance](../../../../SPRINT.md) · Hand proof, pending independent review

**Finding.** No fixed order of joint success statistics suffices as the sole input to a single rule for all sentences, even with totals over the **entire** graph class at every size. The pair of sentences below depends on the order. This leaves open algorithms that use the sentence or exploit its structure. I first predicted loss for externally chosen populations. The full-class test below strengthens the [earlier pair example](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/result.md#the-ordered-pair-comparison).

## Exact coefficient and costs

At positive size $n$ sum over all labelled simple undirected graphs on $[n]$ of maximum degree three. Fix the two-name sentence $`\theta(E,F)`$. In each graph $G$ let $`b_G`$ be the number of vertices for which the sentence holds with exactly that vertex marked. Reject zero and odd sizes for decision. Write $`(a)_j`$ for a falling factorial, including $`(a)_0=1`$. Then

```math
\begin{aligned}
P_n(z)&=\sum_G z^{b_G}=\sum_{j=0}^n \frac{M_j}{j!}(z-1)^j,
& M_j &= \sum_G (b_G)_j,\\[0pt]
[z^h]P_n(z)&=\sum_{j=h}^n(-1)^{j-h}\binom jh \frac{M_j}{j!},
& h&=n/2\quad(n\ \text{even}).
\end{aligned}
```

This is the binomial theorem applied separately to every graph. The coefficient counts balanced labelled graphs exactly. Its positivity suffices even if some graphs have automorphisms. A specified set of $a$ successes and $`j-a`$ failures at distinct labels has total

```math
\frac{1}{(n)_j}\sum_G (b_G)_a(n-b_G)_{j-a}.
```

Indeed permutations act transitively on ordered distinct tuples. The numerator uses only moments through order $j$ because the summand has degree at most $j$. Repeats require consistency followed by deduplication. Adaptive queries to at most $j$ labels of the success vector of a uniform graph give no more distributional information, since each transcript fixes such an event.

**Arithmetic.** The graph count is at most $`2^{\binom n2}`$. Each moment and each evaluation at an integer from zero through $n$ is bounded by this times $`n^n`$ for positive $n$. Exact divisions by $`j!`$, Pascal's triangle and the sums above use $`O(n^2)`$ integer operations on $`O(n^2)`$ bits. Alternatively interpolate from those $`n+1`$ evaluations. The Lagrange numerator for node $i$ is the product of $`z-j`$ over all other nodes $j$. Its coefficient norm in absolute sum is at most $`(n+1)!`$. The denominator is $`(-1)^{n-i}i!(n-i)!`$. Clearing with $`n!`$ gives $`O(n^3)`$ elementary integer operations on $`O(n^2)`$ bits by sequential multiplication by linear factors. Schoolbook arithmetic suffices. These budgets begin **after** the joint counts or evaluations arrive.

**Formula cost.** Use counting quantifiers in the counting reduction only. Impose symmetry, no loops and no vertex with at least four neighbours. For $`M_j`$ use $j$ fresh singleton predicates, disallow their pairwise intersections, and conjoin $j$ copies of $`\theta`$ with the appropriate predicate substituted. There is only one adjacency table and each valid assignment of the predicates gives one ordered tuple. This takes $`O((1+j|\theta|+j^2)\log(j+2))`$ bits with indexed names. For fixed $j$ this fits [Kuželka, v3, Theorem 4](https://arxiv.org/pdf/2007.05619v3#page=17) ([JAIR 2021](https://doi.org/10.1613/jair.1.12320)). The first unpriced operation is evaluating these shared-graph constraints for **growing** $j$, even if it is only necessary to use orders from $h$ upward. For example, distinct singleton colours already require $j$ different realized unary profiles on a model. [Tóth and Kuželka, v2, Theorem 1](https://arxiv.org/pdf/2404.12905v2#page=4) put the cell count in the exponent and count arithmetic operations. [Sun et al., v1, Theorem 2](https://arxiv.org/pdf/2605.03391v1#page=20) also have normal-form parameters in the exponent. These bounds give no fixed degree here. This does not prove an inherent time cost.

There is a constant-size alternative formula. Guess a unary predicate $U$ and require

```math
\forall r\ (U(r)\leftrightarrow\theta[F(t)\mapsto t=r]).
```

Use a fresh $r$ free of capture in the substitution. Give true $U$ weight $z$ and all other literals weight one. This computes $`P_n(z)`$ with one unique expansion per graph. Interpolation of predicate cardinalities is standard, see [Kuželka, `3](https://arxiv.org/pdf/2007.05619v3#page=8). The formula can now use **three** names. Even triangles obstruct a direct unmarked two-name definition on each graph by the [prism control](https://github.com/amcnamara/research-complexity/blob/cfb276cfacc3a7dd84b8a1682f27081df890e7f5/programs/uniformity-logic/sprints/exact-balance/CONTROL.md). This leaves room for summing by a different representation.

## A full-class counterexample at every truncation

For each integer $`k\ge0`$ there are two ordinary two-variable sentences agreeing on all the specified joint totals through $k$ at **every** size. They disagree on balanced existence. Put

```math
d=k+1,\qquad n=8d+6,\qquad h=4d+3,\qquad L=7d+5,\qquad s=5d+4 .
```

For each word $`w\in\{0,1\}^d`$ start with the path $`p_0,\ldots,p_L`$. Add one leaf at $`p_{s+2j+w_j}`$ for each $`0\le j\lt d`$. The last possible attachment is $`L-2`$. This is a simple subcubic tree. Its only diameter pair consists of the two path ends. A tooth is strictly closer to either end than the diameter and two teeth are at distance at most $`2d+1`$. The teeth lie entirely in the second half, so the path orientation is forced. The trees are rigid and pairwise nonisomorphic.

**Pointed isolation using two names.** Take a root $`p_i`$ with $`0\le i\lt s`$ and $`2i\ne L`$. There are at least $`s-1=h+d`$ such choices. In this rooted tree every vertex has its own unary definition.

* Exact distance from the mark uses the difference of successive bounded reachability tests, alternating names and starting from $F$. At a specified distance, define outward height by testing for walks through successive increasing distance layers and subtracting the next longer test. These are unary formulas with two reusable names. Use a separate fixed formula for each length.
* The mark is unique. At distance $a\gt0$, every internal path vertex has positive outward height, either $`i-a`$ or $`L-i-a`$. The two numbers differ. Teeth and unmarked endpoints have height zero. Thus each internal path vertex is distinguished by distance and height.
* Each remaining leaf is distinguished by its named parent and its own layer and height. No parent has two such leaves since attachments avoid both penultimate vertices. Nest the parent's unary definition inside the adjacency test, shadowing the other name only inside that definition.

For this pointed tree require that every defining formula holds of exactly one vertex, that they are pairwise disjoint, cover the domain and give the prescribed edge and nonedge for every pair. Existence and uniqueness use ordinary quantification with equality. In each binary check the two unary subformulas can shadow names internally without capturing the outside occurrence in the other conjunct. Hence the test accepts exactly the labelled copies of this pointed tree, even among graphs of other sizes.

Let $`\theta_0`$ be the disjunction for even-weight words and $`\theta_1`$ for odd-weight words. For a word of weight $a$ include exactly the first $`h+a`$ admissible roots in increasing index order. This finite construction can use $`2^d\mathrm{poly}(d)`$ symbols after expanding the tests (bounded walks use one recursive occurrence per step). Each sentence is fixed once $k$ is fixed. Each word contributes $`n!`$ labelled trees, all with $`h+a`$ successes on its side and zero on the other. All other graphs give zero successes on both sides. Subtracting the two full-class polynomials cancels the constant terms by parity and gives

```math
P_{n,0}(z)-P_{n,1}(z)=n!\,z^h(1-z)^d .
```

The polynomials agree at every other size. At this size the first $k$ derivatives and the values agree at one, yet only the even side has a balanced graph, from the all-zero word. This is a failure of **sentence-independent recovery from the statistics alone**. The syntax itself can reveal the exceptional size. No single pair is claimed to defeat all orders.

## External populations with a common sentence

The [six-vertex parity blocks](https://github.com/amcnamara/research-complexity/blob/cfb276cfacc3a7dd84b8a1682f27081df890e7f5/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#matching-many-moments-on-actual-graph-families) already suffice without relabelling closure. Here is a test of the initial prediction using the same fixed isolate sentence at every order. Choose $N$ large for fixed $d$. At size $2N$ use exactly $`N+i`$ isolates and one rigid connected tree of size $`N-i`$, for $`0\le i\le d`$. Choose

```math
\binom di\frac{(N+i)!}{N!}
```

different tree types at index $i$. This is polynomial in $N$ for fixed $d$. Exponentially many are available by using $`\lfloor(N-i-6)/8\rfloor`$ teeth as above and lengthening the bare end by at most seven vertices to fit, preserving orientation for large $N$. Include every labelling, putting even and odd indices in separate populations. Each type has $`(2N)!/(N+i)!`$ labellings. The difference is $`((2N)!/N!)z^N(1-z)^d`$, again with middle support only on one side. Here the populations are externally restricted. Over all graphs the isolate question itself is easy at these sizes by taking a path on the remaining $N$ vertices.

## Checks

Run `python3 -B combs.py` here. For $`1\le d\le8`$ it checked the distinguishing features on 19,800 rooted trees, orientation, all sign patterns by their numbers of successes and failures, the first differing moment, inversion and exact interpolation. This is a feature and arithmetic check. The syntactic construction, the infinite families and general costs are hand proofs. The binomial identity and fixed-order counting are prior tools. Priority for the full-class construction remains open.
