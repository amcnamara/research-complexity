# Independent check of bounded path disagreement

**Confirmed for the assigned statement.** Fix a positive integer $r$ and a deterministic polynomial-time predicate $B$ with an explicit clock. One effective compilation works for all unary bounds $n\ge 1$. The label exchange is existential. The fraction is over **all** labellings.

This CHECK links to `logic-path` under obligation `path`. I had no prior exposure to the proof or result. I froze the singleton and cutoff tests before opening the program records. The only reviewed source is [the opening statement and argument](https://github.com/amcnamara/research-complexity/blob/799d9e9d8cf77f11fb5fb9f94508e085781276d3/programs/uniformity-logic/BASELINE.md) at `799d9e9d8cf77f11fb5fb9f94508e085781276d3`. The permutation-matrix extension, later PATH work and translations to logic require separate reviews.

## Two different counts

Write $`d=1+m+m^r`$, $`V(m)=2d`$, and let $`A_m`$ be the number of accepting pairs of the specified lengths. The test was designed to catch a construction that requires the names 1 and 2 in the first pair even when counting arbitrary labellings.

A directed path has one traversal from its source. Its labellings correspond bijectively to the permutations of its names in traversal order. In each consecutive pair of positions, an increase reads as 1. For a **fixed** comparison word, choose an unordered set of two names for the first pair, then another from the remaining names, and so on. Each choice has only one arrangement consistent with the word. The number of labellings is

```math
\prod_{j=1}^{d}\binom{2j}{2}=\frac{(2d)!}{2^d}.
```

Exactly $`A_m`$ words pass, since the flag must be 1 and the remaining bits specify the two strings uniquely. Dividing by the total number of permutations gives $`A_m/2^d`$.

Now fix the first two names to be 1 then 2. Each accepted word still has $`(2d-2)!/2^{d-1}`$ realizations by the same count on the tail. Each has a rejecting mate obtained by switching just those two names. This proves existence for every accepted pair. Requiring that prefix throughout would undercount by a factor of $`\binom{2d}{2}`$. For example, with six vertices each singleton gives 90 successes, only six with this prefix. Nor must the swap change the answer everywhere. With $B$ constantly true, the order $`(3,4,1,2,5,6)`$ still passes after switching names 1 and 2.

## Bounds and clock

On a labelled adjacency matrix of order $v$, reject unsupported sizes and require a directed path on the whole vertex set. For example, require a unique source, follow unique successors for $`v-1`$ steps, check that every vertex appears once and that the matrix contains exactly those consecutive arcs. A disjoint cycle beside a shorter path can pass local degree checks but fails the traversal test. No empty or singleton convention matters since $`V(1)=6`$.

Scan $`1\le t\le v`$ for $`V(t)=v`$. There is at most one such $t$ since $V$ is strictly increasing. On success set $m=t$, take the first comparison as flag $a$ and split the remaining comparisons after $m$ bits, then return $`a\land B(x,y)`$. A disagreement through $`V(n)`$ includes an acceptance, hence $`V(m)\le V(n)`$ and $`1\le m\le n`$. Conversely any accepting pair in this range gives the swap above at $`V(m)`$. Gaps between supported sizes contribute nothing.

A fixed number of matrix scans per vertex and polynomially many operations on vertex indices suffice. Even a sequential machine can rescan the matrix and a list of visited names each step. Computing powers by $r$ multiplications per trial uses $`O(r\log(v+2))`$ bits per intermediate integer. The predicate runs at most once on strings with total payload length $`v/2-1`$. These loops and the supplied clock give an effective polynomial bound for each compiled program. The unary bound map has polynomial output length for fixed $r$ and the program never receives $n$ as advice.

## Reproduction and scope

[check.py](check.py) is an independent implementation using a set of arcs for the matrix relation. For each singleton at $m=1$ it ran all 720 labellings and checked each of the six swap tails. It rejected 720 path-plus-cycle tests and 25,920 single-arc changes. For $r=2$ the first witness in the cutoff test occurs at 14 vertices. It checked all orders through six vertices and increasing orders through 14, including the gap. At 14 vertices it also checked the distinct string splits for $r=1$ and $r=2$.

[Count.lean](Count.lean) proves the exact count by another bijection. Exchange an auxiliary word with the comparisons of a labelling by reversing just the pairs that disagree. This maps accepted labellings times arbitrary words bijectively onto arbitrary labellings times accepted words. Dropping the true flag identifies the latter words with accepted pairs. `PathCheck.path_count` is the cross-multiplied identity for arbitrary string lengths $m,k$ and Boolean predicate, instantiated here at $`k=m^r`$. The pair indices represent the flag followed by the two bit ranges and labels start at zero in Lean. Path recognition, the size and clock argument, and the prescribed names for the swap are hand proofs.

Run from the repository root with the project's Lean 4.19.0 and built Mathlib v4.19.0 (`c44e0c8ee63ca166450922a373c7409c5d26b00b`) and its dependencies. The package directory below is the one used for this check.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-path
python3 "$d/check.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Count.lean"
)
```

Both passed. `#print axioms PathCheck.path_count` reported only `propext`, `Classical.choice` and `Quot.sound`.

**Attribution and boundary.** [Chen, Flum and Müller, Bulletin of the EATCS 138 (October 2022)](https://eatcs.org/beatcs/index.php/beatcs/article/view/738), [author PDF, pp. 6–7](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=6), encode assignments by comparing fixed name pairs in an interpreted order, with unary predicates carrying a string. Here the path fixes the positions, numerical names are compared and both strings vary with the labelling. The prior construction is context only. I also checked the program index for order-invariance, searched for pair orientations, and used the academic index for order invariance (arXiv metadata through 2026-12-25, partial citation coverage and some stale vectors). Priority for the precise restriction remains open. The verified fraction can be exponentially small for one accepting pair. This result gives no running-time lower bound or guarantee for a more restricted evaluator.
