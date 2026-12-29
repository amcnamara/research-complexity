# Redesign for the forced output

Use the full [model](law.md) and write $`C_N`$ for ordinary minimum separator size with arbitrary mixed answers. Both [the basic operation](law.md#operation) and [the delayed version](delay.md) have the following comparison. The basic count uses $`r=1`$. Write $`H_N`$ for the minimum passing [directed witness](https://github.com/amcnamara/research-complexity/blob/7e595592ac8f3ae760acfc939a8a265b3f60adaa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models/replay.md#domain-witness-and-price) for the particular operation. It is one physical DAG for all rows and all orders, paid once. Write $`U_N`$ for minimum ordinary separator size with just the **root** required to keep its ordinary value throughout every freezing order off $`T'`$. Thus $`U_N`$ permits hidden changes. For all sufficiently large powers of two,

```math
(2-o(1))N\le H_N\le C_N\le U_N\le C_N+O(N), \qquad (7)
```

```math
C_N\le \left(1+\frac{8+o(1)}{r}\right)H_N+(2+o(1))N . \qquad (8)
```

Consequently the basic law gives $`C_N\le(10+o(1))H_N`$. With $`r=\lceil\sqrt w\rceil`$ the factor is at most $`2+o(1)`$, and $`H_N,C_N,U_N`$ all agree up to relative $`o(1)`$ on any subsequence where $`C_N/N\to\infty`$. The latter is a conditional comparison, with **no claim** of such growth. In contrast, the [all-wire price](guards.md) is at least $`(7/5-o(1))C_N`$ even allowing redesign of the separator.

## Keeping only the root stable

Start from any ordinary separator. Apply the $`m+1`$ [shared raw copies](guards.md#which-exemptions-matter). All local hits off $`T'`$ are now in $E$. Compute a second branch that tests exact membership in $E$ and supplies the label there. The branch has ordinary cost $`O(N)`$.

For detail, check the header, then scan the records in parallel. In the successor template there are just three special successor outputs and one special predecessor. In the predecessor template there are two special successor outputs and one special predecessor. For each of the two templates separately, require the colour successor to have the unary copy format. Among noncolour successors require exactly one nullary one, exactly one of the specified binary types in the first template and none in the second, and otherwise exact nullary zeros. Require exactly one nonzero predecessor record, at a noncolour index, of the specified unary or binary type, and all others exact nullary zeros. Check truth entries and padding. A running pair of bits for seen and repeated verifies uniqueness. For each special role extract the output index and names by masking and OR by digit, and compare the resulting constantly many words to enforce exactly the index equalities, distinctness and slot choices in [the two families](law.md#common-errors-on-sensitive-pairs). These tests take $`O(mw)`$ gates including extraction. The same comparisons give the answer. This rejects malformed strings as well.

Select this answer on $E$ and the original branch elsewhere. Guard each binary of the new computation before use, and insert one OR with zero at its incoming interface from the original branch. Thus no new binary has a hit off $`T'`$. At every prefix the new gates on such a row apply their ordinary operations to the current signals, since the parents of any already frozen gate are themselves frozen. The computed selector is therefore correct throughout. It masks all changes of the old branch on $E$, and off $`E\cup T'`$ the old branch never changes. In ordinary evaluation even the old answers outside $D$ are unchanged since $`E\subseteq D`$. This proves the upper bound on $`U_N`$. The linear stand-alone lower bound on handling $E$ does not imply a linear lower bound on $`U_N-C_N`$.

## Passing the directed test

If the final root is wrong, the directed test requires some step from correct to wrong. Every ordinary separator passes, as the initial output is correct. For instance a local hit in the original DAG by itself has no adverse consequence for this test. Conversely on a row with no hit anywhere, the root is unchanged. The ordinary output of a passing circuit must be correct there. These implications give $`H_N\le C_N`$ and reduce (8) to correcting a size $s$ witness that may be wrong on $`G\cup E`$ and at most $`\lfloor s/(rn+2)\rfloor`$ further prints.

On $G$ the only mutual edge is the source edge, so the first truth entry of the colour successor is correct. Test all predecessor truth entries for zero or all successor arities for zero. This uses $`O(m)`$ gates.

For (8) we want to avoid the separate membership scan costing $`O(N)`$. Enlarge $E$ to the following region $R$ in $D$.

* There is just one nonnullary predecessor, at some $`i\in I`$. All others are nullary zero.
* At most one noncolour successor is nonnullary. The colour successor is arbitrary.

Testing these shape conditions takes $`O(m)`$ gates by reading arities and constant values. This covers both templates. Write $`z=S(0)`$, a vector of raw truth entries. The only possible tails are zero and $`e_i`$. When $`z\ne e_i`$, it is an endpoint and the forced answer is $`z_0`$. When $`z=e_i`$, put $`h=S(e_i)`$. There is a further edge just if $`P_i(h)=1`$, in which case $h$ is distinct from zero and $`e_i`$ by the source condition, and its colour gives the answer. Otherwise use $`z_0`$.

For each side, each of the two slots and each digit take the OR of that digit over **all noncolour records**. These $`4w`$ wires give the names at the possible special records since unused names are zero. Beyond these ORs only $`O(m)`$ gates are needed. Retrieve truth tables, arities and one-hot index flags by scanning records with arity tests. Evaluate the colour successor and the possible nonconstant noncolour successor at $`e_i`$ by indexing the one-hot vector with their names, taking the colour names directly from the print. All other coordinates of $h$ agree with $z$. Select the changed entries, then index $h$ for the predecessor record. A binary selector tree on $m$ entries has $`m-1`$ constant-size multiplexers and there are constantly many lookups. Use the tables according to the actual arities. This proves the price even when the noncolour successor exception is absent.

## Share the ORs with all point corrections

Use the [earlier batch argument](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/cost.md#correcting-the-exceptional-rows) with

```math
b=\lfloor\log_2 N-4\log_2\log_2 N\rfloor .
```

Batch the exceptional words off $`G\cup R`$ in groups of at most $b$, using one empty batch if necessary. For a batch of $t$ words group the raw positions by their $t$-bit pattern **and** by which of the $`4w`$ disjoint ORs they enter, with one further category for other bits. Use one AND and one negated OR of the group inputs for the two unanimity tests, with fan-in expanded and the OR wire retained. There are at most $`(4w+1)2^t`$ groups. The cost of these tests is at most $`2N+O(w2^t)`$. Merge the ORs of the first batch by category to supply the $R$ computation. For each point conjoin the appropriate unanimity tests and overwrite the output there. The number of further gates per batch is $`O((t+1)w2^t)=o(N)`$. The points and their labels are nonuniform constants. No model gate receives these constants as extra inputs.

Apply the $R$ and $G$ corrections last. Since $`b/w\to1`$ and $`rn+2=(1+o(1))rm`$ uniformly for $`1\le r\le w`$, the resulting ordinary size is at most

```math
s+(2+o(1))N\left(1+\frac{s}{b(rn+2)}\right)+O(m)\ \le\ \left(1+\frac{8+o(1)}{r}\right)s+(2+o(1))N .
```

This proves (8). The test uses actual sharing between two corrections. Charging a separate linear name scan in addition to the first batch would worsen the constant.

## Lower estimates and free completions

For $`s\lt2N`$ there are $`O(w)`$ outside hits off $`G\cup E`$. The [sensitivity and restriction proof](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/cost.md#why-a-passing-circuit-still-pays-twice-the-printed-length) survives this exclusion.

1. In each single-name pair take **two** extra fresh noncolour outputs copying fresh input coordinates. Avoid the tested addresses, dummy, colour and all active coordinates. Vary one copied name over $`m-O(1)`$ choices. These copies vanish on both possible tails and are ignored by the predecessor. Thus each digit still has disjoint opposite-label pairs outside $R$, with nonconstant successor and nonzero predecessor. Some pair avoids every outside hit. All $`4mw`$ raw name positions must reach the ordinary root.
2. In the referenced parity restriction there are many nonnullary predecessors and a nonconstant successor, so it misses both $G$ and $R$. Put $`d=w-\lceil\log_2 w\rceil-1`$, $`q=2^d`$, $`a=2(m-3-q)`$. The $`q^2/2`$ choices of a fixed first pair leave a clean restriction with $a$ parity blocks of $d$ digits. The cited block elimination costs $`3ad-2a-1`$ binary gates, and marking the other necessary inputs removes at least $`4mw-ad`$ further binary gates. This gives $`s\ge4mw+2ad-2a-1=(2-o(1))N`$. We import that hand argument, without independent review.

The [smaller projection](https://github.com/amcnamara/research-complexity/blob/02e2a825b48e84a37b6d01fa855d61b54dd5764c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-generated-probes/comparison.md#smaller-printed-length) also avoids $G$ and $R$ by its fresh successor chain and nonzero predecessor. Its disjoint copies preserve both forced colours. At $`m=8m_0`$ the same outside count therefore gives $`C_{N_0}\le H_N`$ for large powers. Nothing here requires a fixed answer on a mixed print. The comparisons leave the unrestricted growth of $`C_N`$ open.
