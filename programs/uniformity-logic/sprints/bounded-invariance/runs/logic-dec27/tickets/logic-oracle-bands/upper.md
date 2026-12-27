# From first words to interval tests

For a positive integer $N$ let $`h=|\mathrm{bin}(N)|`$, with no leading zeros. For a fixed positive integer function $f$ and a binary language $L$, let $`B_f(L)`$ accept this input just when some integer in

```math
 I_f(N)=[N,N+\lfloor N/f(h)\rfloor]
```

has its **canonical** binary word in $L$. Reject all other inputs, including the word for zero. Assume $f(h)$ can be generated in binary from $`1^h`$ in deterministic $`2^{O(h+1)}`$ time without any oracle.

Use a common charged membership oracle $A$. Let $`\mathcal P(A)`$ mean that every binary $`L\in\mathrm{NE}^A`$ has a deterministic transducer with $A$ which, on $`1^k`$, returns its first accepted word of length $k$ including all leading zeros, or reports absence. The allowed time is $`2^{O(k+1)}`$. The predicate on canonical inputs above does not change this all-words convention for first-word output.

Use the [same machine model](https://github.com/amcnamara/research-complexity/blob/87f1db8bf0b914aab37c79a0bba67e709e592126/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-intervals/intervals.md#one-charged-interface). All queries start empty, cost at least one step per written symbol and are cleared on the charged reply. Count setup, computation, subcall inputs, copies, query costs and output. $`\mathrm E^A`$ and $`\mathrm{NE}^A`$ refer to deterministic and nondeterministic linear-exponent time with this interface. There is no advice. Constants can depend on fixed programs and the chosen oracle. We need no procedure to infer a clock exponent from a description.

## Two direct controls

For $f=1$, $`[N,2N]`$ is a suffix of length $h$ followed by a prefix of length $h+1$, considering just the canonical positive numerals. Obtain the largest canonical accepted word at length $h$ and the smallest at length $h+1$. Use first-word output for the canonical filter of $L$ and for the language of bitwise complements of its words. Both are in $`\mathrm{NE}^A`$. The latter may have leading zeros. Accept on a present maximum at least $N$ or a present minimum at most $2N$. This includes $`2N=2^h`$ and takes linear-exponent time under $`\mathcal P(A)`$.

For $f(h)=h$ even both extrema can be insufficient. At $N=10$ the interval is $`[10,12]`$. Canonical sets $`\{8,15\}`$ and $`\{8,11,15\}`$ agree on both extrema at all lengths and give opposite answers. This only rules out using those particular summaries. The hypothesis allows arbitrary fixed auxiliary languages.

## The size of an encoding

For each $`h\ge1`$ let $m_h$ be the least power of two at least $f(h)$, capped at $`2^{h-1}`$. Define

```math
 b_h=2^{h-1}/m_h=2^{s_h},\qquad
 W(h)=m_h(s_h+1),\qquad F(H)=\sum_{h=1}^{H}W(h).
```

Then $`h\le W(h)\le2^{h-1}`$. Indeed, starting with one cell, a doubling of the cell count replaces $s+1$ by $2s$ bits per former cell for $`s\ge1`$. This is nondecreasing from the initial $h$ bits to one bit per integer. In particular $`H(H+1)/2\le F(H)\lt2^H`$.

**Upper bound.** For any oracle satisfying $`\mathcal P(A)`$ and every $`L\in\mathrm{NE}^A`$, there is a deterministic test with $A$ for $`B_f(L)`$ taking time

```math
 2^{O(\sqrt{F(h)})}.
```

Write $m,b,s$ for the parameters at length $h$. Divide the half-open integer range $`[2^{h-1},2^{h+1})`$ into $3m$ consecutive cells of width $b$. This covers the entire possible query and the boundary at $`2^h`$ is a cell boundary. Every query has at least $b$ points. Indeed if $`f(h)\le m`$ then $`\lfloor N/f(h)\rfloor\ge b`$, and in the remaining case $b=1$. Also

```math
 0\le\lfloor N/f(h)\rfloor\lt 4b
```

because $`N\lt2mb`$ and $`f(h)\gt m/2`$, including at the cap.

Keep the minimum and maximum accepted **offsets** from the left edge of every cell, or an empty flag. This suffices. If there is a hit in a cell and neither extremum lies in the query, then the minimum lies strictly to the left and the maximum strictly to the right. The whole query would lie strictly inside a cell with fewer than $b$ points available to it. Conversely any extremum in the query is an actual hit.

For each extremum use one field of width $s+1$. The allowed values are the default $b$ and, for each canonical accepted offset $u$, the value $u$ in the minimum field or $b-1-u$ in the maximum field. Always allow the default. The least allowed value in each field is exactly the required encoding, even for $s=0$. Altogether the fields for length $h$ have $`6W(h)`$ bits.

## Use one auxiliary language

Order all fields by increasing $h$, then by cell from left to right, minimum before maximum. Use one word of capacity $k$ at each length $k=1,2,\ldots$. Place the next whole field in the current word if it fits. Otherwise pad its unused suffix with zeros and try the same field at the next length, repeating if needed. Positive field widths and unbounded capacities give a complete allocation.

Two estimates ensure that these positions can be used uniformly.

1. A field for $h$ cannot even be tried at a length $`k\lt h`$. Earlier fields alone require at least $`3h(h-1)`$ bits, whereas all capacities through $h-1$ sum to $`h(h-1)/2`$. The first length is automatic.
2. Let $K$ be the position, measured by word length, of the last field through length $H$. For each $`i\lt K`$, the load at $i$ plus the width of the first field that failed to fit exceeds $i$. That field fits at $i+1$ because its source length $h$ satisfies $`h\le i`$ by the first estimate and its width is at most $h$. Thus the loads in the two successive words sum to more than $i$. Count only fields through $H$, including in the final word. Summing the adjacent load bounds gives

```math
 K(K-1)/2\le 2\cdot 6F(H),\qquad K\le 1+\sqrt{24F(H)} .
```

Define one binary language $U$ on words of length $k$. Reconstruct that word's layout. Require zeros at all padding positions and require each field independently to be allowed as above. Reject at length zero. Every positive length has a feasible word by taking defaults. The lexicographically first feasible word simultaneously minimizes **every** field. If any field were not minimal, replacing it by a smaller allowed value would give a smaller feasible word of the same width. Independence holds even when two fields use the same cell, since each has its own accepting computation.

To reconstruct through $k$, generate fields only through source length $k$. Later fields cannot be placed there. Binary arithmetic, generating $f$ using its stipulated clock, and even enumerating all the cells for these lengths take $`2^{O(k+1)}`$ time. For a nondefault field invert its offset encoding, construct the canonical word of length at most $k+1$ and simulate the fixed nondeterministic program for $L$ with its linear exponent. Require success separately at every such field. There are at most $k$ fields to verify, so $`U\in\mathrm{NE}^A`$.

On the actual input, compute its band and the layout through the last field for $h$. Obtain the words of $U$ through that position by the one transducer supplied by $`\mathcal P(A)`$. Access at shorter and longer lengths is fully charged. A word containing some later fields is returned in full. Ignore its unneeded suffix. Extract the extrema and compare with both endpoints. The bound on $K$ and $`\sqrt{F(h)}=\Omega(h)`$ pay for every subcall and the remaining $`2^{O(h+1)}`$ work. This proves the upper bound with a fixed program and no precomputed table.

For $f(h)=h$, $`m_h=\Theta(h)`$ and $`s_h+1=\Theta(h)`$. Thus $`F(h)=\Theta(h^3)`$ and the time is $`2^{O(h^{3/2})}`$. A constant positive denominator gives $`F(h)=\Theta(h^2)`$ and linear-exponent time.
