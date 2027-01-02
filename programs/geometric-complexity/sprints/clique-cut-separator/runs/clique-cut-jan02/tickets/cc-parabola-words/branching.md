# Many prices force word contrasts in both directions

This strengthens [the one-entry test](returns.md). It tolerates arbitrary exceptions on a number of entries growing with the dimension. It is unconditional as a **contrast** bound. The conclusion about **increases between compulsory zeros** still requires a hypothesis. A large discrepancy in the support itself plays no part.

## Statement

Take a whole [real triple witness](mass.md) and count $k$ entries that vary with the word somewhere, including variation against the star. Use any $M$ polynomial comparisons with $`2s^D u\le m`$, $`M\lt u^{s-1}`$ as in [degree descent](degrees.md). One may simply take no comparisons and $`u=\lfloor m/2\rfloor`$. Assume $u$ grows and $`k=o(u^3)`$. There is a family of
```math
          H\ \ge\ \exp\left(\Omega\left(u\log(u^3/k)\right)\right)      \qquad (1)
```
distinct genuine unit prices with full-support descriptions, all having identical comparison signs. They may lie in an arbitrarily small neighborhood of any of the allowed anchors, replacing $m$ by the free count. Fix a winning vertex per price, writing $`q_A`$ for that of $A$. These choices can be prescribed on the domain before the family is selected, including any rule on ties.

For **every ordered pair** $`A,Y`$ of distinct family members and **every** feasible payment $`c(Y)`$ there are the following contrasts at $`q_A`$.

* There are $`L=\lfloor u/8\rfloor`$ fixed scales $`\rho_j\gt0`$ with disjoint bands $`[\rho_j/10000,\rho_j/1000]`$. On at least $`3L/4`$ scales, one index $i$ per scale satisfies
```math
             c_i(Y)\big(F_i(\ast,q_A)-F_i(x,q_A)\big)
                                     \ge \rho_j/(4k)                  \qquad (2)
```
for at least $`2^{\lfloor u/2\rfloor}/(2000k^2)`$ ordinary words with pairwise distinct actual losses in that band. The scales that work can be taken independent of the payment. No distinctness of the indices or numerical contrasts across scales or words is asserted.
* Every indicated entry vanishes compulsorily at $A$, and $`q_A`$ strictly loses at $Y$. No assertion about other tied vertices is needed.
* Fix any simultaneous selection of payments. There is a single pair with **both directions** exhibiting at least
```math
                 \Omega\left(\frac{u\log(u^3/k)}{\log(k+1)}\right)    \qquad (3)
```
different indices each paid positively and distinguishing the star from at least the displayed number of ordinary words with distinct strictly positive losses. The payment functions on those indices in one direction are linearly independent on the selected family, and likewise separately for the other direction. This is a strict-sign conclusion for the set of indices in (3), without the quantitative band requirement. The pair can depend on the payments.

## Why the scales can share the same labels

Use the interior construction of [degree descent](degrees.md#if-the-comparisons-are-required-in-the-interior) with a generic final leakage price $Z$ as in [the one-entry proof](returns.md#a-common-target-with-many-ordinary-words). On the resulting $u$ bits use ordinary all-positive triples of bits. Physical loss at a test word is a common positive scale times the mixture of their monochromatic bits, plus $`\delta U_Z`$.

Reserve two bits fixed to one and $L$ additional marker bits. At level $`j=1,\ldots,L`$ a branch chooses **any** triple $`e_j`$ among the still free nonreserved bits. Fix its first two positions, in label order, to zero and one respectively for all later levels on this branch. Future triples avoid these fixed positions. At least $`\lfloor u/2\rfloor`$ nonreserved bits are available at every step for all sufficiently large $u$. The marker triple $`d_j`$ uses the original two ones and marker $j$.

At each leaf take a single mixture, with weights proportional to
```math
             \theta^{j-1}\text{ on } e_j,\qquad
             \theta^{j-1}/10000\text{ on } d_j,\qquad
                        \theta=10^{-5}.
```
The common normalization is independent of all choices. Let $`\rho_j`$ be the resulting coefficient of $`M_{e_j}`$ in the physical loss. Choose the final leakage in the interior construction small enough that $`\delta\le10^{-5}\rho_L`$. This is possible since the earlier embedding and the weights are fixed before the last leakage scale. The same $Z$ can make losses on **every** leaf distinct up to complementation. Indeed $Z$ separates all test words up to complementation and one need only avoid finitely many values of $`\delta`$. The signed substitution includes both signs of every bit. Thus these ordinary words are nonconstant and a full-support description makes their losses strictly positive.

For a fixed prefix through level $`j-1`$, use its assigned colors, set marker $j$ to one and all other markers to zero, and vary every remaining nonreserved bit. Every preceding triple is mixed. This is a common subcube for **all** next choices and all continuations. After division by $`\rho_j`$, the loss at a leaf is
```math
             M_{e_j}(x)+\xi(x),\qquad
             1/10000\le\xi(x)\le 1/10000+\theta/(1-\theta)+10^{-5}
                                      \lt 1/1000.                      \qquad (4)
```
This is why freezing only two more labels per level suffices. Different leaves give distinct actual prices. At the first differing level choose an extension making one triple monochromatic and the other mixed. Equation (4) separates their losses.

## Bounding the continuations with small contrasts

Fix an arbitrary vertex $q$ and one prefix. Call a next choice bad if **there exists any continuation and any feasible payment** with at most a fraction $`1/(1000k)`$ of the subcube both mixed on the chosen triple and satisfying
```math
       \sum_i c_i(Y)(F_i(\ast,q)-F_i(x,q))_+\ge \rho_j/4 .
```
The fraction uses the whole subcube as denominator. Select one such continuation and payment for each bad choice, without using the free colors. In [the clipping proof](mass.md#clipping-before-summation) take $`\eta=1/10`$, divide by $`\rho_j`$ and clip individual positive contributions at one. At each monochromatic word the clipped positive sum is still at least one by (4). At mixed words outside the exceptional fraction it is at most $`1/4+1/1000`$. On the exceptional fraction use the bound $k$. Therefore, if $`b_0`$ counts the bad choices, the same ordered-list inequality gives
```math
       b_0\left[\tfrac14-\tfrac{11}{10}
            \left(\tfrac34(\tfrac14+\tfrac1{1000})+\tfrac1{1000}\right)
           \right]\le C_{1/10}k .
```
The bracket exceeds $`1/25`$. Thus $`b_0\le25 C_{1/10} k`$ for **every** prefix and fixed vertex. At any other next choice, in every continuation and payment, pigeonhole the indicated words over their contributing indices. Some one entry gives (2) on more than $`2^{\lfloor u/2\rfloor}/(1000k^2)`$ words. Discarding complementary duplicates costs at most a factor two. The band follows from (4).

## Choosing one family for all ordered pairs

Take uniform choices down the tree. All leaves have equal probability, since each level removes exactly two positions. Write
```math
       p=\frac{25 C_{1/10}k}{\binom{\lfloor u/2\rfloor}3},\qquad
                        \epsilon=2^L p^{L/4}.
```
For a fixed vertex, at every prefix the conditional probability of a bad choice is at most $p$. For any specified subset of levels the probability that all of them are bad is at most $p$ to the size of the subset by successive conditioning. Thus a fraction at most $`\epsilon`$ of leaves have at least $`L/4`$ bad choices. Eventually $`p\lt1`$ and $`\epsilon`$ tends to zero.

At every leaf $A$ fix its prescribed winner $`q_A`$. Draw an arrow to every leaf counted in the last bound for that winner. With $N$ leaves, the outdegree is at most $`\epsilon N`$. Each leaf points to itself because a winner has zero star deficit. In every induced undirected subgraph ignoring self-arrows the average degree is at most $`2\epsilon N`$, by counting outgoing arrows. Repeatedly keep a minimum-degree vertex and remove it with its neighbors. The resulting set has size at least $`N/(1+2\epsilon N)\ge1/(3\epsilon)`$ and no arrows between distinct members. This proves (1) and (2), including the stated quantifiers. Each contribution in (2) has positive star value. Its compulsory zero at $A$ and strict deficit at $Y$ follow directly.

## Independent entries, exceptions and the second endpoint

Call an index eligible at $A$ if $`F_i(\ast,q_A)\gt F_i(x,q_A)`$ on at least $`2^{\lfloor u/2\rfloor}/(2000k^2)`$ test words taken up to complementation. Use one sign representative per successful pair of complementary words, which can depend on the index. On **any** leaf the losses on that many words are distinct and positive. The index need not be quantitatively large there.

For the simultaneous payments, let $`B_Y`$ be the support on word-varying entries and $`D_A`$ the eligible set. Then $`D_A\cap B_A=\varnothing`$ and $`D_A\cap B_Y\ne\varnothing`$ for every other $Y$ by (2). One may from the outset restrict all the $`D_A`$ to an exceptional set $E$ of indices if only those indices can realize (2). Otherwise take all $k$ indices. Put $`t=|E|`$.

In fact the sets $`D_A\cap E`$ make $H$ distinct patterns, giving $`t\ge\log_2 H`$. For independence, shrink each such set to a basis of the coordinate evaluations on the linear span of the selected payments, restricted to these evaluations. This means taking a maximal independent subcollection of the functionals from $`D_A\cap E`$. Denote its index set by $`I_A`$. Every required nonempty intersection survives. Otherwise all evaluations in its span would vanish on that particular payment.

For any integer $`d\ge0`$ with $`(\sum_{h=0}^d\binom th)^2\lt H`$, some pair has $`|I_A\cap B_Y|\gt d`$ and $`|I_Y\cap B_A|\gt d`$. Indeed the matrix
```math
                 P_{AY}=\sum_{S\subseteq I_A\cap B_Y,\ |S|\le d}
                                       (-1)^{|S|}
```
has diagonal one, and vanishes on nonempty intersections of size at most $d$. Its rank is at most the indicated unsquared sum, by expanding in products of containment indicators. Without such a pair its entrywise product with its transpose would be the identity, contradicting the squared bound by multiplying those factorizations. This is the [KERNEL crossed count](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/cross.md#both-orientations-must-have-large-intersections) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf`, using here eligibility on actual word differences. For $`d\ge1`$ the sum is at most $`(k+1)^d`$ by padding sorted lists. This proves (3).

For example fix the polynomial tests and mark the indices for which [the comparison condition](returns.md#an-alternative-with-a-quantitative-cost) fails somewhere. Suppose no word-varying entry increases from two compulsory zeros with a positive drop. Then every overlap of an eligible entry and a paid support in this family must be marked. Otherwise the comparison condition supplies both endpoints. Thus even after discarding indices to repair the condition we must discard at least
```math
                        \Omega\left(u\log(u^3/k)\right)
```
indices, with (3) of them paid together on a single pair in each direction. Alternatively, if the condition holds on every entry, each of the independent entries in (3) has such a chord, with common target in that direction and possibly different endpoints per entry. The same conclusion about the number of necessary exceptions follows if one excludes only increases on entries distinguishing this many words. The family and marked sets may depend on the tests.

All these implications hold for [the full direct table](bridge.md#lower-transfer) through the same fixed affine restriction, scaling all bands and (2) by its common positive radius. A direct chord supplied by the condition may use endpoints elsewhere in the direct domain. No conclusion here places the missing second endpoint on an arbitrary unmarked interpolation without the condition. The support drop can be arbitrarily rescaled. All costs are exact real costs, without any generation claim.

[Branching.lean](Branching.lean) checks the arithmetic of the clipped bound, geometric tail, disjoint bands and the extraction size. [branching.py](branching.py) tests the weighted prefixes and the support argument. The full probabilistic and linear-algebraic deductions are hand proofs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-words
python3 -B "$d/branching.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Branching.lean")
```
