# Printing many turns and a small set of control bits

We use two kinds of data in an ordinary **indexed** two-input Boolean gate list. The first is a small vector of control bits. The second is a table of independent random strings. A string describes the turns of one connection. One labeller call needs only a constant number of these strings. Reading an individual **bit** of any part of the print costs one probe. Reading an entire gate, or obtaining its value on a free choice of inputs, is not a single probe. A whole vertex label is available for one probe.

All logarithms are binary. Let $j$ be a sufficiently large power of two. Use

```math
 \begin{aligned}
 n&=2^j,\quad m=n^{1/4},\quad L=n^{3/4},\quad mL=n,\\[0pt]
 a&=16j,\quad A=2^a,\quad H=2^{16}m,\quad q=2^{-16}nj.
 \end{aligned}
```

The construction has $`O(n)`$ gates in addition to the other labelling logic. We use $`O(mj^2)`$ control bits and $H$ table entries, each with $`3La`$ logical bits. Every control vector has encodings in the same template. For fixed controls, sample uniformly among those encodings. The table has separate independent uniform raw bits.

* Any $q$ direct reads in the control encoding give a distribution independent of the controls. Every such partial reading can be realized simultaneously with **any** control vector.
* For each table entry, fewer than $`La`$ reads of its raw coordinates are independent of its entire logical string. Even if an observer can choose a different set of coordinates on each branch, every fixed branch below the threshold has that property before using the branch's label constraints.
* All other printed bits are fixed by the template. Labelling can recover the controls and any required logical string with the stated gate count.

These are statements about coordinate projections. Label values may depend strongly on both kinds of data. The separate observation argument must pay for them.

## A linear calculation

Represent a binary linear code of dimension $k$ and length $b$ by a map $E$ on column vectors. Suppose every nonzero codeword has Hamming weight at least $d$. Take $b$ independent uniform bits $x$ and use the $k$ bits $`E^{\mathsf T}x`$.

After fixing any fewer than $d$ bits of $x$, the remaining columns of $`E^{\mathsf T}`$ still span the target. Otherwise a nonzero linear functional annihilating them would give a nonzero codeword supported on just the fixed positions. Thus the logical output is uniform even conditional on the observed bits. Equivalently, sampling $x$ uniformly conditional on **any given output** leaves the observed bits uniform. A translation by a vector zero on the observed positions bijects the fibers. This is the usual dual-distance property of linear orthogonal arrays. [Coordinates.lean](Coordinates.lean) proves surjectivity on the unread positions and the equal-fiber bijection over a field. Its two axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.

If a linear encoder has an XOR circuit of $g$ gates, the transpose uses $`O(g+b+k)`$ gates. In reverse order add all contributions at each node, starting with one variable per output position. Send the resulting sum down both incoming wires. The coefficient on each path is one and summation counts paths modulo two. The total fan-in to the summations is bounded by the original wire count including the output references. This argument charges sharing once.

## Control data

Set $`v=2^{j/2}`$. Group the controls into $`j/2`$ bit symbols of a field of order $v$, padding the last symbol, with $`k_0=O(mj)`$ symbols. Use them as coefficients of a polynomial of degree less than $`k_0`$ and evaluate at all $v$ points. For each evaluation output all $v$ binary inner products with the coordinate vector of that symbol. This is [Reed–Solomon concatenated with Hadamard, Guruswami, September 2001, Figure 8-1](https://www.cs.cmu.edu/~venkatg/pubs/papers/frozen.pdf#page=164). The binary length is $`v^2=n`$. A nonzero polynomial has fewer than $`k_0\le v/2`$ roots. Each nonzero symbol gives exactly $`v/2`$ ones, so the minimum weight is at least $`n/4`$.

Schoolbook evaluation uses $`O(v k_0 j^2)=o(n)`$ XOR gates, since multiplication by fixed field elements is linear in a polynomial basis. All subset sums of one symbol take at most $v$ more gates by adding one coordinate to a previously computed subset. Applying the transpose costs $`O(n)`$. One may retain the padded positions in the logical output and fix their desired values to zero.

To give the transpose its $n$ input bits, first provide $n$ consecutive wires whose Boolean **values** are the parities of the $j$ low bits of their **indices**. These are ordinary constant gates. Start the bank at a multiple of $n$ after the input wires. There are $`2n+O(j+\log L+a)`$ inputs in the application, so starting at $`4n`$ fits after padding with unused gates. For each transpose input use a projection gate with its first index in the bank. Let just its low $j$ index bits vary. Each group of $j$ printed bits now contributes one parity.

Sample the $`nj`$ bits uniformly conditional on the transpose output. The composed map has transpose code distance at least $`jn/4`$, because every selected parity repeats its coefficient $j$ times. The projection calculation therefore applies to all $q$ probes, including probes concentrated at the same selected wire. The values of all the constant gates and of all the high index bits are public. No printed gate table contains a varying control value.

## One table entry

We give an explicit gate bound for a second, higher rate map. Let $`u=n^{3/16}`$, so $`u^4=L`$. A group of $`La`$ bits gives a four-dimensional array of side $u$ over the field of order $A$. On each axis apply the length $`2u`$, dimension $u$ polynomial evaluation map on distinct fixed points, treating each input line as coefficients. The resulting array has $`16L`$ symbols. The minimum symbol weight is at least $`(u+1)^4`$. Indeed a nonzero slice stays nonzero with at least the inductive weight in its processed coordinates, and each nonzero line along the next coordinate yields at least $`u+1`$ nonzeros by the polynomial root bound. This is the [product distance calculation, Ben-Sasson and Sudan, 30 August 2004, p. 4](https://arxiv.org/pdf/cs/0408066#page=4).

For each symbol use the same binary linear inner code of length $`8a`$, dimension $a$, minimum weight at least $a$. Such a code exists. In a random binary matrix the image of each fixed nonzero input is uniform. The union bound on a low-weight image is at most

```math
 2^a 2^{-8a}\sum_{i=0}^{a}\binom{8a}{i}
 \le 2^{-7a}(8e)^a\lt1 .
```

For the sum bound, weight the binomial expansion by $`(1/8)^i`$ and use $`(1+1/8)^{8a}\le e^a`$. Fix one successful matrix publicly. The field bases and this matrix are size-dependent constants of the family. No uniform writer for the hard examples is required. Every gate implementing the maps is printed.

Use three independent copies of this code side by side. The binary input length of the encoder is $`3La`$, output length $`b=384La`$, and minimum weight at least $`La`$. The transpose on $b$ raw bits produces the required string. Schoolbook linear operations on all axes and the inner code use $`O(Lu a^2)=o(n)`$ gates, since $`Lu=n^{15/16}`$. This permits a constant number of evaluations per label **after** selecting the desired entry. Evaluating all $H$ entries within the circuit would lose the size bound.

## Table lookup with variable wires

We need a binary table of $H$ rows and $b$ columns with $`Hb=\Theta(nj)`$ raw bits in $`O(n)`$ gates. Use the elementary lookup construction behind [Lupanov's synthesis bound, Theorem 2 in the UCSD notes](https://mathweb.ucsd.edu/~sbuss/CourseWeb/Math262A_2013F/Scribe02.pdf#page=2). The details of the **index bits** matter here.

Let $`p=j/8`$, a power of two. The low $`\log p`$ bits of the entry address select one of $p$ rows within a group. Build every Boolean function of these low bits using $`O(p2^p)`$ gates by truth tables. Copy the outputs into an aligned consecutive bank of $`2^p`$ wires in numerical order of the truth tables. Within a table the bit for row zero is least significant. Alignment needs fewer than $`2^p`$ unused gates.

For each of the $`H/p`$ groups and each of the $b$ output positions, use one projection gate from this bank. Its variable low $p$ index bits **are** the corresponding $p$ raw table bits. All $`Hb`$ bits occur exactly once per lookup copy. Select the group by a binary multiplexer tree on the remaining address bits. The total size is

```math
 O(p2^p+Hb/p)=O(n).
```

For multiple copies of the lookup, reuse exactly the same raw bits. An observer may know the exact correspondence of all copies. It pays at most one new raw coordinate for each direct bit probe. The index width of every gate is fixed after setting the total gate count. Every selectable index points to a strictly earlier wire. The address signal driving the lookup is computed by fixed gates from the controls and the vertex. There is no feedback to the control bank.

This distinction repairs a failure of the [previous print layout](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/print.md#which-bits-of-the-print-can-vary). In that family the only variable bits were $`O(nj^2)`$ individual gate table entries while the full length was $`\Theta(nj^6)`$. For every fixed positive fraction one can read them all for sufficiently large $j$, reconstruct the rest of the public template and evaluate the internal output. That example has no lower bound at the present fraction. In the new layout the varied information occupies $`\Theta(nj)`$ **indexed** bits in a print of the same order.

## Exposure during a run of the test

One can first sample the control vector, all logical strings and the raw coordinates conditional on them. The vectors in different table entries are independent. Along the actual adaptive transcript, the simulator can answer previously unread control coordinates by independent fair bits, reusing every answer. This exactly simulates the conditional law for at most $q$ direct reads. For soundness each resulting partial record is simultaneously realizable with any control vector. There is no requirement that the same simulated control bits for **all possible** queries be jointly consistent. The distribution of the original real prints is used for completeness.

For a table entry, answer its first $`La-1`$ distinct direct reads the same way. Immediately before its $`La`$-th read, mark the entry as extensively read. Complete its raw coordinates from the conditional uniform law using the previously chosen logical string and the already answered bits. The projection property guarantees this is possible. Reuse the completed coordinates. At most $`q/(La)`$ entries can be so marked. This simulation works for arbitrary timing interleaved with label observations, since it holds conditional on the logical strings. The entire underlying raw table may instead be fixed in arguments that need only a bound over the independent controls.

[storage.py](storage.py) checks the calculation on smaller fields, the selector and lookup conventions and the size inequalities. The general gates, distances and conditional observation argument above are hand derivations.
