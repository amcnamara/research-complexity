# Replaying the nested schedule checks

From the repository root set `MATHLIB_PACKAGES` to the built Lake packages directory with Mathlib and dependencies. I used Lean 4.19.0 at the repository pin and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-nested"
python3 -B "$ticket/travel.py"
cd lean
export LEAN_PATH="$(printf '%s:' "$MATHLIB_PACKAGES"/*/.lake/build/lib/lean)"
lean -j 2 -t 0 -DwarningAsError=true "$ticket/Nested.lean"
lean -j 2 -t 0 -DwarningAsError=true "$ticket/Cover.lean"
```

## Formal coverage

[Nested.lean](Nested.lean) passed with warnings as errors. The declarations are in `WindowNested`.

* `separate` takes a prime $q$ with $`D\le 2q`$, distinct target and reference polynomials of degree at most $L$, at most $r$ references and $`r(2L)^k\lt D^k`$. It obtains one tuple of digits with a differing evaluation coordinate for each reference. This includes the proof of the two-copy bound, counting roots and taking the union of all collision sets. Put $`L=W-1`$. The encoding of binary strings as distinct polynomials and parameter choice are hand arguments.
* `charged` proves (4) in [the proof](route.md) from a recurrence. At a node of height $`k+1`$ run $D$ children of height $k$ and charge $`D^{k+1}`$ iterations for each of the $`D-1`$ transitions between them. The two outer trips are separate.
* `packed` takes a common block index $`\lfloor x/H\rfloor=\lfloor y/H\rfloor`$ and $`R\le H`$ or $`H\mid R`$. It proves the one-sided strict displacement bound by $`\min(R,H)`$ after reduction modulo $R$. Exchange the arguments for the other direction. Here $`H=D^i`$.

`#print axioms` reports `propext`, `Classical.choice` and `Quot.sound` for `separate` and `packed`, and only `propext` for `charged`. Relating the recurrence and common block to the head trajectory, binary compilation, the assembly proof and the asymptotics remain on paper.
[Cover.lean](Cover.lean) checks a step of the [restricted lower bound](limits.md) under the same pins. `WindowBoxes.cover` produces one target and a pool of other actual columns agreeing with it box by box whenever the number of columns exceeds the number of boxes times the restriction alphabet size. Its `#print axioms` report gives `propext`, `Classical.choice` and `Quot.sound`. Encode the selected digit values with padding to an alphabet of size $`P^t`$. The argument that this suffices for agreement, the choice of boxes and the cost deduction are by hand. The [larger-preparation comparison](tree.md) is also by hand.

## Local counter and trajectory checks

[travel.py](travel.py) runs a single-head constant-alphabet transducer over logical cells. It imports the [shift and scan transitions](../tape-window-switch/motion.py) from `b662246dc2d4147d957cd72e06741aca34567fe9`. The continuation after a shift is changed to test the next reserved iteration, and after the slot loop to finish that trial. The first timing check detected the old automatic return after each slot loop. The nested version returns only after its last trial.

The observer supplies the next destination and slot after evaluating the polynomial externally. The transducer increments the trial counter and derives the budget mask from its carries, including overflow for the return trip. A separate counter uses the mask and is reused for the slots. A direction comparison, change of position register and physical shift or stay cost $`6B+1`$ steps per reserved iteration. The measurement visits all $B$ bits including zero padding, with $`B=\log_2 P`$ here. One slot costs $`2B+1+6B^2`$ steps. The logged time for one enumeration is

```math
2BP+(6B+1)(2+k(D-1))P+(2B+1+6B^2)P^2/R .
```

All logical moves are unit moves or stays. The check compares actual position, contents, serial digits, tags and marks at every measured sweep. It checks the mark through the intervening gaps, synchrony, stationary padding and a clean return to the origin. Each pair of columns is checked against its digit collision count raised to the depth. All target and reference sets up to the stated cap are then enumerated, counting trials that separate from the entire pool.

| Parameters $`(W,D,q,k,R,r)`$ | Target and pool choices | Minimum clear trials | Reserved shifts | Most actual shifts | Steps per word |
|---|---:|---:|---:|---:|---:|
| $`(2,4,3,2,1,3)`$ | 32 | 11 | 128 | 0 | 30,208 |
| $`(2,4,3,2,16,3)`$ | 32 | 11 | 128 | 42 | 5,008 |
| $`(2,4,3,3,8,3)`$ | 32 | 55 | 704 | 106 | 144,064 |
| $`(3,8,7,2,8,3)`$ | 512 | 51 | 1,024 | 178 | 155,904 |
| $`(4,8,7,2,16,4)`$ | 31,056 | 35 | 1,024 | 240 | 97,280 |
| $`(4,8,7,2,64,4)`$ | 31,056 | 35 | 1,024 | 416 | 53,312 |

The first two cases also run at all intermediate dyadic extents. For $`W=4,D=8,q=7`$, target 1 and references $`\{4,12,14,15\}`$ have zero clear trials at depth one and 42 at depth two. Use the low bit as constant coefficient. The last two rows deliberately test below the sufficient size in (3) and use direct enumeration. All cases shrink the widths for testing. These tests omit prefix collection, polynomial evaluation on the tape, binary expansion of the logical cells and the choice of donors in full histories. They check the hypotheses used inside the two witness arguments. They give no independent review of the theorem.
