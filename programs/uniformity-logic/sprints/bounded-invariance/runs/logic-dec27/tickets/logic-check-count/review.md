# Preserving counts between blank histories and two-head words

**CHECK · [clock](../../../../../../OBLIGATIONS.md) · confirmed in both directions.** I checked [the forward maps](https://github.com/amcnamara/research-complexity/blob/843fa70730832fd2cb083357f68532803c49bb9a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-count/forward.md) and [the return](https://github.com/amcnamara/research-complexity/blob/843fa70730832fd2cb083357f68532803c49bb9a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-count/return.md) of `logic-clock-count` at `843fa70730832fd2cb083357f68532803c49bb9a`. The pin covers all 16 files and I verified their hashes. The verdict concerns the four exact-size correspondences below. Each uses one effective output description for every source size. I found no missing implication in these statements.

Write $`L(x)=\lceil\log_2(x+2)\rceil`$. A raw word is the entire binary string, including every position that goes unread. Count blank histories by legal indexed joint choices through the accepting stop, with time equal to the number of transitions. Distinct indices with identical effects remain distinct. Respect forced halts, including a possible immediate stop. All tapes start at zero. Each step reads, writes and moves all heads simultaneously, each by at most one cell.

| Distance at word length $m$ | Histories to raw words | Checked words to histories |
|---|---|---|
| $`\lfloor m^{1/d}\rfloor`$ for fixed integer $`d\ge2`$ | Unrestricted blank histories | Unrestricted blank histories |
| $`L(m)^2`$ | One-sided, at most $`cL(t)^2`$ visited cells per tape at time $t$, fixed positive integer $c$ | One-sided, at most $`L(T(m))^2`$ visited cells per tape |

In each forward case the deterministic verifier halts and respects its cap on **all** words. In reverse the cap applies only along the given word's run. Each direction gives mutually inverse polynomial-time witness maps per fixed description at strictly increasing, polynomially bounded, unary polynomial-time image sizes. The target count is zero outside that image. The review excludes literal polynomial identities, universal descriptions, labelling factors, other transfers and priority.

**Independence.** I froze my tests and exposure before the linked proof was disclosed. I had already reviewed the path, square-root, gap, forward power, forward squared-logarithmic, logarithmic and fixed-machine rate claims, the three-name successor encoding and two-variable spectra. I knew the row and padding methods and had seen summaries of related returns. That is substantial prior exposure. I did not recall auditing this precise indexed counting equivalence. My tests targeted duplicate effects, branches that meet again, extra spellings, truncated growth, terminal tape visits and gap charges, suffix multiplicity, stalled runs, timing and off-image acceptance.

## Forward direction

The essential distinction is between a legal sequence of **indices** and its sequence of configurations. Attach one tag for the state and actual instruction index or stop, with separate tags for any explicitly distinguished legal stops. Require equality of the full tag across each row before comparing effects. Use injective fixed-width block codes, canonical unused fields and a unique representation for every required blank, flag and delimiter. Recompute all constants with these codes. Even a source with no legal acceptance can use the same clocks with an empty set of acceptable stop tags.

Here is my uniqueness check using the [joint row interface](https://github.com/amcnamara/research-complexity/blob/8fbddf57e266da9570d301865d710ef3ff69ec3d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/rows.md). The first configuration is prescribed. For each tape the mark of its old head identifies exactly one read and one write. Check the **same joint instruction** against all reads, the state and any origin convention. Every new symbol is the specified write at the old mark and is unchanged elsewhere. The new mark comes from the centre or one of its two neighbours as specified by that instruction. A one-cell delay supplies the right neighbour. Exterior blanks handle the expanding case. In the bounded case check both ends and forbid a right exit even on the terminal move. Check all cells, including those never read later. Thus the indexed history fixes every row, and every passing pair certifies exactly that step. The state and alphabet are finite for the source, so the checks need fixed buffers and a mask of heads seen.

Both named heads start at the left marker and advance together onto the first symbol or the right marker. They use only state and symbols. After each validated row the trailer is at its start and the leader just beyond its end. Pair comparisons use the old end, reread on the immutable word, to limit the scan. Simultaneous bit steps preserve distance. Stop in place on a missing bit, before a clipped move can change this calculation. Each iteration consumes input or halts, and each check between moves is finite. No sensing is required.

### Fixed roots

Use the [power schedule](https://github.com/amcnamara/research-complexity/blob/1adb9660b57cfce23be8cfee0a02012f03d060d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock/clock.md). Put $`k=d-2`$, $`b=b_0+k`$ for the data width $`b_0\ge1`$ and $`C=(16b)^d`$. The header is $C$ synchronous zero bits. Row $i$ has $`r_i=2(i+1)`$ blocks, for positions $`-i,\ldots,i`$ and a delimiter. For a one-sided source keep the forbidden side fixed and mark the origin.

For width $r$ the $k$ one-hot tracks give base-$r$ digits, including the delimiter column. At the start all marks are in column zero. The old delimiter mask tells which digits are maximal. Reset the lower maximal digits, move the first nonmaximal digit's mark one column right and retain the rest. A saved previous bit and a first-column flag suffice. At overflow reset for another lap if one remains. Require identical data on each copy. The lap number in finite control and the digit value give successive ranks from zero to $`Cr^k-1`$. For $`k=0`$ there is one copy per lap. Even repeated bytes cannot choose a boundary. Only the last rank can switch to the next configuration or, for a stop, require immediate EOF.

The first row costs two leader-only blocks. Growth adds one leader-only cell before the simultaneous scan through the old delimiter and one leader-only delimiter after it. All copies retain width. Hence

```math
G(t)=C+Cb\sum_{s=1}^{t+1}(2s)^{d-1}.
```

Before an attempt at group $`i\ge1`$ the header and earlier groups have supplied at least $`Ci^d`$ bits, since $`s^d-(s-1)^d\le d s^{d-1}\le(2s)^{d-1}`$. The gap through that attempt is at most $`2b(i+1)\le16bi`$. At group zero the header covers $`(2b)^d`$. These paid prefixes bound the gap even on partial blocks, malformed growth and arrival at the right marker. The sum strictly increases and is $`O_{M,d}((t+1)^d)`$ for fixed source $M$.

### Squared logarithm

Use the [square schedule](https://github.com/amcnamara/research-complexity/blob/3352be8b3eb7c38c18ca76192e0b9983cd5e2000/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-square/square.md). Choose $`p\ge2`$ after the payload width so $`b=b_0+p\le p^2`$ and put $`D=2^p`$. Begin with $D$ synchronous zeros and a single selected zero timer block marked as the end. To grow from level $j$, copy selection flags, remove the old end, insert two unselected blocks after each selected block and append a selected end. This uniquely gives $`(j+1)^2`$ blocks and $`j+1`$ selections from $`j^2`$ and $j$.

Within a level the layout is fixed. The selected timer digits count in radix $D$ from zero to all maximal for exactly $D$ laps in control. This forces $`D^{j+1}`$ rows. Require empty timer payloads and zero unselected digits. The first new pair after the last lap is simultaneous for both possible actions, even at width one. Its new kind determines growth or the switch to history. Check the corresponding rule throughout that row. Only the old selections authorize inserts.

In history mode keep the layout, flatten $c$ consecutive cells per tape per block and check consecutive counts starting at one. Selected digits must be literal binary values, with every spare bit zero. Forbid overflow. The high digit must be one at stop, forcing $`2^{j-1}\le t+1\lt2^j`$, hence $`j=L(t)`$. No choice of switch level remains. Each one-sided unit walk visits a prefix including zero, so the cell capacity $`cj^2`$ tests exactly the required budget at the **final** time. No earlier, smaller time bound applies.

```math
P_i=D+b\sum_{j=1}^i j^2D^{j+1},\qquad
G(t)=P_{L(t)}+bL(t)^2(t+1).
```

Before attempting level $`i+1`$, the actual length satisfies $`m\ge P_i\ge2^{p(i+1)}`$. At most $`2i+1`$ extra leader blocks can follow the old separation of $`bi^2`$, counting the single first block for $`i=0`$. Thus even at a rejected prefix the gap is at most $`b(i+1)^2\le L(m)^2`$. The formula strictly increases because the prefix is nondecreasing and the history term strictly increases. It is polynomially bounded since $`2^{L(t)}\le2(t+1)`$.

For either clock, extract the first tag in each logical row, skipping all forced timer material and other copies. Validation makes this a legal indexed history. Conversely simulate the indices from blank and write the unique forced expansion. These maps undo each other down to every bit. Immediate acceptance still needs the full initial group or the first timer and initial history. EOF after the prescribed final block excludes all other lengths.

## Return from checked words

### Which choices occur?

Use the [interval construction](https://github.com/amcnamara/research-complexity/blob/d82e3f1942a550a52b7d4d6df2f439d3c0711b50/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/windows.md) for one trajectory. Store the named positions and their closed interval of symbols in position order. Its endpoints are both nondecreasing and advance by at most one. Clip at the right marker. Check the initial configuration and each proposed gap before admitting the new interval or an accepting halt. A rejected or timed-out branch has no accepting continuation. For a fixed completion a repeated state and pair of positions repeats the future. Testing through $`|Q|(m+2)^2`$ steps, including a halt there, suffices for state set $Q$.

Keep overlap symbols. If the maximum advances, the one new position is either the fixed right marker or a single internal bit. Make exactly one binary choice in the latter case, including on a terminal move. A discarded cell is below the new minimum forever. By induction the internal requests are exactly $`1,\ldots,u`$, where $u$ is the smaller of $m$ and the current maximum. This includes a simultaneous advance of coincident heads to a disjoint singleton. At an accepting halt choose positions $`u+1,\ldots,m`$ in order, using distinct indices even if the bits are immediately discarded.

Every passing word now specifies a unique branch. Conversely the branch's bit choices assemble a word, and each retained interval agrees with that word. There are no other simulator choices. In particular an initial acceptance requires $`2^m`$ branches, one even for $`m=0`$. State merging would lose this multiplicity.

Let $`j=L(m)`$. Reuse work prefixes at the origin, shifting or copying the interval as it moves. Its length in the squared-logarithmic case is at most $`j^2+1`$. The positions, step bound, gap and suffix counters use $`O_A(j)`$ cells for a fixed automaton $A$. For the root test compare the gap raised to the fixed power with $m$. The interval there is at most $`m+2`$ cells. Bounded prefix scans, ordinary integer arithmetic, the step bound and suffix completion give effective positive integer constants $K,a$ with work at most $`K(m+2)^a`$ per branch. In the square case enlarge $K$ to bound visits on **each** procedure tape by $`Kj^2`$, charging input, scratch, origins, endpoints and final moves.

### Which times occur?

In the [return timer](https://github.com/amcnamara/research-complexity/blob/3352be8b3eb7c38c18ca76192e0b9983cd5e2000/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-square/transfer.md#exact-return-from-checked-lengths), choose $`e\ge a+\lceil\log_2(K+1)\rceil`$ with $`e^2\ge\max(K,3)`$. These are constants of the effective simulation. The extra radix field is in the fixed timer alphabet.

1. Write one positive binary numeral $`N=m+1`$ in parallel on two tapes, low bit first, using one shared guess per bit. The end choice is possible only immediately after a one. This gives exactly one setup per length, with $j$ digits. An endless guess never accepts. The left marker, $j$ digits, right marker, $j$ return steps and launch stay cost $`2j+3`$.
2. Use additional zero fields on the timer copy for a radix-$`2^e`$ increment on each sweep. Go one step from the left marker, cross all $j$ digits, turn at the right marker, then cross the digits back. A first-digit flag identifies the last return step. Cost is always $`2j+2`$, even with early carry clearance. The first overflow completes sweep $`2^{ej}`$. Pair each timer step with one procedure step on disjoint tapes. The timer action is unique. Since $`2^{ej}\gt K(m+2)^a`$, latch success after all bit choices and wait deterministically.
3. On the unchanged numeral perform full decrement sweeps, detecting zero from the updated bits. This costs exactly $`m+1`$ sweeps. Accept only on the final return to the left marker if success was latched, with one forced stop. All earlier states, including the latch, are nonaccepting.

Consequently the only accepting time for this seed is

```math
T(m)=2j+3+(2j+2)(2^{ej}+m+1).
```

The sweep count strictly increases, including within a constant bit length. All other factors are positive and nondecreasing. The bound $`2^j\le2(m+1)`$ gives polynomial growth. Each timer or seed tape visits $`j+2\le3j^2`$ cells during its own setup or sweeps. The procedure's subsequent use of its copy is covered by $K$. At time $`T(m)`$ the bound per tape is

```math
\max(K,3)j^2\le(ej)^2\le L(T(m))^2 .
```

Thus every accepting branch meets coefficient one in the square case. The accounting uses actual stop time, independent of the word's first halt. No accepted history is possible off the image.

To produce the indexed history, use the canonical seed and answer every bit choice from the word while replaying the product. To invert, validate the history and retain just fresh and completion bits in order. Deterministic instructions, waiting and the final stop add no multiplicity. All three size formulas are evaluable by bounded sums and integer arithmetic with polynomial unary output per fixed description. They dominate the source size, so even linear search for the inverse through the supplied target size is polynomial. Simulating the indicated steps, validating rows and writing either explicit witness fit the same per-description polynomial convention.

## Verification record

**Independent controls.** [checks.py](checks.py) uses original verifier components by historical commit and digest. The input generation and comparisons are separate from the parent's tests.

* Two tapes split and return, with two equal-effect alternatives at **each** step. The four histories produced four distinct words of 1,066,240 bits under the full square-root schedule. Eight edits failed, including a mixed tag, a changed lap, an incompatible joint read and a change to a cell never read again.
* I tried 4,608 block alternatives, all nine-bit replacements at each history block for two small examples. Only the original block passed at every site. Time zero used a complete word. The larger example and 72 rightward walks used the history check starting at a validated timer boundary, without building the preceding timer. There were 42 right exits. At time 24, 25 cells fit. At time 25, the final move visits cell 26 and fails. At time 31, the same walk continued to 32 cells fits the new budget of 36.
* I checked 172,032 prefixes of named-head move scripts, including clipping, comparing symbolic positions and suffix completions. A separate first-one example compared accepted words with completed branches through size nine under both caps. It included 1,645 positive cases counting multiplicities. Tests also covered 15,360 forward and 16,384 reverse arithmetic cases. With exponent two, admitting the high-zero extension of the seed for length zero would give a spurious time $`25\lt109\lt115`$ between the first two image times. Canonical termination excludes it.

**Formal scope.** [Requests.lean](Requests.lean) proves interval retention for consistent new symbols and the ordered list of all branch positions, including completion, along any legal head trace. [Digits.lean](Digits.lean) proves that local digit equations with in-range digits imply the full carry equation, unique next digits and overflow. Reading those equations in reverse gives the positive decrement, the zero test and the duration of any complete countdown. Existence follows by ordinary digit addition or subtraction with a carry or borrow bit. These lemmas assume the trace or local checks. The finite-control implementations, correspondence to indexed instructions, full sweep schedule, procedure majorant and end-to-end translations remain hand proofs.

I reran the parent's [choice tree](https://github.com/amcnamara/research-complexity/blob/843fa70730832fd2cb083357f68532803c49bb9a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-count/Choices.lean) and [return arithmetic](https://github.com/amcnamara/research-complexity/blob/843fa70730832fd2cb083357f68532803c49bb9a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-count/Return.lean), which cover abstract branching multiplicities, canonical seeds, strictness and the tape inequality. All four Lean files passed the pinned Lean 4.19.0 toolchain. Printed dependencies were subsets of `propext`, `Classical.choice` and `Quot.sound`. I also replayed [forward.py](https://github.com/amcnamara/research-complexity/blob/843fa70730832fd2cb083357f68532803c49bb9a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-count/forward.py) and [returns.py](https://github.com/amcnamara/research-complexity/blob/843fa70730832fd2cb083357f68532803c49bb9a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-count/returns.py) after comparing their dependencies with the indicated revisions. Among the passing controls, comparing only effects admitted eight spellings for a two-choice row. Including the index gave exactly two. The return replay covered 1,020 machine, length and cap cases and 914 timed branches with abstract signal times. Finite checks alone do not establish the general claim.

Run the independent checks from the checkout root with Python 3.12 or later and the pinned Lean toolchain.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-count
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d/review.md"
(
  cd lean || exit 1
  for f in Requests Digits; do
    "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

**Prior work.** [Bertoni and Goldwurm, 1993, Proposition 8, p. 147](https://www.numdam.org/item/ITA_1993__27_2_135_0.pdf#page=14) already give matching word counts at increasing lengths for computations of a fixed duration per unary input, including one-way deterministic two-head automata. [Holzer, Kutrib and Malcher, 2009, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5) give the adjacent-configuration check. Neither cited passage supplies the all-input gap accounting and the reverse tape coefficient here. I used them for comparison.

I checked the program and wider index for two-head census and indexed-history constructions. The local academic snapshot included S2AG computer science dated 2026-11-10 with citing years from 2020, arXiv metadata through 2026-12-25 and Crossref links from 2026-07. I checked both directions of citations for arXiv 0906.3051 and DOI 10.4204/EPTCS.1.9. The older census paper was absent from the title results, so I checked the journal scan directly. Some local vectors were stale. These searches leave priority open. Changes to the source conventions, timing or canonical fields would require reassessment.
