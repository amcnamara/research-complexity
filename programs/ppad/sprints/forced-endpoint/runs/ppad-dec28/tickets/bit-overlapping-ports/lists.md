# Charged boxes and the decision bit

Work with the [physical family](layout.md#directed-paths) at a fixed size, with either fixed side $b$. For the lower bounds allow free knowledge of $b$, dimensions and both permutation arrays. Supply one fixed face of the neutral pair, the same on every instance. Vary only the two offsets. Use $`u,z\in[P]`$ and write $`D=4+u`$ and $`v=u\mathbin{\oplus}z`$. In particular all $`P^2`$ pairs $`(D,v)`$ occur.

## A box determines both offsets

Every charged box has horizontal coordinate $D$ or $`-D`$. For the inlet endpoint its row is $`2+v`$. For an ordinary endpoint its row, after removing the group base, is $`R/4+8(iP+c)`$ or one more. The two ranges are disjoint. The row gives $`i,c`$, hence $`v=c\mathbin{\oplus} f(i)`$ using the fixed table. Thus each specified box can be charged on at most one of these $`P^2`$ boards. A list meeting every set of charged boxes needs at least $`P^2`$ boxes. The possible inlet endpoints give equality even when the permutation arrays are allowed to vary. This count is for one side and the neutral supply.

## A bound with adaptive reads

Consider a test with $`2^w`$ possible words. Each word chooses an adaptive inspection of at most $p$ combined printed bits and labels. At each transcript the test may give a list of at most $C$ boxes. Require only that on every input **some** word names a list containing a charged box. Then

```math
 P^2\le 2^w (p+1)2^p C .                                    \qquad (1)
```

It matters that a vertex label is a single observation even if it takes three different values. We check all possible outcomes at a fixed vertex, choosing one incident box by the public convention.

* At an ordinary row, for fixed box coordinates the path is either disabled, or its local row is fixed. At column $`-1`$ it has a fixed bend if enabled. Away from that column varying the horizontal length can give blank, a terminal or a straight segment with fixed orientation. The terminal is all $`2`$ except for one port. On that port it agrees pointwise with the straight tile. Hence each vertex has at most **two** possible labels even across those three states.
* The inlet rectangle, neutral pair and exterior are fixed. Along the horizontal part after the inlet turn the same straight and terminal argument applies. At column $`-1`$ above the inlet, the only possibilities in the inlet region are blank, a vertical transit and a turn. These are determined just by comparing the row with $`2+v`$. If equality occurs, $v$ is fixed. Elsewhere in that column the ordinary row rule applies.

Printed reads are binary. Enlarge the observation at a possible inlet turn to the full comparison, even if the actual labels coincide. Until the first equality there are at most two outcomes other than equality at each node. After that equality all further such comparisons are determined. One can describe the transcript by the time of the first equality or its absence, and at most $p$ bits. This gives at most $`(p+1)2^p`$ transcripts per word. At each one at most $C$ of the shift pairs can be covered, proving (1). Early stopping can be padded. The statement allows different lists at different leaves and erroneous guesses on the other words.

Consequently

```math
 w+p+\log C\ge 2\log P-\log(p+1)
             =2\log R-O(\log N)
```

for $`p\le N`$. With public dimensions, the sum of the word length and probe budget for **naming a single charged box** can also be at most $`2\log P`$. Guess some of the offset bits and read the rest at their public gate positions. A correct guess determines the inlet endpoint. If authentication is required, audit its $`4S`$ perimeter labels. This upper bound uses a fixed proposed side. A word naming the box may use the same absolute offset coordinates regardless of the supplied face.

## What can be accepted

A verifier of the **bit** need not name any charged box. On the family a single printed bit giving $b$ already decides the side. That bit is used for actual orientation. Trusting its position on an arbitrary print would be unsound.

There is also a globally sound branch for the family, requiring **no word**. Read the header and charge the full supplied address, even though the face is not needed. Check the dimensions and length against the template. Read one table bit for each of the $`2\log P`$ offset gates. Propose the inlet endpoint determined by these offsets and the *proposed* side. Sum the signed boundary contributions using the real $`4S`$ labels. Reject on a zero charge. Otherwise accept if the proposed side equals the half of the box XOR the indicator of negative charge. Reject on an incompatible format, invalid position or before an observation would exceed the cap.

This is sound on every legal opposite input by the [sign and integrality argument](https://github.com/amcnamara/research-complexity/blob/736660f28172d48deabb3f76dd17027d1d4e1188/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection/greedy.md#authenticating-the-result). A nonzero charge has the sign of its half total. With right total $d$, a charged right box votes for one exactly when $`d\gt0`$, and a charged left box does so when $`1-d\lt0`$. Whenever a left box is charged, $`d=1`$ is impossible. The test is complete on every printed family member with any eligible supply and costs at most

```math
 A+2\log P+4S=O(n)\lt \lfloor N/2\rfloor .
```

It can reject both bits on other inputs. The cost includes the geometry and face term $A$ from [the print calculation](layout.md#gate-and-header-accounting). After this particular inspection the side has a single known witness on the family, despite the many possible remaining assignments. On a supplied terminal the box containing the supplied face already works. The witness lower bound uses the neutral supply precisely because the original quantifier allows it.

## Checks

[Lists.lean](Lists.lean) formalizes an observation tree with arbitrary binary tests and comparisons to one common level. It proves the set of attainable outputs has size at most $`(p+1)2^p`$ and proves the covering bound with a different tree per word. Its four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The geometric classification, the identification of the shift from a charged box and the promise audit are hand proofs.

[geometry.py](geometry.py) checks the disjointness of charged positions across shift pairs for fixed tables. Across the small shift classes it counts 552 local vertex occurrences with three possible labels. In every case some label fixes the vertical shift and fixing the shift leaves at most two outcomes.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-ports
python3 -B "$ticket/geometry.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Lists.lean"
)
```
