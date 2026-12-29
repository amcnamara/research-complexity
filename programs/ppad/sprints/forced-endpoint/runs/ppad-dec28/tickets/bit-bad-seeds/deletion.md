# Deletion with unbounded failures in the pointer model

[Bit result](replay.md) · [Counting lemmas](Deletion.lean) · [Finite checks](check_events.py)

This is a separate test of [the missing-row exchange](../bit-three-to-one/exchange.md) at `2b89cf0f1af9475c1a7ffc09e79913031baa5163`. The input now supplies **both** proposals at a queried vertex of an arbitrary synthetic graph on $`2^k=2n`$ vertices with $`k\ge3`$. Correctness is required only on graphs with exactly three other answers of the same colour. There is no fixed-locality restriction on these input oracles. Let $B=p+4q+e$ count these whole-row probes. The random seed fixes all tests and decoding, has the same distribution on all inputs and may create arbitrarily many answers on failure.

There are two bounds. Success requires one accepting target name and a correct report from it.

* If the report is just the bit, pointwise failure at most $`\epsilon`$ implies $`4B\ge(n-2)(1-2\epsilon)`$.
* If the report must be an actual input answer, pointwise success at least $`\delta`$ implies $`4(B+1)\ge(n-2)\delta`$. For this bound even a source promise of **three red answers** suffices.

In each case single-answer correctness concerns the entire target graph. A chosen endpoint is never supplied. The second conclusion is about full labels. With red inputs alone, the bit is constant.

## Tests and controls

Condition on a seed. It suffices to have deterministic tests with the following guarantees.

1. Each name may use up to $B$ probes to test acceptance and report a bit or label. On success exactly one name accepts and its report is correct.
2. On the single-path controls defined below, some name accepts. No success probability, uniqueness or accuracy is required there.

To see the second condition, extend the preprocessing, each pointer tree and the decoder to all histories within budget. At a prefix with no promised continuation use a fixed default. For a fixed setup and seed this defines total proposals even on a control. For a nonzero target label, check both incidence equalities and the report. If the setup or source is invalid, one auxiliary name accepts after at most three evaluations and gives any report. For a valid source the finite path from zero has another endpoint. The extra name rejects on good promised runs. This uses no certificate of uniqueness and does not assume the reduction maintains its promise on controls.

Use all $n$ red vertices $R$, the blue source $s$ and $n-1$ other blue vertices as spares. Take **every derangement** $f$ of $`R\cup\{s\}`$. This is a nonempty family, for instance it contains the long cycles. Write $`t=f^{-1}(s)`$. The control $`I_f`$ keeps the arrows of $f$ except $`t\to s`$. Spares are loops and missing proposals use self. This leaves a single path from $s$ to $t$ and possibly cycles. On each control fix one accepting name for this seed, arbitrarily among all accepted names. Retain its probe set $`Q_f`$ and report. This is a choice in the proof, made just once per control, before varying the deleted row.

## One ordered choice gives two promised graphs

Take $`r\in R\setminus\{t\}`$ with $`u=f(r)\ne t`$. There are at least $n-2$ such choices for every $f$. We have $`u\notin\{s,r,t\}`$. Exchange rows $t,r$ to make $g$ with $g(r)=s$ and $g(t)=u$. It is still a derangement, fixes the first step from $s$ relative to $f$, and $`(f,r)\mapsto(g,t)`$ is an involution on ordered choices.

* **Red graph $J$.** Delete $`r\to u`$ from $`I_f`$, equivalently $`t\to u`$ from $`I_g`$. There are sources $s,u$ and sinks $t,r$, whether the opening lies on the main path or in a cycle. Relative to the two controls only rows $`\{r,u\}`$ and $`\{t,u\}`$, respectively, change.
* **Blue graph $D$.** Order all $n-1$ red alternatives other than $t$, including any ineligible one. Identify their positions with the cyclically ordered blue spares. At the position of $r$ take the three consecutive distinct spares $a,b,c$ starting there. In $`I_f`$ add $`t\to a`$ and $`b\to c`$, replacing the corresponding defaults. The three answers are $a,b,c$. Only $t,a,b,c$ change. A given spare belongs to at most three of these triples for fixed $f$.

Both graphs are fixed before sampling the seed. The cyclic assignment avoids choosing a favourable completion after seeing any test.

## Counting one event per seed

Call a choice hit from $f$ if $`Q_f`$ contains $r$ or $u$. A hit from $g$ uses $t$ or $u$. If neither occurs, both chosen names accept on $J$ with all replies unchanged. On success there they must coincide. With the same name, same seed and same input $J$, their entire deterministic runs coincide, including the probes and reported answer.

**Bit.** On success on $J$ with both hits absent, the run from $f$ reports red and it omits $t$, since the run from $g$ omitted $t$. Unless it probes a member of the blue triple, it therefore replays on $D$ as a red answer. This contradicts success on $D$. Consequently **joint success** on $J,D$ requires a hit on at least one side or a spare probe from $f$ in the triple. In particular, no separate red-spare completion is necessary.

Write $C$ for the number of controls and $M$ for the number of ordered choices. Count for one fixed seed. Each red probe from a control can hit at most twice in its own direction, once as $r$ and once as $u$ by injectivity. It accounts for at most two more choices by the involution. A spare probe pays for at most three choices, and a probe at $s$ pays for none. Thus at most $4BC$ choices succeed jointly. On each choice, joint success has probability at least $`1-2\epsilon`$, without independence. Averaging gives

```math
M(1-2\epsilon)\le4BC,\qquad M\ge(n-2)C.
```

For $`\epsilon\lt1/2`$ this gives the first bound, which is trivial at larger error.

**Full label.** Use $J$ alone. Include the reported input label of each chosen control name in its set of marks, in addition to its probes. Use any fixed label for a malformed report. Suppose neither side hits and $J$ succeeds. The common report must be in $`\{u,t,r\}`$. The marks from $f$ exclude $u,r$ and those from $g$ exclude $u,t$. This is impossible. Each marked vertex pays for at most four choices as before. Therefore

```math
M\delta\le4(B+1)C.
```

The indicator of joint success or of full-label success is counted only once per ordered choice. One seed could fail on all red deletions and print exponentially many answers on every one of them. Such a seed contributes zero successes throughout. There is no need to truncate the number of answers on those inputs.

## Consequences and limits

For [Ghosh, Goldberg and Hollender, v1, open problem 1 and Definitions 2.5, 2.7 and 2.8](https://arxiv.org/pdf/2612.13114v1#page=3), consider the following randomized variant of a promise-preserving many-one reduction from End-of-Line to Unique-End-of-Line. For each source instance, with probability at least $`\delta`$, the target meets the uniqueness promise and its solution decodes to an actual source solution. Even that joint event can have arbitrarily small probability on some input when only polynomially many probes in $k$ are allowed.

Indeed the synthetic sources above have reciprocal nonself edges and default self, so their nonzero solutions under the disjunction in Definition 2.7 coincide with the stated endpoints. For the target test that disjunction itself, including the possible outgoing failure at zero. If the required $`P'(0)=0\ne S'(0)`$ fails, an auxiliary name suffices. Otherwise a failed first edge makes zero a solution, or the valid first step forces another solution. Thus the control argument still applies. If a pointer table of target width $h$ is produced by depth-$a$ trees per bit and a decoder costs $a$ probes per output label, take $B=4ha+a$. Here a source bit costs at most one whole-row probe. With $h,a$ polynomial in $k$, this rules out even inverse-polynomial success in $k$, allowing unrestricted failure multiplicities.

This is a quantitative randomized black-box consequence. For the single Boolean oracle version one can repeat [the earlier block argument](../bit-three-to-one/exchange.md#full-search-and-the-external-question) at the same revision. Enumerate clocked machine pairs with finite random tapes and an inverse-polynomial threshold in $k$ for each. At a fresh width use disjoint blocks for the two pointers, with $`1^k0`$, the vertex, direction and output index. Hold all other oracle replies fixed as previously frozen or zero. For a large enough $k$ evaluation and decoding budgets, over all seeds, violate the full-label inequality at that threshold. Fix a red three-answer block with smaller success and freeze all oracle strings through the maximum queried length for construction, every possible target evaluation and decoding on every tape, and through the length of this block. The clocks and explicit circuit pins bound this length. Later blocks begin beyond it. No ordinary polynomial-time class separation follows.

The pointwise success convention adds the target promise to the successful event in a decision-tree model like [Göös et al., v3, Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13). Compare [Jain et al., v2, Definition 2.11](https://arxiv.org/pdf/2401.12604v2#page=14) and [Kiselev, CCC 2026, Definitions 2 and 3, end of Section 2.1 and Theorem 13](https://doi.org/10.4230/LIPIcs.CCC.2026.42). Kiselev's distribution evaluates simultaneous validity over the target solutions. For restricted families the mapping into the target family is required of each component reduction. Here the uniqueness promise itself may fail on the bad seeds. The direct count uses no general derandomization theorem.

**Printed access.** The [one-row encoding](../bit-three-to-one/printed.md) of the earlier ticket gives the corresponding linear *record* bound at locality eight. The [address encoding](../bit-three-to-one/bits.md) also allows fixing a canonical address separately for each field value. Each bit can then be simulated with at most one row probe, yielding only order $`N/\log N`$ bit probes by this simulation. Individual transcript masses from the earlier proof need not control a union on bad seeds. We make no linear-in-bits assertion about that particular address encoding with arbitrary failures. The [new printed proof](replay.md) treats the full exact-three promise directly, using another subfamily.

## Verification

[Deletion.lean](Deletion.lean) checks the two implications about hits after replay, the bound for a union covered by charged choices, and averaging over seed weights. The construction of the involution, the coverage assumptions from the named transcripts, cyclic spare incidence, and the oracle interpretation are supplied by hand. The printed axiom lists are `propext`, `Classical.choice` and `Quot.sound` at trust zero on Lean 4.19. [check_events.py](check_events.py) verifies all changed rows, answer sets, paired controls and per-vertex incidence inequalities for $n=4$ through $7$, including relabelled non-power-of-two examples. The 84,636 directed choices include opening cycles.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bad-seeds
python3 -B "$d/check_events.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Deletion.lean")
```
