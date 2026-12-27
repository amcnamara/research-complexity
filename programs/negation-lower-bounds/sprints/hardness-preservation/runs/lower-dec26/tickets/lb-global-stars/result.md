# How the top OR changes the one-score comparison

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** The unrestricted polynomial question remains open. A term covering sufficiently many lower labellings forces one common upper labelling for all its tests. With polynomially many tests, the number of terms must grow at least as a fixed positive power of the order. For terms covering whole level sets of additive statistics on components, the lower bound on the number of level sets is superpolynomial. There is a specific obstacle to extracting such level sets from general terms.

## Model and outcome

Use [the assigned pair (39)](https://github.com/amcnamara/research-complexity/blob/93172083582ec39e036140112832a2e16ed3f341/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-adjacent/result.md#one-auxiliary-pair-at-each-scale). For fixed integer $`h\ge1`$ and integral scale $`z\ge1`$, put $`M=2^{hz}`$ and $`n=6M+3z+3`$. Let $`P_i`$ denote the path of order $i$, and let $`\mathcal A,\mathcal B`$ denote all labelled copies of the two graphs

```math
\begin{aligned}
 A&=(M+z-1)P_1\sqcup(M+z+2)P_2\sqcup M P_3,\\[0pt]
 B&=M P_1\sqcup M P_2\sqcup(M+z+1)P_3.
\end{aligned}
```

The edge counts are $`3M+z+2`$ and $`3M+2z+2`$. The maximum matching sizes are $`2M+z+2`$ and $`2M+z+1`$, by counting the components containing an edge. In particular there is no containment from lower to upper.

One test gets one real score per vertex, nondecreasing in its set of neighbours. Its Boolean output is any coordinatewise nondecreasing function of the scores. Grant both stages free. Permit different scores by vertex and test, nonuniform redesign and arbitrary reuse, with no symmetry assumption. Count $S$ distinct tests and $T$ terms, each an AND of tests. Their OR must accept all of $`\mathcal A`$ and reject all of $`\mathcal B`$. After removing repetitions within terms, the total number of test occurrences is at most $TS$. We distinguish this auxiliary count from $S$.

For a term with lower acceptance family $F$, a single $`y\in\mathcal B`$ defeats the term's soundness if each test sees on $y$ a vector dominating its vector on **some** $`x\in F`$. The witnesses $x$ may differ by test. The [supervisor's four-label argument](https://github.com/amcnamara/research-complexity/blob/f374eeadae46c348d9cc71cbed17e65760d3cdf1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-232217-alignment.md#four-labels) supplied the exchange and the bound for a single conjunction. The new tests of the common-family requirement give the following results.

| Lower acceptance of one term | Consequence for a separator |
|---|---|
| Arbitrary family of density at least $`1/D`$, where $`D=(1+1/4608)^{z-1}`$ | [Consecutive shadows (1)–(4)](shadow.md) force $`S\ge 3\exp(\lfloor M/2\rfloor/80)/(4D)`$ for $`z\ge2`$. Polynomially many tests therefore require $`T\gt D=n^{\Omega_h(1)}`$ eventually. |
| All lower copies satisfying any feasible $`o(M)`$ fixed required edges | [Freezing the touched components](shadow.md#fixed-requirements-and-the-quantifiers) leaves exponentially many tests necessary, even if the lower density is much smaller. |
| An entire count vector for arbitrarily coloured labelled components | With at most $`\exp(n^{9/10})`$ tests, [independent exchanges and matching increments (5)–(10)](signatures.md) require more than $`n^{\Omega((\log n)^{1/3})}`$ such fibres to cover the lower orbit. |
| An entire level set of a sum of arbitrary component weights in any abelian group | With at most $`\exp(n^{1/4})`$ tests, [short sums (11)–(15)](sums.md) require $`n^{\Omega_h(\log n)}`$ such fibres to cover the lower orbit. The group and weights may vary between fibres. |

In the last two rows a fibre used in the cover must be wholly accepted by **one** term. A term may account for multiple fibres. The bounds count fibres in that cover, with no direct charge for an absent term or a shared test. In particular, they exclude polynomially many terms with a polynomial list of these fibres per term covering the lower orbit. The last row includes exact equality of real scores summed over components and equality modulo any integer.

The first argument lifts $F$ to the families obtained after adding ordinary edges from isolates to single-edge components. The product of the successive density ratios is at most $`1/\Pr(F)`$. A small ratio gives near invariance under both consecutive automorphism groups. Together they implement the exchange of the six positions used for a switch with six positions in another trial. The argument needs a ratio close to one. At density $`n^{-C}`$ all it forces is a ratio at most $`n^{C/(z-1)}`$, tending to $`2^{hC}`$. This is the first quantitative loss for arbitrary families.

For exact sums the stronger argument uses many independent lists of possible edge additions. A dense level set forces typical short sums on one list to have many representations. The intersection and union of their index sets give corrections in the two required directions. The difference of two edge weights relative to their isolates is a signed sum of four promotion increments. Separate lists pay for all 24 assignments of the four labels before testing the actual order. This is how one can change the lower witness while keeping both the upper labelling and the additive total fixed.

## Random and adversarial subfamilies

For a labelled $B$, fix two distinct triples and choose one leaf of each. Reverse the [six-position exchange](shadow.md#one-labelling-for-the-entire-conjunction) by pairing the leaves, retaining both other arms. Choose any $`z-1`$ remaining triples and shorten each to an edge and an isolate. There are exactly

```math
 L=2^{z-1}\binom{M+z-1}{z-1} \qquad (16)
```

distinct lower outcomes for this trial. Different choices change an edge on at least one disjoint triple. There are fewer than $`n! n^2`$ such lists, using ordered choices of the two leaves. The lists do not depend on any scores.

If a family meets every list, the one-conjunction argument applies to it. For a uniform upper labelling and a fixed test, use $`\lfloor M/2\rfloor`$ disjoint trials with prescribed positions. Each has success probability at least $`1/12`$ conditional on the earlier exposures, by the four-label lemma. On any success the list supplies a lower witness inside the family. Thus for fewer than $`(12/11)^{\lfloor M/2\rfloor}`$ tests a common upper labelling exists. This holds for **every** choice of those tests after the family is known.

For independent inclusion of each lower graph with probability $p$, the chance of missing any list is at most $`n!n^2\exp(-pL)`$. This tends to zero for **every** fixed inverse polynomial $p$, since $`L=n^{\Omega_h(\log n)}`$. In contrast even one required edge can cause many empty lists, while leaving the frozen-complement argument applicable.

There is also a necessary condition without whole fibres. For a sound term with polynomially many tests, on all but $`\exp(-\Omega(n))`$ of upper copies, at least a $`1/48`$ fraction of choices of the two ordered leaves from distinct triples must have **empty** intersection between their list and the term's lower family. To see this, in a uniform physical labelling use a random ordered arrangement and independent orientations of the triples, taking $`m=\lfloor M/2\rfloor`$ disjoint consecutive pairs for trials. By (4) and the union bound, except with probability at most $`S\exp(-m/80)`$, every test succeeds on more than $`m/24`$ trials. At least one test rejects this upper labelling, so each of its successful trials must miss the family. If an upper graph had less than $`1/48`$ missing fraction, the conditional expected number of misses would be less than $`m/48`$ and the chance of more than $`m/24`$ would be below one half. Hence the fraction of such graphs is at most $`2S\exp(-m/80)`$. The same argument applies after freezing a compatible pattern of entire components and restricting both families to that pattern, with $m$ adjusted to the available triples. This last use requires linearly many residual triples and enough for the $`z-1`$ shortenings.

There is no general rule extracting a large whole additive fibre from a term. The [integer-span argument](sums.md#why-one-cannot-take-a-fibre-for-granted) gives a fair two-colouring with both parts dense and neither containing a whole fibre of size $`n^6`$ or larger. The same colouring can have both parts meet every list in (16), by the two probability bounds. Each part on the lower orbit is selectable by a single test. One could split every term of an arbitrary separator by these two tests, doubling the terms and adding at most two distinct tests. Thus the extraction can fail even in a representation of a separator obtained at negligible extra cost. This example itself still admits common upper witnesses for each part. It demonstrates a failure of the extraction, without providing a separator.

## An exact criterion with no free decision function left to choose

At every vertex order all possible neighbourhoods of size at most two by a strict total order extending inclusion. Write $R$ for one choice of all these orders, and $`x\preceq_R y`$ for weak comparison at every vertex. Define

```math
\begin{aligned}
 U_R(F)&=\{y\in\mathcal B:\ \text{there is no }x\in F\text{ with }x\preceq_R y\},\\[0pt]
 \beta(F)&=\min_{\varnothing\ne Q\subseteq\mathcal B}\ \max_R
 \frac{|U_R(F)\cap Q|}{|Q|},\\[0pt]
 \Phi&=\max_{\varnothing\ne F\subseteq\mathcal A}
 \frac{|F|}{|\mathcal A|}\,\beta(F).
\end{aligned}\qquad (17)
```

Tie-breaking a score by a linear extension can only remove comparisons. Thus a test accepting $F$ rejects a subset of some $`U_R(F)`$. Conversely rank the small neighbourhoods in the given order, send all larger sets to a common larger score, and use the upward closure of the vectors of $F$. This realizes exactly $`U_R(F)`$ as the rejected upper family. For any one $y$ one can put all subsets of its neighbourhood first at each vertex. This rejects $y$ by noncontainment. In particular $`\beta(F)\gt0`$.

Let $P$ be the minimum total test occurrences, charging reuse once per containing term for this comparison only. Then

```math
 \frac1\Phi\le P\le
 \frac{(2+\log|\mathcal A|)(2+\log|\mathcal B|)}{\Phi}.
 \qquad (18)
```

Indeed, if a term contains $w$ tests and accepts the nonempty lower family $F$, their rejection sets cover every $Q$. One of the tests covers at least a $`1/w`$ fraction. Hence $`\beta(F)\ge1/w`$, so $`|F|/|\mathcal A|\le w\Phi`$. Sum over terms.

For the other direction take a maximizing $F$. On the still uncovered upper copies apply (17) and the exact test just constructed. Each step removes at least a $`\beta(F)`$ fraction. At most $`(2+\log|\mathcal B|)/\beta(F)`$ tests suffice for one sound conjunction. With $`\alpha=|F|/|\mathcal A|`$, at most $`(2+\log|\mathcal A|)/\alpha`$ relabellings of this term suffice. Indeed a uniform permutation covers an expected fraction at least $`\alpha`$ of any remaining lower copies. This proves (18) by elementary greedy covering, in the setting of [Lovász's cover comparison](https://www.sciencedirect.com/science/article/pii/0012365X75900588).

Both logarithms are at most $`n\log n`$. Thus the requested polynomial regime is **equivalent** to $`\Phi\ge n^{-O(1)}`$ eventually at fixed $h$. The auxiliary occurrence count changes no polynomial quantifier since nonempty terms with polynomial total occurrences give polynomial $S,T$, and conversely $`P\le TS`$ for any representation without repetitions inside terms.

For a positive answer it would suffice to exhibit, at every large scale, **one** inverse-polynomial-density $F$ for which every nonempty $Q$ loses an inverse polynomial fraction to one order system. For a negative answer one needs, for every constant $C$, arbitrarily large scales with $`\Phi\lt n^{-C}`$. This allows $Q$ to depend on $F$. It requires one $Q$ before the choice of the order system. The random case, the limited density range of (1) and the whole-fibre bounds do not settle this extremum.

## Gate price and comparison

The permitted neighbourhood rankings themselves can be presented by polynomially many positive binary gates. For each vertex and each rank threshold OR the containment tests for the neighbourhoods of size at most two meeting that threshold. This is exact on the promise by inclusion monotonicity. It costs at most $`O(n^5)`$ gates per order system over all vertices and thresholds even without optimizing shared subexpressions. The upward closure at the decision stage can have a row for every member of $F$. Its unrestricted positive price remains unaccounted for. A bound on $S,T$ would only pay for combining actual test implementations once those implementations were priced. No new NOT exclusion for K3 or native HALF-CLIQUE follows.

[The matching comparison of Cavalar et al.](https://eccc.weizmann.ac.il/report/2025/102/download/#page=1) and [Rao, 3 September 2026, Corollary 2](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf#page=2) concern other input promises and count monotone gates. They do not supply the one-score bound with arbitrary postprocessing here. [Universal relation with a subset promise](https://arxiv.org/abs/1704.00633) asks for a differing coordinate with communication and error budgets. Here there need be no coordinate output and a different lower witness may serve each test. [Ferber, Jain and Zhao's rank estimate](https://doi.org/10.1017/S0963548321000377) is used in (8) with its proof reproduced in the special case. The stronger alphabet-free conclusion in (11) uses the separate short-sum proof. The exchange input belongs to the cited supervisor report. The common-family arguments and applications are proposed deductions. Priority and independent review are open.

The comparison on 26–27 December 2026 used published program records, local graph and semantic searches, the offline academic graph and public primary sources. Terms included monotone matching, vertex neighbourhood scores, set cover, spread approximation, universal relation, disjoint bases and inverse Littlewood–Offord bounds. Coverage included S2AG CS of 10 November 2026 with citing years from 2020 and abstracts from 2018, arXiv metadata through 25 December and July 2026 Crossref links to arXiv. Citation and reference queries used available preprint and journal identifiers. Older references, the spread paper's journal links and local semantic vectors were incomplete. These comparisons are separate from proof verification.

## Replay

Starting checkout `7075580f5b0da99916a57a19b63b9b9a5b790a8c`. The three notes specify the local checks. Eleven Lean declarations pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. Three Python files check finite instances. The asymptotic, probabilistic and full circuit arguments remain hand proofs. Replay from the repository root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-stars"
node graph/github_math.cjs "$ticket"/*.md
for file in "$ticket"/*.py
do
  python3 -B "$file"
done
(
  cd ../math
  for file in "$ticket"/*.lean
  do
    ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$file"
  done
)
```
