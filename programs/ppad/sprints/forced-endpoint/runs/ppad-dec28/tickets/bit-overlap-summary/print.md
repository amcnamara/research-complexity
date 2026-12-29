# A locality-two print for prefix-dependent digit sets

Use the [exact control](../../../../../../CONTROL.md) and the [full one-based layout](../bit-growing-choice/transfer.md#domains-prices-and-the-width-change). This gives a construction with $m=\Theta(r)$ vertex bits and

```math
N=m+1+2m\big(6+2\lceil\log_2(m+1)\rceil\big)=\Theta(r\log(r+1))
```

printed bits. It applies to [the private parent family](cuts.md#the-words-and-one-observable) and to the five-symbol controls. The desired role query concerns one whole **compiled** vertex. A valid word has one canonical compiled name independent of all the parent names and local states, for fixed colour.

## Words and absent ports

Use a fixed alphabet with $a+1$ positive and $a$ negative symbols. At position $i$ a table depending on a local state and on at most one earlier digit specifies an allowed set with positive count minus negative count one. The parent address $p_i\lt i$ and the local table can vary. A root needs no parent. Interpret the tables on every earlier symbol, including in prefixes that are not legal. A digit word is legal when every digit is allowed by the preceding digits. Give a word the sign obtained by multiplying the individual signs.

For each local table row fix a matching of the **excluded** symbols, for example by increasing index among positives and among negatives. This exists by the two counts. For a word outside the legal set change its **first excluded** digit to its mate. The preceding digits are unchanged, including every input to the test at the changed digit. The new digit remains excluded with the same mate rule. Later legality can change. Hence this is an involution reversing sign exactly on the illegal words. Insert the associated directed edges from positive to negative words.

Independently pair $P_j$ with $N_{j-1}$ for $1\le j\le a$ at the first digit different from $P_0$. This sign-reversing involution misses just the all-$P_0$ word. Use the edges from negative to positive and an edge from a fresh source to that remaining word. Subdivide **all** these latter edges once, with a middle vertex indexed by the positive head. These fixed edges supply one incoming direction for every positive and one outgoing direction for every negative. Put self proposals on missing ports. Thus a legal positive is a sink, a legal negative a source, an illegal word internal, and each middle vertex internal. Loops on unused encodings and any cycles give no new answers. The fresh source is all zero with predecessor zero and a distinct mutual successor.

Use separate fixed tags for words and middle vertices. Put the desired first bit at words, zero elsewhere. Loop noncanonical copies. For a variable forced colour one can use $r$ independent input bits $x_i$ stored as constant gate rows and compute their parity, using a fixed chain of binary gates. For the role argument a single fixed colour already suffices. Even if the entire $x$ is given away the lower bound holds. A summary may also send the single parity bit for raw words. For constructing full compiled names we discuss the individual $x_i$ below.

## Private wiring that leaves no extra trace at legal words

Implement both raw proposals by one ordered array with $O(r)$ wires, including inputs and outputs. Use fixed tests per digit, a sign computation, cumulative flags and the fixed second matching. To implement the first excluded position without recording the value of a privately selected parent on a legal word, do the following.

1. For each **possible** earlier position $p$ compute, in advance, all Boolean functions of its symbol from a fixed finite list. It is enough to include all functions on the constant alphabet with fixed extensions to invalid codes. Include dummy constants for parentless positions. These lists have total size $O(r)$ even for unbounded repetition of a parent.
2. For every slot $i$ and pair of distinct opposite-sign symbols $c,c'$ compute a gate

```math
[\text{word tag and digit }i=c] \land [\text{the row at }p_i\text{ pairs excluded }c\text{ to }c'] .
```

3. The first operand is fixed wiring outside the lists. The second operand is **directly** a name in the lists in step 1. The choice of the function encodes the local table for this pair. The gate is an ordinary two-input AND. There is no separate wire for a selected entry. Combine these masked results by fixed gates to find the first excluded digit and its mate. All remaining wiring is independent of the tables.

On every legal word all these AND outputs are zero. At each middle vertex and the source the tag tests force zero. The other two raw evaluations at the proposal neighbours of a legal word only see itself or a middle vertex. Thus at all three evaluations the entire ordered trace is fixed by $x$ and that word. Individual list entries behave the same for all tables because **all** entries were computed, before any name was selected. On a word with a bad digit code the loop rule takes precedence.

For the two-layer construction put each of the finitely many lists of first-half values in a separate aligned block of length a power of two between $n$ and $2n$. Then a selected name consists of a fixed block field, a constant-size choice of function, and the binary index of the parent. Even constant functions can use that parent's offset. For the general one-parent construction do the same with $r$ in place of $n$ and a dummy choice for roots. This is bounded padding in the width. The high fields distinguishing functions, the full parent address, the truth entries and any padding are all included in the print price.

## Compilation and decoding

Apply Sections 1–4 of [the ordered projection](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6` with the [direct AND specialization](../bit-matching-redesign/prints.md#preserving-the-answer-names-at-locality-two) at `bb0b6b0f54540deccb537fb2a86407de253a87dc`. Here are the required hypotheses and where the specialization matters.

* Pad the joint array to a power of two $O(r)$ with the final two output blocks in their prescribed order. The long trace contains the three evaluations above and the source and incident-direction tests. Every gate has two earlier inputs after fixed padding. All selected operands in step 2 above are read **inside** their AND at every use in the short-depth re-evaluation circuit. This uses two distinct primary array positions. It works in either copy of the array. At zero both positions are zero, so the original zero normalization and the bidirectional induction on levels still apply. Individual $x_i$ entries use the guarded truth rows of the ordered projection.
* By that projection the new source is valid, only principal copies of the old answers are answers, with the same signs and first bits, and each has one full encoding. In a principal copy the full array holds the long trace and the other array is zero. Every direct re-evaluation of a selected pair gate is zero there. No variable parent tap is used anywhere else, including among the short circuit's legality tests. All other stored positions are determined by the word and $x$. This gives a fixed encoding $w_x(v)$ on every legal word $v$.
* To form the encoding for a proposed word, evaluate the fixed template with every exclusion gate forced to produce zero, in both the long and the short trace. This takes $O(r)$ binary gates including the three evaluations, since their number is constant and each array has linear size. For illegal words it just defines a proposed encoding. Read the original digit fields at fixed positions, check the full string against this encoding and test legality of the digits. This classifies roles exactly, including on arbitrary incorrect helper words. It needs no further print access beyond the one word test. Conversely a legal-word query can be made as a role query to $w_x(v)$ when $x$ is given.
* The source shift and colour placement leave all variable list taps alone. Align each sending block at a one-based multiple of its padded list length, padding gaps with positions forced zero. There are constantly many copies of the arrays, with constantly many lists in each. The first colour bit can be moved by a fixed swap outside the lists. Thus the width stays linear and each parent address and local lookup choice can be read at a designated fixed field. The parameter data determine the whole print by a fixed wiring template. Its validity as a member of this family can be checked by reconstruction and comparison, with $O(N)$ binary gates for fixed layouts. To read the parent table and store it verbatim from the canonical positions only wires are needed. The number of transmitted bits is still counted.

This argument uses exact graph incidence and the documented ordered compiler, including its separate rejection of corrupted traces. Merely giving a polynomial-time decoder from answers would not guarantee the upper simulation of a role query in (2). The invisibility of the selected entries on legal words is the additional requirement.

For the [two-layer bounds](cuts.md) one can vary the forced bit with a single colour parameter or give away $x$ in the parity version. If $x$ is private and must be sent too, include the $r$ bits of $x$ in the summary. This changes the estimates in (1) by $O(n)$ at most. The one-parameter version costs at most one additional bit.
