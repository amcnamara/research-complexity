# Prescribed size records the first accepted word

**PROOF · bounded invariance · 27 December 2026 UTC · candidate for independent review**

Let $Q$ assert that one deterministic algorithm, polynomial in unary $n$ per fixed sentence, decides whether a simple undirected graph on exactly $`n\ge1`$ labelled vertices has at least $`\lceil\log_2(n+1)\rceil`$ starts of **each** sign. The two signs must come from the same graph. At each start an ordinary two-variable first-order sentence with equality and adjacency sees a singleton first predicate. The algorithm has no restriction on how it inspects the input.

**The sufficient direction holds. The converse reduces exactly to a class question about final intervals.** Put $`\mathrm E=\mathrm{DTIME}(2^{O(h)})`$ and $`\mathrm{NE}=\mathrm{NTIME}(2^{O(h)})`$ at input length $h$. The two results are

```math
 \begin{aligned}
 \mathrm E=\mathrm{NE} &\ \Longrightarrow\ Q,\\[0pt]
 Q &\ \Longleftrightarrow\space
   \text{every }\mathrm{NE}\text{ language forming a final interval at each length is in }\mathrm E .
 \end{aligned}
```

An interval may be empty or full. Order all binary words of the given length lexicographically, including words starting with zero. Equivalently, for every $`L\in\mathrm{NE}`$ the least accepted word of length $h$ or an absence flag must be computable from $`1^h`$ in deterministic time $`2^{O(h+1)}`$. The move from this condition to membership for **arbitrary** words is unresolved without oracles. A recursive oracle makes the condition hold while arbitrary membership fails even with polynomial advice. This is a decisive barrier to a relativizing proof of the missing implication.

## Why the query supplies precisely a comparison

1. **Only a final interval.** For $k$ protected starts per sign, failure of the copy rule at an unmarked point is witnessed by two evaluations forbidding the two possible edge bits. The pair of unary types then isolates that point. Only $`O_\theta(k^2)`$ points can be marked or isolated in this way. Thus in sufficiently large binary lengths a successful size can be increased one vertex at a time up to the end of the block. [Proof and uniform evaluation](tail.md) cover all syntax and padding costs.
2. **Every such comparison.** For a given $`\mathrm{NE}`$ language and a positive input length $a$, a fixed sentence works on a window of $`2^a`$ prescribed sizes. At offset $x$ it tests whether there exists an accepted word of that length with value at most $x$. [Two orders of prefixes](price.md) force the required populations despite potentially failed selectors. [The binary charge and replicated histories](history.md) make a choice of value $v$ cost at least $v$ extra vertices, and ensure one whole computation is undamaged. Unused vertices can be padded. This is the reason for the inequality.
3. **One hard sentence.** A [universal machine indexed by length](classes.md) turns even a polynomial algorithm on one particular unary slice into the final-interval condition. Conversely one stretched language supplies the joint algorithm. The same note characterizes the condition by restricted unary optimization and by recovering adaptive oracle transcripts.
4. **A second exact formulation.** For all joint $`\mathrm{NP}`$ tests of $`(d,1^s)`$ nondecreasing in $s$, with $`r=|d|`$, the deterministic bound $`2^{C\,2^r}(s+2)^C`$ for some constant per test is equivalent to $Q$. Allow arbitrary tests with the same bound, or require single-exponential dependence on $r$ for the nondecreasing ones, and the assertion becomes $`\mathrm E=\mathrm{NE}`$. [The comparison](translation.md#a-complete-comparison-using-nondecreasing-unary-tests) charges the exact length of the binary field.
5. **Where the obstruction lies.** [Two oracle constructions](oracle.md) separate the class condition from the full equality in one direction and from guarantees for sublinear output in the other. The latter distinction concerns the relativized computation problem. The graph syntax stays ordinary throughout.

## Effect on proof and endpoint

Prescribed size implies the inclusive algorithm. At the one-polynomial-per-description quantifiers the [minority result](../logic-synth-minority/grid.md#from-a-logarithmic-detector-to-full-bounded-inspection) identifies inclusive size with full bounded order inspection. A fixed inclusive description can always hardwire its first success or its absence. The prescribed-size slice can encode a new minimum at every relevant input length. A polynomial reduction on the universal slice using only finitely many inclusive descriptions would already imply $Q$.

Under $Q$ the nondecreasing comparison even gives a common degree for the inclusive graph problem. Applied to a clocked search for a producer's first unsound output it gives [a polynomial-time proof translator with a computable bound](translation.md#translation-including-the-output-bits). Its time and the entire written proof are charged. Mere existence of short proofs does not supply that algorithm. The reverse implication from p-optimality to $Q$ is not proved. The [literature record](sources.md) separates the established proof-system implications and oracle methods from the candidate graph claims. Neither priority nor an independent verdict is claimed.

## Reproduction and next review

The three sets of arguments were published at `42fa84e4520bd9d0f86ba0cec365b8a6c970bd4f`, `8291b99601e0146445a7fec7bd0ed93101563c69` and `63fdb59720fad3842bc76d05b3066044a9344437`. The handback also strengthens the color comparison to use full observations and adds the two middle-marker controls. To reproduce from the repository root run the following.

```sh
set -eu
folder=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed
for check in twins grids cycles clocks
do
  python3 -B "$folder/$check.py"
done
(
  cd lean
  for check in Twin Price Diagonal
  do
    "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "../$folder/$check.lean"
  done
)
node graph/github_math.cjs "$folder"/*.md
node --test graph/test_markdown_math.cjs
```

Lean 4.19.0 checked [copying](Twin.lean), [the population budget](Price.lean) and [the finite diagonal step](Diagonal.lean). The printed dependencies are subsets of `propext`, `Classical.choice` and `Quot.sound`. This is partial formal coverage. The syntax induction, realization of all selector tests using two names, grid simulation, machine encodings and asymptotic arguments are hand proofs.

[The color checks](twins.py) include 1,096 small graphs and 21,924 successful copy choices. [The labelled graphs](grids.py) include the adjacent sizes 49,151 and 49,152 and a machine distinguishing the two possible delimiter positions. [The multiple-cycle checks](cycles.py) cover 60 choices and 149,152 increments. [The clock checks](clocks.py) include 16,376 description and length pairs, 32,768 adaptive response trees, 65,536 subsets of four-bit words and eight sample pairs of oracle budgets. These are author checks.

**Next decision.** Seek a fresh statement-only review of the realization theorem (1) at all prescribed sizes, especially whether incomparability across failures or a duplicated address can evade a comparison. The class question after that review is to remove the monotonicity requirement at the displayed double-exponential parameter cost. Any attempted argument for that step needs to account for the first oracle.
