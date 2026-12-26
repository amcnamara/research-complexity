# How much can a single short orbit pair require?

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** The general polynomial bound remains open. The logarithmic question reduces exactly to graphs agreeing away from one vertex, on a fixed background at each size. Even **moving one edge** at equal counts captures the ordinary circuit size of recognizing every copy of one fixed template against all other graphs. Two native cases have unconditional polynomial bounds throughout the logarithmic range. The general upper bound here is quasipolynomial.

## Model and answers

Let $A$ be one native yes graph and $B$ one native no graph on $v$ vertices. Use $`N=\binom v2`$ edge bits, threshold $`k=\lceil v/2\rceil`$, edge counts $Y,Z$ and $`0\le d=Z-Y\le C\log_2 N`$. Write $`P(A,B)`$ for the least number of binary AND and OR gates accepting **every** relabelling of $A$ and rejecting **every** relabelling of $B$. The same circuit must work for both full orbits. Each gate is charged once. Constants, input wires and fan-out are free. Depth, sharing, advice and redesign for each pair are unrestricted. The output elsewhere can be arbitrary. In particular there is no global invariance requirement. Ordinary circuits also allow NOT.

| Hypothesis or restriction | Result |
|---|---|
| All native pairs at each fixed $C$ | Equivalent to all graph pairs with no copy of the first contained in the second at the same surplus range. The [first construction (1)–(2)](flag.md) uses just one physical edge per variable. |
| Only the [fixed backgrounds (15)–(17)](star.md) at exactly $`\lfloor\log_2 N\rfloor`$ surplus | A polynomial bound here already implies the preceding bound with exponent allowed to depend on $C$. All variable wires are incident to one vertex. Both native parities work. Even orders suffice for this implication. |
| A bound at zero surplus, even for the [single moves in (18)](star.md#the-equal-weight-case-already-contains-one-test-against-all-alternatives) | Equivalent to one ordinary polynomial-size circuit per fixed graph recognizing its orbit **against all alternatives**, with a common exponent. Also equivalent to the native assertion at each fixed constant surplus. |
| Either native graph regular | A polynomial for every fixed $C$ by [the cut and odd cycle tests (5)–(7)](cut.md). A fractional regular factor with nonbipartite support and small total excess in the complement of the no graph also suffices. |
| Either graph has at most $a$ vertices of each degree | A polynomial for fixed $a,C$ by [threshold counts, masks and a marked clique (8)–(11)](cells.md). This uses an ordinary coloured isomorphism upper bound. |
| All pairs, unconditionally | [The deletion recurrence (3)–(4)](lift.md) and ordinary quasipolynomial graph isomorphism give $`\exp((\log N)^{O(1)})`$. |
| Polynomial ordinary fixed-template recognition, but a superpolynomial sequence at fixed $C$ | [Equations (12)–(14)](cards.md) require arbitrarily many consecutive edits preserving superpolynomial price, with superlogarithmically many choices at each step in either prescribed direction. |

In the fixed-template equivalence the advice for a graph includes tests for incompatible next vertex images after each prefix. On copies, every query with an extendible prefix belongs to one of those promises. A final direct check handles arbitrary inputs. This explains why a polynomial number of pair tests can cover all alternatives, even though the number of isomorphism types can be enormous. There is no assertion about a common ordinary circuit for two variable graphs or about the time to obtain advice.

The first unresolved implication at zero is a common ordinary polynomial bound for fixed-template recognition. Even assuming it, the leaf tests in (3) still have $`\binom Nd`$ possible restriction sets. A single recognition circuit rejects every deletion card, but is evaluated at many different arguments. Equation (13) reduces the cost when few one-edge edits stay hard. A polynomial bound in the remaining regime, or a superpolynomial lower bound against arbitrary shared circuits, is missing. No argument here needs the [earlier dense Hall comparison](https://github.com/amcnamara/research-complexity/blob/b1b943bf712e94c099144711c2d410cb4e131ac4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-dense/result.md).

## Stress test for the two native bounds

Fix $`s\ge4`$ and $`1\le d\lt s`$. On $2s$ vertices take two disjoint $s$-cliques on the yes side. On the no side take a complete bipartite graph with parts of size $s$ and remove a matching of size $`s-d`$. On both sides add one vertex with no neighbours in the core and then a universal vertex. The order is $`2s+2`$, the threshold is $`s+1`$ and the common additions leave surplus $`s^2-(s-d)-s(s-1)=d`$. Each yes witness consists of one full clique and the universal vertex. The no side has clique number at most three. One may take $`d=\lfloor C\log_2 N\rfloor`$ for any fixed positive $C$ and all sufficiently large $s$.

Both complements have an isolate, excluding every positive regular factor. When (8) starts with one colour, the core stays a single class. Its degrees including the universal neighbour are $s$ on the first side, and $s$ or $`s+1`$ on the second. The only threshold splitting the core has unequal counts. After separating the two exterior vertices the only internal split still has unequal counts, and all exterior incidences agree. The sole masked cell is the whole core. For every yes witness the number in (9) is $`\binom{2s}s\ge4^s/(2s+1)`$, by the largest binomial term. Yet a positive test for a four-clique costs $`O(v^4)`$ and separates. The obstruction concerns those particular sufficient conditions and the unindividualized enumeration.

## Consequences for pure alternating lists

Use the [single-orbit model](https://github.com/amcnamara/research-complexity/blob/b0f4a96bd128d4c4accb87a4407a72fd1883d6af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/levels.md) with unrestricted positive tests. A list has $K$ yes-to-no links and $`K-1`$ intermediate no-to-yes links. Each position uses the uniform law on one full orbit, shared by its incident links. A weak link at price $S$ has mean drop strictly below $`\delta`$ for every test at that price, $`0\lt\delta\le1`$. An exact separator has drop one.

At $`S\ge 2N^2`$ the edge weights along a weak list are nondecreasing. A unary threshold separates any decrease. Hence for $`C\gt0`$ fewer than $`N/(C\log_2 N)`$ forward links can have growth greater than $`C\log_2 N`$. In fact this count times $`1+\lfloor C\log_2 N\rfloor`$ is at most $N$. At prices covering (5) and (10) for fixed $C,a$, every remaining weak forward link must avoid both easy classes in the table.

* A general positive answer with price $`N^{p(C)}`$ would give $`K\lt N/(C\log_2 N)`$ at that price enlarged to cover the thresholds. For each fixed $`\eta\gt0`$, choosing $`C\gt1/\eta`$ would give **some** polynomial price excluding $`K\ge\eta N/\log_2 N`$ for all sufficiently large orders. The price could depend on $`\eta`$.
* A common exponent for every fixed $C$ would give $`K=o(N/\log N)`$ at **one** polynomial price. The order dilation in (17) does not supply this quantifier.
* A hard pair at **positive** surplus cannot itself supply the return link, since the threshold distinguishes that reversal. Edits in (14) need not provide compatible middle orbits.

There is an exception at **equal** counts. For such a pair a separator in either direction converts to one in the other at cost at most twice its size plus $`O(N^3)`$ by complementing the answer on the common slice. Thus failure of polynomial fixed-template recognition would already give pure lists of arbitrary length along a subsequence. Indeed by (18) choose equal-weight native pairs with $`P(A,B)\gt N^{p}`$ for exponents tending to infinity on increasing orders. Both directions then resist every fixed polynomial exact price along this sequence. By [the amplification bound (1)](https://github.com/amcnamara/research-complexity/blob/b0f4a96bd128d4c4accb87a4407a72fd1883d6af/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/support.md#from-one-bad-pair-to-a-cut-of-the-relation), a directed drop at least inverse polynomial at polynomial price would give an exact polynomial-price separator. Therefore alternating the very same two laws works eventually on that sequence for each fixed polynomial price and inverse polynomial margin. Conversely, pure lists with $`K\gt N`$ at every such price on a sequence force failure of that ordinary bound, since at least one forward link must have equal counts. These are subsequence implications only.

This changes no K3 or native NOT budget. The comparison concerns separate tests on two orbits. A shared test on whole score levels or mixed laws would require another argument.

## Attribution and verification

The price comparisons use the [Berkowitz slice observation, Karakostas et al., pp. 5–6](https://pages.cs.wisc.edu/~dieter/Papers/r-monotone.pdf#page=5), [Babai's theorem](https://doi.org/10.1145/2897518.2897542) and [Corollary 1.1.4](https://arxiv.org/pdf/1512.03547#page=5). Compare [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) for a full band, [Booth and Colbourn, section 2.2](https://cs.uwaterloo.ca/research/tr/1977/CS-77-04.pdf#page=5) for vertex identification, and [isomorphic priors, pp. 11–12](https://arxiv.org/pdf/2609.37979v1#page=12) for template promises. The linked proofs identify further ingredients including the earlier positive labels and modular counts. The pair-specific recurrence, cut, marked-clique test, branching bound and reductions here are proposed deductions. Independent review and priority remain open.

The shared program and historical searches and academic graph are partial. The local comparison used the November 10 computer science snapshot, citing years from 2020, July Crossref links and arXiv metadata through December 25, 2026. Semantic coverage and citation joins were incomplete, including a memory limit during a literature query. The linked versions control the statements used here. Missing hits give no priority evidence.

From this ticket directory, with the repository's adjacent mathlib checkout, replay the checks with

```sh
set -e
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
for file in "$ticket"/*.py; do python3 -B "$file"; done
(cd "$root/../math" && for file in "$ticket"/*.lean; do
  ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$file"
done)
node "$root/graph/github_math.cjs" "$ticket"/*.md
```

All six finite replays and 15 Lean 4.19.0 declarations passed. Printed axioms were contained in `propext`, `Classical.choice` and `Quot.sound`. Each note describes its specific coverage. The complete circuit constructions, asymptotic comparisons, external theorems and list conclusions are hand arguments.
