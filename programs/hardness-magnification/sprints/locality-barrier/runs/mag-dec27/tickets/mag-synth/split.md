# A disjoint charge for NOT gates on the exact slice

Let $`N=2^n`$ with $`n\ge1`$ and $`s\ge n`$. In a charged De Morgan decision DAG write $b$ for the number of AND and OR gates together, $q$ for NOT gates, and $z$ for constants. Use the [same decision and compact catalog bound](endpoint.md) with

```math
B=(s+1)(2\lceil\log_2(n+s+1)\rceil+3),\qquad
d=\left\lfloor\frac{N}{B+1}\right\rfloor.
```

**Transfer.** If a full binary lower bound $L$ holds for this same decision bit with a free predicate of its one output, then **every** such De Morgan implementation satisfies

```math
b\ge L,\qquad d<2^q,\qquad
b+q+z\ge \lceil L\rceil+\lceil\log_2(d+1)\rceil .
```

The first premise matches [Thistlethwaite v3, Theorem 1.1](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=4), with inner measure 2.2(a), whenever its slope and threshold conditions hold. In particular, for every fixed integer $`k\ge2`$, $`s=n^k`$ and sufficiently large $n$, take $`L=72N/35`$. The second bound alone holds also at $`k=1`$. It charges at least $`n-k\log_2 n-\log_2\log_2 n-O_k(1)`$ NOTs for fixed $k$. This is an additive separation of resources. It gives no improvement to the limiting coefficient because any fixed smaller slope already has slack. Artsemyeu's finite bound already counts the NOTs and cannot be added this way.

## Proof

1. Carry each De Morgan wire as a unary function of a previously available binary-circuit wire. Constants can use any input as a dummy, and negation composes with the unary map. For either binary De Morgan operation, absorb both unary maps into one arbitrary two-input truth table. The final predicate absorbs the last unary map. Fan-out preserves the same reference and each binary gate enters the count once.
2. Sort rows by decreasing integer address. The table $`P_i`$ with exactly the first $i$ positions true is cheap for **every** $`0\le i\le N`$. The endpoints are constants. Otherwise compare the address with $`N-i`$ using the predicate “at least”. At the last set bit of the threshold the predicate on that suffix is the corresponding variable. Moving toward the most significant bit, take AND with that variable for threshold bit one and OR for zero. This uses at most $`n-1`$ gates. The argument refers to row ordering only and introduces no sorting circuit.
3. For $`a+B+1\le N`$, the order interval between $`P_a`$ and $`P_{a+B+1}`$ contains $`2^{B+1}`$ tables. At most $`2^B`$ tables are accepted in total by the compact gate-list encoding. Pick a rejected intermediate table in each of the $d$ successive full intervals starting at $`a=0,B+1,\ldots,(d-1)(B+1)`$. The rejected points lie on one increasing chain interleaved with accepted endpoints. The endpoints by themselves would give no decreases.
4. Apply the descent argument from [Markov, JACM 1958](https://doi.org/10.1145/320941.320945) (see also [Jukna, §10.2](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=290) and [the Frontier rank proof](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/Circuit/Boolean/Inversion/LowerBound.lean#L17-L36)). Read the inputs of the NOT gates in topological order as a binary number, most significant first. Between comparable tables the first differing bit can only rise because all earlier negations agree. Equal ranks make every output monotone on that pair. Hence each accepted-to-rejected step strictly increases the rank. There are only $`2^q`$ possible ranks. This counts the same transcript throughout, including shared NOTs. Summing physical NOT costs of separate restrictions would be unjustified.

A control is the monotone predicate accepting only the all-ones table. Its accepted set is sparse and it needs no NOT. Removing the nested accepted endpoints invalidates step 3. Another control is a negated projection. The full binary model with a final predicate needs zero gates, while charged De Morgan needs one NOT. Absorbing the output sign relies on the outer predicate convention.

## Formal boundary

[ChargeSplit.lean](ChargeSplit.lean) uses a local straight-line model. Each step adds one available Boolean function. Existing functions remain readable, arguments may repeat and an output selects an available function. A semantic reference can be implemented by pointing to one occurrence of that function already available, by induction on the finite list of steps. Conversely any topological list yields such a derivation. This identification with ordinary circuits is a prose argument.

* `absorb` proves the conversion with exactly $b$ binary steps. `rank` proves the monotonicity and capacity assertions for a single-output shared DAG.
* `blocks` uses an injection of $`2^w`$ indices into each interval of width $w$, encoded by bits. `splitCharge` takes the full binary inequality, sparsity (no $`2^w`$ distinct accepted tables), all initial segments accepted and $`N>0`$ as explicit premises. For $`w=B+1`$ it gives the strict rank inequality and the integer-scaled additive inequality. The MCSP catalog, comparator and asymptotic substitutions above are by hand. This file does not import or certify either external project.
* Checked with the project pin Lean 4.19.0, using `Std`. The four `#print axioms` commands report only subsets of `propext`, `Classical.choice` and `Quot.sound`. The chain method is established. Priority of this slice calculation is open.

From the repository root, replay with

```sh
(cd lean && "$HOME/.elan/bin/lean" ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/ChargeSplit.lean)
```
