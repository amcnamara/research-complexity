# Linear printed length forces almost every input bit to be repeated

**Candidate negative answer for lift.** In the ordered format of [bit-map-cost](../bit-map-cost/transfer.md), a read-once projection to locality two requires $`\Omega(L\log L)`$ printed bits on a family of source lengths $L$. At linear printed length, even allowing unrestricted multiplicities, **all but $`O(L\log\log L/\log L)`$ source positions must occur at least twice** on this family. The obstruction already applies to preserving the common colour on promised inputs with a single two-edge path. Keeping every endpoint and its direction, even on mixed inputs, is therefore impossible at the requested cost.

The two tests constrain different ways an encoder could place the bits of a wiring name. Splitting the name among unrelated printed fields raises matrix rank. Keeping many bits together forces two lookups into the same three physical coordinates. On these coordinates every fixed mutual pair satisfies an identity that two independent uses of the source array violate.

## Precise scope

Use the [control](../../../../../../CONTROL.md) and the [paired format](../bit-map-cost/transfer.md#model-and-result) at `ac81f0bd320c741d73f37078f42ad467de25d822`. Let $`s=2^k`$ tend to infinity. There are three input wires, then $s-3$ ordered binary gates, the last six outputs being $F,G$ in that order. Each gate has two $k$-bit zero-based earlier names (repetition allowed) and a four-bit table. The target has two lists of $m$ records, one for $S$ and one for $P$. A record has two $w$-bit names and a four-bit table with fixed padding conventions. Thus

```math
L=(s-3)(2k+4),\qquad w=\lceil\log_2 m\rceil,\qquad N=2m(2w+4).
```

For each size, every output position is fixed to a constant or an input position. Count occurrences in **all** $N$ positions. We even allow complemented copies, unrelated layouts at different sizes and unlimited computation to choose them before seeing the input. The proof uses fixed positions for the three fields of each record. No input-dependent parsing, helper values, promise test or output decoding is free.

Require a source-valid, colour-promised target of the same colour on every promised source. In particular, no constraints on which vertices correspond, on mixed images or on ill-formed inputs are used in the lower bound. A literal restriction is a special case. The result is about projections of **descriptions**, with no computational lower bound on a separator that is given a description.

## 1. A source with two evaluations of each selected name

Let $`b=2^{\lceil\log_2 k\rceil}`$, $`r=s/b=2^p`$ and $t=s-16r$. Use sufficiently large $k$, so $t$ is positive and divisible by $b$. Split the $t$ consecutive gates in positions $`8r,\ldots,s-8r-1`$ into $t/b$ groups of $b$ gates. All indices below start at zero. One name of gate $i$ in this region has value $`7r+A_i`$ for an independently variable $p$-bit address $`A_i`$. Its high bits are fixed. Each such gate XORs the addressed bit with the previous result in its group, starting each group at zero. Either the first names or the second names can be used for **all** the addresses. We use these as two separate source families for the same projection.

Write $x$ for a three-bit vertex and $z$ for its middle bit. Let $C(x)$ depend only on $z$, with values $`B_0,B_1`$. The table in positions $`7r,\ldots,8r-1`$ and a final combination of group parities implement two modes.

* **Rank mode** uses an arbitrary array $H$ of $r$ bits in those positions and returns
  $`B_0=\bigoplus_i H(A_i)`$, $`B_1=0`$.
* **Selector mode** has two $p$-bit group numbers $`g_0,g_1`$ and two $p$-bit words $`\alpha_0,\alpha_1`$. At context $z$ the table is the indicator of $`\alpha_z`$. The output $`B_z`$ is the parity of $`[A_i=\alpha_z]`$ in group $`g_z`$. Unused group numbers select nothing.

Here and below $[E]$ is the bit of a condition. The mode bit and the four words use $4p+1$ logical control bits. Implement **each** as the XOR of $8k$ independent literal positions of the source. These are disjoint sets of truth-table entries outside the address region. This gives the following freedom that will be essential later. For $`m\le sk`$, any two target names together use at most $`2w\le4k`$ positions. We can change the logical controls arbitrarily while fixing every source position used in these two names. Even if all other positions may repeat, at least one input to each control XOR is untouched.

Here are size and placement details. Make a zero wire, then use gates on zero inputs with one free table entry each for the independent bits. All control XORs together cost $`O(k^2)=o(r)`$ gates. Choose $`\alpha_z`$ and $`g_z`$ by bitwise multiplexing. Decode each into singletons by extending both children of every binary prefix by one AND with a bit or its negation, using fewer than $2r$ gates per tree plus $O(k)$ gates for negations. For the lookup table, a gate with inputs the mode and zero can return the free bit $H(j)$ in rank mode and zero otherwise. OR this with the mode-gated singleton for $j$. The final ORs occupy the aligned block, and the preparation fits below $7r$. After the groups, mask and XOR the group values, suppress rank mode on $z=1$ and make the six final proposals using $O(t/b)+O(1)$ gates (at most four per group plus a constant), within the last $8r$. Pad with fixed zero gates. The only variable name bits used in this construction are the stated low bits. All functions of the data just described are gates inside the source graph.

Write $`u_a=01a`$ and $`v_a=a01`$ in bit-string notation. Set

```math
F(000)=u_{B_0},\qquad F(u_a)=v_{a\oplus B_1},\qquad
G(v_a)=u_{B_0}.
```

All unlisted proposals are zero. A single $C(x)$ suffices, since $`000,v_a`$ have context zero and $`u_a`$ has context one. The mutual graph consists exactly of

```math
000\longrightarrow u_{B_0}\longrightarrow v_{B_0\oplus B_1}
```

and isolated vertices. Indeed the backward proposal at either terminal requires the same middle label selected at zero. The unused middle label has neither incidence. The source is valid and the forced bit is $`B_0\oplus B_1`$. Every address bit is essential by rank mode, varying that bit alone and distinguishing its two values in $H$. Thus a correct projection must print it somewhere.

## 2. The rank cost of splitting one-use bits

For a promised target write $c$ for its colour. Let $`I_{uv}`$ be the indicator of $S(u)=v$ and $P(v)=u$, where $u,v$ are **fixed** target vertices. Use the identity

```math
c=\sum_{u,v}(v_1-u_1)I_{uv}. \qquad (1)
```

Here subscript one denotes the first bit. Summing incoming minus outgoing degrees over red vertices gives the right side. The distinguished blue source contributes $-1$ to total divergence, all other endpoint contributions sum to one, and on the promise either all or none of them are red. This reasoning permits any number of target answers and extra cycles.

Fix one orientation of the source names. In each $`A_i`$ vary only its $`\ell_i`$ bits that occur exactly once in the target. Fix all other address bits to zero. Assign each of these $`\ell_i`$ bits to the field where it occurs, a name or a whole four-bit table. Let $`d_i`$ be the largest number assigned to any one field, or zero if $`\ell_i=0`$. These numbers depend on the projection, before setting $H$ or the controls.

Partition all target fields into two sides, inducing a partition of these independent source bits. Use rank mode, with $H$ fixed for now. Form a real matrix indexed by the two sides' bit assignments, with entries $`(-1)^c`$. Its rank is at most $`2^{6m+1}`$ for **every** partition.

Indeed for fixed $u,v$ each of the $2m$ record equalities has matrix rank at most four. If the table is on one side, the other side need send only the at most two *values* addressed in the fixed vertex by its names. Thus there are at most four different rows or columns. Multiplying the equalities entrywise costs at most the product of the ranks by expanding sums of outer products. Sum over $`2^{2m}`$ pairs in (1), then use $`(-1)^c=1-2c`$. This is ordinary rank over the reals. No matrix completion off the promise is involved.

On the source side the same matrix is a tensor product, up to ordering, of the sign matrices for $`H(A_i)`$ on disjoint variable sets. Thus its log rank is the **sum** of their log ranks, all logs base two. With $`a_i`$ and $`\ell_i-a_i`$ free bits on the respective sides, a uniformly random $H$ gives each individual factor an independent-sign matrix of shape $`2^{a_i}`$ by $`2^{\ell_i-a_i}`$. Entries within one factor are independent because they access different words. Different factors may be correlated.

Write $`h=2^{\min(a_i,\ell_i-a_i)}`$. A square $h$-submatrix has full rank with probability at least $1/4$. A $j$-dimensional subspace contains at most $`2^j`$ sign vectors, by projecting onto $j$ pivot coordinates. Exposing rows therefore gives probability at least $`\prod_{j=1}^h(1-2^{-j})\ge1/4`$, by separating the first factor and using the sum bound for the remaining losses. The expected log rank of the factor is at least $`\min(a_i,\ell_i-a_i)/4`$.

Now put every field independently on a fair random side. If the field counts in name $i$ are $`n_{if}`$ and $`\ell_i>0`$, then

```math
\begin{aligned}
\mathbb E\min(a_i,\ell_i-a_i)
&\ge \mathbb E[a_i(\ell_i-a_i)]/\ell_i \\[0pt]
&=\frac{\ell_i^2-\sum_f n_{if}^2}{4\ell_i}
\ge \frac{\ell_i-d_i}{4}.
\end{aligned}
```

The zero case contributes zero. Linearity of expectation and the universal upper bound give

```math
\sum_i(\ell_i-d_i)\le16(6m+1)=96m+16. \qquad (2)
```

All random choices here average deterministic inputs or partitions. The projection and its correctness guarantee are exact.

## 3. The cost of keeping bits in one name

Assume $`m\le sk`$. Take the source with all free parameters zero. For each $i$ with $`d_i>4`$, choose a maximizing target field. It must be a name. Vary just its $`d_i`$ one-use bits of $`A_i`$. Its possible physical indices form a binary subcube of size $`2^{d_i}`$, since the positions are distinct even if permuted or inverted. All indices are legal as the source stays promised.

In that cube mark every centre with an unordered pair of distinct one-bit neighbours. Count each mark on the $S$ side or the $P$ side of its name, forgetting the record number. There are $`2^{d_i}\binom{d_i}{2}`$ such marks for this $i$ and at most $`2m\binom{w}{2}`$ physical marks.

**A physical mark can come from only one source group.** Suppose names chosen for $`A_i,A_j`$ in different groups share the mark, including the side. They cannot be the same name field because the two sets of variable bit positions there would be disjoint, whereas the mark specifies the two directions. Label the common physical positions $0,1,2$ locally, with the centre labelled zero.

Vary only the two marked directions in each name. Write $`x,y\in\{0,1,2\}`$ for the chosen physical positions and $`A_i(x),A_j(y)`$ for the corresponding source words. These three words per name are distinct. Select the group of $i$ on the first pass with $`\alpha_0=A_i(0)`$ and the group of $j$ on the second with $`\alpha_1=A_j(1)`$. By the control XORs we can set these controls **after finding the mark**, leaving the two names unchanged. The settings are fixed for the whole three-by-three test. All other words in each selected group stay fixed, so the colour is

```math
c(x,y)=e\oplus[x=0]\oplus[y=1] \qquad (3)
```

for a fixed bit $e$. One-use means no printed fields except those two names vary.

For a matrix $M$ on these three points put

```math
D(M)=M_{01}+M_{12}+M_{20}-M_{10}-M_{21}-M_{02}.
```

For each fixed $u,v$ in (1), both reads are from the same vertex, $u$ for $S$ or $v$ for $P$. Hence its weighted contribution has the form $`Q(z_x,z_y)`$ for the **same** three bits $`z_0,z_1,z_2`$ and some function $Q$ on two bits. This permits the two names to occur in the very same record. Since two of the three bits coincide, the two cyclic sums agree. Thus $D(c)=0$ by (1), but (3) gives $-2$ or $2$. This proves the claim. The argument uses both directions of the graph only through the mutual-pair identity. Mixing names from different maps in a mark would invalidate it.

A group contains $b$ words. Each word uses just one chosen field and gives a mark at most once. Consequently

```math
\sum_{i:d_i>4} 2^{d_i}\binom{d_i}{2}
\le 2b m\binom{w}{2}.
```

For $`d_i\le4`$ use $`2^{d_i}\le16`$. Concavity of the logarithm and (2) now imply the following finite bound for either orientation.

```math
\sum_i\ell_i\le 96m+16+
t\log_2\left(16+\frac{2b m\binom{w}{2}}{t}\right). \qquad (4)
```

## 4. Consequences for the full string

Here $`b<2k`$, $t=s-O(s/k)$, $`w\le 2k`$ for $`m\le sk`$, and $`p=k-O(\log k)`$. Thus the logarithmic term in (4), including $t$, costs $`O(s\log k)`$. In the one-copy case $`\sum_i\ell_i=tp=sk-O(s\log k)`$ even for a single orientation, so

```math
96m\ge sk-O(s\log k),\qquad N=\Omega(L\log L).
```

The conclusion also holds immediately if $`m>sk`$. It excludes nonuniform read-once projections, hence uniform ones too.

For general multiplicities let $U$ count source positions used **at most** once, including omitted positions. Apply (4) twice to the same projection, using the other gate argument for the variable address the second time. These two disjoint sets of $tp$ positions are all essential by Section 1, so no omissions there were missed. The remaining $L-2tp$ positions cost only $`O(s\log k)`$. We obtain

```math
U\le 192m+O(s\log k).
```

At $N=O(L)$ we have $m=O(s)$, whence $`U=O(s\log k)=o(L)`$. In particular one cannot repair this by copying just a sparse set of input positions many times. The [bounded-repetition construction](../bit-map-cost/transfer.md#4-cost-on-the-printed-input), if accepted, uses $O(L)$ extra occurrences, matching the required order of total extra occurrences. The minimum possible maximum multiplicity at linear length is not determined here.

The [earlier single-path result](../bit-map-cost/projection.md) starts from one evaluation of an ordered circuit. The present source also has a single path but uses a *pair* of maps with shared gates and evaluates the very same address fields on two contexts. Path uniqueness alone does not imply a restriction with no repetition.

## 5. Detached component and checks

For a detached test use four-bit labels as integers with red starting at eight. Keep $`0\to1`$ by setting $F(0)=1$. On the other component set

```math
F(2)=4+B_0,\quad F(4+a)=3+8(a\oplus B_1),\quad
G(4+a)=2,\quad G(3+8a)=4+R,\qquad a\in\{0,1\}.
```

Set all remaining proposals to zero. The same context bit (of weight four) supplies $`R=B_0`$ in a consistent instance. With $`B_0=R`$ the detached path runs from two through $`4+B_0`$ to $`3+8(B_0\oplus B_1)`$. Its answers are all blue for equal responses and mixed otherwise. With a stale $`R\ne B_0`$ the two edges are disjoint and the two middle labels become extra endpoints. For example choose the same group and singleton zero twice, and addresses $(0,1)$ in that group. Changing the first address to one flips both responses from one to zero. The end colour is unchanged, but retaining the old reverse response creates a spurious red answer.

* [Collision.lean](Collision.lean) proves `SingleCopy.obstruction` for arbitrary finite sums of the two-read contributions, allowing unrelated bit vectors per term. It checks the noncomplemented (3) off the diagonal. Negating the sign of the alternating sum for the complement is immediate. `core` and `detached` verify both incidences for every label and all response bits, including inconsistent reverse values. With Lean 4.19.0 run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-single-copy/Collision.lean` from `lean/`. Axioms reported are `propext` and `Quot.sound` for the obstruction and `propext` for the two graph checks.
* Run `python3 -B replay.py` here. It checks the joint ordered gates on all 256 assignments of four two-bit addresses, both name positions, 16 rank tables and 64 selector settings, for 40,960 arrays on all eight vertices. The toy layouts use two groups of two taps, 2,048 wires and a smaller aligned table with padding. They exercise the literal controls and shared taps, independently of the asymptotic placement inequalities. The script also checks 128 Boolean triangle cases, a displaced pair of word maps, the single-address perturbation and all 16 two-by-two sign tables.
* The projection argument, field cuts, averaging, large layout and counting are handwritten. These are author checks. No proof of a time or circuit lower bound for an unrestricted separator follows. The cost above is a necessary price for this kind of **input map**.

## Comparison and provenance

I previously derived [bit-map-cost](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822`. Its linear printed length permits bounded repetition. The [earlier source comparison](../bit-map-cost/transfer.md#comparison-and-remaining-decision) discusses Rubinstein, Liao–Sotiraki–Zampetakis and Lee. In particular [Lee, 16 December 2026, Theorem 4.1](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives an endpoint correspondence at locality two with a quadratic width bound and input-dependent normalization. [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) concern local exact search. Neither search result is a one-use projection claim.

[Bollig and Wegener, TR95-042, Theorem 1 and Definition 4](https://eccc.weizmann.ac.il/report/1995/042/download/) already distinguish multiplicity two from read-once projections for decision diagrams. See also [STACS 1996](https://doi.org/10.1007/3-540-60922-9_40) and the [1998 journal paper](https://doi.org/10.1006/inco.1998.2710). The comparison uses the technical report's statements. Here the obstruction depends on forced colour, a rank bound for *all* field partitions and repeated physical addresses in exact local graphs. The proof is self-contained. Priority for the combination is open.

Search on 29 December 2026 UTC included the scoped and historical indexes (historical snapshot marked stale), semantic literature and local full texts under read-once projection, address fragmentation, mutuality, rank and exact EOL. The offline graph has S2AG CS through 10 November, arXiv metadata updated through 25 December and Crossref-to-arXiv July 2026. The two Bollig–Wegener DOIs had no S2AG neighbours locally. The December arXiv and Zenodo records lacked resolved citation neighbourhoods. External searches and the cached primary texts supplement these gaps without excluding other versions or methods.
