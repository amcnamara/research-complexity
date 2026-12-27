# Verification scope for the density estimates

The [image estimate](fiber.md) and [adaptive query bound](queries.md) are hand proofs awaiting independent review. Their common input is the uniform distribution over all ordered lists. No external lower bound is assumed.

## Replay from the repository root

```sh
t=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber
python3 -B "$t/check.py"
node graph/github_math.cjs "$t/fiber.md" "$t/queries.md" "$t/verification.md"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME"/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "../$t/Moment.lean")
```

The Lean command uses this checkout's pinned Lean 4.19.0 and prebuilt sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

## Formal coverage

[Moment.lean](Moment.lean) checks the following statements in `DistinctFiber`.

* `mismatch` bounds the geometric sum in (2) for $`1/2\le v\lt1`$ when $`2v-1=v(1/2)^r`$ and $`d\le r`$.
* `tangent` proves the finite weighted exponential inequality by a supporting line.
* `imageBound` derives (1) for finite nonnegative weights, given the summed density estimate, the partition budget, the formula for $u$ and the mass inequalities $`pa\le s\le u`$. Its variable $K$ is the bound on the sum of weighted exponential moments, instantiated by the expected number of correctly accepted images.

Each `#print axioms` returned `[propext, Classical.choice, Quot.sound]`. The affine partition and pivot arguments, probability interpretation, multiple-query composition and circuit description count remain handwritten.

## Finite checks

[check.py](check.py) uses exact integers and fractions. It verifies all of the following.

* At $`w=1,2`$, there are respectively 12 of 16 and 43,680 of 65,536 distinct lists. The biased constants, all choices of prefix length in the guarded example and the full equality output agree with the stated counts. Mixing a one-parity decoder and always accepting gives a pair of error budgets that neither seed attains alone. At $`w=1`$ the program also checks (1) for this mixture by clearing the exponent denominator.
* For a fixed three-bit encoder of depth two in dimension four, the program considers all 307 nonempty affine starting cells. It tests the relative weight in (2) for every prescribed output. The two-answer partition is tested for all subsets of the eight outputs, giving 78,592 cases. The script checks disjoint coverage, constant answers and expected codimension. Testing one adaptive controller gives 11 terminal cells and checks all eight events on its three transcripts, including nonmonotone decisions.
* The slope in (3) passes for all word counts from zero to $m$ at $`1\le w\le10`$. The local weight inequality and the geometric split cost pass through $`r=120`$.

These finite controls exercise particular encoders and cases of the proof. They do not establish an asymptotic statement.
