# An exponential dual using only promised descriptions

Fix $`K=2`$. In the binary naming convention below, infinitely many lengths $N$ admit a **literal restriction** of the forced bit to parity on $`d=(1/24+o(1))N`$ free printed bits. Every row of that subcube has just one other endpoint. Consequently the [free real cost](completion.md#finite-comparison) on the full promise is at least $`2^{d-1}`$. The same lower bound holds for **every** Boolean completion and for any prescribed extension, irrespective of mixed, invalid or malformed inputs.

The witness uses ordinary probability distributions on the two sides after normalization. The restriction itself has a linear-size Boolean circuit, which limits the conclusion.

## The printed subcube

Take $`n=2^\ell`$, $`\ell\ge1`$, and $`m=6n+1`$ vertex bits. Number coordinates starting at zero. Each of $`2m`$ outputs is printed as two ordered names of $`w=\lceil\log_2 m\rceil=\ell+3`$ bits, followed by four output bits in lexicographic input order. Pad unary and constant rules with fixed unused inputs. Length determines $m$ since $`N=2m(2w+4)`$ increases strictly. There is no external advice.

Place $`y_n`$ first, then $`y_1,\ldots,y_{n-1}`$. Coordinates $n$ through $`2n-1`$ form a bank of bits $`B_j`$ for $`0\le j\lt n`$. The other coordinates are clock bits $`t_0,\ldots,t_{2n}`$ and two bits $`h_i,r_i`$ for each $`1\le i\le n`$. Use $`y_0=0`$ as a constant. Let $`\pi(j)`$ be parity of the $`\ell`$ bits of $j$. Choose addresses $`x_1,\ldots,x_n`$ independently from $`0,\ldots,n-1`$.

Successor proposals, with primes denoting the output, are

```math
\begin{aligned}
 t'_0&=1,& t'_1&=t_0,& t'_{j+1}&=t_j\land t_{j-1}\quad(1\le j\lt 2n),\\[0pt]
 B'_j&=\pi(j),& h'_i&=t_{2i-2}\land y_{i-1},&
 r'_i&=t_{2i-2}\land B_{x_i},\\[0pt]
 y'_i&=h_i\oplus r_i .
\end{aligned}
```

Only the second name in each $`r'_i`$ rule varies. It is $`n+x_i`$, with a fixed high prefix and the $`\ell`$ bits of $`x_i`$ literally in its low positions. This names a vertex coordinate. The table itself is always AND. There are exactly $`d=n\ell`$ independent varying positions. All other printed bits, including **every table entry**, are fixed.

Assign the data coordinates stages

```math
 \sigma(B_j)=0,\qquad \sigma(h_i)=\sigma(r_i)=2i-1,\qquad \sigma(y_i)=2i .
```

For predecessor proposals on an input $`(t,z)`$ with data vector $z$, shift the clock left and mask each data bit by its restored clock bit,

```math
 \widehat t_j=t_{j+1}\quad(j\lt 2n),\qquad \widehat t_{2n}=0,\qquad
 \widehat z_a=\widehat t_{\sigma(a)}\land z_a .
```

Substituting the shifted bit gives at most two vertex inputs per output.

## All edges, including those at malformed states

Write $`p_0=0`$ and $`p_i=p_{i-1}\oplus\pi(x_i)`$. The intended data values in order $`B_j,h_i,r_i,y_i`$ are $`\pi(j),p_{i-1},\pi(x_i),p_i`$. Define $`v_k`$ for $`0\le k\le 2n+1`$ to have $`t_j=[j\lt k]`$, with the intended values at stages below $k$ and zeros elsewhere.

**Claim.** The entire mutual graph consists of $`v_k\to v_{k+1}`$ for $`0\le k\le 2n`$ and isolated vertices.

For $`k\le2n`$ the successor grows the prefix by one. The bank appears at the first step. Both operands stored for each XOR appear together when their clock gate opens. The preceding output is then available, or the prescribed zero is used for the first pair. The XOR of two absent values is zero. Hence $`S(v_k)=v_{k+1}`$ and masking gives $`P(v_{k+1})=v_k`$.

Conversely every tail $v$ satisfies $`P(S(v))=v`$. Its clock therefore has $`t_{2n}=0`$ and $`t_j=t_j\land t_{j-1}`$ for $`1\le j\lt 2n`$. This forces a prefix of some length $`k\le2n`$. Each inactive data coordinate must be zero. Each active coordinate must equal its own recomputed successor value, since its mask is one. Induct on stage. The bank is fixed, each stored operand reads earlier correct data, and each XOR reads the preceding pair. Thus $`v=v_k`$. This also excludes every possible stray incoming edge by classifying its tail.

The all-zero vertex $`v_0`$ has $`P(v_0)=v_0`$ and a nonzero mutual successor. The clocks distinguish all path vertices. The only other endpoint is $`v_{2n+1}`$ with first bit $`p_n`$, parity of the varying names.

## A witness on both sides

Give each description in this subcube weight $`+1`$ for odd parity and $`-1`$ for even parity. Give every other row zero. There are $`2^{d-1}`$ rows of each sign. A printed conjunction restricts to zero or a subcube. A surviving free bit pairs opposite signs, and a singleton gives magnitude one. This proves dual feasibility in (1) of [the finite comparison](completion.md#finite-comparison). Dividing each side by $`2^{d-1}`$ gives two probability distributions whose discrepancy on each conjunction is at most $`2^{1-d}`$.

The objective is $`2^{d-1}`$. More generally, any signed representation with pointwise error at most $`\epsilon\lt 1/2`$ on promised rows has absolute coefficient mass at least

```math
 (1-2\epsilon)2^{d-1}.
 \qquad (5)
```

Each unit of pointwise error can lose at most one unit of objective per row. On this subcube alone equality holds by taking the offset $`\epsilon`$ and coefficient $`1-2\epsilon`$ on each odd singleton of the free bits. Only the lower bound passes to the whole promise. The conclusion survives allowing all conjunctions after merging answers, hence also any further restriction to conjunctions carrying a colour certificate. It uses no conversion of violation labels or search proofs.

## Allowing local products with hidden bits

Consider a larger model on the same printed input. Each paid term is

```math
 T(z)=\sum_{u\in\{0,1\}^{h'}}\prod_j f_j(z,u),\qquad
 0\le f_j\le 1,\quad 0\le h'\le h .
```

Here $z$ is the entire description. Each factor has a specified subset of printed inputs and may also read the hidden bits. Factors and scopes are fixed before evaluation. There is no bound on their number, overlap or precision. The hidden sum is unnormalized. One coefficient on the whole term pays only its absolute value, and the global offset remains free.

Join two of the $d$ varying positions when they occur in a common factor of this term. Suppose **each term** admits an independent set of at least $a$ positions, with $`1\le a\le d`$. The sets may differ completely between terms. Then the mass lower bound is

```math
 (1-2\epsilon)2^{a-h-1}.
 \qquad (6)
```

Indeed fix the hidden bits and the $`d-a`$ other varying positions for this term. The product now groups into a scalar and unary factors $`g_i`$ in $`[0,1]`$, including all repeats. Up to a sign the alternating sum on the remaining bits is the scalar times $`\prod_i(g_i(0)-g_i(1))`$, of absolute value at most one. Summing over the fixed choices costs at most $`2^{d-a+h}`$. Divide the **same** original dual by this number. In particular a maximum interaction degree $`\Delta`$ allows $`a=\lceil d/(\Delta+1)\rceil`$ by greedily deleting closed neighbourhoods.

**Sharpness on the subcube for $`0\le h\lt a`$.** Partition the varying bits into $a$ nonempty blocks. For each pattern of the last $`a-h-1`$ block parities make one term. Force that pattern with one indicator per block. Require the parity of the first $`h+1`$ blocks together to make the total odd. Use $h$ hidden prefix parities between these blocks, starting with zero and ending with the required bit. Each factor tests that its block parity equals the XOR of its two boundary values. Each term admits one independent position per block. A matching input has exactly one hidden witness. Thus the $`2^{a-h-1}`$ unit terms sum to the bit. The same scaling and offset as in (5) attain (6). For the degree example choose blocks of sizes at most $`\Delta+1`$.

The range restriction on factors matters. With signed factors in $`[-1,1]`$, the product of the $d$ signs $`1-2z_i`$ gives the parity bit after multiplying by $`-1/2`$ and adding $`1/2`$. Even with nonnegative factors, $`a-1`$ hidden bits suffice for unit mass on the subcube.

## Consequence for transfer

This witness is exponential in the **whole printed length** because $`d/N\to1/24`$. The addresses are essential to this scale. Replacing a binary name by a free lookup of the parity of that name changes the observed columns. A single new coordinate for the joint parity collapses the subcube cost to one.

The same restriction admits a circuit of $`d-1`$ two-input XORs, each implementable by a constant number of Boolean gates. This defeats a claim that arbitrary small circuits on restrictions would always yield polynomial mass, even with fixed maximum interaction degree and logarithmically many hidden bits per term. A theorem special to separators correct on **all** promised descriptions would still have to bound their mass, or exploit information beyond the restricted truth table. Neither an unrestricted circuit lower bound nor a time lower bound follows.

## Checks and scope of attribution

[Clock.lean](Clock.lean) proves `PrefixClock.pathEdges` for the actual update rules, arbitrary bank values and addresses. It numbers the pairs from zero and pads the clock by zeros. It classifies **all** mutual pairs as consecutive prefix states with data supplied by the running XOR recurrence. Its general lemma `mutualEdges` needs both the step on intended states and forced recomputation from earlier stages. The printed encoding, identification of the final bit with parity of the names, and reading off endpoints remain hand arguments. Both lemmas print only `propext` and `Quot.sound`.

[ParityMass.lean](ParityMass.lean) proves the alternating correlation identity, normalization, balance and the exact subcube mass bound for $`d\gt0`$ in product form, assuming pointwise representation of the parity bit and each unary difference bounded by one. Its printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The restriction, approximation loss, grouping of factors and hidden-bit tradeoff are hand proofs. No LP or formal graph-to-mass bridge is imported.

Run from the repository root with the pinned Lean 4.19.0 toolchain and a built Mathlib 4.19 checkout under the sibling `math` project.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion
python3 -B "$ticket/examples.py"
python3 -B "$ticket/wiring.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Clock.lean"
  ~/.elan/bin/lean --threads=1 "../$ticket/ParityMass.lean"
)
```

[The wiring replay](wiring.py) decodes the binary descriptions. For $`n=2`$ it checks every vertex on all four rows. For $`n=4`$ it checks all 256 intended paths, including the terminal failure of mutual succession, without enumerating unintended vertices. It checks every projected mask at both sizes, respectively 9 and 6,561, and all 36 choices of block and helper counts at $`d=8`$ for the sharpness construction.

**Related results.** All comparisons below concern scope or priority. The lower bound is derived here.

* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) give the exact search convention and fixed-locality completeness. [Lee, v1.0.0, 16 December 2026, Theorem 4.1](https://zenodo.org/records/25293698/files/Main.pdf) treats locality two via a general circuit transformation. Both are external preprint comparisons. Neither search statement supplies a subcube of independently varying printed names with a prescribed common bit.
* The [agreement construction](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) also uses prefix states, with additional registers to check arbitrary source circuits. Here consistency follows directly from the two proposals on a single path. The bank permits logarithmically many varying bits per address at constant locality.
* [The earlier profile test](https://github.com/amcnamara/research-complexity/blob/c7602fc5e5d84961a4f9566a12727b850b5ca324/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-profile/mass.md) already uses the elementary alternating subcube witness. [Liu, v1, Theorem 2.5](https://arxiv.org/pdf/2608.06256v1#page=6) develops duals for approximate generalized weight on total functions. The contribution here is the restriction to actual promised rows and its length accounting. [Emdin et al., MFCS 2022, page 47:2 and Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol241-mfcs2022/LIPIcs.MFCS.2022.47/LIPIcs.MFCS.2022.47.pdf#page=2) use block parity with helpers and price clause count and width for existential encodings. Equation (6) prices signed mass of sums of nonnegative products.

The comparisons used published program records, local and paper semantic search, bulk academic titles, and sampled references and citations under arXiv and DOI identifiers. Coverage includes S2AG computer science of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026 and arXiv changes through 25 December 2026. The local historical index flagged staleness. Some recent items, the Zenodo deposit and the MFCS DOI had no resolved local citation neighbourhood. Primary versions were checked separately. Priority and independent verification remain open.
