# What an old label has to preserve

**Candidate.** There are two distinct tests. In the first, retaining all the projected tables and both signs still loses a necessary distinction. In the second the restricted task is feasible, yet a grouped computation using almost all label bits pays the cubic exponent. Both use the [same prefix contract](relay.md) from [the image construction](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#data-and-two-guarantees).

## One prescribed erased bit

For each old map prescribe a linear sketch of its $q$ label bits of rank at most $q-1$. For example delete a specified position, allowing different positions per map. Keep all the old names, lists, projected label bins, presences and both signs of each physical coordinate per bin. Projection means OR of the flags in the same bin. Give the block all these tables at the **true** entrance pair, the pair itself, the trial wiring, block and suffix permissions. Then for some admissible trial and matrix, even an unrestricted Boolean function of this information cannot supply the true exit table. Even one unlabelled coordinate sign can fail. This quantifies over prescribed sketches **before** testing trial maps. It does not rule out selecting a sketch after inspecting the maps or carrying information around the tables.

Let $`b=\lfloor n^\delta\rfloor`$ for fixed $`0\lt \delta\lt 1`$. As in [the embedding](relay.md#size-and-embedding), use $K=M-g-2-b$ top units, then $g$ bottom zeros. In bottom coordinates denote a unit by its name. Use one of the two permissions $X$ and $`X+Z_1`$, then the common column $`Z_1+Z_2`$. The first choice is indexed by $`\epsilon=0`$, the second by $`\epsilon=1`$. The entrance is here. The common block consists of

```math
                    F,\quad Z_1+R,\quad D_1,\ldots,D_{b-2}.
```

Take mark $X+R$ and no other active permissions. The bottom vectors selected besides the zeros are independent. Both weights are $M$, both nullities $g$. The bottom uses $b+3$ rows in $m-K=b+2+3g$. The number of ordinary positions after the units before disabled fillers is $g+3+b$. Thus the same three embedding estimates apply, with independent top bits chosen once for all ordinary non-unit columns and the mark. In particular both masks satisfy the assigned global and local hypotheses. The mark is attainable precisely at $`\epsilon=1`$. To obtain $X,R$ both indicated coefficients must be one, and the remaining two coordinates can sum to zero exactly when their parity vanishes.

**Trial.** Read the top, then $`X,F,Z_1+Z_2,D_1,\ldots,D_{b-2}`$ by $C$, where now the sum denotes a parity row. Follow this by a zero row called $`\Lambda`$ and zero padding. Projected rank loses at most one from the smaller dimension. Indeed after the common old column the first $`\rho-1`$ rows are covered, and before it there is no deficit. At the entrance the last row at true rank is $F$. After the first step it is the parity, after the second it is the first filler or $`\Lambda`$, then it advances in order. Use three lists.

1. Use one auxiliary bit only in row $F$.
2. Use one only in the parity row.
3. Use one on **all** the filler rows and $`\Lambda`$ together.

Pad by copies. The first list is necessary at entrance and the third at exit. At the step with parity last, that row differs from a linear combination of earlier rows by precisely the new auxiliary bit of list two. Once the first two columns of the block are included, any covered filler pivots can cancel earlier entries of the third list. These lists give the coverage event at every prefix.

Before a final invertible recoding take each label to consist of $z$, the bit $`Z_1`$ and $g$ periodic sums of the coordinates

```math
                 \text{top},\quad X,F,R,D_1,\ldots,D_{b-2}
```

in that order, padding by zeros. The sums group positions by residue modulo $g$. This fits $q$. Every such map is good. In a homogeneous difference with label zero, first $z=0$. Write $l$ for the number of available coordinates from the displayed sequence. Through the prefix these are consecutive, $`\rho\ge l`$, and all other positions in that sequence are zero. Killing the first $v$ observed rows kills at least the first $`\min(v,l)`$ displayed coordinates. At the parity row this uses $`Z_1+Z_2=\epsilon X+R`$ for vectors in the span. Thus at $`v\ge\rho-g+1`$ at most $g-1$ trailing coordinates remain. They have different residues and must all vanish. Finally $`Z_1=0`$ in the label forces $`Z_2=0`$ as well. For each sketch independently choose an invertible recoding sending the label direction for $`Z_1`$ into its nonzero kernel. Such a recoding extends a map on one nonzero vector to a basis. Injectivity before sketching is unchanged.

**Collision.** At entrance, for every name, list and feasible $z$, the top and $X$ are fixed independently of $`\epsilon`$. The row $F$ only restricts feasibility of $z$. The two remaining bits have the possible pairs

```math
             (Z_1,Z_2)=(t,t+\epsilon X), \qquad t=0,1 .
```

Their projected signatures are identical even if **all maps' sketches of the same image** are retained jointly. Each coordinate attains both signs. The other coordinates are fixed and agree. This proves identical projected tables on the two inputs, for every old name including unit names beyond the current rank. No activation, count or rank distinction is available in the given data.

At the exit, at name $X$ and the third list, the first two observed bottom rows force $X=1,F=0$. The parity row forces $`R=\epsilon`$, regardless of auxiliary values. Both fibers are nonempty. So the one flag of $R$ after OR over every label has to differ. This is also a collision for a suffix decision restricted to this interface. The common raw mark, block and suffix do not help. A raw selector from before the entrance or even the old parity of the two coordinates at this name would separate these examples.

[erasure.py](erasure.py) checks the equality and the new discrepancy by enumerating these two constant-dimensional alternatives, including the final-list condition. Over nine small block lengths the check gives 270 equal projected tables, 27 different full tables and 18 forced exit signs. [Erasure.lean](Erasure.lean) proves the collision and forced exit after the displayed two-coordinate reduction, plus the spacing fact used below. The growing filler and top sequences, all choices of linear sketch, and the matrix estimates use the argument above.
## A price even with almost all bits retained

Here the receiver only needs the output bits specified by [the product tests](product.md#contract-tested). Keep the old **primary names** at $`z=\tau=0`$, including those names' full physical-coordinate signs and presence, at **all but $k+2$ bits** of the labels. The bit positions kept in each map are designated as part of the trial. Even grant joint projected signatures across maps. Keep all the previously granted single-factor pattern observations on distinct color pairs with the same signatures. Raw choices, the other names and omitted bits are outside this interface. Giving it these many bits need not save any fixed power, even though the two-test task still has the school product upper bound.

Use the [relay](relay.md#realizing-the-two-factors) with the following spacing changes. For the new construction take

```math
 b=\lfloor n^\delta/g\rfloor,\quad B=b+2,\quad
 r=\lfloor P/(1000kg)\rfloor,\quad s=\lfloor P/(1000k)\rfloor .
```

In the block keep the first $F$. Replace **each** of the $B$ steps after it by $g$ consecutive steps, the real one followed by $g-1$ new unit directions, observed immediately in that same order. Likewise stretch each $Z$ step of the suffix by $g$, with fresh observed filler units. Keep the original gap from $`\Lambda`$ through the buffer. Now the block length is $`1+gB=\Theta(n^\delta)`$, the suffix length is $`a_*=1+g+gr`$, the number of copies is $`\lfloor P/(1+gB)\rfloor`$, and $`K=M-g-(p+gB+2+a_*)`$. Thus $`m-K=p+gB+2+a_*+3g`$. All the earlier room estimates persist since $gB=o(P)$ and $`gr\le P/(1000k)`$. Apply the same top embedding. The consecutive pivot argument is unchanged. Extend each list interval on the $A$ or $Z$ segment using the expanded order, with unit or periodic rows as specified there. In particular the early boundary list ends on the first $k$ **expanded** rows following $F$. A periodic list on the expanded $A$ segment still has no pivot tail before the real $Z$ segment. Entrance and exit still have disjoint covering lists. The added unit coefficients at the designated readout are zero.

For the special map keep $`z,\tau,\eta`$ and pad with zeros. In each other map use

* $`z,\tau,\eta`$,
* one parity of all real $A$ coordinates and one parity of all real $Z$ coordinates,
* $q-d-1-k-2$ random linear rows on the remaining ordinary coordinates, ignoring $`\eta,\tau`$ and all real $A,Z$.

Hide the $k$ tag bits and the two parities, using two padding bits in the special map. At every old primary name in the specified slice the entire visible label is now fixed across all alternatives on all tests, since the other coordinates are fixed by the primary name and the observed old rows. In particular every visible signature across maps and lists is the same on the low and high tests of that name.

We check that these maps can still be good in the required majority. Take the [normalized difference spans](relay.md#simultaneous-trial-conditions) from the unspaced proof. They use at most $g-1$ consecutive pivot slots and the same bound $`O(n^3 4^g)`$ on the number of possible spans, since the inserted columns are fixed. The two parities and the coordinates seen by the random rows together are injective on each normalized span. Indeed after setting the ordinary coordinates outside the real $A,Z$ to zero, no earlier pivot can contribute. This follows in observed order through the old primary, relay and chain rows and then at $F$, with all inserted units separate. At most one real $A$ or $Z$ pivot occurs in the trailing slots, by the spacing and the buffer. If it is a reduced $A$ column, the $A$ parity detects it even in the presence of its $Z$ tail. If it is a $Z$ unit, the $Z$ parity detects it. Therefore every nonzero vector left after the two parity tests has a nonzero input to the random rows. The random-row count is $`g+f+3-k\ge g+6`$. The same per-map bound $`2^{-7}`$ and majority union bound apply. This choice gives admissible trials for every required growing $g$.

At the visible old signatures the individual $X,Y$ signs are exactly the original tests. Every remaining physical bit is fixed or is a switch tag. For a tag, use just sign zero in the interpolation. The lower tests have only that sign and every upper test includes the all-ON submask, so this is valid. The pattern observations still concern the two factor arrays one factor at a time. Hence the [same Boolean interpolation](product.md#interpolation-at-the-gate-inputs) applies with no extra gates. Conversely the school Boolean product uses just the one flags and realizes all the required bits on the two kinds of tests. This control concerns the two-test specification alone.

For disjoint grouped modules the AND count on this one matrix and trial is at least

```math
       \left\lfloor\frac{P}{1+gB}\right\rfloor rsb
                     =\Omega\!\left(\frac{n^3}{k^2 g^2}\right)
                     =n^{3-o(1)}
                     \quad\text{as a lower bound}.
```

The [independent-input version](product.md#sharing-across-blocks-and-its-limit) permits arbitrary cross-job sharing at the same price. For individual signs take $c=e=1$, so only **six** bits per label need be withheld in this example, uniformly through full logarithmic width. For growing color groups use $k=4ce$ as before. This addresses a worst-case guarantee for the designated observations. The bits kept have special structure, and a circuit allowed to choose which bits to keep could use precisely the ones we dropped.
