# How much updating has to be allowed?

Keep the [same forward tester](interface.md) and the [same row lengths](rows.md). Write $`D_{\rm short}`$ for the ordinary matching between adjacent blocks. In this note equivalence of tests means equivalence of their $`\mathcal A`$ assertions and, separately, of their $`\mathcal J`$ assertions. [Reflection](interface.md#reflecting-a-forward-computation-on-its-actual-stream) gives the corresponding length and finite soundness equivalences.

## Only one bit may change, at a known address

Use a cap $`0\le b(t)\le t`$ computable in polynomial time and logarithmic work from $t$ in unary. Impose the following extra rule on $`D_{\rm short}`$, calling the result $`Y_b`$. During block $i$ the **only** place the old and new rows may differ is column $`i\bmod w(t)`$, and even this is forbidden when $`i\ge b(t)`$. Indices start at zero. Thus the entire update schedule is fixed by length. The inequality need never occur.

| Cap | Pointwise assertion | Joint assertion |
|---|---|---|
| $`b(t)=O(w(t))`$, including zero | $A(g)$ | $J(g)$ |
| $`b(t)=\lfloor t^{1/d}\rfloor`$ for any fixed positive integer $d$ | $`\mathcal A_{D_{\rm short}}`$ | $`\mathcal J_{D_{\rm short}}`$ |

**First row.** The repeated-word encoding in [rows.md](rows.md#from-an-immutable-word-to-a-repeated-stream) has no changes. It gives the implications to the raw assertions. In the other direction updates are confined to the first $`\lceil b(t)/w(t)\rceil`$ sweeps, allowing a partial last sweep. A constant bound on the **number of sweeps with updates** need not bound the number of different intermediate rows. Instead supply the scale, the entire initial row and exactly $b(t)$ bits, one **new value** per allowed update. They specify one legal stream. To fetch column $j$ in row $i$, find the last $`a\lt\min(i,b(t))`$ congruent to $j$ modulo $w(t)$. Use update $a$ if present, and otherwise the initial bit. All lookups use logarithmic counters and rescans. This is a cover by singletons in the [group construction](rows.md#from-a-stream-to-one-word-describing-a-group), computable in both directions on admissible words. The same timer works with a larger fixed exponent for the $`O(L(t)^3)`$ bits. For this family an effective constant in the cap bound can be built into the reduction for the fixed test. It never has to be inferred from an arbitrary test description.

**Restriction.** For every such $b$, the full matching assertions imply those for $`Y_b`$. On input with matching, an error tester for the full domain simulates the restricted tester and checks the additional rule directly on every pair, saving a halt and checking through the end if necessary. Reject every failed check. Counters need logarithmic work. For pointwise use, dispose of invalid inputs directly. Cleanliness agrees at every length. This argument uses a restriction checkable by the forward machine. An arbitrary semantic subset would not justify this step.

**Second row, reverse.** Replace a block with a sweep. For original parameter $t$ use

```math
T=(t+2)^{16d^2},\qquad W=w(T),\qquad
tW\le b(T)=(t+2)^{16d}\le T.
```

Indeed $`L(T)\le (16d^2+1)L(t)`$, so $`tW\le 17^3 d^6(t+2)^4`$. Use $`3^{16d-4}\ge17^3d^6`$ by induction from $d=1$. Thus $`N(T)`$ is a strictly increasing polynomial stretch in the unary size, even for small $t$.

Pad all original rows on the right by zeros to width $W$. To go from $u$ to $v$ use $W$ blocks. After $j$ blocks the first $j$ columns come from $v$ and the rest from $u$. At block $j$ of the sweep the designated pair is exactly $`(u_j,v_j)`$. Repeat for each successive original block and then keep the final row constant through block $T-1$. This gives a $`Y_b`$ stream at the stretched length.

Conversely a forward tester at $N(T)$ checks the image length, zero extension in every row and equality within all pairs in the tail after the first $tW$ blocks. Reject other lengths. During each sweep feed only the designated pair at each $`j\lt w(t)`$, in order, to the old tester with its original binary length, endmarkers and bounds. Retain the current bit during stays. This uses only counters in addition to the simulated tester. On any guarded stream the old designated bit is the bit at the **start** of the sweep, and the new one is the bit at the **end**, since that column cannot change elsewhere in this sweep. Adjacent sweeps share their boundary row. Consequently the fed stream passes $`D_{\rm short}`$. [Cuts.lean](Cuts.lean) verifies both local sweep statements. Finish the checks even if the old tester has stopped. Simulate trailing stays on the old right marker if needed.

The construction realizes all and only the original errors at corresponding lengths. Through any horizon $h$ take the largest $t$ with $`N(t)\le h`$ and query through $N(T)$, or accept when no such $t$ exists. The affirmative polarity is unchanged. For individual queries use the deterministic expansion, accepting untyped or unmatched inputs directly. Global cleanliness and clean prefixes are preserved. Time is polynomial per fixed description, and the simulation uses squared-logarithmic work. This proves both entries.

For comparison, require at most $a(t)$ **changed blocks** at arbitrary places, with all columns then permitted. The same table holds with the first row replaced by **bounded** $a$. Indeed $a+1$ distinct rows suffice for a bound of $a$ changed blocks. Use [the list argument](rows.md) with the streaming count of changed blocks imposed as an extra check. The constant-row converse is unchanged. For $`a(t)=\lfloor t^{1/d}\rfloor`$ the cyclic construction already meets this bound and the extra check is again forward. No assertion about intermediate growth follows just from these two rows.

## A limit for literal generation from one word

Fix a scale and a nondeterministic machine with a two-way immutable binary seed of length **at most** $s$, separate scale information, and a write-only append stream. Require both of the following.

* Each successful path produces a complete admissible stream at that scale. There is no subsequent filter that can inspect the emitted stream.
* Every admissible stream is produced by some successful path on some seed.

Include in a cut record every mutable register, head location, scanned work prefix, resource meter and clock needed to resume. Include any changing choice of scale or length information. Exclude only the fixed scale, immutable seed and past output. Require at most $`2^B`$ records per seed at each of the cuts used. Under polynomial time in length $m$, a polynomially bounded seed and squared-logarithmic visited work on fixed tapes, $`B=O(L(m)^2)`$. A polynomial choice of auxiliary horizon costs just another logarithmic counter. There is no second long immutable string.

**Cut estimate.** Suppose at $d$ specified cuts there are $d$ independently prescribable rows of $w$ bits each. At each cut, a prefix from one prescribed output joined to a suffix from another fails the test whenever their rows at that cut disagree. Then

```math
dw\le s+dB .
```

For each prescribed tuple select one success and record the seed once and the configurations just after the specified output positions. If two successes agree on seed and the configuration at any one cut, the second continuation can follow the first prefix with its original timing and budget. The resulting success must still be admissible. That one row must therefore agree. The entire recorded vector distinguishes all tuples, so

```math
2^{dw}\le (2^{s+1}-1) (2^B)^d \lt 2^{s+1+dB}.
```

This proves the estimate by integrality, including variable-length seeds. It adapts the accepting-path splice of [Glaister and Shallit, Theorem 1](https://cs.uwaterloo.ca/~shallit/Papers/nfa.pdf#page=2), charging the **same seed only once** across many cuts. [Cuts.lean](Cuts.lean) checks the injection and integer bound given splicing, rejection on a mismatched row and the finite counts.

**Adjacent rows.** Cut between blocks $i-1$ and $i$ for $`1\le i\lt t`$. The two halves expose precisely the two copies of $`r_i`$. Use the following independent prescriptions.

| Admissible outputs | Number $d$ of cuts | Prescription |
|---|---|---|
| $`D_{\rm short}`$ | $t-1$ | All internal rows |
| At most $k(t)$ distinct rows | $`\min(k(t),t-1)`$ | First $d$ internal rows, repeat first and last to fill the ends |
| At most $a(t)$ changed blocks | $`\min(a(t)+1,t-1)`$ | Same, using at most $d-1$ changes when $`d\ge1`$ |
| $`Y_b`$ | $`\lfloor\min(b(t),t-1)/w(t)\rfloor`$ | Internal rows after full sweeps, starting from zeros and holding after the last sweep |

Here $k(t)$ is positive. Empty cut sets give a vacuous bound. Since $`L(N(t))=\Theta(L(t))`$, $`w(t)=\Theta(L(t)^3)`$ and $`B=o(w(t))`$, the seed must contain at least $`(1-o(1))d w(t)`$ bits. No fixed polynomial stretch of the raw query can provide this if $d$ is unbounded, even along a subsequence. This gives a sharp cutoff for this particular use of seeds in $`Y_b`$ at $`b(t)=O(w(t))`$, by the first row above. For unrestricted matching one can indeed store just the internal rows and guess the two unshared endpoints bit by bit. For a constant number of distinct rows the list construction suffices.

The literal paired history already has length $`2tw(t)`$. For example at $`t=2^{24}`$ this is 65,531,805,696 bits and the entire raw budget even at $`t^{16}`$ is 57,066,625 bits. The cut argument goes beyond the printed length comparison because it allows nondeterministic expansion and sharing.

**Repeated visits.** For the [walk test](https://github.com/amcnamara/research-complexity/blob/307447e38aa18fbffe76052aee14587989f7acb9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-onesided/guards.md#a-fixed-test-for-arbitrary-patterns-of-logarithmically-many-crossings) take $t=2h$ steps and the common header $`11\,0^{t-2}`$. Move right $h$ times and left $h$ times. Read before each move. Cells zero and $h$ carry zero. Prescribe the $h-1$ bits on cells one through $h-1$ freely. Each cut is crossed at most twice, including the final left move. After the first $h$ records every prescribed bit must be repeated in reverse order after the turning cell. A splice with even one changed bit on return fails the test. Using one cut gives $`s+B\ge h-1`$. Even cubic-logarithmic **mutable** work and a cubic-logarithmic seed do not suffice for literal generation of all chronological transcripts.

**Scope.** These are limits on generating all guarded streams in the specified order by successful paths. They still apply if the machine chooses a schedule nondeterministically. They do not rule out deciding that *some* error exists without printing those streams, changing the representation, or using a separate global check. A literal history of a particular fixed computation might be highly compressible. No lower bound on short proofs or on the recognizers follows.

## Replay

[cuts.py](cuts.py) checked 4,108 sweep expansions and found 92 accepted paths by exhaustive reverse checks at small synthetic widths. It also checked eight actual width examples at $t=2,T=128$, including a last spare-bit fault. The script checked 24,772 row splices, 21,845 walk splices and 10,010 length inequalities. The large scales use arithmetic bounds without materializing the full expansion.
