# Synthetic controls for the two traces

[fixtures.py](fixtures.py) constructs the two levels of circuits using two-bit fixtures only. Each old table is binary. The old mutual pairs are asserted directly against independent edge lists. The four inputs, written as integers in order with the colour bit first, are as follows.

| Control | $S$ | $P$ | Mutual edges |
|---|---|---|---|
| Heavy | $1,1,2,2$ | $0,0,3,3$ | $`0\to1,3\to2`$ |
| Loop | $2,1,2,3$ | $0,1,0,0$ | $`0\to2,1\to1`$ |
| Red intermediate | $2,0,1,3$ | $0,2,0,3$ | $`0\to2,2\to1,3\to3`$ |
| Cycle | $1,1,3,2$ | $0,0,3,2$ | $`0\to1,2\to3,3\to2`$ |

In the first pair all **eight** argument positions name bit zero. Its detached source and sink make the instance mixed. In the second pair word three is isolated. Across these fixtures the inner checks include every listed valid word, the two port flags with all incoming copies, all open steps in both directions, all tests, and all old hub labels. Flip each single bit of $`U_D(0)`$ separately, requiring a failure on each damaged word. The check evaluates the columns in parallel. It does not enumerate all invalid words.

| Control | $J$ | $W$ | Clock copies | $w$ and number of flips | Valid words |
|---|---:|---:|---:|---:|---:|
| Heavy | 58 | 3831 | 20021 | 20463 | 120 |
| Loop | 56 | 3761 | 19644 | 20078 | 116 |
| Red intermediate | 56 | 3761 | 19644 | 20078 | 172 |
| Cycle | 56 | 3761 | 19644 | 20078 | 172 |

## Physical row check

[replay.py](replay.py) passes the two indicated outer traces and selected expected words to [rows.cpp](rows.cpp). The latter streams every physical row of both maps. The source conjugation on each argument and result is applied while evaluating that row. One pass audits every writer, each genuine name, the arity and number of truth entries including constants, and tagged truth parameters in the two proposals. The check uses the translated truth operations directly in memory. It does not serialize null padding or headers.

Both examples give $`R=131072`$, $d=23$, $Q=49$. All 16 old truth positions are tagged. The maximum number of occurrences per position was 864 against the proved cap $20Q=980$. Every tagged gate has zero argument and offset at the distinguished input.

| Control | Trace wires $L$ | Guards $K$ | New bits $M$ | Names | Truth bits |
|---|---:|---:|---:|---:|---:|
| Heavy | 782611 | 2028306 | 63676519 | 134662612 | 272266194 |
| Loop | 776372 | 1990184 | 63049206 | 133278343 | 269444118 |

| Control | Zero uses | One | Two | Three | More |
|---|---:|---:|---:|---:|---:|
| Heavy | 581242 | 15489879 | 23643461 | 23961937 | 0 |
| Loop | 577756 | 15374656 | 23386695 | 23710099 | 0 |

For each layout, test both compositions on 32 words. Check the direct images on open ports against the expected traces as well as the predecessor at zero. These include the four embedded labels, the blank loop, selected positions on the path out of zero and on the detached path or old loop, and corrupt words. Faults include inconsistent activity, a second slot, a leaked root, both private bits separately, markers, an incoming flag, a proxy, a prefix and a failure leaf. The full layouts illustrate large constants. They give finite checks of the formulas, with no inference about asymptotics from their sizes.

## A spare word that really creates an endpoint

On the first edge $`0\to y`$ take the inner $`V_D(y)`$ and flip the last gate of the full left register at level $D$. Call this word $u$. It has both flags open and a failed test. Its forward move clears that level, so $`v=f(u)`$ is the ordinary next valid word. Reversing regenerates the correct gate, hence $`g(v)\ne u`$.

Keep the entire **outer** encoding correct, forming $`T_d`$ on $u$ with the right trace on $v$. With all guards in place this has neither incidence. Replace only the fourth family of forbidden predicates in [the construction](compiler.md) by false. Now the preceding $`T_{d-1}`$ on $u$ points to this word and back, since both sides of that link use the same malformed $u$ and its exact trace. But the middle link fails the reverse seed $`g(v)=u`$. There is a new sink. In the loop fixture it even has the wrong colour. Before the final mask its $C$ data are blank, so its colour is zero there and remains zero after translation. The only original answer, word two, is red. The corrupted construction has a blue answer.

The final eight-lane pass repeats exactly the first eight words with only this change to the guards. It observed the new sink on both layouts. This also explains the need to check **each** full trace for failure, even when all its own gates are mutually consistent. The experiment tests removal of the family together and makes no minimality claim about individual guards.

## Reproduce from this directory

```sh
python3 -B fixtures.py
python3 -B replay.py
```

Use Python 3.12 or later and a C++17 compiler available as `c++`. Leave assertions enabled. The replay builds a temporary executable in this directory and removes it on exit. Checks here used Python 3.14 and Apple clang 21.
