# One cutoff per tree word, exact middle and tails

**Candidate.** Assume $`r\ge1.99Q`$ as in [the crossing construction](crossings.md), so the length condition holds infinitely often. Set $`N=r+Q`$, $`L=\lfloor .70Q\rfloor`$, $`R=\lfloor .40Q\rfloor`$. There is one table with the following properties.

1. On each actual tree word the table uses **one** graph threshold. Constants are allowed. It matches every graph edge pivotal count at every weight.
2. Simultaneously it matches every total and every named incidence on the active layers
```math
J\le H_+,\qquad L\le J\le N-R,\qquad J\ge N-H_- . \qquad (20)
```
Here $`H_+,H_-`$ are from [equation (10)](crossings.md). Thus it matches the zero-pins at remaining weight $J$ and one-pins at remaining weight $`J-1`$ there, when defined.
3. Even in the two gaps the **absolute** error in each pinned acceptance fraction is $`\exp(-\omega((\ln w)^2))`$, uniformly. The shared ordinary circuit costs $`O(n^8)`$ gates in the [same basis](price.md). The construction gives no tree order or positive size bound.

The suffix stays ignored. Convolve each pinned count with the binomial row for the free suffix to get full-length counts. Exact middle agreement in (20) is on **active** layers. It does not generally survive a convolution involving the gaps. The uniform error bound and full graph crossing equalities do survive. A pin in the suffix uses the unpinned estimates.

## 1. Make a preliminary table

Use the two [ordinary replacement votes](price.md#a-small-ordinary-replacement-for-every-seed) and call their AND $U$, OR $V$ and disagreement class $D$. On $D$ the desired fractional graph acceptance at edge count $s$ is $`p_s`$, the HC fraction at that count. This gives exactly K3's total and all incidences by [the pin identities](integers.md#the-exact-equations). In the dual coordinates use the complemented votes on complemented inputs, with $`1-p_{Q-s}`$ as the graph fraction at $s$ missing edges. Dualizing interchanges the two constant classes and preserves disagreement.

Give the words in $D$ actual thresholds of colors $`1,\ldots,Q`$, using proportions $`\pi_s=p_s-p_{s-1}`$. Do this separately at each tree weight, preserving the number and every tree incidence of each color up to additive polynomial error. We will also keep some pairs available for corrections.

**Rounding many colors.** On any eligible class of words, take the colors one by one. Request the proportion for this color divided by the sum of the remaining proportions, applied to the still uncolored set. Skip zero proportions. Use [prefix rounding](price.md#rounding-with-a-short-list-of-prefixes) with this scalar. In each coordinate the remaining error is multiplied by a number in $`[0,1]`$ and increased in magnitude by at most $`r+1`$. Thus all errors stay polynomial for polynomially many colors. Eligibility at the next step excludes the previous choices using their shared gate outputs. This reasoning also applies to pairs indexed by common free bits, since the fixed positions on each member use just the count statistic.

**One-column changes.** At a tree rank $h$ in either orientation, changing the graph cutoff from $s$ to $`s+1`$ deletes one winner at graph weight $s$ alone. The reverse adds one. To adjust incidences without changing the count, reserve pairs of words differing only by moving one tree bit from $i$ to $l$. Give the source cutoff $s$ and the destination $`s+1`$. Interchange the cutoffs to move one incidence from $i$ to $l$. We will have both single words of each type and directed pairs for every $`i\ne l`$.

Use disjoint cylinders, including disjointness between different columns of the same tree layer. A pair has the same free bits. Both members can be forced into $D$ by fixing opposite votes away from the two named positions. In either branch, starting at its root, fix the two inputs avoiding the positions if both positions are in one child. If they are in different inputs, force the third input and one of the affected inputs avoiding its single position. If an affected input is a seed, use the affected large child instead, fixing two inputs at its root. An unaffected vote takes a single path. The same method forces both votes to one or both to zero. This uses only $`O(j)`$ seed blocks. Use [separate tags](price.md#exact-large-adjustments-with-a-polynomial-number-of-comparisons) across all the polynomially many reservations. When $h$ and $`r-h`$ are linear in $Q$, every cylinder has $`\binom rh\exp(-o(Q))`$ words since only polylogarithmically many bits are prescribed.

In a paired cylinder in $D$ take the joint distribution of the two thresholds to be identical colors on the diagonal except for moving mass $`\min(\pi_s,\pi_{s+1})`$ from **each** of the two diagonal entries to the two off-diagonal entries, one share each. Both marginal distributions are unchanged. Round the joint colors as above. Use single-color rounding on the unpaired cylinders and the rest of $D$. Consequently each type of change at this column has at least
```math
\binom rh\exp(-o(Q))\min(\pi_s,\pi_{s+1})-\mathrm{poly}(n) \qquad (21)
```
available instances, with polynomial error in the initial totals and incidences. Use the dual distribution for dual columns. For a correction to the unweighted count and individual incidences of size at most $B$ satisfying the incidence sum, use at most $B$ single changes, then at most $`2rB`$ incidence transfers by pairing excesses with deficits. Any quota within a type can be selected by one hardwired binary comparison on the common free bits of eligible instances.

## 2. Where to reserve the changes

At each total $J$ in the middle of (20), count ones if $`J\le N/2`$ and zeros otherwise. Write $j'$ for the weight in this direction. Use four graph columns
```math
0,\ 1,\ a,\ a+1,\qquad
a=e\text{ for ones},\qquad a=\lfloor .20Q\rfloor\text{ for zeros}. \qquad (22)
```
At column $s$ the tree rank in this direction is $`h=j'-s`$. Call $`a,a+1`$ the interior columns and put $`B_s=\binom Qs`$. All logarithmic rates below are natural logs divided by $Q$.

For the interior columns, (21) **multiplied by** $`B_s`$ exceeds $`\exp(1.04Q)`$ eventually. To check this, for $t$ original graph ones between $e$ and $`.81Q`$ we have
```math
\binom Qt(p_t-p_{t-1})\ \ge\ (1-o(1))\frac et\binom{Q-e}{t-e}. \qquad (23)
```
Force one fixed clique, then sample the remaining edges uniformly. With probability $`1-o(1)`$ there is no other required clique. One changing $b$ vertices requires at least $`b(k-1)/2`$ new edges with $`k=\lceil w/2\rceil`$. There are at most $`w^{2b}`$ choices, and the probability for each is at most $`.81^{b(k-1)/2}`$. Delete a uniform edge. Losing a clique edge destroys acceptance on these unique-clique graphs, proving (23).

Write $`F(x,y)=xH(y/x)`$ with binary entropy $H$ in natural logs. For ones the tree rank and its complement are at least $`(.45-o(1))Q`$. Thus the tree contribution alone to the rate is at least $`F(1.99,.45)-o(1)\gt1.06`$. For zeros these ranks are both at least $`(.20-o(1))Q`$. The relevant original edge counts are $`.80Q+O(1)`$. The rate is at least $`F(1.99,.20)+F(.75,.55)-o(1)\gt1.08`$. Moving one step between binomials costs only a polynomial. In both cases $`B_s\le2^Q`$, so the unweighted supplies also grow exponentially.

For columns zero and one take $`\lceil\exp(.84Q)\rceil`$ instances per type inside cylinders with **both votes one** in the chosen direction. Assign the two consecutive cutoffs for the prescribed changes, starting from the constant winning answer. This modifies only columns zero and one. Both tree distances from the ends are at least $`(.40-o(1))Q`$, with layer rate at least $`F(1.99,.40)-o(1)\gt .99`$. Use disjoint quotas in all these reservations. Even if a word prepared for column one also changes column zero initially, every later switch on it affects only column one.

Finally on the two tree bands $`h\le H_+`$ in ones or $`h\le H_-`$ in zeros, prepare the [tail sets from (13)](tails.md#what-must-be-adjusted) instead of the baseline AND, including the designated switches. All changes there use agreement words. These tree bands are disjoint from the reservations in (22), including after converting back to ones. Leave the colors in $D$ for now. The number of changes to the AND at any such tree rank is at most $`\exp(.04Q)`$. Indeed in the low band the two discrepancy bounds before inversion use at most $`2^w\binom{3Q}{\lfloor .002Q\rfloor}`$ up to polynomial factors by the clique union bound. The inverse uses at most $`.002Q`$ steps and factors bounded by $`\binom{\lceil1.002Q\rceil}{\lfloor .002Q\rfloor}`$. The rate sum is below $.033$, absorbing polynomially many switches and corrections. In the high band the entire tree layer has log size $`O(w\ln w)`$.

## 3. Repair every middle diagonal independently

In (22) write $`d,M,y`$ for the signed deficits of total count, graph moment and tree incidence vector, all including graph binomial factors. Initially their magnitudes are at most $`\exp(.85Q)`$ in each coordinate. The rounding errors cost a polynomial times $`2^Q`$, the endpoint preparations a polynomial times $`\exp(.84Q)`$, and the tail changes a polynomial times $`2^Q\exp(.04Q)`$. We have $`\sum_i y_i=j'd-M`$.

First use the two interior columns. Request **weighted** count corrections
```math
u=(a+1)d-M,\qquad v=M-ad .
```
These sum to $d$ and have graph moment $M$. Give the first column tree correction $`(j'-a)u`$ on the first coordinate alone and the second the rest of $y$. The two sums are correct. Divide each column's data by its own $`B_s`$. Round its count and all but the first tree coordinate to nearest integers, setting the first coordinate by the sum condition. Implement these integers by (21). A polynomial times $`\exp(.85Q)`$ in weighted units fits.

Recompute $`d,M,y`$. Only rounding errors remain, at most a polynomial times $`2^Q`$. Also $`Q\mid M`$ because each named edge has equal incidence in the target and in every new graph-symmetric row. In columns zero and one use **unweighted** corrections
```math
c_1=M/Q,\qquad c_0=d-M,\qquad
b_1=(j'-1)c_1 v_1,\qquad b_0=y-Qb_1,
```
where $`v_1`$ is the first unit vector. These are integers with the correct sums, and these two supplies again suffice. This proves the full middle claim. Every change uses a different word or disjoint pair and affects exactly one diagonal. The values across the middle in each row are ordered.

## 4. Join the tails without changing the middle

Use one end at a time in its own coordinates. Let $A$ denote $L$ or $R$, and $H$ denote $`H_+`$ or $`H_-`$. For each $`h\lt A`$ fix the word answers at graph weight $`s_0=A-h`$ from the just-completed middle. The task is to extend these answers down to graph weight zero. The two ends involve disjoint tree ranks because $`L+R\lt r`$.

For $`h\le H`$ keep exactly the prescribed tail answers on the agreement words. On $D$ **delay every winner at the boundary until** $`s_0`$, making those words lose at every smaller graph weight. Thus (13) applies exactly through $H$. The extra switches on $D$ use up some of the pivotal count $`P_{A-1}`$, in the notation indexing by ones or zeros **among the other positions**. We check explicitly that the load fits.

* At the low end it is at most
```math
\sum_{h\le H_+}\binom{Q-1}{L-h-1}
\left(\binom rh p_{L-h}+\mathrm{poly}(n)\right).
```
By the clique union bound the rate is at most $`F(2,.251)+F(.75,.199)+o(1)\lt1.19`$, or $`\ln 2+o(1)`$ for the polynomial errors. Indeed for $`x=h/Q\le.251+o(1)`$ the function $`F(2,x)+F(.75,.45-x)`$ is increasing, as seen by differentiation. In contrast, take tree weight $`\lfloor .327Q\rfloor`$ and original graph weight $L$ minus this weight. Force disagreement by two paths, retaining a fraction $`\exp(-o(Q))`$ of the tree layer. By (23) and edge transitivity the pivotal rate is at least $`F(1.99,.327)+F(.75,.123)-o(1)\gt1.22`$. Converting from the crossing winners to a single named edge costs at most a factor $Q$.
* At the high end the entire load is bounded by $`2^Q\exp(o(Q))`$. Use $`\lfloor .20Q\rfloor`$ tree zeros in the pivotal lower bound. The corresponding graph in the original direction has $`.80Q+O(1)`$ ones at its winning endpoint. Equation (23) gives the same rate above $1.08$ as for the zero-side interior columns.

It remains to fill the requests $`H\lt j'\lt A`$, subtracting the boundary load at $`A-1`$. The main difficulty is that a small fraction of a tree layer need not fit in the set of boundary winners. Use the original disagreement words for the main allocation. Use a separate reserve in the AND for errors only.

Let $`D_h`$ denote the number of disagreement words on tree layer $h$ in this orientation and $`\rho_s`$ the corresponding color distribution, original or dual. For each index the nominal pivotal count is exactly
```math
P_{j'}=\sum_{h+i=j'} D_h\rho_{i+1}\binom{Q-1}{i}. \qquad (24)
```
Indeed, in a random graph ordering the increment of the winning fraction at $`i+1`$ is the pivotal probability given $i$ other graph ones, averaged over the distinguished edge. Edge transitivity gives it at each edge.

Call an index outer for $`j'\lt .38Q`$ in ones or $`j'\lt .757w`$ in zeros. For outer indices use the [outer allocation](crossings.md#outer-allocation) in its entirety. It uses only $`h=j'`$ and at most an $`\exp(-\Omega(w))`$ fraction there. At each remaining index keep the following quota for each term of (24) with $`h\gt H`$.

1. Start with the preliminary $D$ words of that color which are still winners at $`s_0`$. Such a color switches at $`i+1\le s_0`$. Use at most $`\lfloor(1-\alpha)D_h\rho_{i+1}\rfloor`$ of them. Here $`\alpha`$ is zero except at $`A-1`$, where it is the mandatory boundary load divided by $`P_{A-1}`$. Above we proved $`\alpha=\exp(-\Omega(Q))`$ there. Taking the smaller of availability and this cap never overspends the remaining request.
2. Allocate the residual by [the mode and binomial remainders](crossings.md#interior-allocation). This step now needs only an $`\exp(-\Omega(w))`$ fraction of each tree layer it uses.

Here is the estimate for step 2. Normalize a request by $`\binom{N-1}{j'}`$. Under these weights the tree rank is hypergeometric with mean $`rj'/(N-1)`$. For the nonouter indices the mass at $`h\le H`$ is $`\exp(-\Omega(j'))`$. In fact $`H/j'`$ lies below $`r/(N-1)`$ by a fixed positive amount in either orientation. For a direct proof expose the sampled positions successively. The exponential moment of the number of graph positions for positive argument is bounded by that for independent draws of the same density, by expanding a product of one plus a positive multiple of each graph indicator. The probability of any prescribed subset all being graph positions is at most the corresponding power of the density. A sufficiently small constant positive argument and Markov's inequality give the stated bound.

At $`h\gt H`$ the loss from the cap is at most $`\alpha\binom rh+1`$. The preliminary color errors are polynomial, and the number of boundary words whose answers changed in the middle repairs is at most $`\exp(-\Omega(Q))\binom rh`$ at the affected ranks. Indeed the endpoint reservations have rate $.84$ against layer rate above $.99$. At an interior column, the product of layer size and $`B_s`$ has rate above $1.04$ against at most $.85$ plus a vanishing term in weighted corrections. Each elementary change uses at most a polynomial times the unweighted correction size in words. All ranks $`H\lt h\lt A`$ have $`\ln\binom rh=\Omega(w\ln w)`$. Thus the normalized residual is $`\exp(-\Omega(w))`$, proving step 2 by convolution and the unit denomination. All tree ranks in that step satisfy $`H\lt h\le j'`$.

Take every extra quota, including the outer allocation, from boundary winners with both votes one. A pair of paths forcing these votes retains a fraction $`\exp(-O(mj\ln w))=\exp(-o(w))`$ on every participating tree layer. The endpoint changes remove at most an exponentially small fraction in $Q$. Thus this reserve suffices even after summing all the requests. Choose disjoint quotas by binary order among eligible words. Other boundary winners win at every lower graph count, and boundary losers lose below. The two joins give ordered rows and exactly the prescribed pivotal counts. For two consecutive weights in the middle, the full incidences already imply the pivotal count by subtraction.

## 5. Size and error in the gaps

At $`H\lt h\lt A`$ the retained colors of $D$ reproduce the preliminary answers below $`s_0`$ except on a fraction $`\exp(-\omega((\ln w)^2))`$ of that tree layer. For nonouter colors this follows from the cap and availability estimates and polynomially many colors. For omitted outer colors on the one side the original graph win probability up to $`.38Q+1`$ ones is exponentially small in $Q$ by the clique union bound. On the zero side their tree ranks are below $`.757w`$ and the entire disagreement fraction is at most $`\exp(-\omega((\ln w)^2))`$. This follows from [the disjoint seed intervals](crossings.md#rarity-at-every-index) on a uniform tree layer of zero density $`O(1/w)`$, since the replacement preserves the disagreement count. The extra AND quotas and changes of boundary status also obey the claimed bound.

For $`h\le H`$, compare directly to the fractional assignment below $`s_0`$. The disagreement contribution to be suppressed is at most the original graph fraction at $`.70Q`$ ones on the one side, or the tree disagreement fraction with at most $`.501w`$ zeros on the zero side. Both are negligible as above. The tail AND changes are exponentially small fractions of their layers by [the tail estimates](tails.md#space-for-all-the-integer-adjustments). Thus on every cell in a gap the count and each incidence differ from the fractional data by at most the stated fraction times the cell size. Weighting and summing gives the same bound relative to the whole layer. Conditioning on one bit in a possible direction costs at most a factor $N$, proving assertion 3.

There are $`O(n)`$ tree ranks, a bounded number of reserved columns per rank and $`O(n^2)`$ cylinder types in each. The paired distribution still has $`O(n)`$ nonzero colors. Each scalar rounding costs $`O(n^3)`$ additional gates, reusing the earlier eligibility tests and the replacement votes. Quota comparisons, color changes, tests of membership in previously selected sets, the two joins and the graph threshold tests cost at most $`O(n^8)`$ in total even using a separate linear-size comparison for each quota in each type. For instance the final reserve quotas at one tree rank use disjoint consecutive ranges of the binary codes among the eligible boundary winners. The ends of all ranges and all retained prefixes are nonuniform data. This charges the shared ordinary circuit once. There is no cost guarantee for enforcing tree order.

[Diagonal.lean](Diagonal.lean) checks the two weighted equations, final exact integrality, paired marginals and one-column property. [middle.py](middle.py) checks the entropy constants by rational enclosures and 9,828 signed repairs. The constructions and estimates are hand arguments.
