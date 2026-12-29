# The local work behind short communication

Keep [all pins, gates and crossing costs](pins.md) and the [unique-endpoint promise](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/paths.md). The input length is $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$. The source is $`s=0^m`$, with $`P(s)=s`$, $`S(s)\ne s`$ and $`P(S(s))=s`$. An edge must satisfy both maps. There is exactly one endpoint other than $s$, with cycles and isolated vertices allowed. Nothing is required off this promise.

**Quantitative simulation.** Let $T$ be a public bound on the number of edges from $s$ to the genuine sink, $`1\le T\lt 2^m`$. There is an ordinary, nonuniform fan-in-two separator of size and crossing count

```math
 G=O((T+1)N^6),\qquad
 c=O(m(1+\log\log(m+2))). \qquad (3)
```

The same communication order works for all unique inputs with polynomial-space local message functions. Consequently if $`\mathsf{PSPACE}\subseteq\mathsf{P/poly}`$ there are circuits achieving polynomial size and this crossing bound on the **full** unique domain. Even a subfamily on which every polynomial-size separator misses this crossing order would imply $`\mathsf{PSPACE}\not\subseteq\mathsf{P/poly}`$. No such assumption is needed for (3). One can take $`T=2^m-1`$ in (3), at exponential cost. An ordinary polynomial-size separator alone has not been shown to meet both targets.

## What the circuit simulation must pay

For a fixed input cut, a circuit of size $G$ with $c$ crossing producers yields a protocol with fixed sender order using $c$ bits and $`O(G)`$ local gates in total. Send a value once when its producer is reached in topological order. Every consumer can reuse that bit. The output owner can decide privately, or add one bit to make the output public. Conversely a protocol with fixed sender order, using $d$ bits and local circuits with $H$ gates including all state updates, compiles into a circuit with at most $`H+O(d)`$ gates and $`d`$ crossings. Add identity gates where necessary and retain the ownership of the sending party for each transmitted bit. A public sender rule depending on earlier bits can be run locally on each side and implemented with two fixed sends per step, the inactive sender contributing zero. **The cost of computing the rule and the two candidate bits belongs in the local size.** A polynomial-time bound per step with polynomially many steps suffices. A different unpriced circuit for every transcript need not give polynomial total size.

In particular an ordinary separator of size $G$ may be placed entirely at Bob, sending every successor pin once at a cost of $`N/2`$ crossing values. The [earlier midpoint family](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/decision.md#what-survives-arbitrary-circuit-sharing) achieves $`O(N)`$ size and $`O(m\log\log m)`$ crossings by summing multiplexer costs over the equality levels. There is no analogous printed midpoint array for arbitrary successor orbits. We account for generating the points and decoding the last interval.

## The transcript

Write $`p=T+1`$ and $`x_i=S^i(s)`$ for $`0\le i\le p`$. The true path ends at $`x_t`$ for $`1\le t\le T`$. Test zero positively and sentinel $`p+1`$ negatively. At any positive real index $i$, Alice supplies $`i,x_i,x_{i-1}`$. Bob returns one precisely if

```math
 P^i(x_i)=s,\qquad P^k(x_i)\ne s\quad(0\le k\lt i),\qquad P(x_i)=x_{i-1}.
```

The [exact-test argument](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/paths.md#a-test-which-certifies-another-starting-point) applies even at positions after the real path. Every genuine prefix passes. A late pass would give a real incoming edge and first hitting time $i$ to $s$ under $P$. Real forward edges increase a finite such time by one, since the next vertex cannot be $s$. Hence this vertex leads to a sink of height at least $`i\gt t`$, distinct from the unique sink. This is impossible. The test is therefore true exactly through $t$.

Use the public catalogue of syntactically legal successor descriptions with ordered distinct live names, arbitrary tables including inessential arguments and zero padding. Impose no source filter on the catalogue. These codes represent every allowed map. If an input convention allows repeated live arguments, a local table restriction can first identify them and discard repeats. The exact first-message comparison below uses the stated catalogue throughout.

Let $`C_j`$ count the descriptions generating the same successor word through position $j$. Alice starts at zero and chooses the first later $j$ with $`2^m C_j\le C_i`$ from the preceding checkpoint $i$. Continue and append sentinel $`p+1`$. There are at most $`\lfloor N/(2m)\rfloor`$ actual drops as each divides a positive count by at least $`2^m`$. Send the number of actual drops, then halve by list ordinal, paying the fields and the reply at each midpoint. Use at most

```math
 d=\left\lceil\log_2(1+\lfloor N/(2m)\rfloor)\right\rceil
```

bits for that count and $d$ tests, padding unused tests. With position width $`\lceil\log_2(p+2)\rceil=O(m)`$ the cost is $`O(m(1+d))`$. At the consecutive final checkpoints $`i,j`$ we have $`i\le t\lt j`$. Bob knows the word through $i$ by reversing the predecessor chain from $`x_i`$. Alice sends $`i,j,x_i`$ again, the $m$-bit address below, and $`x_j`$ if real, with a dummy otherwise. From the extension and final symbol Bob finds the first failed mutual step after $i$. Its tail is $`x_t`$. This step is available even at the sentinel since $`p\gt t`$. Bob returns the bit. The circuit has fixed wires for every possible field in these bounded rounds.

## Integer addressing without a public list

The earlier [dictionary argument](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/checkpoints.md#choosing-positions-without-sending-a-list) ranks extensions of length $`j-1`$ that retain a large share of the class. Computing that list explicitly may be expensive. Instead arrange **all** $`M=C_i`$ descriptions consistent through $i$ by their extension bits in time order, with any fixed row order at each time. Each extension occupies one block. Let $`[l,l+w)`$ be the block of the actual extension, with $`w=C_{j-1}`$. With $`B=2^m`$ the first-drop rule gives $`Bw\gt M`$. Use

```math
 z=\left\lceil\frac{lB}{M}\right\rceil,\qquad
 R=\left\lfloor\frac{zM}{B}\right\rfloor .
```

Then $`lB\le zM\lt lB+M\lt(l+w)B\le MB`$, so $`0\le z\lt B`$ and $`l\le R\lt l+w`$. Transmit $z$. Bob locates rank $R$ in the correct block. Neither party needs the underlying description at that rank.

For implementation, a prefix of observed transitions prescribes just one output bit of a specified row on each observed input. Maintain one surviving list per row, initially all $`2+4m+16m(m-1)`$ records. Filter independently at each prescribed bit. The product of list lengths counts matching descriptions **exactly**, including at a partial next symbol since its input vertex is already fixed. Thus Alice obtains $l$ by adding the zero-child count whenever her actual next bit is one. Bob obtains the same extension by comparing his rank with the zero-child count and subtracting that count on a one. The input row constraints through $i$ can be accumulated by Bob **in reverse order** as he traverses $P$, since they are intersections. Bob only needs the current vertex, the rank and the surviving lists. No inversion of a private name or reconstruction of an unknown catalogue element is required.

## Local resources and the full promise

There are $`O(m^3)`$ record flags across all lists. The products and the address calculations use $`O(N)`$ bits, including the factor $B$. One can filter the flags, count by serial increments and recompute the product by ordinary binary arithmetic in $`O(m^3 N+mN^2)`$ gates per prescribed bit. There are $m$ bits per vertex. Indexed input access can use a binary multiplexer per name. A forward pass builds the $`O(\log m)`$ checkpoint records and their count. A second pass suffices for the address after the bracket is known. Bob uses at most $d$ reverse tests of length at most $p$, one reverse filtering pass and a forward decoding pass with mutuality tests. Time and position counters fit in $`O(m)`$ bits. All scans can be padded to their public limits and their register updates gated by comparisons. Even charging $`O(N^5)`$ gates per vertex per pass, and allowing $`O(N)`$ passes, gives (3). The circuit has no free input-dependent preprocessing or free output-length signal.

For the full promise, the register state in this computation is polynomial in $N$ even when the loops have exponential length. A fixed local message bit is computable in deterministic polynomial space from one half, the public length, the previous messages and the requested field position. Recompute intermediate state if needed. On bad transcripts or malformed encodings use bounded loops, dummy answers for invalid ranks and defaults on division by zero or array overflow. These conventions make a total language of indexed local bits. If that language has polynomial-size circuits, use a copy per field bit and feed earlier transcript values forward. This still uses polynomially many gates. It proves the conditional statement and identifies the actual local circuit requirement. The [first-message construction](opening.md) gives a converse for retaining **that message**. A redesigned separator may send something else.

## Checks

[Interval.lean](Interval.lean) verifies `address`, recovery of the same leaf for every heavy block in a binary tree of multiplicities in `decode`, and the two-threshold inequality `no_third` used in the [opening comparison](opening.md). The four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The [earlier formal graph argument](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/Restarts.lean) covers the exact positive test. Counting compatible rows, the implementation and the circuit costs are hand arguments.

```sh
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings"
(cd lean && "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/Interval.lean")
python3 -B "$work/counts.py"
```

The [finite check](counts.py) enumerates all multiplicities zero through two on the eight three-bit words for budgets one through four bits. It recovers the correct block on all 64,336 eligible tests. It also tests the flag examples reported separately.
