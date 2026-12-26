# Reproducing the tests

Run at the repository root with Python 3.12 or later and the pinned Lean 4.19.0 toolchain available through elan.

```sh
set -e
export PATH="$HOME/.elan/bin:$PATH"
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-profile
for f in Profile.lean Third.lean Rise.lean
do
  (cd lean && lean --trust=0 -DwarningAsError=true "../$d/$f")
done
python3 -B "$d/replay.py"
python3 -B "$d/frequencies.py"
node graph/github_math.cjs "$d"/*.md
```

## Machine-checked lemmas

* [Profile.lean](Profile.lean) proves the edge inequality for Boolean guard and answer values under ordered guard values and the fixed-guard implication. The integer lemma `GuardProfile.budget` charges the signed declines on the three designated edges against the entire increase of the guard on a chain. In the tight case `saturatedGap` gives the guard value throughout each intervening interval. Apply these lemmas **to a draw**. If the mean of the sum of declines is one, each draw of positive mass attains one. Averaging its forced values proves (2). The same file checks the common-threshold construction for any positive integer denominator with both numerators on its grid, in `recover`.
* [Third.lean](Third.lean) proves the cubic-root identity using only the three integers 2, −1, −1. The lemma `Third.translate` sums the translated pattern over **all words** of any face specified by fixed bits and free positions. A free position translates the pattern by two and reverses its sign. The lemma `Third.cost` checks the difference of the sections on one more distinguished bit. The bound of two becomes one after undoing the scaling in [the test](drop.md#proof-by-a-cube-root-of-unity).
* [Rise.lean](Rise.lean) proves that exchanging two neighboring updates in a list of commuting steps can move a positive guard's first one by at most one. `GuardRise.three` checks the extension to arbitrary permutations when every order has one of the three separated rise positions. For [the rigidity argument](rigidity.md), take steps to be insertion into a set of present bits, initially empty.

All three files passed with warnings treated as errors and trust zero. The printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. The circuit interpretation, averaging over real laws, Fourier estimates, upper bounds, coupling and asymptotic analysis remain hand arguments.

## Exact arithmetic

[replay.py](replay.py) checks the following finite cases with integer and rational arithmetic.

* There are 84 possible six-point traces satisfying the edge conditions, of which 10 attain equality. All satisfy the budget and all tight ones give the predicted guard.
* All 12,528 pairs of numerators at denominators 1 through 32 are recovered by the common cuts.
* For each of the 168 increasing truth tables on four bits, all 24 query orders give the claimed identity after averaging the accepting leaves. The maximum over functions of the least count over orders is six.
* Among all guard rise positions and Boolean answer traces on a full chain, imposing tightness and the three extremal level means leaves seven possible pairs at nine bits and eight at ten bits. Both endpoint constraints cut these down to exactly the original three traces. The permutation argument is separate.
* Explicit binary threshold gates and the three draws are evaluated on every input at nine and ten bits, for signed advantages 1/3, 1/5 and 1/32. These are small instances outside the asymptotic estimate. The three reachable gate counts including the NOT are respectively 64, 67, 60 and 74, 77, 72.
* The test in (6) is evaluated from layer counts on all 19,683 and 59,049 faces respectively. The extrema are −16/18 and 18/18 at nine bits, −18/20 and 19/20 at ten. Each face also passes the stronger bound given by its fraction of fixed coordinates.

## Numerical controls

[frequencies.py](frequencies.py) uses floating point and an absolute comparison tolerance of two billionths. These are consistency checks.

* For 64, 65, 128, 255 and 512 bits it shifts all six profile entries against their three declines by 1/256. The unused guard rise goes on an intervening edge. The finite threshold simulation recovers both means. For both the constant and logarithmic margins, choosing each independent layer error of size 1/48 against (5) still gives a ratio to the central coefficient between 0.314 and 0.355.
* For seven and eight bits at declines 1/3, 1/6 and 1/16, the test expands all 2,187 and 6,561 literal products and recovers the proposed guard on every word. The triangle estimate at the critical decline, multiplied by the bit count and divided by the cube size, ranges from 0.355 to 0.390 on successive powers of two from 64 through 4,096.
* The [partial retention control](repair.md#a-positive-fraction-can-be-kept) uses the five larger test lengths and parameter 1/24. Each answer with a charged guard falls precisely at that guard’s rise. The retained fraction lies between 0.041 and 0.047. Maximum observed error is below 0.109. The test checks the fourth-root filter identity directly for three choices of the angle.
