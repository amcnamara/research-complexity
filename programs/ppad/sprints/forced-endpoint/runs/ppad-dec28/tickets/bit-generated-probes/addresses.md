# The union of possible reads has an exponential price

Under the [same generated-pair guarantee](law.md#quantifiers), let $M$ be the size of a common pool containing every nonlocal address ever read on a generated input. The algorithm is deterministic and may be adaptive. Suppose each output costs at most $q$ distinct other rows per invocation. For $`L=o(N)`$, suppose each promised print can be hit by some $L$-gate circuit and each circuit of at most $L$ gates hits at most $`R=2^{o(N)}`$ rows. Then

```math
q\log_2(1+4M)\ \ge\ (1-o(1))N . \qquad (4)
```

This needs no symmetry. It implies a positive constant lower bound in the new model, hence **optimal order** $`\Theta(1)`$ with [the construction](law.md). It also gives a different answer with polynomially many potential addresses. In that case $`q=\Omega(m)`$ even on generated pairs. The [previous fixed-set upper bound](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-probes/sharp.md) achieves this order with a quadratic pool.

There is a more precise version. Allow a second pool of $B$ addresses, with $`\log_2(1+B)=o(N)`$. If $`q=O(1)`$ and at most $r$ of the reads per invocation come from the first pool of size $`M\ge1`$, then

```math
r\log_2 M\ \ge\ (1-o(1))N . \qquad (5)
```

For **each fixed integer** $`r\ge2`$ we can attain (5) to first order while retaining all [separator comparisons](comparison.md). This counts **addresses**, not the number of ones stored or the number of rows hit.

## A transcript of the first error

For a large family $F$ take [the one-edge prints](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/support.md#a-set-of-easy-rows-large-enough-for-counting) with colour fixed. At the first four coordinates use constant successor bits $`b,1-b,0,0`$ and zero predecessors. For each $`i\ge4`$ independently on each side use the AND of two distinct ordered coordinates from $`2,\ldots,i-1`$. The mutual tail equations force zero by induction, and the source has a nonzero head. There are $`((m-3)!(m-4)!)^2=2^{(1-o(1))N}`$ different prints.

At each $`x\in F`$ choose a witnessing circuit, stopping at its first local error **at this row**. Use this gate as root, retaining its ancestors. Fix operand order. Write down

* the gate operation and two local parent bits,
* the positions of the raw inputs used in the retained computation and the values of $x$ there,
* the ordered list of other addresses queried for this gate at $x$ and both replies at each.

Read both bits on first use and cache them. The list has length at most $q$. Each physical gate has at most two input ports, hence at most $`2L`$ distinct raw positions are needed in the second entry, including any raw operands of the final gate.

Choose one representative $x$ of a record and run **its** circuit on every $y$ with that record. If it already hit $y$ earlier, it succeeds there. Otherwise its local parent bits at $y$ are ordinary, just as at $x$. Equality of the partial assignments therefore gives the same two saved bits. Its parent columns are fixed across all output queries. In particular at every nonlocal address in the record these columns contain exactly the replies of the witness for $y$. Deterministic replay of the query algorithm **for** $y$ on these columns gives the same final answer as in that witness, hence an error. The algorithms for $x$ and $y$ need not be identical. There is no attempt to impose answers at unobserved addresses or to splice two histories. This works even if the algorithm would behave arbitrarily outside its promise.

At most $R$ rows can share a record. Thus

```math
|F|\le 8R\,(1+4M)^q\sum_{j=0}^{\min(2L,N)}\binom Nj 2^j .
```

The list uses an extra symbol for padding. The logarithm of the sum is $`O(L\log_2(eN/L)+L+\log_2(L+1))=o(N)`$ for positive sublinear $L$. This proves (4). With two pools replace $`(1+4M)^q`$ by $`(5+4B)^q M^r`$. Each slot holds padding, a small-pool address with the two replies, or just a large-pool marker with the two replies. The list of large-pool addresses can be padded to length $r$. This gives (5), including the impossibility of zero large-pool reads. Overlapping addresses can be assigned to the second pool first.

[FirstHit.lean](FirstHit.lean) proves adaptive replay and the record-class bound, using a tree chosen by the requested print, operation and local bits. The earlier-hit alternative and agreement of clean values under the partial assignment supply the circuit hypotheses. Unrolling a deterministic procedure to its finite transcript tree for a fixed length, the circuit induction, encoding lengths and asymptotics are hand arguments. Unreachable branches can be completed arbitrarily. Using the [Lean setup](law.md#formal-check) with `FirstHit.lean` in the command, `replay` uses `propext`, `actual` also uses `Quot.sound`, and `transfer` and `count` use `propext`, `Classical.choice` and `Quot.sound`.

## Achieving the exponent with two or more large addresses

Already in [the main rule](law.md#match-rows) all the base, token, control and bit match addresses together have size $`2^{O(m)}`$. Only name match rows need a larger pool, of size $`4((m+1)^n-1)`$ where $`n=m-1`$. No invocation needs more than four of these, and the logarithm of their count is $`(1/4+o(1))N`$. This saturates (5) at four.

For general fixed $`r\ge2`$, retain the control and base rows, the twelve bit match families, the phase rules and the tokens unchanged. Replace just the four name match families. Group the two successor name fields together and likewise the two predecessor names. Write $`b=\lceil 2n/r\rceil\le n`$. The new large addresses describe

* a nonempty support $`U\subseteq I`$ of size at most $b$,
* for each included coordinate, a choice of one of the two groups and the pair of requested names in that group.

Use nullary zero predecessors, constant one at colour and nullary zero elsewhere outside $U$. At an included coordinate requesting names $`j,k`$, for unequal names use a binary record with these ordered inputs and one of two distinct essential tables for the group. For equal names use a unary copy for one group and negation for the other, on that common name. This is an equivariant injection. It permits a different group at each included coordinate. Even with self names or zero names it is disjoint from the retained rows. The only retained rows with constant-one colour and zero predecessor have all-ones successor. The pool size satisfies

```math
M=\sum_{u=1}^{b}\binom nu 2^u m^{2u}
\le 3^n m^{2b},
\qquad \log_2 M=(1/r+o(1))N ,
```

using also the term of size $b$. Here and in (5) the limit is taken at fixed $r$.

A singleton now tests **two** requested relation cells. Use the same launch and deletion recursion. After active round $t$, an address is live just if its size is at most $t$ and the requested pairs all match. Per support of size $u$ at most $`2^u`$ patterns are live, one per choice of groups. At any active gate the ordinary AND is zero on all these rows. Together the match families contribute at most $`12(2^n-1)+3^n`$ local errors per gate. Each can still be hit individually by writing the requested partial data.

On an outside continuation keep the sixteen tests at colour and the twelve full bit matches. Define the **total law** to check the four name relations directly at all noncolour coordinates using the base. This is equivariant and costs $`4n`$ extra reads without a generated guarantee. On generated pairs the full bit matches already require at least $n$ previous active rounds. At that point every group match of size at most $b$ is available. Hence the following fixed short test gives exactly the same result.

List the successor group at all noncolour coordinates in numerical order followed by the predecessor group in the same order. Split the $`2n`$ entries into at most $r$ consecutive intervals of length at most $b$. Since two occurrences of the same coordinate are $n$ places apart, each interval is a legal address. Probe these addresses with the patterns taken from the requested row. Their conjunction tests all names. If a full bit match fails neither name test can change the result. The numerical order is used only in the short implementation.

The largest number of large addresses read is at most $r$, including the two deletion queries inside a large row. At most $`40+r`$ other rows in total suffice. The union of the remaining addresses has size $`2^{O(m)}`$. The bit layers still force the full $n$ rounds, so the charge of $`m+1`$ physical gates per outside hit is unchanged. One can reach any outside print in $`18m+1`$ gates as before. All rows in the new address set satisfy the same guard, giving (3) and the same $`m+1`$-gate redesign. Membership in the new address set is tested by inspecting local records and counting included indices. Neither implementation needs to enumerate the pool.

[paired.py](paired.py) checks this variant's address layer with `python3 -B "$here/paired.py"`. At $`m=4`$ the $`35{,}936`$ possible paired addresses for unrestricted support are distinct from one another and from the retained rows. The script checks $`215{,}616`$ transported patterns, $910$ comparisons with whole-name equality, and the interval property at widths through $128$. It does not run the variant's entire gate recursion.

## Comparison with static membership

[Garg and Radhakrishnan, preprint v1, Definition 1](https://arxiv.org/pdf/1612.09388v1#page=2) specify the nonadaptive bit-probe model for membership. Compare the [STACS 2017 publication](https://doi.org/10.4230/LIPIcs.STACS.2017.38). [Radhakrishnan, Sen and Venkatesh, v4, Theorem 5](https://arxiv.org/pdf/quant-ph/0007021v4#page=14) give the classical deterministic counting inequality. At singleton set size it already puts a lower bound of this exponential order on storage when an exponentially large universe must be distinguished in constantly many bit probes. Dividing a single key into blocks and testing one indicator per block is the corresponding elementary upper bound.

There is no assumption here that a history stores an exact singleton or even has its first error on the same gate at different rows. It can already have hit up to $R$ rows, and a new query receives the two local bits for free. The partial-assignment and representative argument accounts for that freedom. The construction must build the indicators through **the same** equivariant binary operation with sparse errors on every generated history, inside actual promised prints. These are the extra steps beyond the static comparison.
