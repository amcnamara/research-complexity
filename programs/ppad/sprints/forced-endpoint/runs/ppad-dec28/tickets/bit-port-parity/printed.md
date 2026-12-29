# Reading bits of an ordinary printed grid

Under the same [acceptance conditions](exchange.md) with $`\lambda\in\{1,2\}`$, there are infinitely many printed lengths $N$ where one name test must read $`\Omega(N)`$ individual bits of the grid description, charging setup and decoding. This uses **ordinary acyclic gate lists**, with exact fixed-width indices as in [the grid format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions). The grids have two box rows, a supplied triangle and odd parity. This bound is linear in the input, hence compatible with ordinary polynomial time.

A probe returns one named bit, including any bit of wiring. Only length-dependent advice and computation on observations are free. Tests can read different parts of the description for different names. The argument uses the address encoding of [the earlier printed bound](https://github.com/amcnamara/research-complexity/blob/a72bd885742e10158e39bded149d72661afc0115/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/bits.md#put-many-encodings-on-each-row), adapted to the two tables, a missing-column sentinel and a separate exit. No conversion to fixed-locality tables is needed here.

## Fixed bits and variable indices

Take $`n=2^k`$ with $k$ a positive multiple of $32$ and $w=k/16$. Use the [two-table family](layout.md), including all permutations, red extensions and deletions of two ordinary images. Encode each value $0$ through $n$ in five fields of length $k/4$, four low chunks and a zero-padded high bit. Each field of value $v$ receives its own $k$-bit address $x$ satisfying $Dx=v$ over the binary field. Use every such encoding independently per field, reusing the same address throughout the printed circuit. The matrix $D$ has $k/4$ rows and $k$ columns, with every nontrivial row combination of weight at least $w$.

Indeed, add each row outside the balls of radius $w-1$ about the current span. One ball has size at most

```math
\sum_{i=0}^{w-1}\binom{k}{i}\le 4^{k/16}(1+1/4)^k\lt 2^{k/2}.
```

There are fewer than $`2^{k/4}`$ centers. Greedy enumeration in polynomial time in $n$ works and the rows are independent. For any choice of fewer than $w$ address coordinates, every assignment to them has equally many extensions for **each** $v$. A rank drop on deleting those columns would give a nontrivial combination supported on them. Thus fixing $a\lt w$ positions leaves $`2^{k-k/4-a}`$ choices. This is the elementary [dual distance and independence property](https://www.cs.cmu.edu/~venkatg/teaching/au18-coding-theory/pset1.pdf#page=2), applied also to translates.

## Wiring the two lookups

Compute the row or column index requested by the tile rule on $O(k)$ bits. A constant number of lookups suffice. For one such index $z$ use binary prefix trees to form indicators of equality with each $k$-bit integer and, for each low chunk, each possible chunk value. This costs $O(n)$ gates. Make a block of $n$ copy gates per chunk, with wire numbers beginning at a multiple of $n$. At offset $x$ the copy is the equality indicator of that chunk of $z$ with the fixed value $Dx$. Also make aligned blocks of the indicators $[Dx=0]$ and $[Dx=1]$ for testing high fields. Alignment by padding costs $O(n)$.

To test an ordinary stored value for equality with $z$, tap its four chunk blocks and the high-zero block using that entry's five addresses. Combine by AND. A tap is a copy gate reading the selected wire and ignoring a fixed second argument. Every variable bit of every wire number is one address bit, since adding a low $k$-bit offset to an aligned base causes no carry. All gates referenced this way are earlier in the list.

* For $F(z)$, test $P(j)=z$ for each ordinary $j$. The selected index is the low part of the answer, default zero. The separate high bit is the OR over rows $i$ of $`[z=i]\land[F(i)=n]`$, using the high-one block for the latter test. Thus missing and exit differ even though both lack an ordinary preimage in this lookup.
* For $P(z)$ at $z\ne0$, test $F(i)=z$ for every row $i$. Use the selected row index and set the high output to one precisely on absence. This distinguishes a legitimate preimage at row zero from a missing column. For $z=0$ force the unused output to $n$. All ordinary values are distinct among positive images.

For an index from indicators with at most one success, each subtree of height $j$ outputs presence and $j$ suffix bits, default zero. OR the child presences, take right presence as the high bit and OR corresponding lower suffixes. Pad unused positions with zeros. This costs $`O(\sum_{j=1}^k jn/2^j)=O(n)`$ gates. The second lookup uses its one-success property only for $z\ne0$.

Instantiate these blocks in [the tile computation](layout.md#cost-and-replay), making separate tap copies when needed. The geometry, label truth tables, dimensions and supplied data are fixed by size. The remaining arithmetic takes polynomially many gates in $k$. In particular $S=144n$ permits shifts and fixed constants. Both $F$ and $P$ blocks may be retained even on unused branches. With padding there are $`\Theta(n)`$ gates and $`N=\Theta(nk)`$ bits including all names and header fields. The [fixed southwest variant](result.md#literal-colours-and-scale) changes only the fixed local rules. This is a uniform list construction in time polynomial in the printed size. Every combination of allowed field addresses produces a valid input. Changing any of them affects only the corresponding low bits of tap names.

## Transport of an accepting run

Suppose each name reads at most $B$ printed bits. Pull the entire transcript on a fixed encoding back to the distinct address bits observed, identifying repeated copies. Mark a table entry heavy if at least $w$ of its bits were observed in total over its five addresses. There are at most $`r=\lfloor B/w\rfloor`$ heavy entries. If only light entries change value, for this transcript the sets of consistent old and new encodings have equal size. For unchanged fields this is immediate. For changed fields it follows from the rank calculation and independence across fields. Equality also holds for a partial assignment from an adaptive test, because the recorded replies force all the same choices along that branch.

An accepting blue run on a blue permutation must make its missing forward row heavy. Otherwise the red extension would admit the same transcript. Choose one blue acceptance per control **and encoding** for counting. Touch ordinary columns using heavy entries alone, at most $r-1$ columns. For a surviving start in [the exchange](exchange.md#exchange-among-several-controls) all changed entries are light. For each fixed control, deletion, name and accepting transcript, match all consistent control encodings bijectively with the consistent deletion encodings, for example in lexicographic order. Use this same bijection on the subset where this acceptance was chosen. The choice need not be constant across encodings.

On a fixed deletion encoding, a given surviving name determines its transcript, including all heavy entries. Among the distinguished forward rows precisely the missing row of the originating control was heavy. This determines the swap. Given that control, the name and transcript also fix the bijection, so its inverse determines the originating encoding. Thus there is at most one charge to each name on each deletion encoding in a fixed group. This is exactly the replay and recovery hypothesis of [the finite count](Exchange.lean). All inputs have the same number of encodings. Counting with this additional factor gives

```math
(3-\lambda)(n-1)\le6(\lfloor B/w\rfloor-1).
```

For either cap this forces $`B=\Omega(nk)=\Omega(N)`$. The proof concerns the cost of checking an arbitrary guessed name even with free computation. It leaves open what an algorithm can do after reading the input. Here $S$ itself is linear in $n$. The exponential dependence on coordinate width in the label model is a different resource statement.

## Coverage

[The circuit check](checks.py) uses a small four-bit address alphabet and a one-row matrix, checking the full light-coordinate property there. It tests the two lookups with fixed truth tables, aligned parent names and explicit sentinel cases. The large matrix construction, assembly with the grid circuit, asymptotics and transport proof are by hand.
