# How close can a paired NO be?

**A boundary for the positive test · LAYOUT · candidate.** Keep the [paired marginal and conventions](recovery.md), including $`T=Q^2`$, $`D=SL`$ and binary logs. All changes are in the suffix. Put

```math
k=\lceil 33D/Q\rceil,\qquad M=kQ,\qquad \ell=\lceil\log_2 L\rceil.
```

The [trade law](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md#joint-patterns-and-the-same-negatives) changes positions within at most $k$ whole chunks, including on the exceptional seeds by the [first-block rule](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#combine-enough-changes-to-force-genuine-no). This geometry matters. Choose any such chunks. Write $`h_u`$ for the number of flips in chunk $u$, $`h=\sum_u h_u`$ and

```math
E=\sum_u \log_2\binom Q{h_u}.
```

* **All seeds and all arrangements.** If $`T+E\le D-20S\ell`$, the edited word is YES, with the same threshold and either constant convention. The [one-head machine](machine.md) can include this sufficient test within its fast budget. In particular **every genuine NO in the pairing differs in more than $D/10$ positions**, even if the law only promised some nonzero distance up to $33D$ within those chunks.
* **Most seeds and most arrangements.** For an absolute constant $C$, outside seed mass $`2^{-\Omega(S)}`$ the following holds simultaneously for every such choice of chunks and every profile $`(h_u)_u`$ with $`T+E\ge D+CS`$. All but a $`2^{-\Omega(S)}`$ fraction of the masks with that profile give NO. The analogous assertion holds for choosing only a total $h$ on any $k$ chunks and replacing $E$ by $`\log_2\binom Mh`$. Here fractions count **all masks** in the indicated class. The paired law can select particular ones.
* **Every profile admits YES on every seed**, including the exact counts on a prescribed paired NO. Flip the first $`h_u`$ positions of each designated chunk. An equality test on each high word and a comparison on the low index suffice, with $`O(kn)=o(S)`$ gates altogether. Combine with the planted circuit by XOR. Consequently no exact rejection can use only the planted word, chunk names and per-chunk discrepancy counts. This remains true even for profiles where almost every arrangement must be negative.

## A simultaneous circuit for a mask with different row weights

Here is the local coding calculation with an explicit loss. A row of $Q$ bits is indexed by a $j$-bit address. Row labels are explicit distinct strings of length $O(n)$, with zero output off the list. Use at most $`k+Q=O(Q)`$ rows and let $E'$ be the sum of the binary logs of their binomial counts. Put

```math
w=2^{2\ell},\qquad v=L-16\ell.
```

For large $n$, $w$ divides $Q$ and $v$ is positive. Split each row into blocks of $w$ columns. Decode the low $`2\ell`$ bits once. For every subinterval of these $w$ columns and every weight $b$ with $`\binom ab\le 2^v`$ for its length $a$, prepare every OR of $b$ corresponding indicators. There are at most $`O(w^2)`$ intervals and $`w+1`$ weights. Even using $w$ gates per subset costs $`O(w^4 2^v)=O(S/L^8)`$. Include the empty subset by a shared zero.

Within each block, repeatedly take the longest next piece with $`\binom ab\le2^v`$ for its actual length and weight. A bit always fits. Except on the last piece, adjoining the next bit fails. The binomial coefficient would increase by a factor at most $`a+1\le w`$, whether the bit is zero or one. Thus each nonfinal piece accounts for more than $`v-\log_2 w=L-18\ell`$ logarithmic units. The product of the binomial counts over **all** pieces of a row is at most $`\binom Q{h_u}`$ for its weight $`h_u`$. Fix the chosen partition and vary the subsets inside its pieces independently to see this, regardless of how that partition was found.

For each block OR the prepared wires for its pieces. This takes at most one binary OR per nonfinal piece. Enable the result by the row and block tests and OR the enabled results together. The row comparisons cost $`O(Qn)`$. Sharing the block tests costs at most another $`O(Qn)`$. There are $`O(D/w)=O(S/L)`$ blocks with a constant further cost each. This gives a total bound

```math
\frac{E'}{L-18\ell}+O_\mu(S/L). \qquad (1)
```

Every wire selected for a piece already tests its own column positions. No circuit for determining piece lengths at run time is needed.

Apply (1) once to the mask with high chunk labels, then separately to the $Q$ rows of the seed with the projected address. The seed costs at most $T$ logarithmic units, since every binomial coefficient in a row is at most $`2^Q`$. The slot-dependent maps cost $`O(Qnj)=o(S/L)`$ as in [the gate check](recovery.md#a-family-of-possible-descriptions). Form the XOR and mask it by the suffix bit. This preserves the first half, costs a constant further number of gates, and proves the first claim since $`2S\ell/(L-18\ell)`$ absorbs the additive term for large $n$.

Pad the list of chunks to $k$ with zero counts. Then

```math
E\le\log_2\binom Mh\le h\log_2(\mathrm e M/h)
```

for positive $h$, with $`\mathrm e`$ the natural base. For $`h\le D/10`$ the last bound is at most $`(0.1\log_2(330\mathrm e)+o(1))D`$, using $`M=33D+O(Q)`$ and monotonicity. Even adding $`T\le D/2^{16}`$ leaves the coefficient below $0.99$ eventually. The case $h=0$ is immediate. The bound also gives a lower limit on the number of changed chunks, since each contributes at most $Q$ to $E$.

## A flag carried through the final advance

Include this positive test on a surviving whole-chunk record when at most $k$ of its at most $2k$ exclusions actually differ. After comparing predicted bits with the stored raw chunks, compute the product of the row binomial counts as an integer and compare with $`2^{D-20S\ell-T}`$. Disable this additional test below a sufficiently large fixed dimension. Test only the recovered prediction and the **observed** masks. By [uniqueness](recovery.md#uniqueness-at-full-length), on any word from a planted word by changes in at most $k$ chunks the first list survives and returns that planted word. Indeed $`3kQ\lt B/Q^3`$. On arbitrary input any success still proves a circuit for the actual table once length matches.

At most $`O(kQ)=O(D)`$ bits of product and scratch suffice. For instance build each binomial coefficient by the integral successive-weight recurrence, multiplying by $`Q-i`$ and dividing by $`i+1`$ when passing from weight $i$ to $i+1$. Each intermediate multiplication adds at most $j+1$ bits there. Use ordinary binary arithmetic with separate product tracks. There are $O(D)$ arithmetic operations on $O(D)$-bit words, each costing $`O(D^2)`$ bit operations even with school multiplication and long division. A full storage sweep with counters per bit operation gives $`O(D^4\,\mathrm{poly}_\mu(n))=o(B)`$ steps. Finish under the last predicted letter and use the flag only on marker confirmation. No logarithms need to be approximated. Every paired NO fails this test and still proceeds to exact fallback.

## Counting at the opposite side of the threshold

The planted law gives each distinct word probability at most $`2^{-T+Q}`$. At every nonzero $x$, varying one complete coefficient in the high address hits all $Q$ indices, by invertibility of multiplication by the associated power of $x$. This exposes at least $T-Q$ independent seed coordinates even if the constant coefficient is truncated. Further, distinct planted words are separated by at least $`B/Q^3\gt 2M`$ positions, by [the two-index calculation](recovery.md#uniqueness-at-full-length). Hence each edited table has at most one underlying planted **word** and one mask of weight at most $M$.

There are at most $`2^{D+cS}`$ YES tables for a fixed constant $c$. Use the [output-cone count](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md#building-the-words). At $a$ reachable gates, depth-first traversal discovers $a-1$ new gates in at most $2a$ child slots. At most $a+1$ references need names from $`n+S+2`$ possibilities. Types and flags cost $O(S)$ bits. Direct outputs and the sum over $a$ fit the same bound.

For a fixed profile choose a mask uniformly and independently of the seed. A specified resulting table has probability at most $`2^{-T+Q-E}`$. Hence the **mean over seeds** of the positive fraction in that profile is at most

```math
2^{D+cS-T+Q-E}.
```

The calculation for total weight uses $`\log_2\binom Mh`$ instead of $E$. Take $`C=c+5`$. As $Q=o(S)$, Markov's inequality at positive fraction $`2^{-S}`$ leaves at most $`2^{-3S}`$ bad seed mass per class eventually. There are at most $`2^{O(kn)}=2^{o(S)}`$ choices of support and counts, including the total-weight tests. Union proves the simultaneous statement.

For example, let $`r_*`$ be the smallest number of flips on any $k$ chunks giving a genuine NO. Outside that exceptional set,

```math
D-T-20S\ell\lt\log_2\binom M{r_*}\le D-T+CS+O(\log M).
```

For the upper bound increase $h$ from zero to the first binomial count reaching the high threshold. This occurs before half the positions, and the last ratio is at most $M$. At that weight even one fixed support contains a NO. The positive test gives the lower bound. This is a distance statement on the indicated supports. It supplies neither a particular mask with a certified negative answer nor a time bound for **deciding** it.

## Comparison and verification

This is an application of Lupanov's local coding principle. [Chashkin, 2024, `5.4, Theorem 5.2, equation (5.17), p. 189](https://keldysh.ru/papers/2024/mvk/mvk2024_152.pdf#page=39) gives the classical weight bound in terms of log binomial divided by its log. [CSLib, sparse synthesis construction](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/SparseSynthesisConstruction.html) explains the shared sparse row patterns in the De Morgan setting. Here the useful refinement of the comparison is the **sum over individual row weights**, an explicit loss and the simultaneous charge for the planted seed. No novelty is asserted for the synthesis method.

[Packing.lean](Packing.lean) checks the single-bit ratio, forced lower charge of a nonfinal piece and multiplication of piece counts into one row via Vandermonde. Lean 4.19.0 reports `propext` and `Quot.sound` for `step` and `full_piece`, with `Classical.choice` also for `join` and `row`. [formal.py](formal.py) checks the repository toolchain with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling `math` checkout. [packing.py](packing.py) exercised 11,430 rows, 31,635 charged pieces, 150 profiles and 880 dimension checks. On two supports it checked 5,208 instances of distinct word and mask recovery within their separate support tests. These are finite checks. The circuit construction, source separation, probability estimates and machine costs remain by hand.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform
python3 -B "$d/packing.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d/masks.md"
```
