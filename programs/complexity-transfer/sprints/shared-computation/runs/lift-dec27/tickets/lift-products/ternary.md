# An equivalent total game with one charge

A **ternary cell** gives Alice and Bob one nonempty subset each of $`\{0,1\}`$. The cell passes if their intersection is a singleton, and then its value is the common bit. In the row order $`\{0\},\{0,1\},\{1\}`$ and the reverse column order, write both letters as numbers $0,1,2$. Failure is exactly equality, and on unequal letters the value is the indicator that Alice's number is larger. The six passing pairs form a cycle. Equivalently each party supplies a bit or a wildcard, written $`*`$. At least one actual bit must be present and all present bits must agree.

On a graph $G$ of maximum degree $D$ with an odd charge $c$, put one such cell on each edge. Legal answers are a failed cell, or a vertex with all its incident cells passing and their values of the wrong parity. This is **total**. The input includes pairs with any number of failed cells. We use the full-root rectangle DAG convention of [positive.md](positive.md).

## Two comparisons with no exponent loss

Write $S(G,c)$ for this ternary size and $P(G,c)$ for one-bit product size, with only a vertex required in the latter. Swapping bits on both sides of a ternary cell leaves failure unchanged and complements the value on passing pairs. Therefore $S(G,c)$ is unchanged by adding any even boundary to $c$, in particular by moving to **any single charge** on a connected graph. Use separate local substitutions on each rectangle, keeping its label. Root, child covers and terminal validity are unchanged. This is exact for every physical node and does not require disjoint children.

First, for the same graph,

```math
S(G,c)\le 2^{4D+1}P(G,c).
```

Give the product instance the two membership bits for the letter one at each edge. At a product sink inspect the original ternary letters at that star, at most $4D$ bits. Report a failed cell there if found, otherwise the same vertex. A fixed-order binary inspection tree has fewer than $`2^{4D+1}`$ vertices and is attached once per physical sink.

Second, let $H$ subdivide each edge of $G$ once, with charge $c'$ equal to one at all insertions and arbitrary on old vertices subject to odd total. Order the ends of every old edge. At the first link read the product of the membership bits for one, at the second the product for zero. The check at the insertion passes exactly when the cell passes. At the second end a passing value is complemented. Set $c$ on $G$ equal to the old charges plus the parities of the counts of second ends. Its total is odd. Then

```math
S(G,c)\le 2^{4D+1}P(H,c'),\qquad
P(H,c')\le 2^{4D+1}S(G,c).
```

For the first inequality pull the product graph back as above. At an inserted sink report that failed cell, and at an old vertex inspect the original star as in the first comparison. For the other direction interpret the two product letters on each side as the mask of a subset. Normalize any empty mask locally to a fixed nonempty mask. At a ternary sink inspect the original masks on that cell or star. A normalized failure either came from an original empty mask, which makes both products zero, or was already a failure. A normalized vertex answer either touches an originally empty mask, or it gives a genuine old defect. This costs at most the same inspection bound. No global promise was used.

Consequently, subject to the same bounded-degree and expansion quantifiers, a lower bound $`\log_2 s=\Omega(N/\log N)`$ on **every** simple expander family at **all** odd charges for AND is equivalent to this bound for the ternary game at **one** singleton charge per connected host. The subdivision is still an expander by [the cut estimate](obstruction.md), and has linearly comparable order. For the forward implication use the subdivision comparison. For the reverse use the same-graph inequality. This isolates the missing case after the fixed-label barrier. It does not prove the universal bound.

## A useful sufficient source

For a positive integer $M$, replace each logical edge by $M$ distinct parallel ternary cells and take their XOR as the logical bit whenever all pass. For a relation $R$ on logical bits, outputs are any failed cell or a valid $R$-answer when all cells pass. In the latter requirement allow **any** ordinary output if some cell fails. This weaker version permits the local vertex answers above. A lower bound for it also holds for the stricter vertex game. In fact the proof below uses just the full child covers and common terminal answer on the set of all-passing pairs. It still requires a full root and full covers on the Cartesian input. Shrinking the domain of the cover requirement to the passing pairs is a separate change.

For Tseitin on a cubic expander take the physical host obtained by subdividing each parallel edge once. This graph is simple, has maximum degree $3M$ and size $N=t+3tM/2$ for $t$ logical vertices. It is an expander for fixed $M$, since the cut proof in [obstruction.md](obstruction.md) also counts parallel edges separately. At **arbitrary** prescribed odd charge on this host, give the first link the membership product for one and give the second link that same product if the inserted charge is zero, the product for zero otherwise. On all-passing inputs the inserted checks pass, and at old vertices we see the logical bits with known incident flips. The effective charge has odd sum. A fixed relabelling of nonempty all-passing sink images suffices, costing **zero** new physical nodes. In the weaker version label even an inserted sink by an arbitrary old vertex, since no all-passing pair reaches it.

The [bundle lifting argument](bundle.md) thus gives a candidate exponential bound for one-bit product on this family for all odd charges. In particular it covers the hostile charge-one insertions, where [the fixed-label obstruction](obstruction.md) excludes direct reduction from the hard full Index source. There is no contradiction. For the ternary source a terminal need only be valid on passing inputs and there is no all-correct column for a cell in the full product.

More generally a subdivision of the parallel-edge graph inside a connected host suffices. Copy the membership product or its complement **on passing pairs** by choosing membership of one or zero on each physical wire. Put zero elsewhere. To place any odd charge, start from the effective target charge on the logical vertices, zero on auxiliary vertices, and route the even difference to the desired charge by paths. On used links change the membership choice at each prescribed toggle. On unused links set a constant. Pulled-back covers are full and all-passing defects agree. This suffices for general hosts that have the required subdivision. Ordinary expander minor universality alone does not supply such a subdivision at degree $3M$. A host of maximum degree three cannot contain these branch vertices if $`M\gt1`$.
