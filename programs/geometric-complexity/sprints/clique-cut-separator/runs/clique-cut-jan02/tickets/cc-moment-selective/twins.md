# The full signed grid with every incident multiset fixed

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate transfer.** Repeatedly reorganizing labels using all values incident to each label might improve the [row selection rule](selection.md) at `68824fa2d9ff018ec5c13d29ae8bfbf7fbef89f0`. The following restriction still contains the entire [separator question](../../../../MODEL.md#the-registered-test), even after arbitrarily many rounds of such reorganization. It combines the two-copy idea below with the supervisor's [matching](../../reports/2027-01-02-matching.md) at `04b9610cfb05ceb03bec7b2130abf69ba5695325` and [proper marginal](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc` results.

## Statement

Write $r$ for the old mask size, $`d=\binom{3r}2`$, $`w=dJ`$ for the old unsigned width and $`N=2dw`$. Take any $`s\ge1`$ independent old inputs, including all cancellation encodings. For all sufficiently large $r$ there is an explicit affine substitution of bits on the registered larger grid with

```math
        H=22N+2(3r+2)+2,\qquad R=2sH,\qquad k'=3R.
```

Every output bit is a constant, an input bit or its complement. The following properties hold together.

1. The image is genuine exactly when all the old inputs are genuine. It is forbidden exactly when some old input is forbidden. Thus if no input is forbidden and any is free, the image is free. The signs that prove exclusion are exact.
2. The images have strictly positive pairs, fixed mass and fixed singleton readings. They are within $`2^{-w}`$ in maximum normalized entry distance of one center. All have an exchangeable extension of the pair law to $`R-1`$ distinct positions with an inverse-polynomial uniform component, even when forbidden.
3. The changing edges lie on vertex-disjoint four-cycles. Every label has the **same multiset of incident encoded values on every input**, even separately into each of a fixed partition's cells of size one or two. Start with a distinct color for each cell and update each vertex by arbitrary common functions of its color and the multiset of incident (value, neighbor color) pairs. All rounds give identical observations across inputs. This includes full edge strings and arbitrary common postprocessing of the observations.
4. There are $s$ specified disjoint parts. Even giving the full named rows of every vertex in any $`s-1`$ parts, and making their colors individual, leaves the entire input in the other part invisible to these observations. The choice of parts can be adaptive from the observations so far. Consequently a transcript on the all-zero instance with fewer than $s$ individualized labels retains a full copy of the old grid.

The restriction in 3–4 concerns what a selector observes. An arbitrary lift has access to the edge locations. In fact for $`s=1`$, if $`q_R`$ is the unrestricted price serving just this image and $`p_r,p_R`$ are the registered prices, then $`p_r\le q_R\le p_R`$. The same holds if the restriction also serves all alternative encodings of every decoded image. No histogram assertion is needed on those extra encodings.

## Pairs of banks and their common tight words

Use $`2s`$ groups called banks, paired by input. Each has $H$ labels. One label in each bank has a corresponding twin at the same position in the paired bank, giving the cells of size two. The $`f=2R`$ other labels are common fillers, each in a singleton cell.

The word choices in an active bank are marker labels fixed at one and literal labels for $`3r+2`$ variables, the data bits $x$ and two controls $`u,v`$. Reserve two markers and one literal of each sign for each variable. The other $`22N`$ labels are additional markers or copies of literals, assigned below. The paired banks have identical roles at corresponding positions. On a **designated word**, just one bank is active, every other bank and all fillers are off. The data and control bits in the active bank are free.

In each bank allow the following tight patterns.

* One marker, two markers, or a marker and any literal.
* Any two opposite literals on an axis, alone or together with one marker or any third distinct literal.

Each pattern hits once or twice whenever its bank is active. Choose the first reserve marker as default. Take every tuple of tight patterns that differs from the defaults in at most two banks. Complete each tuple uniformly with distinct fillers to size $R$. This is possible since there are at most $`2s+4`$ nonfillers in a tuple. For now give each tuple total weight one.

Every pair occurs. Any two labels within one bank fit a tight pattern, and labels of two different banks can be covered by making those two choices. Fillers are plentiful. The only words of zero loss are the designated ones. Indeed three selected fillers could be included in a completion of the defaults. With at most two selected fillers each tuple can avoid them. Thus one or two default markers are on. If two, each of their banks must have a missing marker, since otherwise one can add a second hit in that bank. Changing both defaults to missing markers then gives zero hits, impossible. With one default on, every marker in its bank is on by substitution of a single marker. Two of those markers together with any one changed pattern elsewhere force that other bank off, since every label belongs to some pattern. They also force the fillers off by varying completions. In the active bank each opposite pair, tested with and without a marker, must sum to one. This forces every copy to have its indicated value.

## Encoding by exchanges

Use the unnormalized loss of the larger array. On a designated word for input $Y$, we want the change to be $`2P_Y`$, where

```math
 P_Y=\sum_{i\lt j}Y_{ij}P_{ij},\qquad
 P_{ij}=2(1-u-v+uv)+r(u+v-1)(x_i+x_j)+r(r-1)x_ix_j .                \qquad (1)
```

For each old input bit, expand the corresponding $`P_{ij}`$ into eleven terms $`\gamma ab`$, with $`a,b`$ each a variable or the constant one. Use two fresh positions per term, carrying the corresponding positive literals or markers in the two banks of this input. These are the $`22N`$ positions. A term gives a square of four physical edges between its first pair of twins and its second pair. Different squares have no common vertices.

The initial center is invariant under exchanging the two banks of any input. Its values on the four edges thus have form $`\left(\begin{smallmatrix}c&e\\e&c\end{smallmatrix}\right)`$. Make them all equal. For the smaller orientation, take a tuple of tight patterns covering the endpoints of one of its edges and containing **no other special position**. Use only reserve labels for additions, and use defaults in the untouched banks. Any pair of special labels within a bank can be completed this way, using an opposite reserve literal if needed. Add $`|c-e|`$ copies and the same number of copies with these banks exchanged. No other square changes. These are whole tuple weights, integral since both entries count nonfiller incidences. The added tuples preserve symmetry under every bank exchange. They were already in the original list.

Call the resulting sum of uniformly completed pair arrays $C$ and its total mass $T$. Both the initial number of tuples and $T$ are polynomial in $R$. Scale by

```math
                 A=f(f-1)\,2^{3w+R^3}.
```

This clears the denominators even for pairs of fillers. In the square for a bit $`\beta`$ at place $l$ (units at zero), put

```math
      z=\epsilon\,2^l\gamma(2\beta-1),\qquad
      \begin{pmatrix} z & -z\\ -z & z\end{pmatrix},
       \qquad
       \epsilon=\begin{cases}1&\text{first field},\\-1&\text{second field}.\end{cases}
```

Write $`\Delta`$ for all these changes, output $`AC+\Delta`$. Each row change sums to zero. On an active bank of this input the contribution is $`zab`$, since just one of the two diagonal edges can contribute. On any other input's banks it vanishes. Combining the fields gives exactly (1) with the factor two. The factor is common to **all** terms.

## Signs, encodings and observing the rows

Every positive center entry and every positive center cut loss is at least $`2^{-f}`$, since a witnessing completed mask has at least this weight. The sum of absolute perturbations is at most $`44sN r^2 2^w`$. Thus all entries stay positive, all nondesignated losses stay positive, and $`\|\Delta/(AT)\|_\infty\lt 2^{-w}`$ for large $r$. At $`u+v=1`$, taking two data bits exposes a negative entry by (1). For nonnegative arrays, $`u+v=2`$ only adds nonnegative terms and $`u=v=0`$ gives $`r(r-1)`$ times the old unnormalized cut loss in $`P_Y`$. This proves the forbidden equivalence, even when some old masses vanish. With $u$ and $`1-v`$ the two original word controls, (1) preserves the common winner, all ties and strict losses on the mapped words up to a positive common scale for each nonzero genuine row. At decoded zero every designated loss from that input is zero.

Use the output integer in the first field and zero in the second. The new width is $`\Theta(R^7)`$ by the [registered formula](../../../../MODEL.md#the-registered-test), and $`3w+R^3+O(\log R)`$ bits suffice. Each changing entry has two possible integer values depending on one bit, so each output bit is a constant, a copy or a complement. Both values differ, so each old bit occurs. The affine substitution inside a lift costs only equations, and the output cube forces the old cube. Fixing all but one input at zero proves the price comparison. Computing $C$ needs polynomially many tuples, using the number of remaining positions divided by $f$ for one filler and the corresponding falling-factorial ratio for two. The integers used in the output, binomial widths by integer comparisons, bit addresses and all substitution equations take polynomial work in $`s,N`$. There is no expansion over all fillings.

For any twin cell the two rows have equal multisets into every cell at baseline, by bank exchange. Between twins of different input parts all four entries are identical since either pair of banks may be exchanged alone. The same symmetry holds for any fixed filler against a twin cell. On a changing square, every row has one of each of the two possible entries into the opposite cell, in either orientation. These statements concern actual bit strings with positions inside a cell forgotten. The two members stay indistinguishable at each round by induction. Even naming all vertices in other parts leaves every edge from them to the hidden part unchanged and constant into each hidden twin cell. Arbitrary updates and adaptive choices based on the resulting transcript preserve the argument. On the all-zero transcript, hold all touched parts at zero and change an untouched one. This retains every possible input there, including a forbidden one. Individualizing based on an outside reading of the ordered edge list does not meet the observation hypothesis.

## The span needed for genuine inputs

Use coordinates consisting of mass, nonfiller singletons and nonfiller pairs. Write $`v_U`$ for these coordinates of a nonfiller subset $U$ of size at most $R$, completed uniformly by fillers. Filler symmetry determines the other coordinates uniquely from the fixed size by incident sums and total mass. In particular the change $`\Delta`$ has coordinates $`(0,0,\Delta)`$ in this description.

Consider the linear map taking moments to the list of loss polynomials on all designated words, one polynomial per bank. On $`v_U`$ each polynomial is $g$ of the hit in that bank, $`g(j)=(j-1)(j-2)/2`$. **The tuples in the original list span the kernel.** Here is a proof accounting for interactions between banks.

A linear functional annihilating the list is a quadratic in nonfiller indicators vanishing on all listed tuples. For any one label there are two tight patterns in its bank differing just by that label. For a marker use another marker as the common pattern. For a literal use any marker. Taking mixed differences in any two banks, with the rest at default, kills every cross coefficient. Thus the functional is a sum of single-bank quadratics. By subtracting the value at default in each bank, these can be taken to vanish separately on all tight patterns.

In one bank put $a$ equal to the value at the empty set and use brackets for values on small sets. Every single marker and every pair involving a marker has value zero. For opposite literals $`i,j`$ the pair value vanishes. The zero third difference with an added marker gives $`[i]+[j]=a`$. With another literal $l$ it gives $`[i,l]+[j,l]=[l]`$. Thus singleton values of like copies agree, a like-copy pair equals that singleton, and on distinct axes only one pair value is needed for each pair of axes. This leaves at most $`1+m+\binom m2`$ parameters for $`m=3r+2`$ variables. Conversely the loss map has at least that rank **per bank independently**. Keep all other patterns at default. Empty, one negative literal and two negative literals on distinct axes in this bank yield respectively one, the variable and a pair monomial, with zero in every other bank. The dimension count proves the kernel assertion.

For all old inputs genuine, represent each by nonnegative old clique weights. For an atom in one input use the positive literals of its clique and both controls in **both** corresponding banks and defaults elsewhere, all uniformly completed. Its size before filling is $`2(r+2)+2s-2\le R`$. Multiply the weight by $`2r(r-1)`$. Expanding $g$ gives exactly its contribution to twice (1) on either bank, with zero elsewhere. Sum over the atoms and inputs to get $`G_0`$. The difference between the change and $`G_0`$ belongs to the kernel. Each entry of that difference in moment coordinates has magnitude $`2^{w+O(\log R)}`$ by the mass formula. Select a basis from the original tuples and an invertible row minor. Since the columns are binary, Cramer's rule gives absolute coefficients at most

```math
               (1+R+\tbinom R2)!\,2^{w+O(\log R)}\lt A .
```

Thus $`AC`$ absorbs all negative coefficients while leaving the genuine component $`G_0`$. This proves genuineness, even for arbitrary mixtures with no supplied law. The representation is only an existence proof. The substitution itself uses no atoms of an old input.

## Why free cases stay free

Suppose an image is genuine. Restrict its nonnegative mask sum to the designated words of just one bank. Each atom reads
$`g(a+e_1u+e_2v+\sum_i d_i x_i)`$ with integer coefficients. At empty data and every nonempty control choice (1) vanishes. It also vanishes at singleton data with $`u+v=1`$. Thus every positive-weight atom hits once or twice at those points.

As in the [matching rigidity argument](../../reports/2027-01-02-matching.md#independent-physical-edges), comparison gives $`|e_1|,|e_2|,|d_i|\le1`$ and $`0\le a\le3`$. If $`a=0`$ or $3$, both control slopes are respectively $1$ or $`-1`$ and all nonzero data slopes have the same sign as the controls. Call these atoms active. At $`a=3`$ each negative slope needs a distinct literal already on at the origin, so there is at most one nonzero data slope. For $`a=1,2`$ both control slopes vanish or exactly one is nonzero. In the latter case the two one-control readings differ, forcing all data slopes zero. In the former case the nonzero data slopes have one sign.

Let $b$ indicate activity and $j$ count nonzero data slopes. For one atom the constant, sum of the $`ux_i`$ coefficients, and sum of data-pair coefficients are $`b,bj,\binom j2`$. By (1) their weighted totals are $`M,rM,\binom r2 M`$ with $`M=4\sum_{i\lt j}Y_{ij}`$. Hence the weighted sum of
$`b(j-r)^2+(1-b)j(j-1)`$ vanishes. Each term is nonnegative. Active atoms have exactly $r$ data slopes and inactive ones have at most one. The data-pair coefficients of the active atoms thus give clique indicators summing with their weights to $`2r(r-1)Y`$. This proves genuineness of every old array separately. Together with the sign calculation it preserves the free gap in both directions.

## One law on all shorter prefixes

Normalize by $`AT`$. Delete one uniformly chosen position from the center law on $R$ labels. For each original nonfiller tuple the same tuple and every single-label deletion occur after this step with probability at least $`1/(RT)`$ per resulting pattern. For the unchanged tuple one can delete a filler. Completions by fillers remain uniform. We claim that **every unit moment coordinate** in the nonfiller system is a linear combination of these shorter pattern vectors with sum of absolute coefficients at most $`10R^2`$. Here the size used for filling is $`R-1`$.

* For a cross pair use the four mixed differences from the kernel proof. This gives that coordinate alone.
* Within one bank take any subset of size at most two and leave all others at default. This is available after deletion. The empty set comes from deleting the sole marker in that bank. A single literal comes from removing a marker. A pair of literals that is not already tight can be completed by an opposite of the first and the added label deleted. Taking the four differences on the two labels gives the pure within-bank pair coordinate.
* For a singleton in one bank subtract its empty pattern with the others fixed at default. This creates cross terms with **all** other default markers. Subtract those cross coordinates individually. This costs at most $`2+4(2s-1)`$ in total.
* Take the default tuple and subtract all its singleton and pair coordinates using the preceding representations. This leaves the pure mass coordinate. With $`2s`$ default labels the cost is at most $`1+2s(2+4(2s-1))+4\binom{2s}2\le10R^2`$.

The target inclusion moments on $`R-1`$ positions are the image singletons times $`(R-1)/R`$ and pairs times $`(R-2)/R`$. This is precisely the pair law on two specified ordered slots after uniform ordering. Add

```math
                  \eta=\frac{1}{1000R^5 T}
```

times the uniform law on all $`(R-1)`$-sets to the deletion law. To restore total mass and reach the target nonfiller moments, each residual coordinate has magnitude at most $`2\eta`$. Indeed the normalized changes are exponentially smaller than $`\eta`$ by the formula for $A$ and the polynomial bound on $T$. There are $`1+R+\binom R2\le R^2`$ coordinates. The total absolute adjustment is at most $`20R^4\eta\lt1/(RT)`$. All subtractions therefore fit in the deletion law and the uniform part is left intact. Uniform filler symmetry and the fixed size give the remaining moments. This affine choice on the image gives a consistent exchangeable law at every shorter length by restriction. The list and rational coefficients outside the uniform component have polynomial size and bit cost. They certify proper marginals only.

## Evidence and scope

[Twins.lean](Twins.lean) checks the two active cases of a block, cancellation across unsigned fields, the mixed difference, the weighted rigidity step and the two-element multiset identity. Use [the replay command](histogram.md#verification-and-sources) with `Twins.lean`. Its five reports use only `propext`, `Classical.choice` and `Quot.sound` or a subset. The span, actual atom classification, filling, proper extensions and global transfer above are hand arguments.

Run `python3 -B twins.py` here. The [finite check](twins.py) gives ranks 391 and 407 modulo two for 5,163 patterns on four small banks and their deletion support. It finds eight designated solutions among 16,384 nonfiller assignments in a two-bank test. It checks four equalizations, 32 observations with a named part, and 3,072 integer readings of the bit exchanges. These are controls at small sizes.

For the general observation principle compare [Arvind, Köbler, Rattan and Verbitsky, v3, section 1](https://arxiv.org/pdf/1502.01255v3#page=1) and [Grohe and coauthors, v2, section 1](https://arxiv.org/pdf/1307.5697v2#page=3). Here the edge **values** are included in the multiset. The application is a simultaneous signed-grid transfer with the inverse implication, a uniform shorter law and many independently hidden copies. The [matching result](../../reports/2027-01-02-matching.md) already has bit copies and disjoint changing edges. A matching cannot support any nonzero change with fixed singleton frequencies, since each changed vertex would have exactly one changed incident edge. Four-cycles permit this while fixing the full incident multisets. The [proper slice](../../reports/2027-01-02-proper.md) already gives the proper marginal phenomenon with much smaller enlargement. The shared search for equitable partitions and color refinement reported a stale historical shard. I checked the two preprint introductions and limited reference and citation listings for the preprints and [first](https://doi.org/10.1007/s00037-016-0147-6) and [second](https://doi.org/10.1007/978-3-662-44777-2_42) publication identifiers in the [same snapshot](histogram.md#verification-and-sources). S2AG reference lists were empty. I did not reconcile all editions. Priority and independent review remain open.
