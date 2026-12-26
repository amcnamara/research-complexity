# Can a single orbit recognizer save the deletion cost?

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** The unrestricted implication remains **open**. There is a sharp obstruction for a broad way of sharing the tests even when **both** graphs are known. On one fixed pair at logarithmic surplus, any polynomial cover by the bounded-surplus comparisons in (10) must allow a **single** input deletion to remove essentially the whole surplus from a proposed word. A second bound nearly matches the full deletion cost for adaptive signed calls with common wiring. Structured pairs and almost all lower templates admit substantially cheaper positive circuits.

## Model and quantifiers

Let $A,B$ be simple graphs on $n$ vertices, $`N=\binom n2`$, $`|A|=t`$, $`|B|=t+d`$, $`d\ge0`$. No relabelling of $A$ is contained in $B$. Write $`P(A,B)`$ for the least number of binary AND and OR gates in one DAG accepting all copies of $A$ and rejecting all copies of $B$. Inputs, wires, fan-out and constants are free. Charge each gate once, with arbitrary depth, sharing and redesign for each ordered pair. There is no required behaviour off the two orbits. Ordinary circuits also allow NOT.

The [ordinary premise](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md#the-equal-weight-case-already-contains-one-test-against-all-alternatives) gives a single ordinary circuit for **each fixed template** testing membership in its orbit against **all** alternatives. Its polynomial degree is common to all orders and templates. It gives positive separation for every bounded $d$ by [slice simulation and the deletion recurrence](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/lift.md). At growing $d$ the same ordinary test can still face $`\binom Nd`$ different arguments.

Here are three equivalent **targets** for a lift.

1. For each fixed $`C\gt0`$, polynomial price for all pairs with $`d\le C\log_2 N`$, with one exponent per $C$.
2. Polynomial price at exactly $`d=\lfloor\log_2 N\rfloor`$, even just on the [fixed backgrounds outside a star](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md#normalizing-the-surplus).
3. For one constant $p$ and **every** surplus,

```math
P(A,B)\le (N+1)^p 2^{pd}. \qquad (24)
```

The cited projection gives the first equivalence. For 1 to 3 add isolates to both graphs to reach $`n'=n+2^{d+1}`$ vertices. A containment after padding would map all nonisolated vertices of $A$ to old vertices of $B$. The original isolates fit in the remaining old positions, a contradiction. Now $`N'=\binom{n'}2\ge 2^d`$. Apply 1 just at $`C=1`$ and set all new incident wires to zero. Each required labelling extends by fixing the new vertices, and $`N'+1=O((N+1)2^{2d})`$. Enlarging the exponent gives (24). Conversely (24) gives 1 with exponent at most $`p(1+C)`$. This allows the degree to grow with $C$. The padding in this equivalence leaves the original surplus to be dealt with inside the graphs.

## The fixed pair that forces large loss

A comparison site sees the raw word and its own earlier replies. It uses a positive map to propose a word on the same coordinates. The [precise cover condition (10)](loss.md#what-must-be-certified-at-a-comparison) asks, for each lower and upper labelling $x,y$, for some site with ordered histories whose proposals $u,v$ satisfy

```math
x\subseteq u,\qquad v\subseteq y,\qquad |v|\le |u|+c .
```

This allows the lift to add edges on one side and clear edges on the other. The site may depend on the pair of inputs. Only one trace per input is allowed. Let $b$ bound the number of proposed edges that can disappear on deleting one input edge with the earlier replies frozen. Fixed masks and compare-exchange networks without copying have $`b=1`$.

At $`d=\lfloor\log_2 N\rfloor`$ the following bounds apply to the number $q$ of sites, even with free proposal gates.

| Allowed comparisons | Consequence when $`s=d+1-b-c\gt0`$ |
|---|---|
| [Both moves, fully pair-dependent](loss.md#one-pair-with-many-partners-in-both-directions) | $`q\ge n^{\Omega(s)}`$ on one pair of maximum degree two |
| [Deletion alone](loss.md#a-stronger-exponent-when-only-deleting) | $`q\ge N^{(1-o(1))s}`$ on a connected graph against a clique with an isolate |

For the first pair take a cycle on one side and a path on the other. In disjoint four-vertex blocks join selected pairs of disjoint edges into paths. The upper has $`d+1`$ more joined blocks. Every choice of the prescribed number of joins is isomorphic on its own side. The upper is always a forest. Among close representatives there is one forward edge and the extra joins are uniformly spread even given either endpoint. Small loss forces at least one of two short lists, each computed from just its own trace, to predict at least $`\lceil s/2\rceil`$ of those extra joins. This gives the site bound **without conditioning on success**. The deletion bound uses a random missing matching with a single fixed upper graph.

Both controls are easy for unrestricted circuits, by cycle detection or connectivity. Under the ordinary premise with bounded $`0\le c\le d`$, [equation (16)](loss.md#the-threshold-and-unrestricted-separation) shows that the existence of a polynomial positive clearing map with loss at most $`d+1-c`$ that retains every lower and shrinks every upper to at most $`t+c`$ is equivalent to a polynomial separator. A separator can gate erasure of the first $`d-c`$ present positions. Conversely the reduced output only needs the bounded recurrence. Thus the lower bound locates the obstruction for this approach, and the converse uses the very separator whose existence is at issue.

## What survives other ways of sharing?

* **Common wiring across pairs.** [Equations (1)–(5)](incidence.md) permit adaptive calls on positive wires to the signed ordinary recognizers of both templates, even with witnessing permutations and unlimited monotone computation between calls. If this wiring must work across templates at the same weights and for every correct presentation, it needs at least $`\binom{b'}d/2`$ calls for some $`b'=\Theta(N)`$. This matches $`\binom Nd`$ up to a polynomial at logarithmic surplus. Every task still has one upper orbit. The ordered comparisons here are **between** different tasks. A polynomial menu chosen by the lower template alone also fails. Joint advice picking one distinguished edge suffices on this example.
* **A common separator for many upper graphs.** [Equations (6)–(9)](window.md) use ordinary observations of a small sample followed by positive verification. For all but an $`O(1/n)`$ fraction of labelled lower templates there is one unconditional polynomial separator against **all** noncontaining graphs through surplus $`\lfloor n/(8\lceil4\log_2 n\rceil)\rfloor`$. Sampling whole rows costs only their share of the mean surplus. A cycle against two cycles with extra chords rules out the bounded-width version based on polynomial lists of full copies, even in the dual direction.
* **Sharing within one pair.** [Equations (17)–(19)](blocks.md) give one gate output per local comparison and physical location for nested products, unions and permutations of children. A deficient set of roles gives a counting test. The ordinary premise suffices for common recoverable hierarchies of components and joins when terminal gaps are bounded. Exact decompositions on raw coordinates alone can already require exponential size for one clique orbit if the leaves omit a fixed fraction of the coordinates.
* **An unrestricted necessary condition.** [Equations (20)–(23)](pins.md) use previous separators on the same input to decide where a putative copy can omit an edge. Under the ordinary premise, failure at one fixed $C$ implies a sequence with a growing number of matched vertices available. One collection of expensive anchored pairs persists through arbitrarily many rounds of dropping matches and offering extension bijections. At each state with two places free there are superlogarithmically many possible gain positions on **each** side, even after requiring the new state to lie in the same collection. The templates themselves never change. Compare the [test by successive edits](https://github.com/amcnamara/research-complexity/blob/788a3d092ac571551c5224139986550532d5276c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cards.md#the-other-direction-and-repeated-edits), where different edited pairs can be used on each path. The anchored test recovers a polynomial bound for regular lower graphs of bounded degree under the premise.

**Decision.** Reusing a single ordinary circuit through fixed deletion masks or other low-loss proposals satisfying (10) cannot prove the lift. An unrestricted argument can use high loss, different coordinates or other positive information. A concrete remaining test is whether (21) must fail for some bounded number of pins when the lower degrees take two consecutive bounded values. The regular-graph proof only counts surplus at vertices of degree greater than the common lower degree. With two adjacent levels a gain could land among linearly many vertices at the higher level. Mere survival of a forward adjacency game omits both the price constraint and the condition on available gains. No change to the K3 or native HALF-CLIQUE negation budgets follows here.

## Evidence and sources

The [earlier signed-call argument](https://github.com/amcnamara/research-complexity/blob/4ea374e7852e83c010466d04f5c8ce75a1f64b42/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md) and the [word-reconstruction bound](https://github.com/amcnamara/research-complexity/blob/813a379a3a78f8b108fee66846d766d7027e371d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-protocol/trade.md) concern other interfaces. The new fixed-pair count charges lost edges in a proposed graph even with different proposals at the two endpoints. The proofs give the direct comparisons with [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), [Babai, Erdős and Selkow, pp. 628–629](https://doi.org/10.1137/0209047), [structured decompositions](https://cdn.aaai.org/AAAI/2008/AAAI08-082.pdf#page=2), [subtree isomorphism](https://doi.org/10.1145/3093239) and [Dawar on bijective games, slides 9–11](https://simons.berkeley.edu/sites/default/files/docs/6006/slides.pdf#page=9).

Starting revision `683d36ed3067a6c4976a7bf1c1e5f6d07d1b424e`. Searches on 26 December 2026 covered the shared program and historical records, semantic matches, the local academic index and public sources. Local coverage included the 10 November 2026 S2AG CS snapshot with abstracts from 2018 and citing years from 2020, Crossref links to arXiv through July 2026 and arXiv metadata through 25 December. Citation checks included preprint and DOI identifiers for Kardeş and Abboud et al. and the SIAM article above. Reference lists, recent citations and vector coverage were incomplete. Independent review and priority remain open.

The five Python files replay finite controls. The five Lean files check **12 local statements**, with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. The corresponding proof files state their exact coverage and counts. Asymptotics, the full graph and circuit arguments and the conditional deductions are hand proofs. From the repository root run

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift"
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
