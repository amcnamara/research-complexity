# The binary restrictions can all survive the first test

**DESCENT · [Faces](../../../../../../OBLIGATIONS.md) · Author control.** On the [binary arrays](binary.md) at `3146f021e9bf2c1244c48dad8dbe1745f98e5361` the following three statements hold for **one** body of lift size $`O(k^2)`$, with $`r\ge6`$ and $`m=t=r-2`$. Use the [direct mixture family](../../../../MODEL.md) with its known zero winner throughout.

1. A joint width of $`O(k^3)`$ suffices for all real mixtures on each array's list of $m$ masks, over all $`2^{mt}`$ arrays, including every boundary and losing column.
2. At every such anchor its negative face contains in its directions the **whole** required reading space for each block there. At each generic refinement to the masks tight on a block, equality holds with zero dimension deficit. This survives any further restriction keeping that block's base, fixing some free items at their base values and keeping the spare bit free. No fresh body or larger list of lift inequalities is needed for any of these choices.
3. At the all-zero array choose the all-off block. One further refinement using complementary pairs, which loses the base, gives a common winning vertex for an exact subset table on $`d=\lfloor m/2\rfloor`$ bits. Thus the same body on all mixtures requires joint width at least $`(3/2)^d`$.

Only the **directions** are asserted in the second claim. The first dictionary need not work on the additional prices. Treating all those first direction requirements as a contradiction to a polynomial lift would fail, even if we also demand a polynomial joint dictionary on all initial simplices.

## One sum of intervals

Write $`E_u`$ for inclusion in the mask, $`E_{uv}=E_uE_v`$ for distinct labels. A quadratic reading here means a function on masks extended linearly to the mixture. Use the singles, pairs and constant coordinates in the model to represent it by $`u_\lambda(q)`$ on some vector $q$. For each listed reading include one segment $`[0,q]`$, and sum the segments. This costs two inequalities per reading since the sum is the image of independent unit intervals. Use the entire list simultaneously. At a price each interval either uses a specified endpoint or is free, according as the reading has nonzero or zero sign. The span in reading space of the resulting face differences is exactly the span of the free readings.

Let $`X_j`$ be the items, $`A_i`$ the selectors, $Y$ the gap and $`w,\bar w`$ the spare labels. Use the mode giving $`g(h)=(h-1)(h-2)/2`$. For each $i$ and $`s\in\{0,1\}`$ start with only selector $i$ on, gap value $`1-s`$, every item at $s$, and spares at $`0,1`$, fillers off. Use variables $`z_j`$ flipping each item from this base and $`z_0`$ flipping the spares together. The base hit count and the changes in count are

```math
H=E_{A_i}+(1-s)E_Y+s\sum_j E_{X_j}+E_{\bar w},\qquad h_j=(1-2s) E_{X_j},\qquad h_0=E_w-E_{\bar w}.
```

List the following readings as intervals, reducing squares of inclusion bits,

```math
g(H),\qquad g(H+h_j)-g(H)\ (0\le j\le m),\qquad h_j h_l\ (0\le j\lt l\le m).                 \qquad (1)
```

These are the constant, first and mixed coefficients of the word loss on the Boolean $z$ cube. Crucially the mixed terms need be listed only once per $s$ since they omit $i$. Finally, for every item $j$ and every label $v$ list

```math
k E_{X_j}(2E_v-1).                                                   \qquad (2)
```

For $`v=X_j`$ this means $`kE_{X_j}`$. There are at most $`2t(m+2)+2\binom{m+1}{2}+mk`$ intervals.

### All initial simplices with real weights

On an array the mask $`B_j`$ contains only item $j$ among the items. Let $`\lambda_j`$ be its weight and $`a_{jv}`$ its membership bit at label $v$. Reading (2) is $`k\lambda_j(2a_{jv}-1)`$. At a vertex of $Q$, fix one preimage corner of the interval box. Such a preimage exists by exposing the vertex and taking a maximizing box corner. Call the choices for (2) $`b_{jv}\in\{0,1\}`$. Their total contribution to the actual deficit is

```math
k\sum_j\lambda_j\sum_v |a_{jv}-b_{jv}|.
```

This holds also for absent items. The other intervals pay their own deficits with two factors each, using the positive and negative parts of the row reading and the opposite endpoint indicators. No compatibility between different preimages is needed beyond using one fixed list across all rows.

For each item apply [the replacement identity (9)](profiles.md#4-a-single-dictionary-including-losing-vertices) with true and provisional lists $`a_j,b_j`$. Multiply its row by $`\lambda_j`$. The provisional word loss is a single column function. The single and pair brackets need two and four functions respectively, indexed by the true bits at just those positions. Each item therefore takes $`1+2k+4\binom k2`$ factors including the four modes. Summing gives the first assertion.

### Every block through its base

Take any array, selector $i$ and type $s$. Allow the free flips on its matching block or **any subset** of that block, as well as the spare flip. Keep the other items at $s$. Every $`B_j`$ is tight on the resulting cube as in [the hit calculation](binary.md#binary-arrays-and-the-two-restrictions). For any mask tight on the whole cube, the word loss polynomial vanishes there. Thus every coefficient in (1) retained on these variables vanishes separately at that mask, by evaluation at weight zero, one and two in the flip variables. This holds on the convex hull of all tight masks.

Consequently all those directions are free on the negative face. They span the word losses on the cube, hence the entire space $W$ vanishing on the tight masks by the [filler and pin identities](binary.md#actual-column-changes-in-the-two-cubes). At a generic positive average of all the tight masks, each free interval reading vanishes on them separately. Thus the image of the face directions is **exactly** $W$. This equality is achieved simultaneously by one list of intervals for all these cubes. Retaining $l$ item flips gives $`l+1`$ free bits including the spare, and $`\dim W=1+(l+1)(l+2)/2`$. To keep actual columns nested along a chain, take each average close enough to its predecessor to retain the strict endpoint choices already made. Every old supporting mask is still tight on the new words. The result is a face of the old face in the very same interval box and in its image.

### A further refinement splits all intervals

Use the all-zero array, selector one and $`s=0`$. Start with any positive mixture $`\lambda`$ of its $`B_j`$ and move by a sufficiently small positive fraction toward a generic positive average on every mask tight on the entire matching cube to obtain $`\mu`$. Keep the resulting face as above. The items are all free. Now fix $`w=0,\bar w=1`$ and use disjoint item pairs with values $`x_h,1-x_h`$ for $`1\le h\le d`$. Leave an unused item, if any, at zero. Keep the original selector and gap on. The earlier support remains tight. Pad the following masks only with the original fillers.

| Reading in the common list | A tight mask with nonzero reading |
|---|---|
| Base of either type and any selector | Two whole item pairs, giving $`g(0)`$ or $`g(4)`$ |
| Single item flip $j$ | Two whole pairs containing $j$ if paired. For a leftover $j$, use two whole pairs plus $j$. The base count is zero for type zero and at least four for type one. |
| Spare flip | The singleton $`\bar w`$, changing count one to zero |
| Mixed item flips $`j,l`$ | Include both and complete each used pair, with any leftover included. At least one and at most two pairs are used. |
| Spare and item $j$ | The singleton $`\bar w`$ together with $j$ and its mate if paired |
| Tagged term (2) | A whole pair containing $j$, or a whole pair plus unused $j$ |

Here $`d\ge2`$. Each mask has one or two hits at every new word. It uses at most five nonfillers, and all entries in the table are on actual masks of size $r$. No interval is identically zero on the new tight list. Choose a generic positive average $`\nu`$ of these witnesses so every interval reading is nonzero at $`\nu`$. Move from $`\mu`$ to $`(1-\eta)\mu+\eta\nu`$ with one sufficiently small $`\eta\gt0`$ preserving the nonzero signs at $`\mu`$. The previously free intervals now have strict signs too. The maximizing point is a single vertex $q$ in the previous face.

For every subset $J$ of the positive items of the pairs let $`A_J`$ be that set padded by fillers. Use the composed mixture

```math
(1-\epsilon)((1-\eta)\mu+\eta\nu)+\epsilon\delta_{A_J}.
```

One sufficiently small $`\epsilon\gt0`$ keeps all the strict signs throughout the new hull. At the same $q$ the negative losses are zero. On each selected word the target loss is precisely $`\epsilon g(|J\cap Z|)`$ where $Z$ is the support of the paired bits $`x_h`$. Only the final $`\epsilon`$ enters this scale because the padded tests are pure masks and the entire preceding average is tight. The [reviewed rectangle count](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md#what-the-positive-support-determines) gives the third assertion.

## Decision boundary

The [earlier successive restriction argument](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md) already treats a polynomial list of segment directions. Here the surviving spaces and the further failure are both explicit on the two-block family. [SWITCH](../om-switch/control.md) concerns a separate signed matching family. [DENSE's later sparse test](../om-dense/anchors.md) at `a5c3942d72adfdf450b195b9f7eb35d55a29e8e1` gives a shorter-support obstruction on two different bodies. The [grid control](private-labels.md) costs less joint width on polynomial denominators, using its own lift.

Thus the binary rank conditions at all the first restrictions and their base-preserving descendants are insufficient by themselves to force expensive lifts. The hard next test here uses the explicit list (1)–(2). No argument shows that a new negative lift must leave any comparable next test once it is free to use high invisible ranks and directions outside this list. That implication remains open.

## Replay

Run `python3 -B corner_checks.py` from this ticket directory. The [integer check](corner_checks.py) uses the all-zero array for $`r=6,7,8`$ with respectively 140, 205, 282 intervals. It includes one padding per tight pattern on the nonfillers. This suffices for the first test because every tagged interval already has a strict sign and all other readings ignore filler identities. The successive first averages leave 26, 37, 50 free intervals respectively (the list may contain dependencies). The next 6, 12, 10 masks leave none. Across 96 final entries the same preselected endpoint list in each size gives zero negative loss. These fixtures use integer weights with a sufficiently large ratio between consecutive terms. Each old nonzero sign persists, so the fixtures also test the required nesting. The last mask has numerator one in the common denominator.

The polynomial expansion, general span assertion and counting are hand arguments. [The binary fixtures](binary-checks.md) check the initial ties, and [the replacement fixtures](profile-checks.md) test the word identity. The [earlier comparisons](checks.md) describe the rank and rectangle literature. This control is a structural test of the binary conditions. Priority and independent review of the control remain open.
