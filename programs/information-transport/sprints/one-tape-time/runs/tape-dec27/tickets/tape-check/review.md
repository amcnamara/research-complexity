# One block suffices at every specified cut

**Confirmed for the assigned binary language.** The only source under review is
[the statement and argument, lines 5–11](https://github.com/amcnamara/research-complexity/blob/799d9e9d8cf77f11fb5fb9f94508e085781276d3/programs/information-transport/BASELINE.md#L5-L11)
for `tape-dec27/tape-reuse`, obligation `reuse`. I had no prior exposure to the proof.
Before disclosure I froze tests for mixed splices, ambiguous parsing, repeated
endpoints, incomplete blocks and time on rejected inputs. I found no failed
premise in the assigned claim. The verdict excludes the other claims in the
file and subsequent parent work.

## The matrix at a symbol cut

Fix $m\ge1$, $k\ge3$ and $N=m+1+km$. Write $B(x)$ for the $k$ data blocks
starting with $`x\in\{0,1\}^m`$ and reversing at each boundary. At the cut after
$j$ data bits let $P(x)$ and $S(x)$ be the two parts of $B(x)$. We omit the
common header $1^m0$ from the row labels. The first zero fixes $m$, and
$N$ then fixes $k$. Thus the ones of the matrix are exactly the pairs
$(P(x),S(x))$.

For $m\le j\le(k-1)m$ the first $m$ bits of $P(x)$ recover $x$. The last $m$
bits of $S(x)$ recover $x$ directly for odd $k$ and by reversal for even $k$.
Both maps are injective, even when $j$ splits a reversed block. A successful
splice of $P(x)$ and $S(y)$ therefore forces the same label on both sides.
Ordering both projections by label gives the identity of order $2^m$.
Every nonempty row is one of the distinct singletons $`\{S(x)\}`$, so their
number is exactly $2^m$. One bit before the lower endpoint the prefix map
loses a bit. One bit after the upper endpoint the suffix map loses a bit.

## A local machine with an explicit clock bound

The pinned sentinel construction can pause on the first zero for its one
rewind. That rewind costs at most a constant times the number of header bits
already read. The boundary test must process a sentinel even when the input
is at its end. A saturated count and a bit indicating a partial block suffice.

My independent machine loads the first block **on the way back**. It sees
only its finite control, the input bit or end marker, and the work bit or
blank. It has no supplied length. Each nonhalting transition writes the
scanned work cell, moves one work cell and either advances or pauses the
separate read-only input. A halt costs one step and gives the sole answer.

1. Pause once to move from cell $0$ to cell $1$. Require a first one. Write
   a nonblank zero per header one, moving right. Consume the delimiter by
   moving left from the first blank. A missing delimiter fails.
2. Write the first block from cell $m$ down to cell $1$. Thereafter compare
   against those same cells. In increasing cell order the stored word is
   the reversal of $x$. The second block runs right and each later block
   changes direction. At an exterior blank with input remaining, pause
   for one inward step. This visits the endpoint twice across a reversal,
   once per block, including when $m=1$.
3. The four sweep phases distinguish loading, the second block, odd blocks
   from the third, and even blocks from the fourth. At end of input accept
   only on an exterior blank in one of the last two phases. A mismatch or
   leading zero enters a rejecting state that consumes the remaining bits.
   A partial block ends over a nonblank cell and fails.

On any input of length $n$, each turn follows a distinct completed nonempty
block. There are at most $n$ turns, $n$ advances, one initial pause and one
halt. This gives an upper bound of $2n+2$ steps on all inputs. Members take
exactly $N+k+1$ steps because they make $k-1$ turns.
For example, `1000` ends too early, `10000` passes, and `100000` passes with
one more complete block. For width two, `11001100` fails one bit short of
`110011001`. The count concerns fixed-length suffixes even though the
machine must accept the union over lengths.

## Verification and limits

[Check.lean](Check.lean) uses Lean 4.19.0 with Std. In namespace
`Alternating`, `identity` checks all splices and `exact_rows` gives a
duplicate-free enumeration of all nonempty row predicates. `slice` identifies
the row relation with membership in the union at the prescribed sizes.
`total` checks the sweep invariant and a decreasing step budget.
`one_step` and `simulation` transfer the sweep proof to the eight-state
transition function `delta`. Its two tape rays describe the cells on the
two sides of a single head. `tape_decides` proves termination within the
stated budget and exact recognition for every binary list from a blank
tape. The execution budget bounds the interpreter and is invisible to
`delta`. The printed axiom lists use only `propext`, `Classical.choice` and
`Quot.sound`. This formalization verifies the independent implementation.
The original sentinel sketch was checked by hand.

[replay.py](replay.py) compares a separately written transition table with
an adjacent-block parser. All 131,071 binary inputs through length 16 passed,
including 56 members and 125 complete matrix slices. For $1\le m\le5$ and
$3\le k\le6$, all 69,176 ordered splices over 170 cuts passed. All 40
neighboring cuts lost injectivity on the predicted side. Another 443
long or perturbed inputs passed. These are finite tests. Lean does not
verify the Python source.

Run from the repository root.

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check
python3 -B "$d/replay.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true "../$d/Check.lean")
```

**Attribution.** [Faigle, Schrader and Turán, 1992, p. 21](https://ris.utwente.nl/ws/portalfiles/portal/6852784/Faigle92communication.pdf#page=3)
discuss distinct rows and columns in one-way communication.
[Li, Longpré and Vitányi, 1992, §3.2, p. 700](https://homepages.cwi.nl/~paulv/papers/queue.pdf#page=4)
give the linear stack comparison for one delimited reversal. Here the tape
retains the block for arbitrarily many sweeps. Neither paper is a premise.
The program index and public search were supplemented by a partial citation
check (S2AG CS, 10 November 2026, arXiv metadata through 25 December 2026).
Historical links are incomplete. Priority is unresolved.

**Decision.** Keep this language as a control for any inference from
distinguishable input prefixes to fresh work at each cut. The same cells
remain usable throughout. A further time charge needs a physical event
that the repeated sweeps cannot supply at linear total cost.
