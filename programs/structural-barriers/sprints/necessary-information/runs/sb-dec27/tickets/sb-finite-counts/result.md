# A finite receiver test and six omissions

**MINIMALITY · decoder · candidate · partial resolution.** I found no negative averaged count vector. The unrestricted sign remains open here. There are two new reductions.

1. **All lengths with at most one receiver missing more than six positions.** In particular every count vector works for $N-K\le6$. This is a [computer-assisted comparison](six.md).
2. **An explicit finite test for each $N,K$.** If any list fails, a sublist fails with at most
   $`\max\{100N^2,\ 2D(2^{D+4}DN)^{D-1}\}`$
   receivers, where $D=N-K\ge1$. The [thinning proof](thin.md) in the main range is by hand. The small ranges use the earlier comparisons, including the computer-assisted result through twelve positions. The bound is large and is a witness-size bound. It does not assert success for every longer list without checking the shorter ones.

## Model and implications

Fix $N\ge K\ge1$, a finite positive number $L$ of receivers and any counts $0\le m_i\le N$. The shared list consists of $N$ independent uniform binary rows of dimension $K$. Independently of this list and each other, receivers choose uniform $m_i$-subsets of positions. Success means every selected matrix has rank $K$. Compare the probability $T$ of success with the probability $R$ keeping exactly the rows received by all in common and drawing each other received occurrence independently. The masks have the same law throughout. Their intersection size is random.

The respective value costs are $NK$ fair bits for the shared witness and $K(J+\sum_i(m_i-J))$ fair bits for a redraw with common count $J$. There is no feedback or change to the transmission positions, masks or success criterion. The estimates compare random linear reliability. The [deterministic decoder obligation](../../../../../../OBLIGATIONS.md) still requires optimization over every first-message partition at a common first budget. No optimum for a single deterministic decoder, resource separation or class conclusion follows.

A sufficient fixed-count result averages over any count law supported on its range with these conditional masks. In particular the bound at $D\le6$ carries over to arbitrary independent erasure probabilities for binary rows. The [source and prior comparison](prior.md) distinguishes the general published erasure assertion, the false statement at fixed incidences, and the present restricted positive results. Priority is open.

## What changes in the proof

At a successful minimum-count center, [sharing just the center](../sb-erasure-mean/center.md) already dominates the redraw. To show that averaging over the other receivers' masks permits full sharing, expose one more row at a time. The [five-omission argument](omissions.md) groups a comparison of two Fourier coefficients by the union of their omitted fixed positions. This leaves small binary subspaces even if $N,K$ are arbitrarily large. At five omissions, a negative term from a rank-critical row can be removed as a constant.

At [six omissions](six.md), even a union without a rank-critical row can have negative sign. After removing the analogous constants for two fresh rows, every adverse presentation has three pairs from three independent cosets modulo a plane. Including smaller unions with singleton choices in the same cosets gives each mixed pair probability at most one half under the relevant weights. This restores the sign. The disjointness of those families for each fixed Fourier coefficient is essential.

For [the receiver bound](thin.md), reduce to feasible nonfull counts. The normalized redraw tends uniformly to one with increasing numbers of receivers at fixed length. The actual scores are simultaneously positive exactly on the event that the full matrix spans. Under a negative comparison at large multiplicity, simultaneous approximation gives nearly proportional **integer** multiplicities on a proper sublist. Conditioning concavity on that common support more than pays for rounding. The new list has actual success strictly below even the product of its marginals. No conditioning on the retained masks is needed.

[Dominant counts](dominant.md) treats the test with one weak receiver. If it alone has count $a$ and $M$ receivers have count $b\ge a$, the actual success divided by the product of all marginals is at least the normalized pair probability raised to $M$. The note bounds the additional cost of exceptional counts and explains why padding transmissions or duplicating receivers gives no direct propagation of a failure.

## Remaining decision

The [earlier asymptotic proof](../sb-many-receivers/comparison.md) at `a45e80db1d83e5301de6c5d34b55389c5f06ae89` supplies an existential absolute threshold in $N$. Combined with this receiver bound it leaves only finitely many possible **minimal** counterexamples, without locating the upper transmission cutoff. Neither argument computes all remaining signs. A failure still requires $N\ge13$, $K\ge4$, $D\ge7$ and at least two receivers missing seven or more positions. After dropping full receivers at least six must remain by the [fixed-pattern theorem](../sb-erasure-mean/five.md). The other known sufficient tests continue to apply.

I recommend independent review of the partition into families of unions, the two-coloop separation and the integer rounding on a common support. For the next case, test whether a negative group survives **after** summing the choices within each family. A negative individual group already occurs in a proved positive regime.

## Verification

* [omit.cpp](omit.cpp) passed the full certificate through six, also with undefined-behavior sanitization. At six, 37 presentations gave negative sums before combining their families. Unpruned replay through five passed, including 290699, 397321 and 499611 presentations at five for the three tested word weights. [omit.py](omit.py) checked 202440 groups through five by a separate kernel enumeration and reproduced both adverse individual groups.
* [balance.py](balance.py) checked the 105 local table entries and 10125 small sums. [exposure.py](exposure.py) checked the row scores on six prefixes by direct subset counting. These include the eleven-position obstruction from the six-omission calculation and prefixes with two and three coloops. In each case it tested the constant separation, coefficient order and two product comparisons.
* [check.py](check.py) checked 11238 contractions, three integer thinnings and 48 singleton profiles by exact arithmetic. [Thin.lean](Thin.lean) verifies the support and rounding implication, the double-count implication for a long tail, and the two mixed-weight inequalities. It passed with trust zero, with only `propext`, `Classical.choice` and `Quot.sound` reported. The probabilistic argument, simultaneous approximation, enumeration coverage and programs have no end-to-end formal verification. No independent mathematical review is claimed.

Replay from this directory with Python assertions enabled, Clang supporting signed 128-bit integers and the pinned Lean toolchain with the project's adjacent math dependencies built.

```sh
set -e
out="$(mktemp -d)/omit"
clang++ -std=c++20 -O3 -Wall -Wextra -Werror omit.cpp -o "$out"
"$out" 3 5
"$out" 3 5 unpruned
"$out" 3 6
clang++ -std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=undefined omit.cpp -o "$out"
"$out" 3 6
python3 -B omit.py
python3 -B balance.py
python3 -B exposure.py
python3 -B check.py
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$ticket/Thin.lean"
```
