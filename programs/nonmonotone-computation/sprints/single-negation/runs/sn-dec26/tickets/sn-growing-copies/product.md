# What would pay for a decision on one retained block?

The [explicit list obstruction](layer.md) allows a cheap ordinary circuit on its layer. Here is a test for replacing (7) by an arbitrary ordinary decision, followed by a positive simulation. The extra demand on the **supplied** patterns has an equivalent formulation about ordinary circuits on short data. This is a sufficient route to the ticket. Its necessity for unrestricted redesign is open.

## Three universal assertions

Use the greedy union prefix of [(10)](joint.md#from-mixed-tests-to-many-sparse-maps), leaving $`u=r-\lfloor r/2\rfloor`$ blocks. Only consider runs of this choice rule with $`M_1\gt a`$ and $`M_{z+1}\lt a+d`$, where $`z=\lfloor r/2\rfloor`$. Other cases already give a positive answer. Write $`k_0=M_{z+1}-M_z`$, $R$ for the prefix union at $z$ and $`B_i(x)=S_i(x)\setminus R`$.

* **Subset test.** Under [the ticket hypotheses](statement.md#hypothesis), for every such prefix there is a remaining block $i$ with a polynomial-size ordinary separator on its outside labels. It accepts $`B_i(x)`$ for every true $x$ with $`|B_i(x)|\le k_0`$ and rejects every subset of $`B_i(y)`$ for every false $y$. The polynomial is fixed in $`rn+s+m+c+1`$. The separator may depend on the instance and prefix.
* **Image test.** Ask even just for one successful tie choice of a prefix and a remaining block, requiring rejection only at the actual false patterns. One can further restrict both sides to the points on which the two cofactors of the supplied NOT disagree, and to minimal true and maximal false points there. Allow any prefix reaching a depth-zero solution as success in this weaker version.
* **Product test.** Use solely ordinary nonuniform circuits. For every fixed integer $`K\ge1`$ and integer $`q\ge2`$ take $q$ arguments $`x_i`$ of at most $`Kq^3`$ bits each. Supply ordinary verifiers for individual sets $`Y_i,Z_i`$ and one joint set $T$. A set is the projection on the data, by existence of an accepting witness. The total cost of all gates and lengths including witnesses is bounded by $`2^{Kq^2}`$. Each $`Y_i`$ and the **whole** $T$ uses at most $`Kq^4`$ witness bits. The individual $`Z_i`$ may use any length within the total price. Require $`Z_i\ne\varnothing`$ and

```math
\prod_{i=1}^{q} Z_i\ \subseteq\ T\ \subseteq\space
\prod_{i=1}^{q} \overline{Y_i}.
\qquad (15)
```

In (15) the bar means set complement within that coordinate's data space. Ask for one $i$ and an ordinary circuit on that datum alone accepting $`Y_i`$ and rejecting $`Z_i`$, of size at most $`2^{C_K q^2}`$ for a constant depending only on $K$.

**Claim.** The three assertions are equivalent. The image test need not suffice for a direct substitution into the positive circuit on the given instance. The converse below first passes through a different instance. All three assertions imply polynomial positive size in the ticket. None is assumed true.

## Using a subset separator

The following is the sparse part of [the two-copy color argument](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/extraction.md#one-family-of-colorings-performs-both-tests). Suppose the subset test gives a circuit of size $g$ on block $i$. If $`k_0=0`$, threshold at one by (4). Otherwise first accept all outside words of weight greater than $`k_0`$, which are all true by (10). For the rest use

```math
L=\left\lceil \exp(k_0)(1+k_0\ln(m+1))\right\rceil
\qquad (16)
```

maps of the outside positions to $`k_0`$ colors. Choose the family so that every set of at most $`k_0`$ positions has some map injective on it. This follows by [color coding](https://math.haifa.ac.il/raphy/papers/color.pdf), since a random map succeeds with probability at least $`k_0!/k_0^{k_0}\ge\exp(-k_0)`$ and there are at most $`(m+1)^{k_0}`$ sets.

Take AND over maps and OR over all palettes of colors. Require each selected color present. Supply the ordinary circuit with the outside positions of selected colors, zero elsewhere. For a selected position supply its negative literal by OR of all *other* positions of that color. For an unselected position supply constant one. Compute both polarities of every gate, interchanging wires at a NOT. The resulting circuit is positive in its input signals. For a true sparse word take all occupied colors for each map. Collisions can only increase the supplied signals, so the true value persists. For a false word choose a map injective on its whole outside set. Every palette that passes occupancy then gives exact polarities of a subset, hence rejection.

Pay at most

```math
c+2m^2+1+L\,2^{k_0}(2g+m^2+m+5)
\qquad (17)
```

gates including the axis bank, large-weight threshold, other-position ORs and occupancy. This is polynomial at the scale (10) if $g$ is polynomial. It even handles the sensitive restriction when subset rejection holds there, using [the two cofactors](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/extraction.md#using-the-supplied-one-not-source) at extra cost at most $`2s+2`$.

## From the product test to the subset test

Take $`D=rn+s+m+c+1`$ and $`q=\lceil\sqrt{\log_2 D}\rceil`$. In the remaining case $`d\ge2`$, $`q\ge2`$, $`u\le q`$. Use $`\lceil q/u\rceil`$ groups, padding unused places by zero inputs as in (12). Encode an outside set of size at most $`k_0`$ by a sorted list of distinct indices with trailing zero blanks. The data length is at most $`3q^3`$. Require a valid list in all verifiers.

1. Let $`Y_i`$ accept if $`R\cup B`$ contains a short left proof, for the set $B$ encoded by the datum. This word is in the middle because $`|R|+k_0=M_{z+1}\lt a+d`$. Use the left list in (11).
2. Let $`Z_i`$ be the sets contained in the outside pattern of some false raw input to that block. Witness this by giving that input and running its axis map and the supplied ordinary circuit for $f$. This uses the potentially **long** individual witness. The empty set is included.
3. For $T$, require the right condition of (11) on $R$ joined with the union of the listed sets **in each group**, using the direct right circuit on the complement above the middle. The joint witness length is at most $`3q^4`$ by (12).

For any tuple of required negatives choose their raw preimages simultaneously in each group. Equation (3) gives a short right proof still available after shrinking the outside sets. Hence the first inclusion of (15). Conversely any coordinate accepted by its left test would place a short left proof in that group's joined word. This contradicts the right proof, even if other coordinates in the tuple are outside their promises. This proves the second inclusion. Ordinary gates for these checks and all lengths are polynomial in $D$, thus fit the product assertion for some absolute $K$. The chosen coordinate may be a repetition, still representing one of the retained blocks. Convert its indicator input into a list by prefix counts and ordinary selection at polynomial cost. The price stays polynomial since $`q^2\le4\log_2 D`$.

The subset test implies the image test directly. We prove the remaining implication next.

## From the image test to the product test

Take any instance of (15) and choose a designated negative datum in each $`Z_i`$. Write $`K'=K+1`$, $`k=K'q`$, $`v=q^2`$, $`J=2^v`$. Pad each datum by zeros to $`kv`$ bits and encode it by one present position per group of $J$ positions, giving a word $`e_i(x_i)`$ of length $`kJ`$ and weight $k$. The position in a group encodes its $v$ data bits.

Use the [selector-layer realization](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/pairs.md#putting-both-projections-on-actual-inputs) with enough space for the longest individual verifier. In each raw block use $P$ pairs of bits, encoding a selector, one datum and one individual witness, with fixed padding to equalize lengths. Require one bit per pair for validity. Let $`b_*`$ denote the selector's positive coordinate. Use the **same** raw bit in every block,

```math
f(x)=[|x|\ge P+1]\lor
\left([|x|\ge P]\land\neg\left[\sum_{i\ne b_*}x_i\ge P\right]\right).
\qquad (18)
```

At weight $P$ this is the selector bit. The entire layer is sensitive, with all its ones minimal and all its zeros maximal. It has the stated one-NOT source and also a positive implementation by using $`x_{b_*}`$ in place of the negative test.

On block type $i$, give a full output above layer $P$ and an empty one below. On the layer, a valid record must also satisfy the corresponding individual verifier, $`Y_i`$ for selector one or $`Z_i`$ for selector zero. For a valid record return $`e_i(x_i)`$. For any other record on the layer give full when the selector is one, empty otherwise. These maps are positive. Supply complementary literals on the layer by thresholds of $P$ on the other raw inputs, propagate both signs of the ordinary computation and clip every output to zero below, one above. The costs including lengths and all validity tests are $`2^{O_K(q^2)}`$. In particular the long individual witnesses occur as **paid raw inputs** to the same source size bound for all blocks.

On sparse words require each block to be an encoded datum or empty. Verify a one by a nonempty position of the tuple whose decoded datum is in its $`Y_i`$, giving the index and its short witness. Verify a zero by $T$ on the decoded tuple, reading empty blocks as their designated negatives. The index and the witness together fit $`K'q^4`$ on the left. On the right the original joint witness fits. In the absence of a full block, every true tuple has such a positive coordinate. Every all-negative tuple is covered by (15). For order on arbitrary core words, a nonempty encoded block below a legal block of a zero tuple must stay exactly the same, by equal weights. Its certified positive datum contradicts (15). This is why joint exclusion matters even at holes. Merely being correct on fully promised tuples would not justify this argument.

Apply [(13)–(14)](joint.md#from-joint-witnesses-back-to-short-proofs) directly with $`K'`$, repeating the $q$ block types $`A=8K'`$ times. The core length is now $`rkJ=gJ`$, within the capacity estimate there. The witness slots and core weight bound are the same as in (13). We need only the finite construction with those integers. All prices including $m$ are $`2^{O_K(q^2)}`$. This produces a proof system satisfying the precise copy schedule in (1).

On each block the largest false contribution is $k$, attained on a valid negative record. If $p$ is the constant-one count in (14), then for every tie choice at every positive prefix length $j$,

```math
M_j=p+jk,\qquad M_1\gt a,\qquad
M_r=p+g\lt a+d,\qquad k_0=k .
\qquad (19)
```

Indeed $`a=p-g`$, $`d\ge7g`$. The separate banks have distinct labels, so none of the free block's data positions are in $R$. On **every** residual block the actual outside pattern on a valid record is its data word with every other outside position zero. Both signs have this form wherever present. The same holds on the sensitive extremal test. From any block and tie choice giving an ordinary image separator, supply the data word alone. Existence of a valid record for each promised datum forces the correct sign even though the witness is absent. This gives the product test at cost $`2^{O_K(q^2)}`$. Even allowing arbitrary false anchors instead of maximizers leaves these actual patterns unchanged on each free block.

## Calibration

The product assertion would follow from ordinary separation of all disjoint verifier pairs on $`O(q^3)`$ data bits with $`O(q^4)`$ witness bits per side at the indicated price. Indeed fix all other positions in $T$ to designated negatives. The remaining projection covers $`Z_i`$ and avoids $`Y_i`$.

Conversely the product assertion already implies that separation bound if the negative side uses only $`O(q^3)`$ witness bits, with the positive allowance unchanged. Take $q$ copies of the pair and concatenate all the negative witnesses to form $T$. An empty negative domain is trivial. This calibration leaves a factor $q$ in one witness length. For the [two-copy comparison](https://github.com/amcnamara/research-complexity/blob/6b82801b1d7f6b2b59a6390c39acd14526276d5e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/restricted.md) both the data and the witnesses could have quadratic logarithmic length. Here $`q^3`$ corresponds to a smaller data bound and (15) retains simultaneous coverage of many negative inputs.

The raw target (18) is easy. A redesigned positive circuit can use its selector and thresholds without implementing any separator of the supplied patterns. Thus even failure of (15)'s universal separation assertion would obstruct this strengthened axis method only. It would give no lower bound for the unrestricted ticket.

## A check at holes

Take two coordinates, with negative datum 0, positive datum 1 and hole 2 in each. A right condition accepting just $`(0,0)`$ and $`(1,2)`$ is correct on every fully promised pair. But the certified one with first coordinate encoding 1 and the second empty lies below the alleged zero encoding $`(1,2)`$. The proof needs the upper inclusion in (15).

[Product.lean](Product.lean) verifies coverage with designated negatives, the equivalence of that exclusion with order in the empty-or-encoded model, fixing other coordinates, and recovery of a decision without providing the witness. [The finite check](product.py) takes all 184,832 combinations of two partial three-element tables with nonempty negative parts and an arbitrary joint truth table. Exactly 8,173 satisfy (15). Another 7,380 are correct on the product of the two domains but fail the upper inclusion. It also checks the forward grouping on sample banks over 33 tuples of required negatives and 163 candidate tuples including unattained patterns. No complexity lower bound for these ordinary circuits is asserted.
