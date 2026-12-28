# What happens to an individual exceptional length?

DECIDE · [Shell equivalence](shell.md) · [Definitions](forward.md) · [Finite bounds in Lean](Copies.lean)

**The raw guarantee can miss an infinite sequence of individual lengths.** It is also possible to protect selected lengths by changing the queries. When the error exponent is large enough compared with the description allowance this even works for all lengths. The general comparison does not assume this extra inequality.

## Per table versus simultaneous

Here is a concrete reason for the loss in (7). Suppose $`0\lt\gamma\le1`$ and $`\eta\gt9\gamma`$. For a dyadic base $N$ take $`s=\lfloor\gamma\log_2 N\rfloor`$, $`m=2^s`$. Use $m$ literal tables indexed by $s$ bits each. The header gives two states, one tape, three symbols and $s$ rows. Each row goes from state zero to state one, reads and writes blank, and uses stay or right as specified by the corresponding bit. Duplicate rows are legal and different row strings are different descriptions. Each has at most $`10+s+8s`$ bits, eventually eligible. On any nonempty binary word no first row is enabled, so every fraction is zero.

At length $`r\in I_N`$ prescribe a wrong one only on the family member with index $`(r-N)\bmod m`$, returning zero on the others. Each member gets $`N/m\le 2N^{1-\gamma}`$ errors, yet every length has one. This is a deterministic polynomial-time pattern on that family. If a full per-table procedure exists, overwrite its replies there and leave the rest unchanged. Recognizing the exact family takes a bounded scan, so this preserves the uniform per-table hypothesis. The example concerns the given procedure at unchanged parameters. The implication between **existence** statements in [the proof](shell.md) permits constructing a new procedure and changing exponents.

## An entire grid can fail

For $`0\lt\gamma\le1`$, force every bit reply to zero at every power of two and at every length $`4(2^j+1)`$, $`j\ge0`$. This adds only constantly many errors per dyadic shell even to a simultaneous guarantee. A one-state accepting table is now wrong on infinitely many promised lengths. At $`r=2^j`$ all calls of the specific grid at $`L=4(r+1)`$ give zero even on that table, though the true fraction is one. The edits require only length arithmetic. They do not defeat an arbitrary procedure that changes the query locations or directly recognizes the easy table.

Likewise, for $`0\lt\delta\le1`$, replace a qualifying batch on just the first exponent of each dyadic shell by the [short-history reference](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories). The normalized cost of that replacement is bounded per shell. It stays bounded **below** by a positive constant there. Indeed use the initially accepting fixed table of length $k$, take $`\ell=\lfloor(h-h_0-1)/p\rfloor`$ with the offset from the forward proof, and take $`a=\lceil\log_2 h\rceil+1`$ or one more for parity. Then $`r=(\ell-2k-a-2)/2`$ is eventually nonnegative. The cutoff omits all $`2^r=\Theta(2^{\rho h}/\sqrt h)`$ successes in this term. All occur before half the horizon and all omitted errors have one sign. So the same batch can lack every positive pointwise gain. Conversely, if $`\delta\gt1`$, nonnegativity alone gives $`z_h=O(h^{1-\delta})`$. If $`\gamma\gt1`$, integrality forces no promised errors for all sufficiently large shells.

## Moving the test within the allowed unary length

For the powers of two just attacked, at $`r=N`$ use **every** query length $`4N\le L\lt8N`$. In the [threshold interpreter](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-finite-interpreter) recover $N$ by taking the largest power of two at most $L$ and dividing it by four. Ignore extra seed bits. With a sufficiently small fixed $\epsilon$ as in (6), the same size and time estimates (8) hold after increasing the absolute listing constant if necessary. There are enough bits since $`2N+M-1\le4N`$ eventually. The source, deadline, grid and index are fixed across these calls. At a forced threshold every call has the same required bit. A majority is correct since each table has only $`O(N^{1-\gamma})=o(N)`$ errors in that shell. No control of unforced thresholds is needed.

A wider version gives a sufficient condition for **all** source lengths. There exists an absolute constant $`C_*\ge1`$ with the following property. Take rationals $\beta$ and $\epsilon$ satisfying

```math
 \max(0,1-\gamma)\lt\beta\lt1,\qquad
 0\lt2\epsilon\lt1,\qquad 3\epsilon\lt\eta,\qquad
 C_*(\beta+2\epsilon)\lt\eta . \qquad (14)
```

In particular such choices exist at $`\gamma=1`$ for every positive $\eta$. Then $`G_{\eta,\gamma}`$ gives the [pointwise fraction statement](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#start-with-uniform-mixed-totals) with exponent $\epsilon$.

At $`r\in I_N`$ put $`s=\lfloor\beta\log_2 N\rfloor`$, $`Q=2^s`$, $`u=r\bmod Q`$ and $`r_0=r-u`$. Add to the fixed interpreter payload the frame of the $s$-bit representation of $u$, retaining initial zeros. Its width gives $Q$. Use the very same table for all $Q$ calls of a given threshold at lengths

```math
 L=4r_0+t,\quad 0\le t\lt Q,\qquad
 r=Q\lfloor L/(4Q)\rfloor+u . \qquad (15)
```

Since $Q$ divides $N$, $`N\le r_0`$ and $`r_0+Q\le2N`$. Every query is in $`I_{4N}`$. Also $`Q=o(N)`$ and $`M=o(N)`$, so $`2r+M-1\le L`$ eventually. [Copies.lean](Copies.lean) checks this capacity under $`2Q\le N`$ and $`M\le N`$, and checks (15).

The [linear payload listing](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#paying-for-the-payload-in-unary-syntax) now stores one extra frame of length $`2s+1`$. The interpreter needs only fixed code for parsing, counting and dividing by a power of two. It stores neither exponent in (14) and uses polynomial work in $`\log_2 N`$ per input letter for setup. Thus the new listing is bounded by

```math
 C_*\big(k+\log_2(a+2)+\log_2(q+1)+s+1\big)
 \le C_*(2\epsilon+\beta)\log_2 N+O(\log_2\log_2(N+2)+1)
```

for $`k\le\epsilon\log_2(r+1)`$ and $`2^a\le(r+1)^{1+\epsilon}`$. The constant is chosen before the exponents. The outer deadline still covers every branch by (8) and (14), even though it may vary between calls. The internal deadline is unchanged. The ignored bits have no effect on the fraction.

At any forced threshold there are $`O(N^{1-\gamma})=o(Q)`$ wrong replies for its one table in the whole shell. Majority per threshold therefore suffices simultaneously, without a union bound on the **number** of thresholds. The common onset and constant matter. The grid readout gives error at most $`2/q`$ at every sufficiently large $r$. Writing and using $`Q(q-1)`$ calls of length below $`8N`$ costs $`2^{O(r+1)}`$ in total with one exponent. One can use the same early input checks as in [the shell proof](shell.md#from-per-table-errors-to-simultaneous-fraction-estimates) and return zero if the seeds do not fit. If $`\beta\le1-\gamma`$, overwriting the first $Q$ slots of $`I_{4N}`$ for all tables is allowed and defeats this particular vote at $`r=N`$.

## Limitation of direct repetition

Consider only layouts where each pair of an eligible test table and a query length $`L\le C N`$ is assigned to at most one of $N$ source labels. A slot directly copies the assigned bit. Demand recovery of every label despite arbitrary edits within the individual budgets, using copies of that label alone. Repeated reads of the same slot do not help.

In a target shell $`I_B`$ allow $`\lfloor B^{1-\gamma}\rfloor`$ edits per table. To resist erasure of every copy of a label, some table in some shell must carry more than this budget of its copies. A single table there can do so for at most $`B^\gamma`$ labels by disjointness, as in [the finite bound](Copies.lean). Counting all eligible descriptions and all dyadic bases through $CN$ covers at most

```math
 \sum_{B\le CN,\ B\ {\rm dyadic}} 2 B^{\eta+\gamma}
 = O_C(N^{\eta+\gamma})
```

labels for fixed parameters. If $`\eta+\gamma\lt1`$, even this necessary condition fails for large $N$. This is a finite bound for protection against arbitrary edits. It makes no assertion of efficient adversarial selection or of a limitation on joint encoding, deductions about the source, or unrestricted deterministic computation. Compare the [prior fixed-table packing test](https://github.com/amcnamara/research-complexity/blob/2ad33285ce8d78c32f94efb82a577b09bd9163b3/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise/lengths.md#one-missed-promised-length-per-block-for-direct-copies). Whether the bare existential shell hypothesis suffices for pointwise recovery by some other construction remains open here.
