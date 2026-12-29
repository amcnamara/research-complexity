# How much depth buys a shorter address?

GEOMETRY · Control for [the linear-address obstruction](address.md) · 29 December 2026 UTC

For linear addresses at near-linear wire cost, the [seam inequality](address.md#what-a-dividing-line-must-carry) forces at least

```math
(1-o(1))\,\frac{\log_2\log_2 m}{\log_2\log_2\log_2 m}
```

AND and OR levels even for a signed threshold. On the **clock families** used to prove the inequality this growth rate suffices for an exact signed labelling with full projection. We give the construction, including a mixed variant. The upper bound for arbitrary descriptions remains larger.

## Lower bound when depth can grow

Keep the absolute constant in [IMP Theorem 1.3](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoMatthewsPaturi_2012_soda.pdf#page=3). Section 2 on the same page explicitly allows both density and depth to vary. In [the observation bound](budget.md#keeping-the-depth), duplicating polarities costs at most two gates per gate. Flattening costs no extra gates. Padding uses at most $d$ copies per source, including input literals. Thus for four observed bits one can take $`c=O(d(1+W/n))`$, where $`n=\Theta(N)`$ independent digits vary and $`N=\Theta(mw)`$ for $`w=\lceil\log_2 m\rceil`$.

Let $`D_*=\log_2 w/\log_2\log_2 w`$. If $`d\gt2D_*`$ the claimed lower bound already holds. Otherwise, when $`W=m\log^{O(1)}m`$, both $`\log_2 c`$ and $`d\log_2 d`$ are $`O(\log w)`$. For a constant $C$ depending on the wire budget, the original correlation estimate gives

```math
\ell+5+4\log_2 3\ \ge\ n/(C\log_2 w)^{d-1}.
```

Hence $`\ell=O(m)`$ requires $`(d-1)(\log_2\log_2 w+O(1))\ge\log_2 w-O(1)`$, as claimed. This argument would also tolerate a polynomial factor in the correlation bound, since the cost in the displayed inequality would be only additive $`O(\log n)`$. It does not extrapolate an unspecified fixed-depth constant.

## Exact control on the obstruction family

Use the [clock parameters and paths](address.md#independent-digits-in-a-colour) with $`2T`$ arbitrary $k$-bit address suffixes. Give every permitted printed instance its own original graph and allow the following three settings in a *single* template. The two controls are the only varying truth entries. In addition to the cut bit $`\lambda`$, use $`\rho`$ for the $`(1,1)`$ entry of the root predecessor AND. When $`\rho=0`$ the entire row is zero.

| Cut $`\lambda`$ | Root mask $`\rho`$ | First sink | Detached source | Detached sink |
|---|---|---|---|---|
| 0 | 1 | $`v_{H+3}`$ | absent | absent |
| 1 | 1 | $`v_{H+1}`$ | $`v_{H+2}`$ | $`v_{H+3}`$ |
| 1 | 0 | $`v_{H+1}`$ | $`v_{H+2}`$ with root cleared | $`v_{H+3}`$ |

The last row follows by the same tail equations. The clock and cut permit exactly $`0,\ldots,H,H+2`$ as tail lengths. Only the tail of length $`H+2`$ could hold a nonzero root. The zero backward output now forces it to zero, and no forward update depends on the old root. The two heads at lengths $`H+1,H+3`$ still receive the full parity. These listed moves are reciprocal, hence complete. Odd parity now gives two red sinks and a blue source with signed right sum two, while even parity gives only blue answers. The changed incoming test at a single position can matter on detached components. There is no requirement on the fourth setting for this control.

### A tape of small parity calculations

Choose an integer $`h\ge1`$ and put $`r=\max(2,\lfloor\log_2 w\rfloor)`$. For each level-one XOR, concatenate the $`2k`$ variable digits of its two names. Divide this string into chunks of at most $`r^h-1`$ digits. In a fixed order append one tape bit per chunk, equal to parity of the chunk together with the preceding tape bit **of this pair**, using zero at the start of each pair. The last bit for each pair is its true XOR output because both banks are parity tables. Append each remaining level in order, one tape bit at a time given by XOR or copy of earlier tape bits. Let $Q$ denote the tape length. Direct counting gives

```math
Q=T\left\lceil\frac{2k}{r^h-1}\right\rceil+\sum_{j=1}^{H-1}\left\lceil\frac{T}{2^j}\right\rceil=O(m+N/r^h).
```

A complete tape determines every coordinate of each endpoint using fixed positions, constants and the two controls. Bank entries are constants, clocks are fixed prefixes selected by $`\lambda`$, and original data are fixed tape positions. The detached source has its root ANDed with $`\rho`$.

A local rule checks or appends one bit using at most $`r^h`$ inputs to a parity circuit. Use [the block construction](budget.md#how-sharp-is-the-test) with groups of size at most the ceiling of the current arity divided by $r$. The maximum group size drops to one after $h$ steps. Including the root, at most $`h+1`$ AND and OR levels are needed, plus one level for negated literals. Unary positive copies need no circuit. The depth applies because a rule reads **supplied** earlier positions, never the outputs of other rules in this evaluation.

For growing $h$ the wire cost needs sharing. For each nonroot block compute both parity choices with the required top connective, omitting that connective itself and returning its list of children. Each list has length at most $`2^r`$. To exclude a wrong parity vector across at most $r$ subblocks, one OR uses the corresponding lists of their OR forms. The dual step uses AND. The two choices together require at most $`2^r`$ such gates, each with at most $`r2^r`$ input ports. Extend singleton lists by the appropriate signed literal. Each partition node costs $`O(r4^r)`$ wires, including repeated ports for the same child list. The partition tree on $u$ digits has at most $`u-1`$ nonsingleton nodes. The sum of the arities of the tape rules is $`O(N+Q)`$, including repeated input uses. All local-rule circuits together cost $`O((N+Q)r4^r)`$ wires. This avoids a factor exponential in $`h r`$.

### Every address and face

Use width $`\ell=m+2Q+2`$. In order of decreasing significance an address holds a candidate endpoint $x$, a tape of $Q$ bits, a unary counter of $Q$ bits and a two-bit tag. Use these states.

* Tag $`00`$ requires $`x=0`$, a counter of the form $`1^j0^{Q-j}`$, the first $j$ correct tape bits and zeros thereafter. Link these states in order from $`j=0`$ to $`j=Q`$. The initial address is zero.
* Tag $`01`$ requires a full counter, the complete correct tape and $x$ equal to the first sink in the table. Link the full state of tag $`00`$ to this state.
* Tags $`10,11`$ require the cut, a full counter and a complete correct tape. Require $x$ equal to the detached source and sink respectively. Put a single edge from the former to the latter.

Test the adjacent counter inequalities, and require each tape bit to equal its local rule ANDed with its own counter flag. Forward induction gives exactly one permitted tape per prefix. All tests are parallel. Compare $x$ with the selected vectors coordinate by coordinate. A growth step shifts the flags, inserting one, and uses the local rules masked by the new flags. Every active rule then has all its arguments in the old prefix. A backward step inserts zero at the far end and erases the last active position. On the other edges use the listed tags and endpoint vectors while copying the complete tape. Each missing direction proposes self, including both directions on every malformed address.

Thus each nonself move has its reciprocal. A missing direction at an endpoint cannot give a mutual loop, and wholly invalid states have only a loop. The zero address is the prescribed initial source. The geometric graph has exactly the listed noninitial endpoints with the stated signs. The construction keeps the projected endpoints and signs, without a requirement on the identities of internal path vertices.

Use the [signed tiles](../bit-simplex/geometry.md#the-directed-grid) on this new graph. The row tests its forward move and the column tests its backward move. Every off-diagonal word has sum zero since each routing visit enters and leaves. On the diagonal the incoming boundary route consumes the initial source. At every other vertex only a lone incoming or outgoing move leaves a nonzero word. The parent tile filling gives exactly one full face with its matching orientation for these one-port words, none on all balanced words including crossings, and none in the collar or outside. The counter, tape and tags therefore introduce no extra full face. For each full face with least horizontal coordinate $X$, the top $m$ digits of $`\lfloor(X-24M)/16\rfloor`$ are the original endpoint $x$. The test $`X\ge32M`$ is its colour. Equivalently bit $`\ell+5`$ of $X$ is the first digit, and the remaining digits occupy positions $`\ell+2`$ down to $`\ell+4-m`$ with zero-based numbering from the low end. The original bits can be obtained without preprocessing the print.

### Full cost

The public generator uses $m$ only and the selected depth schedule. Every original bit has one raw slot buffered by two negations and just one raw outgoing port. All repeated reads and copies of intermediate results are charged. In addition to the parity rules each move circuit pays $`O(m+Q)`$ wires for the tests, moves, status flags and their distribution. Build both directions for each of the two coordinates. As in [the parent arithmetic](../bit-fixed-depth/expanded.md#wire-depth-and-print-accounting), a bank of dyadic intervals fed directly by their bits costs $`O(\ell\log\ell)`$ wires. Each exclusive prefix uses at most $`O(\log\ell)`$ such intervals in one more layer. A fixed number of banks suffice for the sparse subtractions and comparisons. Tile words and offsets have fixed tables, and the exterior costs $`O(\ell)`$ further wires. Including both output ports gives

```math
W=O\big((N+Q)r4^r+\ell\log\ell\big)=O(N w^2\log w).
```

Here $`4^r=O(w^2)`$ and $`\log N=O(w)`$. The emitted template can use padding gates for arities that would overflow the current node identifier width, at most one per listed wire. With $G$ gates and identifier width $`p=\lfloor\log_2(2+2(\ell+7)+N+G)\rfloor+1`$, the [binary print](../bit-layout-size/size.md#full-print-and-the-decision-restriction) costs

```math
|\mathrm{header}|+N+(2+p)G+p(W-2)+2p=O(N w^3\log w)
```

bits. The five gamma-coded fields are $`\ell,2,N,G,p`$. The largest address and all lists have polynomial length and the pattern enumeration has at most $`2^r`$ items per node, giving polynomial-time generation. No compiled function of the name digits appears in the header or wiring.

A conservative depth bound for [compressed.py](compressed.py) is $`h+64`$ including negations. By the parent prefixes and sparse subtraction the address bits are available within ten levels. Allow $`h+2`$ further levels for the local rules, six for masking and equality and eight more for status tests, flags and word selection. Copying even the most used control costs one wire per reader. Comparisons add at most eight levels, port flags five, pattern matching, offset selection and output another ten. All these additive allowances are independent of the number of data levels.

For any fixed $h$ this gives $`\ell=O_h(m\log m/(\log\log m)^h)`$ with fixed depth on the clock family. Thus these examples alone cannot force $`\ell=\Omega(N)`$ for all constant depths at the stated near-linear wire budget. Taking $`h=\lceil\log_r(2k+1)\rceil`$ gives one bit per level-one gate, $`\ell=O(m)`$ and depth at most $`(1+o(1))D_*`$. Together with the lower bound this identifies the asymptotic minimum depth for linear addresses on these families. The additive levels prevent a claim of an exact optimum for a given fixed depth.

## General inputs, boundary and scale

The restriction used above is substantial. A general pair of names may point to arbitrary data. The recurrence for the tape relies on bank values being precisely parity of the chosen low digits. That is the first failure of extending this control by direct substitution. For instance an all-zero bank at the first odd offset would already return the wrong bit.

* **All descriptions.** The [existing wider construction](../bit-fixed-depth/expanded.md) works even on mixed and disconnected instances. It uses a fixed trace of sorted reads and inverse moves. It has $`\ell=O(m\log^3(m+1))`$, fixed depth, $`O(m\log^4(m+1))`$ wires and $`O(m\log^5(m+1))`$ printed bits. The new [bound](address.md) excludes linear length and improves on the earlier [additive obstruction](../bit-short-address/address.md). Whether $`O(m\log m)`$ suffices on all descriptions under the same wire and depth requirements remains open.
* **Layout.** Allowing the printer to change predecessors using the description gives the [specialized control](../bit-short-address/scales.md#four-different-costs) with $`\ell=m`$, constant depth, $`O(m\log(m+1))`$ wires and $`O(m\log^2(m+1))`$ printed bits. A word-dependent topology breaks the fixed-site specialization. It is outside the one-slot hypothesis.
* **Witness.** On any promised input a supplied valid full face gives the literal half with no label calls. Checking fullness and sign needs three vertex labels. The projection itself reads $m$ bits. The theorem charges the number of possible supplied locations and the cost of producing those labels. Even a polynomial list per original vertex fits the excluded budget. Individual soundness and coverage are essential for the projection test. On mixed inputs the same fixed projection still distinguishes every answer but their halves may differ.
* **Boundary.** A supplied traversal with $P$ unit edges computes signed charge with at most $P$ vertex evaluations for a closed rim and a signed counter of $`O(\log(P+1))`$ bits. A seam by itself can use one extra endpoint label. For polynomial $P$ this is polynomial work if labels have polynomial cost. On the succinct grid the seam alone has $`32\cdot2^\ell`$ edges and a whole explicit grid has order $`4^\ell`$ faces. Polynomial work in that list length can be exponential in the print. Input-dependent boundary advice would have to be generated or observed within the model. Only the fixed exterior is imposed for free here.
* **Cancellation.** The signed lower bound permits wrong-half pairs and gives no promise that an individual face answers a threshold question. At $`m=3`$, the edges $`0\to2,\,1\to7`$ give a mixed graph with right sum one just like the single red edge $`0\to6`$. Replacing the detached tail by $`5`$ gives two opposite red signs and right sum zero just like $`0\to2`$ alone. These examples are among the [full-mesh tests](checks.py). The [relative boundary calculation](../bit-relative-boundary/decision.md) gives another criterion involving the sign of a supplied face. The exact projection condition here is stronger. The threshold proof prices the entire sum regardless of such cancellation.
* **Multiplicity.** For any larger $m$ write vertices as $`(c,H,z)`$. The maps $`S=(0,1,z)`$ and $`P=(0,0,z)`$ have $`2^{m-1}-1`$ noninitial endpoints, every one blue. Polynomial face count already fails for a bijection on that input. The signed threshold obstruction works even on the single-sink cube, where that multiplicity argument gives nothing.

The [evidence record](evidence.md) gives tests, pins, comparisons and outstanding checks.
