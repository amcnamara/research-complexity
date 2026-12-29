# The sharp comparison in common upper coordinates

**Upper bounds.** Take any based oriented knot plat with adjacent caps and preferred $1/15$ filling. On a connected five-sheeted action keep the three choices of basis data fixed, namely sheet names, geometric upper meridians at the first ports of the cap pairs, and a tree in their lifted graph. The signed exponent of one two-strand slot changes by $60s$ half-twists. Put $`R=\mathbb Z/r`$ for $`r\ge2`$.

* If $`r\mid30s`$, even the **relation submodules** over $R$ agree. In particular the abstract first homology groups agree.
* If $`r\mid15s`$, the **individual entries** of the standard lifted relation matrices agree.

Both statements hold before or after the same tree contraction. They also hold for any succession of allowed increments. The first statement identifies homology in top coordinates. It does not require the identity on every class of a drilled exterior.

## Which presentation

Use [the based transport calculation](../framed-period/period.md) and [the integral walk](../integral-slots/slot.md#replay-and-limits) at `9b8e796d04fff4a70aee806d6f8d74b2f134db36`. For a positive index the right strand passes over the left, taking labels $x,y$ to $`y,y^{-1}xy`$. Use the generator edge from $i$ to $`g^{-1}(i)`$ for an upper permutation $g$, so traversal is left to right. Propagate the upper pairs of inverse labels. Take each ordered bottom pair product and finally the relation $`m\lambda^{15}`$ at the retained upper cut, from each of the five starting sheets. Here $m$ is the ordinary oriented meridian and $`\lambda=m^{-w}U`$ with $U$ the raw underpass word in travel order and $w$ the writhe. The rows count signed traversals of the generator edges. This specific choice is important for any statement about individual entries.

These relators present the filled group by eliminating intermediate Wirtinger labels. Lifting its presentation complex gives the cover group on fundamental groups and thus its abelianization. The lifted relators are cycles. Contracting a spanning tree identifies the cycle module with the free module on the remaining edges. Quotienting by the projected rows gives $`H_1(-;R)`$. Before contraction the ambient edge module also has vertex boundary data, which agree under the comparison.

By the [action theorem](../check-period/review.md), the $60s$ change matches both ways by identical top tuples. Recall why the sheet permutations used below have restricted orders. The base has trivial first integral homology by the numerator-one filling, so its image is perfect, lies in $A_5$ and is nontrivial by transitivity. The meridian normally generates. Orders three and five have cyclic centralizer of the same order in $A_5$, incompatible with $`m\lambda^{15}=1`$. Thus $m$ acts as a double transposition $M$, and the longitude also acts by $M$ since its fifteenth power does. Every geometric arc acts by a double transposition regardless of orientation. These arguments use the specified filling on the base, including when we vary edge weights freely below.

## Recording weights as well as endpoints

Give each generator edge any value in $R$. For a word $g$ record the endpoint $`P_g(i)`$ and total weight $`u_g(i)`$ at each starting sheet $i$. The rules are

```math
P_{gh}=P_h\circ P_g,\qquad u_{gh}=u_g+u_h\circ P_g,\qquad
u_{g^{-1}}=-u_g\circ P_g^{-1}.
```

These records form a group. The records with identity permutation are an additive copy of $R^5$. Transporting such a record by $g$ on the left and $g^{-1}$ on the right pulls its vector back by $P_g$. On a cycle of $P_g$ of length $j$ dividing $d$, the weight of $g^d$ is $d/j$ times the sum of the $j$ weights, also for negative $d$.

Call an assignment closed when it kills all the old rows. Then all defining relations hold as weighted records, and the transport of the based meridian holds as an equality of records around the knot. For arbitrary weights we still have the same **permutation** transport. In particular the prefix of the old raw path to a visited strand carries the pair of transpositions of $M$ to those of the local meridian, and the fixed point to the fixed point.

## One block of full twists

Put $d=30s$. Insert the extra $2d$ half-twists immediately before the old slot, with entering geometric labels $x,y$ and signs $`\epsilon,\delta\in\{1,-1\}`$ for travel down or up. Adjacent opposite letters cancel on records and on downward paths, so this works for any old and new exponents. Write $h=xy$. By [the full twist formula](../framed-period/period.md#the-two-physical-strands), the new labels are conjugated by $h^d$, and the two downward transports inserted are

```math
x^{-d}h^d,\qquad y^{-d}h^d .
```

All three powers have identity permutation. Suppose $`r\mid d`$. A fixed point contributes zero to any of the powers. A length-two cycle contributes a value killed by two. We first analyze the vector $`v=u_{h^d}`$.

1. If $P_h$ is trivial then $v=0$. If it has order $p=3$ or $5$, there is a single $p$-cycle and $v$ is constant on that cycle, zero elsewhere and killed by $p$. The two entering involutions invert their product and preserve this cycle. Thus $v$ is invariant under both.
2. If $P_h$ has order two it has two pairs and a singleton. When $`r\mid d/2`$ the vector is zero for all weights. Otherwise take a **closed** assignment. The singleton is fixed by both entering involutions since it is the unique fixed point of their product. Each of the two labels is a conjugate of the corresponding signed power of $m$ as a weighted record. The sum of weights over all sheets is unchanged by conjugation. At the fixed point the conjugating path cancels with its inverse as well. Therefore the sum of $u_h$ on the four moving sheets is
```math
(\epsilon+\delta)\left(\sum_i u_m(i)-u_m(i_0)\right)
```
where $i_0$ is the fixed point of $M$. Multiplying by $d/2$ gives zero since $`\epsilon+\delta`$ is even. This says that the two pair values of $v$ sum to zero. Each is killed by two, so they are equal. The vector is again invariant under both entering involutions and is constant on their common four moving sheets.

Consequently conjugating either arc by $h^d$ leaves its whole record unchanged. All later arc records and all bottom products agree. Up to here the argument used closure only in case 2 when $`r\nmid d/2`$.

## The preferred relation

The raw word gains two insertions. Their endpoint permutations are trivial, hence their weight vectors add after pullback by the respective old prefix permutations. Use the inverse insertion for upward travel. One can take the two input positions in an initially straight interval, so the prefix at an upward visit is taken at the bottom of that interval.

* For the individual powers $`x^{-d},y^{-d}`$ there is nothing to add for arbitrary weights when $`r\mid d/2`$. For closed assignments, after the direction sign and prefix transport, each contributes exactly the vector of $`m^{-d}`$. Indeed the ordinary arc at the visit is the conjugate of $m$ by the old path, and the upward inversion cancels the sign on the geometric label. Together they contribute zero since $`m^{2d}`$ has zero weight.
* If $P_h$ has order two, the two copies of $v$ pull back to the same vector, constant on the four moving sheets of $M$ and zero on the fixed sheet. Their signed sum vanishes since twice that vector is zero.
* In the odd cycle cases each transported $v$ is $M$-invariant and killed by $15$. This uses only permutation transport. The sum need not vanish at the raw word.

The writhe changes by $`2d\epsilon\delta`$, so its correction makes no additional difference, even on arbitrary weights. The remaining possible longitude difference is $M$-invariant and killed by $15$. The longitude permutation is $M$ on the filled action. The fifteenth power therefore adds fifteen copies of that difference, which vanishes. The final meridian is unchanged at the based cut. This proves equality of every row evaluation on arbitrary weights if $`r\mid15s`$, and equality on old closed weights if $`r\mid30s`$.

## From weights back to homology

Testing all weights includes individual edge indicators, giving entrywise equality in the first case of the preceding sentence. In the closed case the new kernel contains the old one, and the reverse increment gives the opposite inclusion. For a submodule $L$ of a finite free $R$-module, the annihilator of its annihilator under the coordinate pairing is $L$. This follows by putting a matrix of generators in Smith form, changing the dual coordinates inversely. In one coordinate the annihilator of $aR$ for $a\mid r$ is $(r/a)R$. Thus the two row spans agree even for composite $r$. This gives a common quotient on the fixed cycle module and after any common tree contraction.

This is an author argument pending review of the signed transport. The proof avoids inferring an isomorphism of finite modules solely from equal cardinalities. It also explains why the extra factor of two for individual entries can disappear after imposing the old relations.
