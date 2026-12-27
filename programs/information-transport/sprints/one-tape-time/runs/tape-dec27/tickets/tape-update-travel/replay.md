# Executable tests for the joint budgets

These are author tests of the [construction](travel.md) at `83fe75adaadc04108ea98028d338133211476ac5`, the [divider obstruction](cost.md) at `0a8e278826e28d0cb4684218f60e8fa4141b8839` and the [outside-site comparison](spread.md) at `c9296bd913dc9cd83851e8ae86b8909eef3f1c1a`. Run with assertions enabled from this directory.

```sh
python3 -B scans.py
python3 -B checks.py
```

## Unit steps with held input

[scans.py](scans.py) closes a table on 187 nonterminal state and symbol pairs before specifying any sizes or scripts. It implements the distributed increment through the sweep, the return on a miss, the hard cutoff, and an independent read of one probability field. Each step uses the local state, one symbol and at most one fair bit. The simulated input stays paused. The harness supplies delimited fields and the current bracket and measures the state transitions externally.

The first implementation tested the slot carrying the left boundary. The first scripted success exposed that error. The corrected `boundary` state passes through that slot before any offers. All offers are strictly interior, as required by the proof.

* The 114 counter and sweep scripts include sparse groups, coincident successive bases, a displaced left boundary, an empty interior, a last permitted success and timeout. The small exhaustive carry traversals use scaled group widths one and two. Three scripts use the actual $`q=D=9`$ for $`d=1`$. The replay checks each bit's carry count, the final counter and overflow flag, exact offer consumption, and that every interior slot's first mark provided a choice on each tested path with a complete miss.
* The fraction reader tests every bit string of lengths one through five and every padded sequence of fair tosses of twice that length, including ties. For all 62 fields, counting ones across these 37,448 paths gives exactly the required numerators.
* Across the two tests the table took 75,883,324 local steps, including 75,665,025 moves and 758,494 genuine choices. Positions used for offers did not change.

## Arithmetic and adverse paths

[checks.py](checks.py) tests the proof at a higher level. It does not simulate the unit steps above.

* Check every nested endpoint pair from every certified old interval for four small parameter choices, allowing arbitrary estimation errors. All 798,858 modular differences agree with direct differences. The 168,846 passing checks include 4,337 with wrapped residues. As a negative control take $`B=1`$, old block size four and endpoints zero and ten. Modulus eight falsely passes this interval. The construction uses sixteen there.
* Count first-success weights exactly for 6,945 choices of interior size and target section. On the 5,022 cases with excess at least the target size, verify the [stronger weighted saving](formal.md#progress-by-summing-all-possible-pivots).
* Check the time exponents and scratch sums on 5,930 rounds across lengths up to 32,767. Decode both extreme integer head counts strictly inside the allowed estimation error in 5,120 field tests, then check the interleaved prefix. These are deterministic endpoint tests of the rounding rule.
* Exercise 34 prescribed sequences of comparisons at the proof parameters. Ten deliberately bracket a wrong final slot with valid size certificates at every round. The final literal comparison rejects all ten. The tests omit repeated tied comparisons that leave the bracket unchanged.
* On seeded trees of depths one through seven with nonuniform divider probabilities, including some with a certain root, check 2,906 instances of the odds contraction by exact rational arithmetic.

The earlier [local directory test](../tape-update-choice/checks.md) at `85f852c1bf7aee3ae7ca392739aadeb13dc4058c` uses a literal row comparison after the one-stage search. The present construction instead copies the small payload after checking the number. The local table here covers the repeated operations in the outer search. The larger control that moves flags between trials, performs arithmetic, copies fields and calls the directory is a hand construction. No end-to-end runtime was inferred from a sample of paths.
