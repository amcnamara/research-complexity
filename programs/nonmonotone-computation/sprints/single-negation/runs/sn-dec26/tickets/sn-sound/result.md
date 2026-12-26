# Handback on arbitrary sound proof languages

**Candidate obstruction for [reuse](../../../../../../OBLIGATIONS.md). The universal implication remains open.** Every cheap positive decision supplies the ticket's certificate. In the reverse direction both historical lifts preserve the size of the weaker certificate. A small certificate need not let us compute its enabled bit or even decide which branch supplied a required positive. Those are obstructions to specified conversions. They do not establish a large minimum positive decision size.

## The decision at the proof cut

For a total increasing bit, use arbitrary nonuniform redesign with at most one NOT. Charge every AND, OR and NOT, including the guard, and count each physical gate once. Let $A$ be the zero cofactor and $G$ the positive guard. For one positive producer take any single proof language with true supports covering every true word missed by $A$. Permit all support overlap, repeated wires and independent proof choices at their uses. Pay for each gate and each rectangle in the chosen one-hole covers. Publishable results concern exact decisions. The estimates below concern matrices on syntactic proof choices.

| Test | Finding |
|---|---|
| [Normalize and compose](wiring.md) | Adding $A$ gives full coverage. Positive DAG wiring preserves this property with additive cost. The earlier two-selector and tied-bank lifts carry any such full certificate both ways at polynomial price. |
| [Force the joint pattern](splice.md) | A linear lift either extracts a positive answer within the redesigned gate budget, or forces a square of order $`2^{\Omega(s)}/R`$ inside one accepting rectangle. Here $s$ is the base source size and $R$ counts binary-gate rectangles. On the square $A$ and $G$ both equal inequality. This holds for every new guard. |
| [Distinguish the required entries](splice.md) | Add a separate real matrix per accepting rectangle, nonzero at $`A=0`$ and zero at $`G=1`$. A universal polynomial bound on all original charges plus the sum of these ranks is equivalent to polynomial removal. |
| [Try compiling the given proof](controls.md) | A linear source and positive answer allow a witness with $`O(N\log N)`$ total producer and cover cost but an exponentially hard exact enabled bit. Even preserving only the required choices of a single OR tag can be exponentially costly. With that redesign fixed, every polynomial description needs $`\Theta(N/\log N)`$ maximum multiplicity at optimum for polynomial covers of its high entries. |
| [Change the guard](controls.md#even-a-new-guard-under-a-fixed-size-cap) | Under the checked sparse matching premise, there are sources of size $S$ with a quadratic-cost witness and one rectangle per nonempty matrix. Every redesign of size at most $`S^{2-\delta}`$ for fixed $`\delta\gt0`$ still needs exponential total correction rank. A quadratic positive redesign suffices. |
| [Relax exact scores](scores.md) | Few distinct high scores in each row suffice with polynomial rank. For an approximate matrix of rank $r$ and magnitude at least one on misses, $`r\epsilon^2\le 1/2`$ for maximum high-entry magnitude $`\epsilon`$ also suffices. At unrelated polynomial costs and inverse-polynomial errors, priced signed estimates on every proof matrix coexist with exponential exact rank for a fixed redesign. |
| [Ask for a small exceptional set](minima.md) | Even after forgetting all syntax, any polynomial positive replacement for another fixed redesign needs factorially many minimal true supports containing no miss. This uses the dense bipartite matching lower bound. |

**Why this changes the test.** The first prediction was that true splices via $A$ defeat the conflict-free step. This matched. The stronger fact is that a whole pattern is forced simultaneously. A polynomial cover of acceptance can leave all that information unresolved. A lift proving the unrestricted implication would have to use more than the cost preservation in (1), or exploit the paid source in a way that bypasses the compulsory-tag obstruction.

A distinct next test is to ask whether, for every witness, one can build a polynomial positive $J$ with $`A\lor J=f`$ and $`J\le J_K`$, allowing arbitrary suppression on the $A$ branch and no tag fidelity. The exact-bit example can be bypassed by ignoring its optional selector. The factorial example permits the many extra supports. A positive answer to this new test would suffice. No such sandwich theorem is assumed here.

## Sources and priority

The scoped starting revision was `005526c2a70f35229216dd9be868ea4bd5f71be2`. The relevant transfer is [one common signal and one language](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md), including its precise permission for arbitrary accepted proofs and the extra composability conditions used to compile prime queries. [Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) use prime residuals in a bottom-up tree automaton. [Ganty et al., conclusion](https://arxiv.org/pdf/2104.11453#page=41) discuss the connection to congruences. Arbitrary rectangle sides need not be actual residuals. The [earlier off-permutation count](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md#a-total-family-with-identical-local-matrices) puts hard information in the paid guard. Here the tag and optional proof answers vary while the same cheap guard and function stay fixed.

The [prior review](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md#independent-check-with-edge-labels) supplies the edge encoding and the directed agreement argument. Its historical equivalence concerns default languages. This handback uses no bound on failed products. [CHAIN's width-one control](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof/escape.md) already shows the difference between soundness and low support with overlapping reads. [Göös, Kiefer and Yuan, Sections 2.1 and 3.3](https://arxiv.org/pdf/2109.09155v2#page=9) compare cover and partition costs for word automata. The rank and polynomial methods, inequality cover, elementary sign estimates and gate-count enumeration are standard. See [the score comparison](scores.md) for primary locators and the exact difference in hypotheses.

The [Cslib adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows a nonmonotone attached answer. [Kardeş v1, Theorems 5.2, 6.1 and 6.3](https://arxiv.org/pdf/2612.00464v1#page=10) concern fixed savings near the general inversion budget, a separate lower example and a class containment premise. None supplies these proof choices or the one-NOT comparison here. The [previous signed-list result](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/error.md) limits a different witness with a cap on visible outputs. No such cap is used here.

I searched the shared program index, scoped proofs and semantic archive under sound proof covers, residual automata, communication, ambiguity and low witnesses. Historical vectors were flagged stale. I checked offline academic records and available references and citations for `cs/0609015` and `10.1007/3-540-45007-6_13`, `2109.09155` and `10.4230/LIPIcs.ICALP.2022.126`, `2507.16105` and `10.1145/3798129.3800824`, and the published identifiers `10.1016/j.disc.2012.12.001` and `10.1017/S0963548307008917`. The snapshot covers S2AG CS through 2026-11-10 with citing years from 2020, arXiv metadata through 2026-12-25 and a partial Crossref to arXiv collection dated 2026-07. Some older records lack indexed references. I checked the linked primary versions online, without reconciling all proceedings versions or rebuilding the external sparse theorem. Priority of the transfer and controls is open. No independent verdict on this ticket is claimed.

## Replay and verification

Run from the checkout root.

```sh
set -e
td="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound"
for file in cross tags minima scores
do
  python3 -B "$td/$file.py"
done
node graph/github_math.cjs "$td/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t0 -DwarningAsError=true -j 2 --root="$td" "$td/Square.lean"
```

* [Directed counts](cross.py) checked 4,165 reflexive digraphs and 24,576 directed fillings, 768 occupied and conflict-free. Grouping the six markers preserved all 15,625 equal-inside pairs. Removing that condition lost the full bank on 269,297 ordered pairs.
* [The two-edge source](tags.py) checked 1,024 raw words, eight tag maps, two language variants, 21 physical nodes, 851,968 incidence entries and 860,544 true ordered support splits.
* [Minimal supports](minima.py) checked 66,064 raw boards, 92 admissible restricted truth tables across exteriors and 46 distinct selected exceptions. [Signed estimates](scores.py) checked 15,841 split words.
* [Lean](Square.lean) in version 4.19.0 checked the directed extraction from a bound on the number of good successors and full rank of the resulting diagonal matrix given the two entry conditions. Each reports only `propext`, `Classical.choice` and `Quot.sound`. The circuit constructions, syntax-to-relation step, graph counting, general inequalities and interpretation of costs remain hand proofs.
