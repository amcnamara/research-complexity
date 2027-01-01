# Near-cubic charge on the support of the physical certificate

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [direct table](../../../../TRANSFER.md#1-the-actual-table) · 1 January 2027, author result using the TUPLE rank theorem.

I get a stronger **dual** obstruction to inexpensive simultaneous contacts. A random incidence array is read on actual masks. Changing one entry subtracts an entire matrix from the error measured on a short prescribed list. A low rank bound on that error makes at least one of the two choices impossible. This argument needs no union over the physical certificates, which may depend on the entire array.

## Unrestricted implication

Use $`r=\lfloor n/12\rfloor`$, $`d=\binom{3r}2=\Theta(D)`$. Let $Q$ be any added body with fractional support price $`f(Q)\le r^C`$ for fixed $C$. A polynomial numerical bill $`\eta`$ or the proposed simplex containment suffices. In the latter case the reviewed [color payment](../tp-escape/flags.md#2-a-common-row-map-from-flags) gives $`f\le d`$.

Use the [TUPLE pairing](../tp-tuple-budget/dual.md#1-two-necessary-conditions) at `aa5f9a31de9d3c4397b3c632f9425e9c05d9afc4`. To fix conventions, take any length $`a_0\le r^{C_0}`$ representation of all deficits by nonnegative pairings $`d_\lambda^\top j(q)`$. Use **every** mixture and vertex. Take the difference span $M$ of the columns and let $P$ send column changes to changes of losses on pure masks. Pure rows make this well defined. Its values are layer quadratics, meaning functions on masks of size $r$ given by polynomials of degree at most two in membership. Write $`H=\ker P\subseteq M`$. For a law $`\lambda`$ take any nonnegative representative $v$ satisfying the deficit equations and
```math
                         v^\top x=\mathbb E_\lambda (Px)(A)\quad (x\in M).                   \qquad (1)
```
For the difference span the latter condition follows by linearity. Allow any enlarged direction space $M$ with an extended $P$ as long as these identities hold for at least one representative at every law. For a lift take $j$ to be preimage slacks, $M$ the entire feasible slack direction space and $P$ the negatives of changes of readings. Bounded image makes the map well defined. LP duality gives such representatives, allowing free equations and unbounded fibers. Here $`a_0`$ counts lift inequalities. This use of $M$ is local to this note and distinct from the matrix of word losses.

Let $W$ be any matrix with row space $H$. For $`I\subseteq[a_0]`$ write $`W_I`$ for the indicated columns. Let $`G_l(W_I)`$ be the maximum nullity of a further column restriction on which every at most $l$ columns are independent, as in [the deletion test](../tp-tuple-budget/flow.md#1-a-necessary-condition-on-every-presentation).

**There exists one law such that every representative there, with positive support** $I$, **satisfies**
```math
              G_l(W_I)=\Omega(d),\qquad\space
              l=\left\lfloor \frac{c r}{\log^{65} r}\right\rfloor .                    \qquad (2)
```
Constants may depend on the two polynomial exponents. The remaining directions have independent recorded values in a common quotient of the grid of mask readings described below. The earlier dual result permits any fixed power below $`1/2`$ in the length. Here it is linear up to logarithms.

More generally, put $`t=\lceil K\log_2 r\rceil`$ with $K$ large enough for $`(3/2)^t\gt r^C`$, and $`E=(64(1+t+\binom t2))^{32}`$. For any fixed list of at most $`2^{c' r/E}`$ vectors in $`H^\perp`$ there is a law where, simultaneously for all representatives, the span of **all** the listed vectors supported in $I$ misses $`\Omega(d)`$ dimensions of $`H^\perp`$ supported in $I$. One can require this in addition to (2) by decreasing the constants.

## The input from actual word contacts

For a law with winning vertices $F$ write $`M_F`$ for the span of differences of their columns. A word probe in mode $`01`$ consists of free logical bits, some repeated or complemented, at least one opposite pair, two fixed pins, possibly additional fixed ones and at least $`r+2`$ fixed zeros. There will be at most $r$ logical bits. Take all masks on which every word of the probe hits once or twice. Let $V$ be the space of layer quadratics vanishing on these masks. At **any** law supported on those masks we have
```math
                  \dim V-\dim(V\cap P M_F)\le E.                                    \qquad (3)
```

I use [the tied-word argument](../tp-tuple-budget/dual.md#2-the-tied-word-argument) with [selection](../tp-tuple-budget/selection.md) and [positive conversion](../tp-tuple-budget/spans.md) at `3db4e4f92663fecaac67d18e8d17611397399e99` for the latter two files. Here is the precise contact input. For $u$ independent bits, averaging over fixed zeros gives a quadratic determined by values on the padded subsets of $u$ positive representatives. Filler transpositions hold by the pin and opposite-pair tests there. Every additional fixed one behaves like a pin, since alone and with any other label it is tight. Repeated literals have the same coefficient rows using a common opposite. Hence $`\dim V\le1+u+\binom u2`$. Refine the law to generic positive weights on these tight masks near enough to retain the strict losses outside $F$. All new winning differences lie in $`V\cap P M_F`$. A small common perturbation toward the padded subsets gives the full subset display with a common positive scale. That list of winning vertices supplies support on the entire perturbed hull. The differences of readings are quadratic in the moving subsets, using uniform padding on the fixed zeros. Uniform padding has singles and pairs affine and quadratic respectively in the required padding count.

If (3) fails, the difference span on the moving subsets is deficient by at least $E$ in the quadratic space. Selection and conversion produce actual rows and columns testing $t$ bits at **one winning vertex**, with positive losses on disjoint pairs and zero on single intersections. The row normalization in conversion preserves both properties. By [the corrected rectangle bound](https://arxiv.org/pdf/1307.3543v6#page=3), a fractional cover then costs at least $`(3/2)^t`$. Interpolate from the given optimizer cells first, preserving all ties as in [the direction test](directions.md#the-simultaneous-restriction). This contradicts the assumed $f$. Thus no tuple hypothesis is needed here. This application uses the full support selection argument. A bound on numerical weights alone gives no bound on the number of terms.

Fix a linear map $L$ from layer quadratics to $M$ for which $PL$ is the identity on $PM$, extending a section. For $`z\in H^\perp`$ set $`\phi_z(g)=z^\top Lg`$. At any representative with support $I$ all winning columns are zero on $I$. Therefore, if $z$ is supported on $I$, $`\phi_z`$ vanishes on $`P M_F`$ because $`L(Px)-x\in H`$. In particular for any list of such $z$ and any list of forms in $V$, the matrix of evaluations $`\phi_z`$ has rank at most $E$. This is the common linear section of the cited pairing argument. It is fixed before choosing the law.

## The masks and the rank that has to survive

Use three disjoint label sets, each of size $`h=\lfloor r/20\rfloor`$. Denote membership of their labels on a variable mask by $`a_j,b_k,c_i`$ respectively. Reserve two pins, a spare opposite pair and a common background label. For a binary $`h\times h`$ array $X$ use one defining mask per pair $`(j,k)`$. It selects just index $j$ from the first set, just item $k$ from the second, and every label $i$ of the third set with $`X_{ij}=1`$. Include the background and pad to size $r$ with zeros. The pins and spare pair are absent. There is ample room to leave $`r+2`$ fixed zeros. The background can be a pin of a separate probe. We may also include **any** extra masks tight for all the probes below. For example, they may use one pin and none of the three sets or the spare pair.

Define vectors indexed by the items, independently of $X$, by
```math
              B_j(z)_k=\phi_z(a_j b_k),\qquad Y_i(z)_k=\phi_z(c_i b_k).
```
In this proof $B$ denotes the stack of all the $`B_j`$. We write $B(n)$ for the direct minimum. For generic positive weights on the mask list, at **each** support $I$ of a representative,
```math
          \mathrm{rank}\left(B\big|_{H^\perp\cap\mathbb R^I}\right)\ge h^2-E.            \qquad (4)
```
Here $`\mathbb R^I`$ uses zero extension. To prove it first give every first-set label and every item a separate free word bit, with both pins on and the spare opposite pair. At an auxiliary law on a pin with padding, (3) applies. The mixed differences of the word losses are $`a_j b_k`$, which therefore belong to its $V$. So $PL$ agrees with the identity on a subspace of codimension at most $E$ in the span of these products. Evaluating them on the defining masks gives the identity matrix. The array of evaluations of $`PL(a_j b_k)`$ on those masks has rank at least $`h^2-E`$.

For each possible support $I$, the positive weight vectors on the entire mask list admitting a representative with that support either span the whole weight space linearly or lie in a proper subspace. Avoid all the latter subspaces. This is possible even with normalization, since the open probability simplex spans the weight space. For all remaining supports the averages of the last array lie in the image in (4) by (1), using the representatives themselves. Taking the span recovers every defining row. This proves (4) also with the extra masks.

## One bit excludes an entire list

For each auxiliary index $i$ use the following word family. The pins and spare pair stay as above. All items are individually free. Use one bit $u$ on auxiliary label $i$, turning the other auxiliary labels off. The word has value one at first-set labels with $`X_{ij}=0`$ and value $`1-u`$ at the others. All unmentioned labels are off. For every defining mask the first and auxiliary sets together hit exactly once. The item gives at most one additional hit.

The mixed difference of word losses in $u$ and the bit on item $k$, now on the **whole mask layer**, is
```math
                    (c_i-\sum_j X_{ij}a_j)b_k .
```
Indeed $`g(s)=1-s+\binom s2`$ has second difference one. Thus these forms belong to the probe's $V$. By (3), at any support $I$ the linear map
```math
                z\longmapsto Y_i(z)-\sum_j X_{ij} B_j(z)                             \qquad (5)
```
on $`H^\perp\cap\mathbb R^I`$ has rank at most $E$ for **every** $i$. The subspace of errors may depend on $i,X,I$.

Take any list $`\mathcal C\subset H^\perp`$ with $`\log_2|\mathcal C|\le c' r/E`$ and let $`\mathcal C_I`$ be the members supported on $I$. Suppose some $`B_j(\mathcal C_I)`$ spans more than $`2E`$ dimensions. There would be a list of $`2E+1`$ members with independent $`B_j`$ values. Fix such a candidate list from $`\mathcal C`$ and an index $j$ **before** drawing independent fair bits for $X$. Inspect (5) on this list, using one column per member. In row $i$ of $X$, fix all bits other than $`X_{ij}`$. The two possible evaluation matrices differ by a matrix of rank $`2E+1`$. At most one of them has rank at most $E$ by subadditivity. Distinct rows of $X$ use independent bits, so the probability of passing this requirement for every $i$ is at most $`2^{-h}`$.

There are at most $`h|\mathcal C|^{2E+1}`$ candidate choices. For sufficiently small $`c'\gt0`$ the union probability is below one. Fix an array avoiding them all. This works for all possible supports because only the short candidate list was guessed. For every $I$ as above we therefore have
```math
          \dim\mathrm{span}\ B(\mathcal C_I)\le 2Eh,\qquad\space
          h^2-E-2Eh=\Omega(d).
```
Together with (4) this proves the list assertion. The operative change from [the earlier dual proof](../tp-tuple-budget/dual.md#4-one-orientation-defeats-all-short-dependencies) is to test one *row of the recorded grid* of rank above $`2E`$ and use the two possible error matrices directly. There is no record of a basis for all errors and no quotient chosen before the incidence bits.

## Physical consequences and limitations

Use one fixed nonzero vector per minimal dependent set of at most $l$ columns of $W$. It is unique up to scale on its support. Their count is at most $`(1+a_0)^l`$, within the list bound for (2). Every short dependency supported on $I$ belongs to the span of those from $`\mathcal C_I`$ by eliminating one coordinate at a time with a contained minimal relation. Record $B$ modulo the span of $`B(\mathcal C_I)`$. On $`\ker W_I`$ the recorded image has dimension $`\Omega(d)`$. While the map has a nonzero kernel vector there, delete a coordinate on which it is nonzero. Subtracting multiples of that vector preserves the entire image, with the new domain the kernel on the remaining columns. When the map becomes injective there are no short dependencies and (2) follows. This is the [TUPLE deletion](../tp-tuple-budget/flow.md#1-a-necessary-condition-on-every-presentation) with the quotient taken only after the choice of $I$.

Write $p$ for the number of columns of $W$, so $`p=a_0`$. Here is a bound on the **whole cost within a class of presentations**. Use the [qualifying matrices of TUPLE](../tp-tuple-budget/regular.md#which-matrices-are-excluded) at `aa5f9a31de9d3c4397b3c632f9425e9c05d9afc4`. After discarding $`o(d)`$ columns suppose $W$ has a regular column matroid, at most two nonzeros per column, or kernel equal to the row space of such a two-entry matrix. Also allow $u$ extra equations or a rank-$u$ perturbation of the qualifying matrix. It suffices for this to hold on the restrictions under test with a common bound on $u$. Then for polynomial $f$,
```math
                  (1+u)p=\Omega\left(\frac{r^3}{\log^{66} r}\right).                   \qquad (6)
```
In fact the cited [source and derivation](../tp-tuple-budget/regular.md#source-and-derivation) bounds $`G_l(W)`$ by
```math
             o(d)+O\big((1+u)(1+p\log(2p)/l)\big).
```
The first argument of that bound charges disjointly pivoted dependencies in the unperturbed system. It uses the ground-set logarithm, with no requirement that $l$ be a fixed power. Since $`p\ge\Omega(d)`$ here, substitution gives (6).

For a lift presentation where $W$ qualifies with $`u=0`$, this implies $`a_0+\eta(Q)=\Omega(r^3/\log^{66}r)`$ by separating out $`a_0\gt r^3`$ or $`f\gt r^3`$. In particular, it is the matrix of **invisible changes**, built from the actual lift and its price map, to which this restriction applies. A new lift can have a different matrix. The statement also applies to the **length** of a deficit representation satisfying this hypothesis. There is no assertion that every cheapest presentation qualifies.

One may take a growing $t$ directly. For example at $`p=O(d\log r)`$ and $`u=0`$ under the same restriction one obtains
```math
                     \log_2 f=\Omega\left((r/\log^3 r)^{1/64}\right).
```
Indeed suppose $`f\lt (3/2)^t`$ with $`t=\lfloor c_1(r/\log^3 r)^{1/64}\rfloor`$. Now $`E=O(t^{64})=o(r)`$, and take $`l=\lfloor c_2 r/(E\log r)\rfloor`$ for a small fixed $`c_2`$. The counting and support proofs still apply. For sufficiently small $`c_1`$ the upper bound on $`G_l(W)`$ is below $`h^2-E-2Eh`$, a contradiction.

For arbitrary real systems (2) survives but the upper estimate on $`G_l`$ need not hold. Matrices of powers at distinct real points can have full column independence up through the row count even at linear relative nullity. The [earlier counterexample](../tp-tuple-budget/flow.md#3-stress-tests-and-scope) tests this gap. Thus (6) does not establish a super-counting lower bound on unrestricted $`a+\eta`$, the direct minimum $B(n)$ or the virtual price $V$. The certificate length and the numerical price refer throughout to one addition. No cost has been charged again for the other column family or for each array.

## Evidence and dependencies

I found [TUPLE's later regular result](../tp-tuple-budget/regular.md) while checking a separate route through the girth of flow lifts. That result already covers $`O(n^{3-\epsilon})`$ primal size and $`O(n^{5/2-\epsilon})`$ dual size for fixed positive exponent gaps, using its independent product test. I use its matrix estimate, with a stronger dual length from the incidence argument. The low-rank input (3) depends on the hand proofs of selection and conversion, also using [the earlier tied-rank review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-ranks/review.md#rank-on-tied-words) at `b9e6279df46ee0fcac48f796425f4897ef0a03d4`. I read the proofs and replayed the quotient, positive table, cut and Lean fixtures, including 1,024 positive-table entries. They do not constitute a new independent review.

For regular matroids the estimate uses [Knauer, v2, Theorem 1.4, p. 3](https://arxiv.org/pdf/2609.02080v2#page=3). The bounded congestion is on a binary circuit basis. Counting incidences gives a short circuit, and its minimal dependence transfers to the real representation by equality of independent sets. Compare [Chandrasekaran, Chekuri and Zhu, v1, Theorem 8 and Lemma 20](https://arxiv.org/pdf/2610.33918v1#page=34) on nullity and minimum circuit size. The two-entry cases use the direct [TUPLE argument](../tp-tuple-budget/girth.md#1-how-much-rank-a-sparse-presentation-can-retain). I checked the primary statements, program and cumulative matches on short dependencies, girth, and regular matroids. On the [partial academic snapshots](polar.md#checks-and-priority) the arXiv and preprint DOI queries gave two S2AG citations and sixteen references for the basis paper, zero and twenty-five for the deletion paper, and no Crossref matches. No journal version was identified in the records used. Stale local retrieval and sparse recent coverage leave priority open.

[Toggle.lean](Toggle.lean) proves incompatibility using actual finite-dimensional linear maps over the reals, preservation of the image under one coordinate deletion, the hit and mixed-difference identities, the incidence change and annihilation through a section. Six declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [toggle.py](toggle.py) checks 540,672 tight entries over all three-by-three arrays, 105,912 mixed differences on masks, 89,088 pairs of matrices with rank-three difference, and 174 four-row cases attaining the probability bound for fixed lists. The rank transfer, counting, genericity and global assembly are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact-simplex
python3 -B "$d/toggle.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Toggle.lean")
node graph/github_math.cjs "$d/toggle.md"
```
