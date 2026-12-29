# The price of whole sorting records in signed addresses

GEOMETRY · Candidate for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

Let $`w=\max(1,\lceil\log_2 m\rceil)`$ and $`r=\max(3,\lfloor\log_2 w\rfloor)`$. In the [fixed literal model](../bit-linear-address/address.md#model) with arbitrary simultaneous variable names, the following two bounds meet for a specified placement.

* **Upper bound on all inputs.** With $`O(mw^2/r)`$ bits per coordinate, depth at most $`64`$ including NOT, $`O(mw^3r)`$ physical ports and $`O(mw^4r)`$ printed bits, there is a polynomial-time uniform labeller preserving all genuine noninitial endpoints, their signs and their literal colours. The signed threshold is therefore correct on all agreeing sources. The [earlier tape](../bit-fixed-depth/expanded.md) used $`O(mw^3)`$ bits per coordinate.
* **Lower bound for the forward sorting certificate.** Suppose even one read bank has a separately checkable forward prefix with whole records, as specified below. It requires $`\Omega(mw^2/r)`$ supplied bits at any fixed depth and $`m\log^{O(1)}m`$ ports, even with all its swap flags available. Making the blocks longer while retaining this certificate cannot reach $`O(mw)`$.

The unrestricted $`O(mw)`$ question remains open, including for the signed threshold alone. The [projection bound](paths.md) imposes a different necessary cost on encodings of endpoint faces and does not assume a sorter.

## What the lower bound charges

Consider the first forward sort of one bank with zero data, one data record per address and one request per row. Allow the usual padding to $`2^w`$ of each list. Use a fixed comparator network on records, with data before queries at a tie. Either orientation of each comparator is allowed, with a fixed rule at equal keys. A supplied certificate contains any fixed selection of intermediate **whole** record positions, costing at least $w$ bits each, and can include every single exchange flag. Allow arbitrary fixed input and output wiring, charged at the verifier, all constant fields and the public input. Require the following.

1. The true trace can be supplied for every input. At fixed depth and near-linear wires one can check the certificate for this prefix. In particular the type bits in the sorted list, supplied or computed at this cost, must be correct on every accepted string. The rest of the trace may be checked more strongly.
2. On the family below, the other supplied sites beyond whole records and single flags contribute $`O(m)`$ total single-flip changes and have polylogarithmic support per site. This includes a zero-padded future, a fixed counter and marker, and the sorted type bits if given separately. Even a scan of zero data with the zero return answers has no changes. Fields depending only on the permutation may be arbitrary. More generally the proof works for $`o(m\log m/\log\log m)`$ such changes.

This applies to the initial chain of the upper construction at the step just after its first forward sort. There the prefix validator is an actual subcircuit. It forces every claimed record and decision. The conclusion also applies to other verifiers satisfying just these two guarantees. It does not presume that every geometric labeller has a separately readable validity predicate.

Take $p$ the largest power of two at most $`m/4`$. For $`0\le i\lt p`$ supply a request at

```math
2\pi(i)+z_i,\qquad z_i\in\{0,1\},
```

with an arbitrary permutation of $`0,\ldots,p-1`$. All remaining requests use a higher address, as do dummy requests. The names can be first pins in $S$, with all other pins fixed and tables giving a constant nonzero $S$ and zero $P$. These are source-valid descriptions. Only one fixed low slot per active row supplies a variable $`z_i`$. The high digits depend only on $`\pi`$. A bucket $`j=\pi(i)`$ occupies three consecutive sorted positions beginning at $`3j`$. The order is low datum, query, high datum for $`z_i=0`$ and low datum, high datum, query for $`z_i=1`$. The middle type, complemented if necessary, reports $`z_i`$ at the output for $j$.

Two facts about the real trace are crucial.

* Comparing only the bucket numbers gives the same bucket at every intermediate position as coarsening the actual records. Indeed minimum and maximum commute with a nondecreasing map. Outside records can be kept separate and fixed. Thus, for fixed $`\pi`$, a given word depends on at most the one low digit in its own bucket. The same applies to exchange flags, which are constant for different buckets.
* A flip reverses the order of exactly two adjacent keys, the query and its high datum. Before those records meet, every decision involving a third key is unchanged. At their first comparison the decision reverses and the two **ranks** are put in the same order in both runs. All later decisions agree because comparisons see the same ranks, even though the contents can differ. Without a meeting there is no changed decision. With all other digits fixed the flip therefore changes at most one flag over the entire network. Because a nonconstant flag in this bucket depends on this one bit alone, at most one flag per bucket varies over the whole cube.

Apply [the path bound](paths.md#counting-at-the-physical-wire-budget) with $`k=1`$, a single selector value and one site per full stored word. The argument permits grouping all ports of a word without restriction on the verifier within the wire budget. The inputs, reports and flags cost $`O(p)`$ changes. Even if a report is computed, append it and test equality, paying the extra ports. Thus $`\Omega(p\log p/\log\log p)`$ word sites are required, since each site contributes at most one change. Multiplying by $w$ proves the claimed bound. The proof would also allow a small menu as in [the general estimate](paths.md#a-bound-for-fixed-wiring) if the same frozen support and change bounds apply.

This is a cost for keeping words intact. A field storing just the varying bit of each record would evade the multiplication. Additional data-dependent control fields with substantial total changes would also require a new argument. The instance has an easy common colour. The restricted lower bound prices the representation even on such a control.

## Grouped forward sort and return

For the upper bound let $D$ have $`N=2m(2w+4)`$ literal slots, two ordered zero-based names and four truth bits per row for each of $`S,P`$. There is no instance-dependent rewiring. The proposal graph keeps just mutual edges. Require $`P(0)=0`$, $`S(0)\ne0`$ and $`P(S(0))=0`$. A loop uses both incident directions, so it can be discarded without changing the endpoints.

Use a uniform logarithmic-depth sorting network on $`2^{w+1}=O(m)`$ records. The external input is [Ajtai, Komlós and Szemerédi, STOC 1983](https://doi.org/10.1145/800061.808726) in the uniform form stated by [Holmgren and Rothblum, CCC 2024, Definition 7 and Lemma 8, p. 11:6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=6). Polynomial construction time suffices here. Place disjoint comparisons in layers, retaining idle positions. Fixed interlayer permutations can be incorporated in the length-dependent wiring. Supply no sorting advice depending on the input.

Make the data and query records as above with a type bit, $w$ address bits and a payload bit. Pad data with zeros and extra queries with the highest name. Compare keys consisting of the address and then the type, with zero for data. Use strict exchanges. Group at most $r$ consecutive layers at a time and write the following into a Boolean tape.

1. Write one decision per comparator in layer order. Its rule reads only the last saved words (or the initial records) and **claimed** decisions from earlier layers in this group. To recover a bit of one incoming record, enumerate the at most $`2^r`$ possible backward paths. On a path AND the source bit with the required exchange or straight literals for all its switches. OR all terms. Since each claimed flag specifies a bijective switch, exactly one backward path applies even on false claims. Compare the two recovered keys by testing each possible highest differing position together with equality at all higher positions.
2. At group end write every record in full using the same path rule, now with all decisions in the group available. This includes idle positions. The last group ends with the sorted list.
3. Write one bit per sorted position by a sequential recurrence on **tape indices**. The bit is the payload at a datum and the preceding bit at a query, with zero as the initial value. A query sees the unique datum of its key, even with arbitrarily many repetitions.
4. Traverse the exchange layers in reverse order on these bits. At every switch write both outputs, each one conditional selection using the recorded flag. Retain idle positions by their previous indices. The inverse permutation returns each bit to its particular request. Drop padded outputs. The decision list fixes the tie permutation as well.

Each position has one fixed rule on earlier tape indices and public slots. Evaluation on a **claimed** tape does not cascade through previous rules. The first incorrect position is forced to fail its test. The argument applies also at a cut inside a group, a scan or a reverse layer.

A bank with $F$ comparators, $J$ groups and $`b=2^{w+1}`$ positions stores exactly

```math
F+b(w+2)J+b+2F
```

bits in this implementation. Here $`F=O(mw)`$ and $`J=O(w/r)`$ asymptotically. Each key recovery and comparison costs $`O(w(r+1)2^r+w^2)`$ predecessor ports, including every copy of the controls and of the source bits. Each checkpoint bit costs $`O((r+1)2^r)`$ ports. The scan and reverse cost $`O(b+F)`$ ports. This gives $`O(mw^2/r)`$ tape bits and $`O(mw^3r)`$ ports for all rules, using $`2^r=O(w)`$. These accounting bounds include both directions even when the request names coincide.

## From local checks to signed faces

Use eight such banks, two for each evaluation of $`S(x),P(x),P(S(x)),S(P(x))`$. Write the table outputs and the two nonloop mutuality flags, comparing the two round trips to $x$ and excluding a self proposal in the corresponding direction. These extra rules cost $`O(m)`$ bits and ports. With $x$ first, let the length be $q$ and take $`\ell=4q+1`$. The graph is the [checked-prefix construction](../bit-fixed-depth/expanded.md#a-source-that-needs-no-precomputed-trace). Its only requirement on the tape is that each bit after the argument has a deterministic rule reading earlier bits and fixed input slots. [Prefix.lean](../bit-fixed-depth/Prefix.lean) covers the resulting prefix uniqueness, extension and erasure for a fixed argument.

For precision, a word has two arrays of $q$ bits each, a unary counter of $`2q`$ bits and a marker. With marker one, a base $`V(x)`$ has the whole tape in the first array, the second zero, and counter zero. For an edge $`x\to y`$ at step $`1\le t\le 2q`$ keep the first $`\min(q,2q-t)`$ bits for $x$ and the first $`\min(q,t)`$ bits for $y$, zero filling everything else. Before and at the join a complete tail checks the outgoing flag and the active head input against its proposal. At and after the join a complete head checks the reverse condition. With marker zero grow the tape of zero from the empty prefix, then reset to $`V(0)`$. Thus the new initial word is zero for every $D$.

An adjacent counter test, zero checks and the parallel rules force exactly these states. The complete end fixes the other argument even when it is only partially present. Consecutive steps extend or erase one position, except for the specified base copies and resets. The [move masks](../bit-fixed-depth/expanded.md#local-tests-and-both-proposals) therefore still give reciprocal nonself moves. Invalid words default to self in both directions. Every intermediate word has both directions. The added chain makes $`V(0)`$ internal. This proves the correspondence for every connected component.

Use the [signed tile construction](../bit-simplex/geometry.md) at $`M=2^\ell`$, $`L=64M`$. Unit squares are divided northwest to southeast and the last triangles on the hypotenuse are retained. The base changes from label one to two just after $`24M+7`$. Elsewhere on the exterior the label is zero. The initial inlet cancels the known source. Balanced tiles, including crossings, have no full face. Each remaining singly incident tile gives exactly one full face with counterclockwise sign $`+1`$ for a sink and $`-1`$ for a source in the cyclic convention $`0,1,2`$. Thus mixed and disconnected sources, cycles, loops and isolated vertices all obey the very same rule.

For a full face its least horizontal coordinate $X$ satisfies $`X=24M+16V(x)+u`$, $`0\le u\lt16`$. Bit $`\ell+5`$ of $X$, numbering from zero, is the colour and gives exactly the test $`X\ge L/2`$. The remaining original bits occupy positions $`\ell+2`$ down through $`\ell+4-m`$ (empty at $`m=1`$). This gives a literal projection with $m$ paid output pins if requested. Computing the address of a specified endpoint in the same small depth is not assumed.

## Layout, depth and observations

Both coordinate subtractions and all comparisons use [direct dyadic intervals](../bit-fixed-depth/expanded.md#wire-depth-and-print-accounting) with $`O(\ell\log(\ell+1))`$ predecessor ports. Activity, growth, erasure, global validity, proposal copies, boundary, tile ports and the fixed table take $`O(q)`$ more apart from the rule circuits. Count two tapes for each of row and column checks. Buffer each description slot with two negations once and count every outgoing use of its buffer. The total stays $`O(mw^3r)`$.

Path recovery takes at most three levels including negations. Equality of two recovered bits adds at most three, a highest-difference term and the final OR add two. Thus a rule adds at most eight levels, including lexicographic comparisons. Table lookup on two supplied bits, scan, return, and the two flag tests also fit eight. The [parent depth count](../bit-fixed-depth/expanded.md#wire-depth-and-print-accounting) gives coordinates by level nine, local tests with one gate by level thirteen, selected moves by level twenty-two, comparisons by twenty-nine, ports by thirty-three and outputs by forty-one. Replace one gate by at most eight on any path through the local tests or growth, with no second evaluation of a rule on its computed predecessor. Even adding eight to every bound after coordinates fits depth $`64`$.

For $G$ gates and $R$ predecessor ports the [print](../bit-layout-size/size.md#full-print-and-the-decision-restriction) uses $`b'=\lfloor\log(2+2(\ell+7)+N+G)\rfloor+1`$ bits per identifier. Pay the five gamma-coded fields, $N$ literal slots, $`(2+b')G+b'R`$ bits for opcodes, arities and references, and $`2b'`$ for the outputs. Fixed unary padding to fit arity fields costs at most one gate per wire. All wiring and padding depend only on $m$. This proves the print bound. The constants in AKS and in the tile implementation may be large.

For a supplied corner and triangle type, check the domain and three labels with fixed-depth increments, range tests and three copies of this budget. The literal half needs just the high bit on a valid face. Boundary conditions cost only fixed comparisons at a given point. On an explicit polynomial mesh, checking all faces and summing signs takes polynomial work, and the right sum can use just the seam. Here the mesh is succinct. There are $`L^2`$ faces and $`L/2`$ seam edges, exponential in the address length. The small local cost supplies neither a face nor an evaluation of the whole sum for free.

For oriented edge weight $`e(i,j)=[(i,j)=(1,2)]-[(i,j)=(2,1)]`$, internal contributions cancel. The exterior contributes one overall, and on the right the base and hypotenuse contribute zero. Thus by [the downward seam identity](../bit-linear-address/Seam.lean), with $`c_y`$ the label at $`(L/2,y)`$,

```math
R_{\rm right}=\sum_{y=0}^{L/2-1} e(c_{y+1},c_y)
=\sum_{\text{genuine }x\text{ of colour one}}(\deg^-(x)-\deg^+(x)).
```

On an agreeing source this integer is exactly the common bit. Testing positivity works. In general opposite orientations on the same side can cancel. A threshold guarantee alone would allow many other arrangements, including extra cancelling pairs. The signed bijection above is stronger. The [previous general lower bound](../bit-linear-address/address.md) for the threshold still leaves a gap at $`O(mw)`$. The first missing step for this tape route is a more compact sound representation of the forward permutation with fixed-depth prefix checks, or a different certification of all simultaneous reads. A separate threshold-only route might dispense with that permutation entirely.
