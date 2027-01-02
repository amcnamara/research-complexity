# Simultaneous correction for overlapping layers

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The layers in this calculation may group the same labels in different ways even at consecutive bit positions. The list does not require the individual layers, their scales or a bound on their number.

## Statement

Use $`n=3r`$ labels in this note, $`r\ge16`$, $`d=\binom n2`$ and $`w=dJ`$ as in the [model](../../../../MODEL.md#the-registered-test). For an edge vector $Y$ put
```math
 m=\sum Y_{ij}/\binom r2,\qquad h_i=\sum_{j\ne i}Y_{ij}/(r-1),\qquad
 \ell_S(Y)=m-h(S)+Y(E(S)).
```
All these readings are homogeneous. On the edge indicator $`v_A`$ of an $r$-mask the last reading is $`g(|S\cap A|)`$ with $`g(j)=(j-1)(j-2)/2`$.

Take any nonempty finite family of [box layouts](../cc-rational-ordered/boxes.md#geometry-of-the-box) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf`. Each splits the labels into at least two markers, fillers, and literal groups with both polarities present, with arbitrary positive multiplicities. Its assignment cuts select every marker, no filler and the true copies of each variable. Its tight masks hit **every** such cut once or twice. Each tight mask contains at most four nonfillers by averaging hits. All layers share a core $F$ of at least $`r+2`$ fillers. Up to $u$ further labels per layer can be fillers.

The base $B$ is the sum over layers of positive weight $`t_j`$ on every tight mask of layout $j$. Permit arbitrary real scales. With $`p=|F|`$ let
```math
 Q=\min_{j,\ 0\le i\le4} t_j\binom p{r-i}.
```
Consider all signed grid names decoding to
```math
                  Y=B+\Delta,\quad \|\Delta\|_\infty\le\eta\le Q/n^{30}. \qquad (1)
```
The radius uses the **total** weight over core completions, which can be exponential in $r$ even for $`t_j=1`$. There is no required ratio between scales.

Form a graph on the labels outside $F$. Pin a marker to one and an exterior filler to zero in every layout where it has that role. Link each pair of opposite copies in any layout by a required disagreement. Its solutions are precisely the common assignment cuts. Either there is a conflict, or the cuts are a cube of $h$ free components, each with both polarities, $`h\le r-2`$. Indeed each free component contains an opposite pair in the first layout, and there are at least two markers and $`r+2`$ fillers.

* In a conflict every point of (1) is genuine.
* Otherwise, on the common cube put $`f(x)=\ell_{S_x}(Y)`$. A point of (1) is genuine exactly when $f$ belongs to the cone of all [ternary terms](carry.md#output-contract) $`g(s_\tau)`$ on that cube. Strict negative readings are possible only on this cube. The equality of edge vectors in the proof holds before normalization.
* There is a single list selected from observed words of size and generation time $`n^{O(1+u+H)}`$ covering the conflict case and every such array with **some** representation of $f$ by terms of lengths at most $H$. In particular take $`H\ge h`$ for full coverage of the corresponding boxes. A further list of longer proposals can replace the length condition if it realizes one representation together with the short terms. No hidden choices can be supplied as advice to that list.

For the strict sign assertion, the base has positive support at every edge. To see this use two core fillers, one marker with a filler or another label, and an opposite pair with any third nonfiller. Each prescribed pair can be included with probability at least $`n^{-2}`$ over core completions of such a pattern. For any cut failing a layout, mass at least $`Q/n^3`$ pays at least one unit of loss per mask. If at least three core fillers occur, prescribe three under one marker. Otherwise avoid at most two selected core fillers under one marker, forcing every marker into the cut to avoid positive loss. Two markers then exclude every core or exterior filler by prescribing one. An opposite pair, with and without a marker, forces exactly one of that pair. All patterns used here have at most four labels outside $F$. Finally $`|\ell_S(\Delta)|\le 4n^2\eta`$.

## Quantitative kernel

Here is an explicit bounded version of the [matching kernel](../../reports/2027-01-02-matching.md#the-tight-cuts-and-the-kernel) at `04b9610cfb05ceb03bec7b2130abf69ba5695325`, also compare the [single layout calculation](../cc-marginal-coupling/faces.md#all-completions) at `dcfbbe83a916dd0e71924ed84f5ec98a252b0b6c`. Work modulo the span of all **reserve** masks, those tight in at least one layout with at most four labels outside $F$. Measure the cost of an identity by total absolute weight of reserve columns in its difference. Each reserve pattern has uniform mass at least $Q$ over its core completions.

1. For any edge $`ab`$ add $r$ distinct core fillers avoiding its ends. In this set of $`r+2`$ labels use the masks deleting two labels. Weight a mask by
```math
     \frac{r-2}{r},\quad -\frac{r-2}{r(r-1)},\quad \frac2{r(r-1)}
```
according as it deletes two, one or zero of $`a,b`$. Counting at a pair of endpoints, a mixed pair or two other labels gives $`e_{ab}`$ at total absolute weight less than four.

2. For two fillers $`b,c`$ of one layout, at least one from the core, write $`d_i=e_{bi}-e_{ci}`$ for $`i\notin\{b,c\}`$. Choose a core $z$ different from both. For $`i\ne z`$ use a marker different from $i$, another $`r-3`$ core labels avoiding $`i,z,b,c`$, one of $`i,z`$ and one of $`b,c`$. The four resulting masks are reserve masks. Their alternating sum is $`d_i-d_z`$. The sum of the $`d_i`$ over one marker and $`r-2`$ core labels avoiding $`b,c`$ costs two. Subtract the individual differences and divide by $`r-1`$ to obtain $`d_z`$ at cost at most five. Thus every $`d_i`$ costs at most nine. A filler swap on any mask costs at most $`9n`$, and all swaps between core completions cost at most $`9n^2`$.

3. Write $`[U]`$ for the mask on exterior pattern $U$ padded with a fixed prefix of the core. Abbreviate $`[\varnothing]=e`$, $`[\{i\}]=[i]`$, $`[\{i,j\}]=[ij]`$, so $`[ii]=[i]`$. Replacing distinct slots of an all-core mask by the elements of $U$ gives a quadratic in the replacement bits. Expand about zero and change back to prefix completions. For $`k=|U|\le r`$ this gives
```math
 [U]\equiv(1-k+\tbinom k2)e+(2-k)\sum_{i\in U}[i]+\sum_{\{i,j\}\subseteq U}[ij]
```
at cost at most $`40n^4`$. No sum over subsets larger than pairs occurs.

4. A marker gives $`[i]=[ij]=0`$ modulo reserve. For an exterior filler use swaps to give $`[i]=e`$, $`[ij]=[j]`$. For an opposite link $`i,l`$, $`[il]=0`$. The tight triple with one marker and this link gives $`[i]+[l]=e`$ by step 3. With any third exterior label instead, $`[ij]+[lj]=[j]`$. This last rule holds for repeated labels too. Each of these relations costs at most $`n^6`$.

One can therefore substitute $`[i]`$ as a Boolean variable, the indicator of **absence** from the cut, and $`[ij]`$ as the product. This means using only the displayed linear relations in the quotient. Along a simple path a singleton becomes a representative or its complement. With a second factor held fixed, replace $e$ in this substitution by that factor. For a pair, first transport the first factor, then the second in at most two terms. Pins set a factor to zero or one according to absence. Each singleton or pair reduces at cost at most $`n^8`$, retaining at most four units of absolute coefficient. On a consistent graph the remaining monomials of degree at most two on distinct free components are independent by evaluation at zero, singles and pairs in the absence coordinates. Hence any edge array $Z$ with zero common readings has a signed reserve expansion of total weight at most $`n^{14}\|Z\|_\infty`$. Indeed step 1 costs less than $`4d`$ masks per unit maximum norm, each uses at most $`9n^2`$ for prefix replacement and reduces with the preceding bound.

For a conflicting path between pins, transporting the first pin to the second gives $`e=0`$. An odd cycle gives $`2[i]=e`$ and, transporting with the same label held fixed, $`2[ii]=[i]`$, again giving $`e=0`$. Either costs at most $`n^9`$. For **every** singleton a negative unit can now be replaced by a positive opposite or zero using a pin or a link. For a negative pair with first factor linked to $l$, use $`-[ij]=[lj]-[j]`$ and apply the singleton rule. A pinned factor already reduces the pair. Thus an arbitrary $Z$ has a sum of **nonnegative** prefix masks with exterior size at most two plus signed reserve weight, total absolute cost at most $`n^{14}\|Z\|_\infty`$ by the same count. Conflict need not imply a full linear span.

## From the readings back to the actual words

Necessity is the [repeated-copy identity](../cc-rational-ordered/boxes.md#an-exact-description-of-the-genuine-arrays) at the box pin. Each physical mask sees an integer constant plus copies of literals on common components. Pair opposite copies into the constant. With positive constant the expansion of $g$ needs only constant, single and pair indicators, all available as ternary terms using complements. With zero constant and remaining multiplicities $`a_i`$ on literals $`x_i`$, use
```math
 g\left(\sum_i a_i x_i\right)=g\left(\sum_i x_i\right)
       +\sum_i g(a_i)x_i + \sum_{i\lt j}(a_ia_j-1)x_i x_j .
```
All coefficients outside the first term are nonnegative.

Conversely pad a representative of each requested literal by using one of its actual copies and complete each term with the core prefix. Each length $l$ term has mean $`1-l/2+l(l-1)/8\ge1/4`$ over the cube. Since $B$ has zero common readings, any representation uses at most $`16n^2\eta`$ total mass. Subtract these masks from $`\Delta`$ and use the consistent kernel bound, or in a conflict use the conflict bound directly on $`\Delta`$. Either way the signed reserve usage is at most $`n^{18}\eta`$. The remaining issue is to realize it from the observed array on a single short list.

## One list for the corrections

For every exterior pattern of size at most $`4+u`$ that fits, include a weighted strength-four design on its core completions. Use [successive compression](../cc-rational-ordered/pools.md#producing-the-list) at `a6184c8e1a8934e23d83df33e5a0959fbb7a9790`, retaining all containments through four instead of eight. This gives at most $`\sum_{i=0}^4\binom pi`$ masks per pattern with exact uniform inclusion moments. Stepwise extension followed by dropping one positive dependence at a time takes polynomial bit work. At each deletion the denominator grows at most by a minor of that many binary coordinates, hence by polynomially many bits. Each tight pattern after specifying exterior fillers has uniform core completions. Consequently this single design per pattern carries all of $B$, including layers with different exterior fillers.

To handle a signed correction on an arbitrary completion $A$, restrict the vectors $`v_C`$ of this pattern to a maximal independent set of coordinate rows, calling them $`b_C`$. This restriction is injective on their span. Write $`\mu_C`$ for the design probabilities. The matrix
```math
 G=\sum_C\mu_C b_C b_C^\top=\mathbb E_{\mathrm{uniform}} b_C b_C^\top
```
is invertible. Represent $`v_A`$ on the design with signed weights $`\mu_C b_C^\top G^{-1} b_A`$. This gives the right restricted vector by multiplication, hence the right vector. Under a core permutation the vectors transform by an invertible linear map on these coordinates, preserving $G$ by congruence. Thus $`b_A^\top G^{-1} b_A`$ is constant over **all** completions. Its average is $`\mathrm{tr}(G^{-1}G)\le d`$. Cauchy–Schwarz in this inner product bounds the absolute multiplier of each $`\mu_C`$ by $d$. In a reserve pattern the total possible negative use of any position is at most
```math
                  d n^{18}\eta\,\mu_C\le Q\mu_C .
```
This fits the base allocation even if every correction had the worst sign. No design inverse or unknown scale goes into the generator. Include also all core prefix completions up to exterior size $`\max(2,H)`$ to carry the positive terms.

## Recovering the core and paying for the lift

On $B$ each core singleton divided by mass is at least $`(r-4)/n`$ because each layout uses at least $`r-4`$ of its own fillers and is symmetric in them. Total normalized singleton weight outside the core is at most $`4+u`$. In (1) $`m(B)\ge Q`$, and changes in mass and every singleton are bounded by $`n^2\eta`$. Thus all core labels pass the threshold $`h_i(Y)\ge m(Y)/6`$ and at most $`12(5+u)`$ others pass. Guess the core by deleting up to that many passing labels. The threshold can be tested by integer cross multiplication. Use a fixed enumeration of possible deletions with invalid branches padded by a legal default mask. All needed prefixes are taken in label order. No test for the existence of the underlying layouts is required.

Use the literal signed subtraction on all $`N=2dw`$ bits. For $P$ proposed masks and a deterministic bounded fan-in circuit of $C$ gates computing them, include the cube and gate inequalities, generate each mask's pair bits, give each mask one continuous mass in $`[0,L]`$ where $`L=d2^w`$, and require equality with $Y$ on every edge. For each pair bit $b$ and mass $z$ use $`0\le y\le z`$, $`z-L(1-b)\le y\le Lb`$. At a binary input all wires and products are forced. The cap follows by total edge weight. This costs
```math
        O(N+C+Pn^2)
```
inequalities and $`O(w+\log n)`$ coefficient bits with equations free. Generating the circuit and rows costs polynomial bit work in these counts, including enumeration on failed guesses. Here $`C,P\le n^{O(1+u+H)}`$. Additional generators add their gates and positions by the same rule. Every accepted corner is a genuine simultaneous mixture. All names of zero work with zero masses, and no negative entry or strict loser can pass. This construction accepts a tie whenever covered and may reject a free point. It makes no change to the common objective or positive shift in the registered comparison. Completeness so far is restricted to the stated boxes and term lengths.

## Checks

Run `python3 -B merge.py`. At $`r=5`$ (testing the algebra, below the threshold used for recovery) [the rank test](merge.py) gives modular ranks $`98,101,103,101`$ for the consistent examples with $`3,2,1,2`$ free bits. These give lower bounds matching the upper bounds from the common readings. The two conflicts give modular ranks $`104,105`$ and the replacement columns do not increase them modulo $`1009`$. A separate rational calculation uses five pairs of core labels, cancels one parity of transversals and exactly recovers all 16 missing masks, including edges to two fixed exterior labels. The maximum absolute multiplier is $`45`$, the dimension of the restricted coordinates in that example. [Merge.lean](Merge.lean) checks the three inverse counts and their cost, the link identities, odd conflict, negative pair replacement and reserve absorption on scalar coordinates at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The graph, design and price arguments remain author mathematics. Related work and scope are recorded in the ticket handback.
