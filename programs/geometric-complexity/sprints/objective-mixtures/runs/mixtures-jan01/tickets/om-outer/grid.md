# A quadratic packing of independent tests at fixed frequencies

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author candidate.** Suppose the [mixture table](../../../../MODEL.md) has nonnegative width $`b\le n^P`$ for any fixed $P$. At **every** pure mask, arbitrarily nearby mixtures expose at least

```math
             2^{\Omega_P(n^2/\log n)}
```

pairwise disjoint faces of $Q$ inside that pure winning face. The mixtures witnessing the count can have identical individual label frequencies and a single strict ordering of all pair frequencies. Even a list of points meeting all the faces has to be this large. This statement concerns many **points** inside a face. A count of many distinct subfaces alone allows one vertex to hit them all.

A robust version tests groups with different translations for different columns and small nonconstant errors. It uses a loss scale of order $`(\log n/n)^2`$ before shrinking to an anchor. The underlying construction realizes $`\Theta((n/d)^2)`$ independent $d$-bit subset tables for $`d=\Theta_P(\log n)`$. This is the largest possible order of the number of such tables by linear dimension. The resulting count still permits both lifts to have $`O(D\log D)`$ inequalities.

## 1. Mask design

Use $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`g(h)=(h-1)(h-2)/2`$. At $`(s,t)=(0,1)`$ the pure loss on label set $V$ is $`g(|A\cap V|)`$. All words, including all other modes, remain in the full table. We select columns only for a necessary condition. The zero word wins everywhere. All mixtures below are actual probability distributions, and all column labels are fixed before choosing a mixture.

Let $E$ consist of strings with $`s_0`$ digits in prime fields of sizes $`p_i\gt d`$. Put $`N_i=\prod_{j\le i}p_j`$, $`N=|E|`$. A block is a pair $`e=(a,b')\in E^2`$. Use $`x=1,\ldots,d`$ as distinct nonzero field elements in every digit. The data address at position $x$ of block $e$ is

```math
                         (x,b'+xa),
```

with digitwise operations. Each address has one real and one dummy label. For each block we choose an arbitrary subset $`J_e\subseteq[d]`$. Its main mask takes one label per position, real if $`x\in J_e`$ and dummy otherwise. A test word at block $`f=(c,e')`$ and subset $`X\subseteq[d]`$ takes just the real labels at its own positions in $X$.

Two more sets of labels test whether the blocks differ. They are disjoint from each other and the data. On the mask side take the following labels for $`(a,b')`$. On the word side use the listed rule for $`(c,e')`$.

| Labels | Main mask | Test word |
|---|---|---|
| One per slope string | $a$ | Every string except $c$ |
| One per digit $i$, length-$i$ intercept prefix and slope digit | $`(i,b'_{\le i},a_i)`$ for each $i$ | All $`(i,z,c_i)`$ where $`z_{\lt i}=e'_{\lt i}`$ and $`z_i\ne e'_i`$ |

The first test contributes one hit exactly for unequal slopes. The second can contribute one only at the first differing intercept digit, and does so exactly when the slope digits there agree. Identical blocks give no such hits. Distinct blocks give at least one, since equal slopes require distinct intercepts.

**The second test is what allows all $`N^2`$ blocks.** Two different blocks agree at at most one data address. Agreement at $`x\ne y`$ would give $`(x-y)(a_i-c_i)=0`$ in each field, then equality of both strings. If they agree at even one address, each differing intercept digit has unequal slope digits. So the second test contributes zero. Thus different blocks have either one or two hits, even after *any* subset of the potential data hits is removed. A plain test for unequal intercepts would allow three hits.

Include a pin in every test word and no main mask. For **each** slope $a$ and position $x$ add one balancing mask containing the pin and the opposite choice at that position for every intercept $b'$. At a fixed slope and position the intercepts run bijectively through the addresses. Every word therefore hits the pin and at most one further label. This costs $Nd$ masks in total. At each address the main choices and their balancing choices together use the real label $N$ times and the dummy label $N$ times, irrespective of the $`J_e`$.

Pad each mask to $r$ with a fixed initial segment of a bank of $r$ fillers, all zero in the words. Main masks use $`1+s_0+d`$ nonfillers and balancing masks $`N+1`$. The label counts suffice below. The uniform average over all mask occurrences has **fixed marginals** because the other labels, including the padding, are independent of the array. For every array $`\mathbf J`$, the loss at the word of block $f$ with subset $X$ is exactly

```math
             G_{\mathbf J}(f,X)=\mu g(|J_f\cap X|),
             \qquad \mu=\frac1{N^2+dN}.                                  \qquad (1)
```

Indeed only the same block's main mask can contribute, and its hits are exactly the common positions. This retains all intersection sizes and realizes all arrays simultaneously. By weighting arrays, the marginal distribution of the local subset at every block may be chosen independently too.

## 2. Space and scale

For any positive $d$ with $`r/d^4`$ sufficiently large, put $`U=\lfloor r/(64d)\rfloor`$. Choose a prime $`d\lt q\le 2d`$ by Bertrand's postulate. Let $`q^s\le U\lt q^{s+1}`$, so $`s\ge3`$. Take $`s_0=s`$ digits. All except the first have size $q$. By the same postulate choose a prime $p$ for the leading digit with

```math
   \left\lfloor\frac{U}{q^{s-1}}\right\rfloor\lt p
       \le 2\left\lfloor\frac{U}{q^{s-1}}\right\rfloor .
```

Thus $`p\gt d`$, $`p\le2q^2`$ and $`U\lt N\le 2U`$. The number of nonfiller labels is

```math
   1+N+\sum_i N_i p_i+2dN\ \le\ 1+N+4qN+2qN+2dN\ \le\ 16dN .
```

Here $`p^2\le4q^4\le4qN`$ and the remaining prefix sizes form a geometric progression with sum at most $`2N`$. This uses at most $`r/2`$ labels, and both mask sizes fit since $`s\le\log_2 N`$. In particular $`N=\Theta(r/d)`$ and $`\mu=\Theta((d/r)^2)`$. The same conclusions hold for $d$ of order $`\log n`$.

**Packing limit.** With $L$ independent blocks having (1) at a common nonzero scale, the row differences span at least $`L(d+\binom d2)`$ dimensions. Vary only one subset from empty to singletons and doubletons. This gives minus the membership functions and, by second differences, the pair products on that block alone. They are independent by evaluation at singletons and doubletons. All mixture evaluations on fixed words lie in the span of the constant, singleton and pair statistics of masks, of dimension at most $`1+k+\binom k2`$. Hence $`L=O((n/d)^2)`$. This limits this specific packing argument.

## 3. A count for any grouping

Suppose $M$ classes cover the arrays. In each class, allow its **own** table of nonnegative rank at most $b$ on these rows and the selected columns. Even separate such factorizations per block are allowed. On the entries with intersection size zero or one, respectively, require values after division by $`\mu`$ in

```math
                          [1,5/4],\qquad [0,1/4].
```

Impose only nonnegativity on the other entries. In particular errors may depend on both row and column.

Fix a class and project its arrays onto one block. If the resulting subsets shatter $l$ positions, take one realizing array for each trace and restrict the tested $X$ to those positions. We claim $`l\le20\ln(b+1)`$.

For completeness use the [four-entry inequality (2)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md#one-product-and-four-entries) at `b68593cc3391d01059190648b0045c729fdae37e`. Rescale by $`4/5`$. At disjoint pairs the vector of rank-one payments now has total mass in $`[4/5,1]`$, and at singleton hits mass at most $`1/5`$. For nonnegative vectors put $`H(v)=-\sum_i v_i\ln v_i`$, with zero terms understood by continuity. On disjoint inputs $`0\le H(v)\le\ln(b+1)`$ by appending the missing probability. At one bit write $`a,x,y,z`$ for the payment vectors on $`00,10,01,11`$ with the remaining input disjoint. The coordinate identity $`x_i y_i=a_i z_i`$ gives, by the cited inequality summed over coordinates,

```math
 \frac{H((a+x)/2)+H((a+y)/2)}{2}
 -\frac{2H(a)+H(x)+H(y)}4
 \ \ge\ \frac{\|x\|_1+\|y\|_1-\|a\|_1-\|z\|_1}{8}
 \ \ge\ \frac1{20}.
```

Averaging either side of the bit while fixing the other side to zero preserves the products and both mass intervals on the remaining bits. Take the mean entropy using independent choices of $`00,10,01`$ with probabilities $`1/2,1/4,1/4`$. The average of the two smaller tables' mean entropies exceeds the original by at least $`1/20`$. Iterate to zero bits for the claim. This step allows varying mass at disjoint entries.

If $`d\ge 160\ln(b+1)`$, each projection therefore has at most $`2^{5d/8}`$ members. Indeed the shattering bound gives at most $`\sum_{j\le d/8}\binom dj`$. For the bound, split at the last position. The union of the two traces has shattering dimension at most the original one and their intersection loses at least one. Induct by Pascal's recurrence from the empty ground set, counting the empty family separately. The sum is at most $`8^{d/8}(1+1/8)^d\le2^{5d/8}`$.

A class is contained in the product of its projections. Multiplication bounds its size even with arbitrary correlations. Counting all arrays gives

```math
                     \log_2 M\ \ge\ 3dN^2/8.                          \qquad (2)
```

Take $`d=\lceil 256\ln(2n^P)\rceil`$ for polynomial $`b\le n^P`$ with $`P\ge1`$. This proves the claimed exponent. The same count works with $`d=\lceil 160\ln(b+1)\rceil`$ when the size condition of section 2 holds. With zero error an alternative finite estimate is $`M\ge((3/2)^d/b)^{N^2}`$. Decorate each local subset with an arbitrary disjoint set, giving $`3^d`$ choices. Each projection has at most $`b\,2^d`$ decorated choices by [Kaibel and Weltge's valid-set count](https://arxiv.org/pdf/1307.3543v6#page=3), since each positive factor avoids singleton hits. Multiply as before.

## 4. Outer lifts and simultaneous changes of optimizer

In the full table the class name can specify **one point of $Q$ per selected column**, with the points fixed throughout the class. Any such point has a convex decomposition into vertices usable on every row. If all the corresponding negative losses on disjoint and single-hit entries are at most $`\mu/4`$, the physical factors satisfy section 3. Thus even these lists require (2). In particular the bound holds for a list of single points meeting all the maximizing faces. For an outer lift this uses only the [fixed preimage argument](orders.md#why-no-common-translation-is-required) at `f3effb935e7cd1b30d4b230afdbd4c7a2c67639f`, with no restrictions on optimizer changes or kernel corrections. The negative lift is still charged separately.

There is also a local form. Fix any prescribed pure mask. Make it the pin and $`r-1`$ fillers. It is tight on all the selected words. Its mixture with weight $`\theta\gt0`$ on the arrays gives (1) at scale $`\theta\mu`$. For small enough $`\theta`$ all negative maximizers stay inside the prescribed exposed face, by the strict gaps to finitely many other vertices. To keep a single strict ordering of pair frequencies as well, use the following anchor first.

* Give each used label other than pin and fillers a companion of opposite word value using fresh labels. Pair unused labels as complements too, leaving at least $`r+2`$ fillers. The count in section 2 leaves room, and the pin and its original fillers are unchanged.
* The pin with at most one other nonfiller, or a complementary pair with at most one other nonfiller, is tight under every padding. These masks separate any two distinct label pairs for $`r\ge4`$. To include a given pair and omit a specified outside label, use the pin with one nonfiller when possible, otherwise complete a complementary pair avoiding the excluded label. For two fillers use the pin or a complementary pair if the pin is excluded. There is enough padding to retain included fillers and avoid the excluded one.
* A generic positive average of these masks arbitrarily close to the prescribed pure mask makes all pair frequencies distinct by avoiding finitely many proper hyperplanes. A small common $`\theta`$ on the arrays preserves those comparisons and confines the negative winners to the original face, even on the convex hull of all the resulting mixtures. The individual frequencies are constant across that hull. The small scale may depend on $Q$. The unshrunk estimate of section 2 needs no such dependence.

On this hull identify negative vertices with identical readings throughout. Generic relative interior mixtures have a unique winning class. Different such classes give disjoint exposed faces, since an intersection would contain a vertex. The closures of these regions cover the hull by finiteness. A representative from each class wins on the entire corresponding closure. These representatives meet all array faces, so there are at least as many disjoint faces as required by (2). Extra outer winners do not change a translated column's actual loss.

## 5. Comparisons and replay

The [earlier product of projections](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/menus.md) at `171280db2ffd8a31d1fd7c370c592a261d325e91` gave this exponent with other prices. [OVERLAP](../om-overlap/grid.md) at `939d2bacc2accc1f995ca48e74a1c719db7830c4` packs $`n^{2-o(1)}`$ tests on the mixture cone with an equal-distance grid and uses the generic cell argument. Here a first differing digit and line evaluations give the rank order of packing, and column-dependent losses and fixed marginals are included. [SWITCH](../om-switch/orders.md) at `abe47e4e2c8e31489bbe56b7d865fbd8af47e959` uses complementary labels for the chamber argument and separately records the same fixed-frequency prefix count as [orders.md](orders.md). [DUAL](../om-dual/tags.md) at `a2360fe3b34c1729d0c461fdbe937a8e82c5ae6a` counts more faces without requiring them to be disjoint. All are author comparisons.

I checked [Braun and Pokutta, ECCC revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) for the uniform shift, the earlier entropy proof and [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). The latter count is used only for the alternative estimate. Local program, semantic and scholarly comparisons covered shifted disjointness, affine lines, balanced designs and optimizer covers, including both citation directions for `10.1007/s00453-016-0132-0`, `arxiv:1307.3543` and `10.1007/s00454-014-9655-9`. The arXiv 316 supplement through 29 December 2026, S2AG CS through 10 November and July Crossref snapshot have incomplete citation coverage. The exact journal editions have not been collated. Independent verification and priority remain open.

[Grid.lean](Grid.lean) checks the digit implications, uniqueness and existence of the first differing digit in the stated cases, the off-block zero for any subset of shared positions, the binary balancing identity, the gain constant and the product count given projection sizes. The final lemma adapts `NegativeMenus.productCover` from the earlier product proof. The eight axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The translation to masks, size estimates, complete entropy and shattering arguments and geometry remain hand proofs. [grid.py](grid.py) checks every pair of blocks at four sizes up to $625$ blocks and $`187\,616`$ selected entries for specified arrays, with padding, exact losses, balancing and two adverse variations. It does not enumerate all arrays or give a general rank test.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer
python3 -B "$d/grid.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grid.lean"
)
```
