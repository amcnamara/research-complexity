# Replacing the prepared tape itself

There is a physical form of the [common-set result](address.md#a-common-finite-set-of-positions). It uses the original transition table throughout. This also clarifies what part of advice compression is needed for the probability proof.

**Claim.** Fix the machine, an input length $n$, an integer $`e\ge0`$, and one preparation on which all words of that length halt. There exists a preparation blank outside an interval of

```math
O_M((n+e+1)^{6Q+2})
```

cells containing its head, with the following simultaneous guarantees for the **same machine** on all those inputs.

* If the original computation changes at most $e$ sites it still halts with the same answer and the same sequence of changes up to one common order-preserving relabeling of their locations.
* Otherwise the new computation also reaches its first change at a distinct site beyond budget, with the same correspondence through that step. Subsequent behavior is unconstrained.

This preserves the answers on all inputs if the budget covers them all. In particular, a polynomial distinct-edit bound on every input of length $n$ with unrestricted advice implies the same bound with polynomial-length advice, for each length separately. The advice need not be constructible from the length. No running-time guarantee follows.

## Proof

First truncate the original tape far enough to retain all visited positions on all words of length $n$. This interval is finite, since there are finitely many words and each run halts. Fill both exteriors with blanks. Determinism preserves all the original runs. Now compute the mathematical ball of (4) from [the proof](address.md) on this trimmed preparation.

It covers the first over-budget step too. If this step occurs, the prefix ending there contains at most $n$ actual input advances and $`e+1`$ first changes. It has no prior halt. Hence the count of retained steps on fresh sites is at most $`n+e+1`$, including the final change. In both cases of the claim, every relevant event occurs on a listed site.

For each bounded gap choose a shortest word inducing the same state and side table with the same abort replies. The original finite word is one candidate. For a ray use the shortest finite string followed by blanks forever, in order outward from the finite endpoint. Such a candidate exists by trimming. For fixed $M$ there are only finitely many tables and three gap types, so the maximum of these minimum lengths over realizable types is a machine constant. Empty words are allowed. Concatenate the replacement gaps and original marked symbols in the same order, preserving the starting head's marked index and state. The length bound now follows from (3) and (4).

No original excursion into a gap before the stated stopping point aborts. An event there would contradict coverage, and an infinite stall would contradict reaching the stopping point. Every corresponding new excursion therefore returns on the same side as the original return, with the same state and input symbol, without changing any gap symbol. Every marked step is identical under the relabeling. Induction proves both guarantees, even if some gap times differ. This construction is existential. The [direct decoder](address.md#erasing-the-distances) also bounds the number of cheap acceptance lists without the totality assumption.

## Replay

Run `python3 -B shrink.py` in this directory. [The test](shrink.py) uses [the direct simulator](replay.py) on 80 random tapes with stalling walls and all binary words at each selected length zero through five. Keep the walls in addition to the ball, use budgets $`0,1,3,6`$ and try a small dictionary of shorter gaps with identical tables. Run the original unit transitions again on the changed physical tapes. Check the entire sequence of changed locations up to halt or first overrun, including rewrites, and compare answers or overrun. Exclude runs infinite before either stopping point. There were 1,308 halts and 645 overruns compared, including 1,811 comparisons on strictly shorter tapes. Across the 320 tape and budget combinations, 307 shrank, removing 38,314 cells in total. The test uses available representatives without claiming minimality.
