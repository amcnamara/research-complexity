# How many bits can one literal table load?

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Information upper bounds](upper.md) · [Row and head checks](payload.py) · [Local proof](Guard.lean)

**Sharp rates.** For a positive root $x$ and a bit rate $`\lambda`$ defined by

```math
 B(x)=\frac{x^3(1+x)}{(1-x)^2}=1,\qquad
 0\lt x\lt 1,\qquad \lambda=-\log_2 x\approx0.9238561 ,
 \qquad (1)
```

the optimal rate for a stationary, unchanged input tape with **arbitrary** initial word, including empty, is $`\lambda/3\approx0.3079520`$. At a known first symbol the rate is $`\lambda`$. The same full rate works if a temporary change to cell zero is permitted and reversed before handoff. I separate these contracts because the input triple occurs even in rows that have nothing to do with the input.

For $b$ arbitrary address bits the table uses at most $`b/\alpha+o(b)`$ bits at the stated rate $`\alpha`$. The constructor is deterministic polynomial time. Initialization takes polynomially many ticks on **every** branch, independent of the length of the external word. Exactly one path hands the $b$ bits to the fixed continuation, in order on a designated work tape starting at zero, head at zero. Other paths stop unsuccessfully before that state. The length is visible from the first blank. Auxiliary tapes can all be cleared and reset. Initialization has no accepting halt. The continuation may itself have choices.

Here and in the converse, the continuation has a specified entry state. Its input is the address, the original external word and fixed initial work data. There is no advice about how to read an address out of a description. Two competing strings may have different tables but must use the same output convention. The charge includes a complete copy of the fixed continuation.

## Literal costs

Use [the unary format at bab9e693b](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). The code for an integer $i$ is $`1^i0`$. The header of state count $q$, tape count $d$, alphabet size $r$ and row count $s$ costs $q+d+r+s+4$. States start at zero. The last is the sole accepting halt with no outgoing instruction. The alphabet starts with blank, binary zero and binary one, indexed by zero, one and two. All heads start at zero on one-sided tapes. Tape one alone contains an external input. The row from state $i$ to state $j$ costs

```math
 i+j+2+\sum_{t=1}^d(3+u_t+v_t+a_t) .
 \qquad (2)
```

Here $u,v$ are read and write indices. Move indices zero, one and two mean left, stay and right. The whole row is legal only if all reads agree and no head exits left. Duplicate instructions cannot provide additional colors observable by a running table.

The [earlier addressing scheme](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#paying-for-the-payload-in-unary-syntax) and [its use for pools](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#literal-bits) keep the external head untouched and pay several joint rows to recover each parallel bit position. Here the main rows have two small, fixed state indices. An additional bank supplies the row index. The payload uses **both** the read and write fields.

## Packing the payload

For $b$ positive let $`K=\max(1,\lfloor b^{1/4}\rfloor)`$ and $`J=\lfloor\log_2 b\rfloor+1`$. A data row has $K$ payload triples. Allow $`0\le u,v\le J`$ and any move, with the one rule

```math
 a=1\ \Longrightarrow\ v=0 .
 \qquad (3)
```

Thus the head sees blank after the write and move, given blank neighbors. Let $`B_J(z)`$ sum $`z^{3+u+v+a}`$ over this alphabet. Without the cap the sum is

```math
 z^3\left(\frac{1+z^2}{(1-z)^2}+\frac z{1-z}\right)=B(z).
```

The series is increasing on the open unit interval and (1) has a unique root there. The reciprocal-root calculation follows the unequal-duration channel method of [Shannon, 1948, Part I, `1](https://www.tu-ilmenau.de/fileadmin/Bereiche/EI/nt/crl_group/courses/nt/shannon__a_mathematical_theory_of_communication.pdf#page=4). We need the following finite equal-length version.

Compute $`C(t,w)=[z^w] B_J(z)^t`$ by summing $`C(t-1,w-3-u-v-a)`$ over the alphabet. Start at $`C(0,0)=1`$, with missing entries zero. Among positive counts at $t=K$ choose the least weight $W$ maximizing $`p/W`$, where $`p=\lfloor\log_2 C(K,W)\rfloor`$. Use exact integer ratios and binary lengths. Then

```math
 3K\le W\le(5+2J)K,\qquad p/W\longrightarrow\lambda .
 \qquad (4)
```

Indeed $`C(K,w)x^w\le B_J(x)^K\le1`$ for every $w$. For some $w$ the first quantity is at least $`B_J(x)^K/(1+(5+2J)K)`$. Its base-two logarithm is at least $-o(K)$ since $`B_J(x)\to1`$. Divide by $`w\ge3K`$ and lose at most one bit to the floor. This proves (4). There are at least two equal-cost letters already at $J=1$, so $p$ is always positive.

Split the address into $`m=\lceil b/p\rceil`$ blocks of $p$ bits with zero padding on the right of the last. For each block use its zero-based integer rank in the lexicographically ordered $K$-tuples of weight $W$. Count completions of each candidate first triple using $C$, subtract preceding counts and recurse. Invert by adding counts. This is [Cover's enumerative method, Propositions 1–2 and inversion, pp. 73–74](https://isl.stanford.edu/~cover/papers/transIT/0073cove.pdf#page=1) on a finite ordered alphabet. Only the first $`2^p`$ ranks are used. Always expand to exactly $p$ bits and finally truncate to $b$. The controller receives the ordinary binary numeral of $b$ by a chain of $`O(\log(b+2))`$ short-control instructions, so these operations preserve leading zeros. For $b=0$ omit the data phase.

The count array and alphabet have polynomial size in $b+1$. Individual counts have at most $`O(K\log(J+2)+1)`$ bits by the alphabet cardinality. Ranking, decoding, computing the parameters and even repeated sequential scans of the array cost polynomial bit time. The root in (1) is never needed by the constructor or the table.

## A single joint row per block and initial symbol

Use $`h=\lceil\log_2 m\rceil`$ index tapes for $`m\ge1`$, $K$ data tapes, the external tape and a fixed number $f$ of other work tapes. A fixed controller handles counters and the arithmetic above. Reserve state zero for initialization, state one for lookup and state two immediately after lookup. Only the data rows leave state one.

Start each lookup with index and data heads at cell one. On data tapes cells zero through three are blank, and cell four has the guard symbol $J+1$. Index tapes are blank. Guards can be set by four simultaneous right moves followed by writing the guard and returning to one. The input head stays at zero.

1. For block number $`0\le i\lt m`$ prepare the $h$ index bits in order. Use indices zero and one for these bits, including an implicit zero at a blank cell. On each index tape go from one to two, write the corresponding bit at two and return to one.
2. For each data tape in order propose an index $`u\in[0,J]`$ by a choice with exactly one row per possible value at the writing step. Write the proposal at cell two and return to one. Record the proposal in a work string. During each such individual operation every other bank head is scanning blank.
3. Park all $f$ work heads on known blanks. For instance put a marked origin at zero on each work tape, leave cell one blank and use cells from two on for storage with a marked left boundary. Reset to cell one from the known boundary. Move every bank head right once to two, entering lookup state one. The input head still sees its initial symbol.
4. A data row reads the external symbol, the exact index, the proposed data tuple and $f$ blanks. It keeps the input unchanged and stays there. On every index tape write zero and move left. Use the selected triples of the payload on the data tapes. On each ordinary work tape stay on blank. Enter state two. For the given external symbol and index there is only one such row. A wrong proposal has **no** matching row. The correct proposal is legal on every head, even for a left move.
5. Index heads are back at one on blank. Every data head is at $1+a$, scanning blank by (3). To read one tape, walk right up to the guard, even across a nonblank written symbol. The distance $`3-a`$ gives its move. Go left twice, read the write index now at cell two, erase it and move left once more to one. The guard is outside the write range. The other heads remain parked on blanks. Append the recovered fields and use the recorded reads to compute the block rank.
6. Advance the counter and repeat, or clear the guards, restore the banks to zero, deliver the output and enter the fixed continuation. No head reset uses an attempted move out of cell zero. The output can be copied last to an initially fresh tape while a separate length counter controls its rewind.

Only the proposals branch. Each successful lookup determines their entire vector uniquely. Induction over block indices proves exactly one successful load. An input containing a zero bit uses symbol index one, distinct from blank. For the all-input version each row that depends on the stationary symbol has three cases. At a specified first symbol only that case is needed for the data rows. If temporary modification is allowed, first copy the initial symbol to a spare work cell and replace it with blank. Park that work head off the saved cell and restore the symbol before continuation. This uses constant extra control and one data row per block. All-input **unchanged** loading below always uses three copies.

## Charging the controller and the continuation

The data portion of (2) has cost $W$ per lookup row. The state charge is five. An external case of index $l$ costs $`4+2l`$, the index fields cost $`3h`$ plus the number of one bits in the index, and the ordinary tapes cost $4f$. In particular with $g$ initial cases, $`1\le g\le3`$, the data row total, including the row-count contribution to the header, is

```math
 gmW+O(gm(h+1))=gb/\lambda+o(b).
 \qquad (5)
```

Here $`mW\le bW/p+W`$, $`W=O(K\log(b+2))=o(b)`$ and $`m=O(1+b/K)`$. This avoids padding to the next power of two in the number of rows.

Use a fixed alphabet for the control work, with tape symbols shared by index where convenient. The total alphabet size is the maximum of the fixed requirement and $J+2$. The data and index loops may be unrolled by tape position. At each position they need only a bounded number of current indices up to $J+1$, a distance at most three and a phase in fixed routines for copying digits and appending small numerals. For example a state remembering index $u$ can emit it in unary by counting down. Inactive bank heads always see blank except at lookup, where the listed vector handles all at once. At the guard installation and erasure the scanned tuple is prescribed. Thus the number of controller states and rows is at most $`(K+h+1)(\log(b+2))^{O(1)}`$. There is no expansion into all simultaneous data-symbol tuples. Fixed routines on ordinary tapes use all combinations of their **fixed** work alphabets and the indicated input cases. This also allows a fixed interpreter on its own designated tapes after handoff. Its rows include stationary blank triples on all unused tapes. If it uses several control states, renumber them with the unique accepting halt last and adjust targets.

The remaining header terms are unary in the actual state, tape and symbol counts. Every remaining row has both state names, even a large target, and all tape triples. With the controller, header and continuation this costs at most

```math
 (K+h+1)^2(\log(b+2))^{O(1)}=o(b)
```

in addition to (5). The fixed interpreter may affect the implicit constants. The rate is independent of it. The constructor writes every triple explicitly. The scans, counter updates, setup, all ranking operations, resets, copying and failed proposals take polynomially many ticks in $b+1$, using an absolute exponent for a fixed loader. There is no deterministic search for a correct branch in the construction. If a branch-free variant is needed, set every data read to zero and skip the proposals. The same proof uses $`B(z)=z^3(1+z)/(1-z)`$ in place of (1), giving $`\log_2((1+\sqrt5)/2)/g`$ as a sufficient deterministic rate. The optimality assertion here allows the unambiguous successful path in the question.

## Checks

Run `python3 -B payload.py` in this directory. The script checked 4,926 small equal-weight ranks against explicit enumeration. It checked 57 combinations of words and input symbols with reordered rows, including empty and leading-zero strings. A simultaneous permutation of data tapes **and their controller roles** simply renames tapes. Swapping two data columns alone changed a legal rank from zero to 34 at $K=2$, $J=3$. No rank relies on the order of listing the rows. At $K=128$, $J=10$ the data bank alone had 657 usable bits at cost 718. This excludes auxiliary overhead and is a finite check only.

The script assembles the data-row projection in literal unary syntax and checks its costs. It does not compile the fixed controller. [Guard.lean](Guard.lean) checks the local probe and uniqueness of the matching read vector, and the recovery of a row from its projection and a successor used in the converse. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` across these results. The bank scheduling, rank argument, controller construction and time estimates are by hand.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Guard.lean")
```
