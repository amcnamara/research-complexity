# Total changes on the padded address table with unrestricted local guesses

**UPDATE · candidate hand proof.** Unrestricted guesses still force symbol changes. For the addressed word $X$ at threshold $`S=n^2`$ and each fixed machine $M$, every finite accepting path satisfies

```math
W=\Omega_M(N/n^2).
\qquad (1)
```

Here $`N=2^n`$ is the input length and $W$ counts transitions that change the scanned work symbol. The same cell may contribute repeatedly, including when restored. There is **no bound on travel, pauses or local choices**.

The input is separate, one-way and pausable, with a permanent marker. There is one initially blank two-way work tape, one head moving at most one site per step, a fixed finite alphabet and control, no clock, position signal, advice or reset, and one verdict. Each transition reads just the held input letter and scanned work symbol, updates that site, and can consume at most one ordinary bit. Require a finite accepting path on every YES table of the given length, and no such path on any NO table. Other paths can be infinite. Choices need not be consistent between different visits.

This extends the [supervisor's deterministic argument](../../reports/2026-12-27-110044-rewrites.md) at `097fbb2577628f5f882d1677311a2810feb15b41`. Neither a bound on possible destinations after a guessed walk nor a time bound for reading blanks holds here.

## A single input with no repeated long factor

Put $`b=2^{\lceil\log_2 n\rceil}`$, $`r=n-\log_2 b`$. In increasing order, list the $`2^r`$ binary row indices of width $r$, appending $`b-r`$ zeros to each. This is $X$. In increasing binary address order the high $r$ address bits give the row and the remaining bits select the column. A shared set of selector negations, one zero and a binary tree of $`b-1`$ multiplexers with two AND gates and one OR gate each cost at most $`8n`$ gates for large $n$. Inputs, output selection and fan-out are free, NOT is unary, and constants can be free or unit cost. In particular $X$ is YES at $`S=n^2`$.

Take $`L=3b`$. Consider **any** factor of length $L$, even one starting in the padding. For each of its first $b$ offsets compare the three bits at that offset and the next two positions spaced $b$ apart. These are observations of the same column in three consecutive rows. Exactly one offset shows two successive toggles. It is the least significant index bit. A higher bit cannot toggle at two consecutive increments, and the padding never toggles. This unique offset determines the starting position modulo $b$. The factor includes a complete aligned row at a now known offset, which determines the row number and thus the absolute start. This argument is for $n$ sufficiently large that $`r\ge1`$ and at least three rows exist.

For the ordinary circuit catalogue, the logarithm to base two of the number of YES words is at most

```math
H=O((S+1)\log_2(n+S+2)).
```

Indeed give gates in topological order by types and at most two indices into the inputs, constants and earlier gates, then give the output. This overcounts functions and covers either cost convention for constants. Soundness implies the same bound for the accepted set. The argument below only needs acceptance of $X$ and this cardinality bound at length $N$. It allows any control depending on length subject to the state count below.

## One path, including all rewrites

Fix a finite accepting path and drain after any early answer. Let $Q$ include all states after normalization. Use the following two lemmas.

1. The [permutation argument](visits.md) at `634253c652fd35ae90822766973573cd971ead64` counts clean units crossing a spatial cut or confined to a singleton. On each interval the tape is fixed between changes **in that interval**. Matching entry and exit records suffice to permute unequal-length visits on that one path. Each selected visit contains at least $L$ bits. The factor property above distinguishes all resulting words.
2. The [blank-walk argument](blanks.md) at `0bb8f3c76ba3f3735c8641bb2e1d881c8e2bde2c` treats a unit deep inside a permanently blank interval. A sufficiently long displacement supports every sufficiently large displacement of the same sign in one residue class. For a short displacement one can confine the walk to a bounded extension of the interval between its endpoints.

Set

```math
V=(L+1)Q,\quad A=2QV+2Q^2+1,\quad K=3A,\quad
R=Q^2(2A-1+Q(Q+1)).
```

Make every cell within distance $K$ of any site ever changed on this path a singleton leaf. Make each nonempty remaining interval a leaf. The head may have traveled arbitrarily far between changes. There are at most $`(2K+1)W`$ singleton cells from the first rule, and at most one more remaining interval than there are such cells. Thus the total number of leaves is at most

```math
J\le 2(2K+1)W+1 .
```

Use the exact leaf count for $J$. Recursively split the ordered list into halves differing in count by at most one. Its height is $`D=\lceil\log_2 J\rceil`$. In particular at $`W=0`$ the line is a single blank leaf of depth zero.

Each complete unit has $L$ advances. Its footprint includes the landing position after the last one. Charge dirty units to their own changes. Assign every clean unit to the smallest node containing its footprint. Internal and singleton assignments use lemma 1. All other assignments lie inside one remaining interval and use lemma 2, with its extra room supplied by cells that were never changed. We obtain

```math
\left\lfloor\frac{N}{L}\right\rfloor
\le W+R+H+
5\left((15Q)^2(2J-1+(D+1)W)+(D+1)H\right).
\qquad (2)
```

This is a count of units on the original path. Each application of the catalogue bound uses only replacements that can all be made together. There is no assertion that the replacements at different depths or those from the two lemmas are jointly possible.

Assume $`W\le N`$ and $`Q\le N`$, as otherwise $`Q^4(W+1)\ge N`$ already. Since $`L=\Theta(n)`$, we have $`D+1=O(n)`$, $`J=O(1+Q^2 n W)`$ and $`R=O(Q^4 n)`$. The right side of (2) is

```math
O\!\left(Q^4 n (W+1)+ n H\right).
```

At $`S=n^2`$, $`H=O(n^2\log n)=o(N/n^2)`$. Consequently $`Q^4(W+1)=\Omega(N/n^2)`$ even with a length-dependent state count. A fixed $Q$ gives (1). The same proof covers any budget $`8n\le S\le N/n^4`$ for large $n$, since then $`H=O(N/n^3)`$.

## What the quantifiers allow

* **All paths halt.** This is a special case. The proof used only a finite path and finite substitutions.
* **Fresh fair coins with zero false acceptance.** Every finite accepting path of legal coin outcomes has positive probability. A false accepting path would violate zero false acceptance. With acceptance probability $`p\gt0`$ on $X$, every acceptance pays (1), so with probability at least $p$ the run pays that cost. This gives the same lower bound times $p$ in expectation. Only positive acceptance probability is needed for completeness on this word. For two-sided error the new accepted words may have arbitrarily small acceptance probabilities, so the catalogue argument fails.
* **Guessing a circuit.** The path may make an early guess and reuse it throughout. Its verification must still pay (1). An upper bound polynomial in the circuit size times $N$ is compatible with this. We have no argument excluding such total time.
* **Free data and control.** An initial work tape containing $X$ permits a special branch comparing the input against it with no changes. For other positive tables the machine could use its ordinary recognition branch. An unrestricted control table could directly recognize the length slice. These controls violate blankness or the state bound. Delayed output, reuse and arbitrary stationary choices already fit (2).

The estimate charges transitions, with no implication that many different cells have to change. The lower bound alone is smaller than the input length. It identifies a necessary physical operation on a prescribed circuit table and leaves the target time exponent open.
