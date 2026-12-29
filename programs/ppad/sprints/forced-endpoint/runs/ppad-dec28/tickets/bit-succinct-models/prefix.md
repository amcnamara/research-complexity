# A single inexact model forces agreement except at generated addresses

The [shifted families](shifts.md) charge simultaneous testing. Here **one** uniform model suffices for a converse with an additive term. Every gate makes an error. Every row can be subjected to a local error by a short DAG, so there is no fixed region where all operations are exact. Yet every directed witness must give the right ordinary answer outside a small set that its own gates specify.

For the same full locality-two promise and infinite length sequence as in [the printed construction](shifts.md#printed-realizations), let $b$ be the number of bits appended per step, $`1\le b\le\lfloor\log_2 n\rfloor`$. Here $`n/N\to1/2`$ counts the free printed bits of the parent's wiring restriction. For every binary labelling of $D$ the [directed cost](replay.md) in this model satisfies, for sufficiently large $N$,

```math
H\le C_D(f)\le (2b+3)H+19N. \qquad (6)
```

For the actual forced bit $`H\ge n-1`$, so $`H=\Theta(C_D(f))`$ at $b=1$. With $`b=\lfloor\log_2 n\rfloor`$ every row can already be hit with $`O(N/\log N)`$ gates, below the linear lower bound. The loss in (6) then grows logarithmically. Neither estimate proves superpolynomial cost. In particular a claim of an expensive directed cover for this model must address what is almost the original computation.

## Uniform operations on columns

Take all Boolean columns on $D$, exact input bits and constants, with the costs and order quantifiers of [the replay inequality](replay.md#domain-witness-and-price). Use the all-one data subcube $`W_1`$, where every endpoint answer is blue. The disjoint parity subcube is $`W_*`$. These are syntactically specified, with no test of the unknown answer.

* Let $L$ be the least power of two at least $`2N+8`$, $`h=\log_2 L`$. Choose an $h$-dimensional subcube $`T\subseteq W_1`$ by freeing the first $h$ variable positions in printed order and fixing the rest to zero. Order its rows by the free bits. Designate the last row as $`\star`$.
* Choose $b$ digit probes in $`W_1`$. On the first $`2^b`$ free positions put all $b$-bit words as column patterns in order, with all other free positions zero. The probes may overlap $T$. A digit read from an operand is its word on these probes. Every digit is available from a raw input.
* Decode a column by its bits on $`T\setminus\{\star\}`$. A valid code for a prefix $p$ of length $`j\le N`$ consists of a single one at index $j$ in a field of length $`N+1`$, then $p$ padded on the right to $N$ bits with zeros, and all remaining positions zero. Invalid codes are distinct from the valid code of the empty prefix. Every valid code has weight between one and $`N+1`$. Each raw input or constant has weight zero, $`L-1`$, $`L/2`$ or $`L/2-1`$ on those rows. Thus terminals cannot forge codes. The complement of a valid code is invalid as well.

At a binary gate first form the ordinary AND or OR on the two approximate parents. Use the following symmetric replacement.

1. If exactly one parent has a valid prefix $p$ and its length is below $N$, append the digit of the other parent, stopping at $N$ bits. Otherwise emit the empty prefix. Call the emitted word $w$.
2. On $`T\setminus\{\star\}`$ write the code for $w$. At $`\star`$ flip the ordinary answer. Elsewhere flip the ordinary answer only if $w$ is a full word equal to the printed input row. No test of whether $w$ is itself promised is needed.
3. For NOT use ordinary complementation except at $`\star`$, where the result is flipped back. Exact NOT works as a variant. For either convention the complement on the coding positions may **turn an invalid code into a valid one**. The accounting below handles this case explicitly.

The parameters take $`O(\log N)`$ bits besides a fixed program. A gate at a row uses at most $`2(L-1)+b+2`$ lookups of parent bits and polynomial time to form the public indices and compare words. A complete table implementation can copy the probe rows and coding positions once per operation. Model evaluation and orders are outside the physical size of the one witness.

## Accessibility and generated states

The gates $`0\land0`$ and $`1\lor1`$ both write the empty prefix, so their local error sets together cover $T$. To target any outside row, generate the empty prefix and supply the row's consecutive digits on raw wires to binary gates with the previous prefix as other operand. Any required final short digit can be padded with zeros on the right. There is a violation at that row after $`1+\lceil N/b\rceil`$ gates. No promised row remains immune. The construction needs neither an advice column nor a gate identity as an extra argument.

The reachable states even shatter $`D\setminus T`$ with unbounded size. Use NAND by applying AND and then NOT to columns with invalid codes. The AND resets to the empty prefix so is exact outside $T$. The NOT is exact there too and makes the code invalid. Starting with the terminals, arbitrary NAND computations thus remain exact there. Other circuits can still reach a violation on any of those rows.

## What a successful witness must compute

Let a DAG of size $s$ obey the [criterion without orders](replay.md#a-criterion-with-no-orders). Record the valid prefixes emitted at binary gates, keeping a single entry per word if desired. Every valid code used as a parent came from an earlier binary gate. Indeed follow the chain of consecutive NOTs back to a terminal or a binary gate. On the coding positions an odd number of NOTs complements the starting column, an even number restores it. A terminal and its complement are both invalid. A binary gate writes a valid code whose complement is invalid. Consequently a valid parent is an earlier emitted prefix. This also shows that pairing equal parents cannot inject an address.

Every nonempty emitted word comes from appending at most $b$ bits to a previously emitted prefix. Hence the set $P$ of prefixes has at most $s$ nodes and is closed under deleting the last digit, with the last digit allowed to be short only at full length. Write $`F(P)`$ for its full words. The set $U$ of rows with some local error satisfies

```math
U\subseteq T\cup (F(P)\cap D),\qquad |F(P)|\le |P|\le s. \qquad (7)
```

The ordinary answer of the same DAG is therefore exact on at least $`|D|-L-s`$ rows. Which outside rows it can miss is constrained by its own history. This is stronger for the correction cost than allowing an arbitrary list of $s$ exceptional words.

There is also a reverse inequality. Allow $P$ empty and define

```math
J_b(f)=\min_P\left\{|P|+C_{D\setminus(T\cup F(P))}(f)\right\},
\qquad J_b(f)\le 2H,\qquad H\le9J_b(f)+22. \qquad (8)
```

Minimize over trees of the indicated full digits and possibly short last digit. For the first inequality use (7) and the ordinary answer. For the second, generate the prefixes from the root with one physical gate per node and use the two constant gates above for $T$. A shared prefix can feed any number of children. Append an exact circuit on the remaining promise as the designated answer. Every possible mistake is covered, so (1) gives the last inequality. This does not require the designated circuit to identify any row to be ignored.

## Shared correction

Given a witness with $s$ gates, build the indicator of matching each generated prefix. Use the free constant one at the root. To extend a prefix, take the AND of its indicator with the new bit tests, negating a raw input where necessary. This costs at most $`2b`$ gates per new prefix. A full word then has a point indicator. Overwrite every erroneous full word outside $T$ with the required label, using at most two gates per word. For a zero answer use AND with the complemented indicator, and for a one answer use OR. The total cost so far is at most $`(2b+3)s`$, including the ordinary computation.

For arbitrary labels, test membership in $T$ in at most $`2N`$ gates. Form all prefix indicators on its free coordinates for fewer than $`2L+h`$ gates, including the input negations. OR the desired leaves using at most $L$ gates and use a four-gate selector. This adds at most $`2N+3L+h+4\le 19N`$ for large $N$. The labels used to overwrite exceptional points are nonuniform choices, not free oracle inputs to a circuit. This proves (6). For the actual bit the answer on $T$ is simply zero.

**Why the additive cost matters.** On the same domain consider the artificial labelling that is one only at $`\star`$. It has directed cost one. Use the ordinary zero gate $`0\land0`$, which flips at $`\star`$ and is already correct everywhere else. The label has $n$ essential positions on $`W_1`$ by the neighbours of that row, so its exact cost is at least $`n-1`$. This tests the general bound with a different labelling, not a possible choice of endpoint colours on promised inputs.

**Actual labels.** On $`W_*`$, for any one of the $n$ free bits choose an exposing pair by the [parity restriction](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#restrict-any-separator-and-eliminate-physical-gates). On an unrelated flag choose its two names arbitrarily with the first having even parity. This gives $`2^{2l-1}`$ disjoint exposing pairs for the original bit. With $`m=2^{l+1+\lfloor\log_2(l+1)\rfloor}`$ and $`n\le 2ml`$, the pair count exceeds $n$ eventually. Fewer than $`n-1`$ gates cannot hit even one row in each pair by (7), since $`W_*`$ misses $T$. Thus for each bit some pair is completely clean, forcing the bit into the ordinary output cone. Connecting $n$ inputs costs at least $`n-1`$ binary gates. This proves the claimed lower bound for every digit width.

## Checks

[Prefix.lean](Prefix.lean) proves the meaning of the prefix indicators, construction with at most $`2b`$ gates per history entry and overwriting the answer with at most two gates per listed correction. The circuit relation adds one Boolean wire without consuming earlier ones. The valid history, list of corrections and available base answer are premises. The extraction of the history, model operations, endpoint application and counting are hand proofs.

With `here` as in [the replay instructions](replay.md#comparison-and-checks), use

```sh
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/Prefix.lean"
python3 -B "$here/prefix.py"
```

Lean 4.19.0 reports `propext` for `sound`, with `Quot.sound` as well for `compile` and `correct`. [prefix.py](prefix.py) checks all 85 prefixes of the six-bit toy tree with two-bit digits, its 32 outside addresses, the coding rows, input conventions and prefix indicators. On [the parent's printed records](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.py) with $`m=16`$, $`N=457`$ and 1,024 coding and special rows combined, it checks all raw column weights via decoding and tests address formation at $b=1$ and $b=5$ in 458 and 93 gates respectively. No full enumeration of the 457-bit domain is used.
