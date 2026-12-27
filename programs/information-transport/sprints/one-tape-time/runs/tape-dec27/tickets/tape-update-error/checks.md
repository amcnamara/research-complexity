# Replay and proof boundaries

These checks belong to the author of [the construction](labels.md) and [the probability bound](tiny.md). Neither argument has an independent verdict here. Run in this directory with assertions enabled and the repository toolchain.

```sh
python3 -B labels.py
python3 -B swaps.py
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Recovery.lean
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Mass.lean
```

## One fixed mismatch

[Recovery.lean](Recovery.lean) proves `Recovery.first` and `Recovery.full_domain` in Lean with `Std`. For a list of equally likely seeds allowing multiplicity, assume every distinct pair of tokens collides on at most a $`1/d`$ fraction. For any fixed expected and actual lists, and **any** Boolean decision rule on lists, the fraction of erroneous answers on rebuilding is at most $`1/d`$. Missing and extra tokens are allowed. The proof uses the very same seed at every position. Axiom reports are `[propext]` and `[propext, Quot.sound]` respectively.

For the application, give distinct tags to literal bits, complete compared chunks and any partial final chunk. A missing token is an end of list. Literal and partial data have disjoint injective codes. An extra tail may use literal bits. After the length gate, boundaries depend only on the parameters and input length. Decoding concatenates the raw data. The first group is known and can be prefixed by the decision rule. On the all-match branch that rule returns YES for the prescribed word. On failure the rule is the exact fallback. Different complete bytes have independent colors with four equiprobable values. Thus among the $`2^{512}`$ equiprobable tables the collision fraction of each distinct pair is at most $`1/4`$. This last count and the tape implementation are hand arguments.

[labels.py](labels.py) builds two small layouts, with two-bit chunks and $`(n,h,\text{palette size})`$ equal to $`(6,2,4)`$ and $`(8,4,2)`$. For each layout it tries every color table. It moves the header flag and recovers the consumed prefix length from the group and the physical slot. The original input offset is used to test the recovered length. It checks the raw string before any fallback computation.

* All 7,488 changed-chunk trials failed to recover exactly when the first unequal pair collided. Every possible first changed high chunk after the copied group and each of its replacements were covered. Some suffixes were also changed.
* All 272 matching trials, 20,480 proper truncations including 8,064 mid-token ends, 2,016 literal mismatches and 272 extensions behaved as required.
* Production length and size arithmetic passed for $`64\le n\le1024`$. The small layouts use the intended candidate length. Neither the general length gate on wrong guesses nor every low-level head movement is simulated.

## Reversible swaps

[swaps.py](swaps.py) supplies fixed pseudorandom bit strings to three local transition tables on the prescribed input for $`n=12,13,14`$ with seeds zero through two. Each step takes one bit, including setup. All three tables stop at the marker. The control tracks parity, so successful replay requires compatibility across boundaries. They test the map on trajectories, with no membership test.

* On blanks, a zero moves in the direction specified by the held bit. A one advances input. The test pairs units by states and exact displacement.
* Between two written walls, a zero moves the head and a one advances input. The test takes first hits of the midpoint in the first and third units of disjoint triples of hitting units.
* In the slow walk a move takes five consecutive zeros, with a reset after every move or one. The left wall changes on every departure from it. The test takes maximal visits in the right half including the midpoint after setup, leaving all changes outside.

In each case the test thins in chronological order and matches up to three pairs. It favors unequal durations, unequal consumptions and translations. It tries every swap mask on those pairs, re-executes on the new word with the actual permuted tosses, and decodes from the input spans, mask and resulting trace using the fixed rule for this mode. It checks distinct words for distinct masks on the same source, the ordered changes with symbols and positions, total durations and exact recovery of both strings.

| Selection | Masks | Exchanged pairs across masks | Unequal durations | Unequal bit counts |
|---|---:|---:|---:|---:|
| Blank | 72 | 108 | 108 | 0 |
| Pivot | 54 | 73 | 69 | 63 |
| Whole visit | 50 | 67 | 67 | 67 |

Every blank exchange translated its segments. Every whole-visit exchange straddled intervening edits. Pivot and whole-visit exchanges included 245 and 268 cuts respectively after nonadvancing steps, counting repetitions across masks. All 176 inversions passed. These fixed intervals test the local inverse. The selection count for arbitrary trees, local epoch boundaries at edits inside an interval, draining, exceptional blank tail and classification of false inputs are proved by hand.

## From an inverse to probability

[Mass.lean](Mass.lean) proves `Mass.stopped`. Its axiom report is `[propext, Classical.choice, Quot.sound]`. Give a finite list of distinct source toss strings, a list of descriptions and a target list per description. Require each encoded source to occur on its recorded target list, with a left inverse using the description, and equal toss counts. If each target list has total weight at most $K$, the source has total weight at most $K$ times the number of descriptions. Overlap across descriptions is allowed.

Apply the lemma at each truncation time $R$, using normalized halted paths of at most $R$ tosses. A run with $m$ tosses has weight $`2^{R-m}`$. The time cutoff, prefix freedom of stopped strings and soundness give $`K=\lfloor 2^R\eta_n\rfloor`$ for each chosen false word. The first two conditions turn these integer weights into counts of length-$R$ extensions. Equal lengths ensure the encoding stays inside the cutoff. Divide by $`2^R`$ and let $R$ increase. Every finite accepting run eventually contributes. This limiting argument, existence of the description and inverse, and their application to the actual machine are outside Lean.
