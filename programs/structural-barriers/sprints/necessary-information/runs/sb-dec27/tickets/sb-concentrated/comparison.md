# Concentrated readers, compact queries and verification

**Candidate for the barrier obligation.** The [construction](transfer.md) removes the distribution requirement on the supplied reader. The row, column and payload order condition remains. In particular an optimum gap between linear and order $`ma`$ in this regime would force **every** linear reader on the cheap side to violate that order. The statement concerns fixed controls with common, size-dependent preparation. It does not apply a time bound to the preparation. Priority and independent verification remain open.

## Three places to store the correction

I developed the [parent transfer](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/transfer.md) and its [local description](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/local.md). This is a continuation by the same researcher. The only mathematical result imported into the new upper bound is the local description, with the full profile and machine conventions of the [assigned model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile).

Write $`R=a^{3/4}(\log_2 a)^3`$ and $`L=2^{a-\lceil24\log_2 a\rceil}`$. The spatial load $`\kappa`$ in the parent is the maximum number of earlier row requests on the zero prefix in any of the designated work intervals of length $L$, divided by $L$ and raised to one if smaller.

| Placement | What selects the data | Movement guarantee through halt |
|---|---|---|
| In address order | Live signed row, with an appropriate layout | $`O(mR)`$ for the XOR alone by the local description. A common entry can still be needed. |
| Beside the simulated work head | Intervals touched when the corresponding earlier slots are first requested | $`O(m\kappa R\log a)`$ for the full decision by the parent. Concentrated requests can make this estimate vacuous. |
| Beside the starting head of a prepared copy | The actual first one, preceded by a known zero history | $`O(m\sqrt{aR})`$ for the full decision by the new transfer, including concentrated requests. |

The last construction has a tradeoff. For integer $`\lceil R\rceil\le G\le a`$ use strips of at most $`H=\lceil m/G\rceil`$ requests and the same threshold on requests plus work moves within a group. Then $`HR=O(m)`$, so the same proof gives
```math
 O\big(m(G+aR/G+\log a)\big).
```
The two main terms charge walking past complete source copies and transporting the address inside one copy. Balancing them gives the stated choice. Uniformly dispersed runs can retain the better bound of the parent. Even in a very dense interval there is no inference that any particular spatial implementation **must** cost its upper bound.

## Explicit adverse readers

Use the [parent embedding](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/tail.md#embedding-in-the-full-profile) with the common string $F$ identically zero. On the leading-zero half, the first $a$ data columns all equal low-digit parity in one table and its complement in the other. They vanish on the next quarter. Give all data columns distinct singletons in the last quarter, zero elsewhere except for that parity rule. Every joint test of order at most $`\lfloor a/2\rfloor`$ involving an active column leaves a free parity digit on the changed half. The named joint patterns agree and the usual digit, zero and distinctness arguments give the other observations. These tables have linear gate cost. Use the sign, mirror, one-hot and parity checks, a shared tree to extract digits, and polynomially many gates in $a$ to test the formula and singletons. The payload alone needs linear cost.

Put mirror pairs next to each other with sign zero first, in increasing row order, then the corresponding paired columns and the payload. There are $`4m`$ physical row slots. Both examples below are actual fixed readers with $`O(m)`$ movement. They use a separate scratch track at a marked work site for a binary countdown. Keep a tag on the highest one. Subtract at the low end, walking through trailing zeros and back. If the highest one was consumed, the new highest one is its predecessor, or the counter has just reached zero. For $v$ consecutive decrements from $v$ to zero the number of outward steps is
```math
 \sum_{i\ge1}\lfloor v/2^i\rfloor\le v.
```
Returns cost the same and the counter tests zero locally. All copies of a counter share the one physical work head.

* **One busy interval.** Count down from $`4m`$, at home before every fresh request. The first one determines its index by the remaining count, obtainable by copying and subtracting locally. Require even index, a second one immediately next and all other row bits zero. In this order dividing the index by four yields the row and the next-lowest bit gives the sign. Reject if there is no hit. The home interval contains $`2m`$ earlier requests.
* **Alternation.** Use successive phases of $m$ physical slots each. In phases one and three count at home. In phases two and four take a fresh bit per work cell on an outward sweep of $m$ cells. Between the second and third, on the zero history, sweep back through home to a mark $m$ cells on the opposite side and return. This creates a pause of $`3m`$ moves with no fresh supplies. The two countdown phases still put $m$ earlier requests at home. On a hit at home use the phase and counter. On a hit away from home, mark the site and recover its index locally. For this, partition each outward sweep into aligned intervals of power-of-two length at most $`m/a^2`$ with the start index in a short prepared header on another track. Count the distance back to that header with a mobile $`O(a)`$-bit register for $`O(m/a)`$ moves. Combine with the phase and header. The index determines how many row symbols remain, so the same checks can finish with a local countdown. There is no need to transport the full index back to home.

After either hit, at the site with the index, check the column pairs, sign and uniqueness, and evaluate the digit, constant, parity or singleton rule with local polynomial work in $a$. Count down the $m$ payload bits and check parity and the actual marker. An early marker or any excess rejects. The extra moves from initialization, the possible round trip, the residual row countdown and all checks are $`O(m)`$ on every finite word. The count at home implies $`\kappa\ge m/L\ge a^{24}`$ for both readers. This witnesses a real loss in the previous guarantee, even though the examples themselves have easy target readers.

## Why the compact lookup test survives

The parent [compact lookup](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/tail.md) also uses **hard** common strings $F$ in the second half. On the quarter $`10i`$ its signed query asks whether $`F_i=\beta`$. Starting with a public compact query in a small work window, fixed starting state and position and query-independent background, the parent gives $`\Omega(ma)`$ movement for some strings with an exact unary tail of length $m$, even with that whole tail available. A promise of that length permits a linear scan. Both original decisions have linear full readers.

Here a row prefix actually selects a translated work configuration. Once the prefix has passed, the work position, marks and source tape can depend on that prefix. Reducing this to the compact test would have to prepare those query-dependent conditions at the prescribed cost. The exact marker is still checked by the source on the transformed stream. In particular the new proof never replaces the live selector by a public binary input, uses the end of a promised tail as a free clock, or reconstructs a common entry from the XOR.


## What crosses a boundary

[Pighizzini, May 8, 2009, Section 2, pp. 4–5](https://arxiv.org/pdf/0905.1271v1#page=4), [journal record](https://doi.org/10.25596/jalc-2009-107), describes state sequences at a boundary, local compatibility and splicing of computations on an off-line tape. A repeated local state and symbol during stationary steps can be handled there by shortening the stationary computation. Two distinctions matter here.

1. Even with identical work crossings, the two sides may have left **different unread suffixes** on the separate input. The construction aligns the actual next slot with the simulated next slot. Preparation holds no part of the unknown suffix. The first scan consumes exactly the preceding zeros, then the simulation supplies just the zeros since the chosen checkpoint, holding the real hit fixed. Every work step while input is paused is charged, including traversal past unused copies.
2. While stationary on work, a reader can pass fresh input symbols. The guard in [the proof](transfer.md#one-live-continuation-and-exact-rejection) counts fresh supplies only. Repetition would permit pumping the intervening input on an accepting path, violating the required length. This uses exact recognition. A repetition on the work side alone gives no license to delete arbitrary input from a rejecting run.

The [tape reuse comparison](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse/result.md) records input positions and work information for substitutions in a lower bound with blank initial work. Here a deterministic common history allows initialization at multiple positions, and there is only one real suffix to join. The [single-tape declarations](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Machines/Turing/SingleTape/CrossingSequence.lean#L234) found in the library search do not verify the combined model used here.

## Nearby methods and priority

* [Bennett, 1989, proof of Theorem 1, p. 768](https://www.math.ucsd.edu/~sbuss/CourseWeb/Math268_2013W/Bennett_Tradeoffs.pdf#page=3), [SIAM journal record](https://doi.org/10.1137/0218053), stores intermediate configurations and recomputes segments in a reversible multitape simulation. [Buhrman, Tromp and Vitányi, April 19, 2001, pp. 6–8, Theorem 1](https://arxiv.org/pdf/quant-ph/0101133v2#page=6), [journal record](https://doi.org/10.1088/0305-4470/34/35/308), analyze reversible simulation with a variable number of checkpoints. Replaying from a saved configuration is established. Here the preparation can contain all checkpoints along one common prefix, the time coordinate counts fresh inputs plus work movement, and the cost includes the one-head walk to the chosen copy and its correction data.
* [Küçük, Say and Yakaryılmaz, December 13, 2013, Lemma 1, p. 5](https://arxiv.org/pdf/1312.2268v2#page=5), [journal record](https://doi.org/10.1142/S012905411440019X), count state and advice-head positions at a fixed input position. In this proof, a writable work configuration is preserved through the join. Recording its head position and state alone could lose the countdown digits.
* [Vitányi, 1985, Theorems 1 and 2](https://ir.cwi.nl/pub/2499/2499D.pdf#page=2), [journal record](https://doi.org/10.1016/0020-0190%2885%2990020-1), studies one-head on-line simulation of a queue or two pushdown stores. Responding to an operation stream has different obligations from deciding one word. The present construction can postpone every effect of the zero prefix until the first hit.

I checked the local program and historical records, formal declarations, academic index and primary sources for crossing sequences, prefix discrimination, single-head simulation, advice, checkpoints and sparse requests. Some semantic vectors were stale. The [graph scope](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/graph/knowledge/README.md#coverage-and-attribution) includes the November 10, 2026 S2AG CS v2 subset, arXiv version 316 with local updates through December 25 and July 2026 Crossref-to-arXiv matches. Abstracts in the CS subset start in 2018 and citation links require a citing year from 2020 and two covered endpoints. In the order Pighizzini, Bennett, Buhrman et al., Küçük et al. and Vitányi, the reference and citation searches found 12, 149, 10, 4 and 0 incoming records in that subset and no outgoing records. I used the journal identifiers and available preprint identifiers. These totals exclude much early work. I did not establish equivalence across editions or priority for the combined transfer. No external theorem is needed by the new simulation.


## Verification and replay

[Restart.lean](Restart.lean) checks nine results with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The `#print axioms` reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

* `span` and `copies` bound the span inside each bin and the number of nonempty bins. `strip_rank` accounts for earlier flags before the hit. `blocks` bounds how many complete blocks intersect the address interval. `balance` checks the integer inequality for the two main costs.
* `restart` checks replay for any deterministic per-symbol transition, including a hit at the first slot of a copy. `slot_unique` proves that adding the common column offset preserves distinct residues in the allowed range. `verdict` and `joined` check the last-bit operation and its composition with replay. They allow an arbitrary selector parser returning either failure or a key and a combined sign. The source must be exact and the correction must equal the entry XOR on proper selectors at the right length. No hypothesis on the correction is used on other words.

The per-symbol transition abstracts all work between fresh requests. The parser, source realization, choice and accessibility of correction records, guard, one-head implementation, total move bounds and asymptotics remain hand arguments. The local description is a prior candidate, also subject to independent review.

[traces.py](traces.py) imports the [parent finite tables and records](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/profile.py). It checks 13,288 named sets for base and doubled counts on a six-digit pair with six changed columns. It translates and independently replays every prefix within every group, comparing the whole work configuration at each join, including later slots. The zero path uses unit moves. The suffix test uses a direct source verdict and one-bit lookahead. It checks the interface, with no claim to simulate compiled movement or certify asymptotics. The finite block size is eight and the bin widths are stress parameters.

| Blank trajectory and mirrors | Most earlier hits at a cell | Groups for $`H=17`$ | Skipped bins | Groups without earlier slots | Maximum replay charge |
|---|---:|---:|---:|---:|---:|
| Countdown, adjacent | 128 | 45 | 0 | 0 | 16 |
| Countdown, interleaved | 128 | 43 | 0 | 12 | 16 |
| Alternation, adjacent | 64 | 38 | 11 | 0 | 16 |
| Alternation, interleaved | 64 | 36 | 11 | 12 | 16 |

In each row the test covers 11,008 signed queries at each of two parities and 4,241 malformed trials, including selector damage, every truncation of three positives, extensions and a further 100,000 zero bits. The interleaved layout permutes and flips digits. Both shuffle columns and vary sign and copy order. Additional replay tests use widths one and 51, and 2,048 on the countdown for a single group.

Run from the repository root with the adjacent math checkout prepared.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-concentrated
git diff --exit-code b681e04a050a302e7a4c9d8df8ec89e16e7f1d24 -- "$D/../sb-profile-access/profile.py"
python3 -B "$D/traces.py"
F="$PWD/$D/Restart.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Close the request concentration question subject to independent review. A distinct test would keep the three physical parts in order and allow an arbitrary permutation of earlier signed rows. The missing step is how to place the records for a short chronological interval when it can touch every digit block. Charging every block to each interval would lose the movement bound. That accounting failure gives no separation at the optimum. No conclusion about general decision classes follows.
