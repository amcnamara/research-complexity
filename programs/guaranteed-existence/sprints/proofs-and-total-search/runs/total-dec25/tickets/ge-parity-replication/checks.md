# Additional replication checks

[The initial tests](independent.md) preceded reading the proof. The checks below follow that reading and use new code. No original implementation is imported. Run `python3 -B adjoint.py` in this ticket directory, with assertions enabled. The only local import is the [independent block list](blocks.py).

## Two computations of a signed test

The program works on truth tables with orientation one meaning the smaller label beats the larger label. It obtains the action of a row set by direct enumeration of every placement in every chain, retaining signed slot weights. Ties between outside vertices are completed in label order. The tested functions use no edge between two outside vertices.

For each row set $D$ this gives a table of weights representing the composition of a test with $`P_D`$. The program checks two ways of assembling the tables.

* `slices` works backwards from the leaves of the binary recursion in the [dual proof](dual.md). If the two child tables are $a$ and $b$, the parent value at $x$ is $`(a(x)+a(x')+b(x)-b(x'))/2`$, where $`x'`$ flips the queried pair. A skipped comparison carries the table unchanged. Multiplying by $`2^{\binom{s}{2}}`$ avoids fractions internally.
* `scan` takes each sign character separately, scans its support in the specified order, then reads the corresponding Walsh coefficient from the selected table or returns zero on rejection. A fast sum and difference transform of the first output must agree with every one of those coefficients. Both methods share the slot evaluation, so this comparison isolates the assembly step.

For the centered test, order the labels uniformly, reverse the edge between positions one and three to create a cyclic top triple, and subtract the unmodified order measure. Scale by $`s!/(3(s-3)!)`$. Any specified directed triple has exactly $`3(s-3)!`$ favorable permutations for the modified order. Its refinements have absolute value at most one. The test has value zero on constants. Every single-row character is checked against the original test as well.

| Size | Cutoff | Pair orders | Character comparisons | Rejections |
|---|---:|---:|---:|---:|
| 4 | 1 | 720 | 46,080 | 18,576 |
| 4 | 2 | 720 | 46,080 | 0 |
| 5 | 1 | 3 | 3,072 | 2,586 |
| 5 | 2 | 3 | 3,072 | 0 |

Four labels use every pair order. Five use lexicographic order, its reverse, and even indices followed by odd indices in the lexicographic list starting at zero.

## A nonzero constant and its cancellation

With the uniform transitive test, lexicographic scan and cutoff one, the four-label conjunction

```math
1\to0,\quad0\to2,\quad2\to1,\quad3\to0,\quad3\to1
```

has transformed mean $`1/96`$ despite forcing a cycle. Of 180 cyclic conjunctions on four labels, 124 have nonzero transformed mean. On five labels the count is 27,226 out of 28,514. Both counts drop to zero at cutoff two.

For a signed test of the entire identity on five labels let $P$ denote the partition into all fully fixed tournaments, $I$ the direct block identity and $Z$ the zero relation from splitting the star at zero on loser pairs $`\{1,2\}`$ and $`\{3,4\}`$. The list

```math
(5P-2I+7Z)/3
```

has 1,055 merged terms and equals one on every input. A column containing a triangle is assigned to the triangle group even when it contains a star. The triangle group by itself disagrees with the deficit on 200 inputs. Multiplication by the deficit removes all errors and leaves 726 merged columns. At cutoff one, 718 of those columns make nonzero contributions to the transformed transitive mean. Their signed sum is exactly zero. At cutoff two all contributions vanish individually. Testing each point evaluation separately confirms the constant and guarded deficit on every one of the 1,024 outputs at both cutoffs before any symmetry average.

## Extension to the full cube

Pull the centered four-label test back to five labels using all 120 orders of positions and the deficit multiplier. Sum on every one of the $`3^{10}`$ partial assignments, checking all 196,830 one-bit splitting equations per cutoff. Both tests give eight on one and zero on all 3,645 star conjunctions. The 28,514 triangle conjunctions include 26,594 above degree five. Classes can overlap. The largest absolute values on the triangle class are $`3/5`$ and $`7/10`$ at cutoffs one and two respectively. Among 904 completely fixed tournaments with a triangle, 160 have nonzero value at each cutoff. These tests use parameters chosen to exercise the algebra. They do not meet the large-size hypothesis for the asymptotic estimate.

## Formal checks

[Placement.lean](Placement.lean) proves the joint sampling estimate with the [stated event implication](sampling.md). [Roots.lean](Roots.lean) proves the reindexing premise for forest reduction. In `TournamentRoots.exchange` the exterior edges have neither endpoint in $D$ and every parent lies outside $D$. The parent set is empty or a singleton in the application. A transposition of two elements in $D$ preserves every exterior factor. It changes the shared root in the parent factors and permutes the factors over $D$. Right multiplication by this transposition permutes all labelings. Take diagonal comparison values equal to one. `collect` sums the resulting equality over the possible roots. This justifies the averaging step for each output tournament, hence for a symmetrized signed test by linearity.

Both files compile with Lean 4.19.0, pinned Mathlib and warnings as errors. The five printed axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The graph hypotheses, correspondence with the concrete events, linear recursion and full bound remain hand arguments. From the repository root run

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-replication
for f in blocks adjoint; do python3 -B "$d/$f.py"; done
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in Placement Roots; do
   ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
 done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
