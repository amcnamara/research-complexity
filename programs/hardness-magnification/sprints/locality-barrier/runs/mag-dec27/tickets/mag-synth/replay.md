# Verification record

See [the decision and priority ledger](priority.md) for claims, source status and remaining implications. This is a same-author replay. The local files use Lean 4.19.0 with `Std`. All fourteen `#print axioms` checks reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. The three external formalizations use other pins. Source inspection and local proofs do not constitute a rebuild of those projects.

## Local proof interfaces

* [ChargeSplit.lean](ChargeSplit.lean) proves `absorb`, `rank`, `blocks` and `splitCharge` for a semantic shared gate list. [The application](split.md) explains the premises for the full binary lower bound and the MCSP chain.
* [Unate.lean](Unate.lean) proves `LinearInner.budget` for the same model. It states that a circuit with at most $n$ total charged gates and all $n$ variables essential cannot have opposite signs of influence on any one variable. A `Jump` means a YES and a NO assignment differing only at the given variable, with that variable's value recorded on YES. They necessarily differ there, since the outputs differ.
* The Lean proof uses a different argument from [the slot count](probability.md). With $b$ binary gates, `backward` constructs a list of at most $`b+1`$ signed input observations witnessing all ordered separations. When the list is full, the signs witness the separations too. In `pull` all occurrences of the last gate are replaced jointly by at most its arity in observations. Multiple uses create strict slack, so any sign conflict there need not be propagated. At a full list, each used gate has just one occurrence at replacement, and the sign condition propagates by the Boolean truth tables. If a NOT is charged then $`b+1\le n`$. Essentiality forces every input to occur, so the full list contains each once. With no NOT use monotonicity.
* [ForestCount.lean](ForestCount.lean) proves uniqueness of the first root and the total incidence bound for one polarity, then `oneSide`, `missBound`, `combine` and `lower` for [the deterministic calculation](linear.md). Put $`q=2^{w-1}`$, padding short blocks by ignored selection bits. The base list has $`2hq`$ entries. With complements the batch size is $`4hq`$. The pair separation premise asks for at least $q$ separating entries on each distinct pair before adding the complements. `missBound` then bounds the total misses for every group of size at least two by $`(2h-1)q`$. The formal forest takes a unique eligible reader per wire and the membership paths for distinct roots as inputs. It assumes the deficit and boundary inequalities and the summed pin inequality. Extraction of this interface from the published forest, the parity pairing argument, the pin certificate and the catalog bound are by hand.
* [ErrorBound.lean](ErrorBound.lean) checks the numerical argument in [the randomized calculation](probability.md) for nonempty finite lists of seeds and probes, allowing repetitions. At one center use $`R=\binom m2-nN/2`$. The hypotheses of `sphere` require rejection on at most a $`1/128`$ fraction of seeds and at most $`R/512`$ false positives in expectation on the sphere. The hand calculation obtains the latter from pointwise NO error and proves that each accepting bad seed costs at least $R$ such false positives. The lemma bounds the total fraction of bad seeds by $`5/512`$. Given these bounds on both corners and the ordinary probes, with rare mass at most $`13/4096`$, `commonSeed` selects one seed with good corners and bad probe fraction at most $`1/64`$. The lemma `gateCount` proves the final gate inequality using the resulting scaled pin estimate, corner deficit, $`N\ge2^{48}`$ and $`8192m=N`$. The local replacement of sparsity in the original proof, the geometry of two flips, and general distribution averaging remain prose arguments.
* [FixedTaps.lean](FixedTaps.lean) proves `hiddenCube` for a list of observations on inputs restricted to one active block. It allows arbitrary Boolean functions of the block index, and nonempty disjunctions within single blocks. The [construction](recovery.md), its physical cost, identification of these wire types, count of free positions after pinning and the separate laminar fiber estimate are by hand. The redesign proof is independent of Zhang's stated lower bounds.

## Finite controls

[check.py](check.py) uses the Python standard library. It checks the comparator on all addresses and interior cutoffs for $`1\le n\le9`$, the finite square example at $`n=32`$ and parameter arithmetic. It counts all parity probes with multiplicity in 144 cutoff cases, covering 14,200 nonzero pair differences and 1,051,360 nonsingleton groups per polarity. The latter are exhaustive for $`n\le4`$.

For each of $`4\le n\le7`$ the script takes both corners and every parity on at least two variables with both offsets. It inspects every pair of nonadjacent flipped rows and checks for full essentiality and a variable with both edge signs. All 2,094,720 cases passed. It checks the constants by exact rational arithmetic through $`n=256`$ starting at 48. The induction and uniform estimates for larger dimensions are in the hand proof.

For the block mask the script compares the entire vector supplied to the old decider on all inputs for three small examples, counts the gates and independently exhibits a constant cube for each of 45,190 selections of taps among input and added wires. The old decider sees the same all-zero input throughout each test cube. A separate check covers 5,985 selections on a family of 80 one-per-bucket inputs. These examples test the general redesign, independently of whether the dimensions are powers of two.

## Replay from the repository root

```sh
set -eu
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth
cache=$(mktemp -d)
(
  cd lean
  src="../$ticket"
  "$HOME/.elan/bin/lean" --version
  "$HOME/.elan/bin/lean" -R "$src" -o "$cache/ChargeSplit.olean" "$src/ChargeSplit.lean"
  LEAN_PATH="$cache" "$HOME/.elan/bin/lean" "$src/Unate.lean"
  for name in ForestCount ErrorBound FixedTaps
  do
    "$HOME/.elan/bin/lean" "$src/$name.lean"
  done
)
python3 -B "$ticket/check.py"
node graph/github_math.cjs "$ticket"/*.md
```

The temporary directory holds the compiled dependency of `Unate.lean`. The repository-wide Markdown suite is `node --test graph/test_markdown_math.cjs`.
