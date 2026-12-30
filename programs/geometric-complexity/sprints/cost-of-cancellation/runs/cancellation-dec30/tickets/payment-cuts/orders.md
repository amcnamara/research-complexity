# The same graph has a large cut in another order

Use the [projected support, tags and notation](chains.md). We give one choice of the comparison networks there. Compute the physical split **once**, choose representatives on the entire visible list and fix their compatible loads. All gates and all payments remain the same under reordering. In a serial order the peak rank is at most $D$ for large $n$. A different order has a cut with

```math
                   \mathrm{rank}\,P_k\ge(1-o(1))D\log_2 n.             \qquad (14)
```

This holds for **every** choice of those loads, even on just the canonical rows (11). It persists for sufficiently small generic perturbations of the rows keeping all tagged faces. In particular the high peak is an actual transient in a single graph at counting cost. Its existence in some order cannot certify a larger minimum peak.

## 1. The merge and the order

Let $w$ be the largest power of two at most $`p+1`$. In each mode and chain divide the items into full groups of $w$ and a remainder. Compute the part of $`A(t)`$ from a full group for the first $w$ markers $`0,\ldots,w-1`$ as follows.

* Sort the items in increasing order by a fixed network of size $`O(w\log w)`$. Place the markers in decreasing price order by comparing opposite pairs of their list. This works for either sign of $`\mu`$.
* Concatenate the two lists and apply the bitonic merge below. At the final wires compute the affine suffix values of $g$ in the combined list. Route the values back by (12) with $`L=2w`$, traversing the merge and then undoing the marker ordering. We only need returned values on markers. Subtract the marker contribution with $`w-1`$ in place of $p$.
* For any other markers use a separate instance of the sorted formula on the group and those markers. Subtract the corresponding sum over just those markers, an affine combination of the two parts of $`\mu`$. Compute the remainder's contributions for all markers by the same formula. Sum the contributions before taking the length maximum.

No product or independent coefficient for an item–marker pair has been added. Total size per chain is $`O(z\log z)`$ as before. The serial order and (13) are unchanged. For the other order do the initial sorts and forward merges of **all** full groups, and cut immediately. Leave all returns, other marker calculations, length and mode choices and the endpoint computation until later. If a linear expression feeds several consumers its use is free. No maximum is duplicated in passing from one order to the other.

We specify the [Batcher merge](https://doi.org/10.1145/1468075.1468121) to track which inputs can meet. Compare ascending at strides $`s=w,w/2,\ldots,1`$. At stride $s$ compare the wires

```math
       2sa+b,\quad 2sa+b+s,\qquad
          0\le a\lt w/s,\quad 0\le b\lt s.                            \qquad (15)
```

All indices start at zero. After the stage at stride $s$ each subsequence of positions congruent modulo $s$ is sorted. To see this, threshold the original list anywhere. Its ones form a single circular interval, possibly empty or full. On the original positions congruent modulo $s$, the numbers of ones in the two alternating classes modulo $`2s`$ differ by at most one. By induction each of those two classes is already sorted before the stage. Comparing equal ranks places the possible single unequal pair in increasing order at the transition between zeros and ones. This sorts that subsequence. Thresholding commutes with every comparator, giving the assertion on real keys as well. Compare [Savage, Section 6.8, Theorems 6.8.1–2](https://cs.brown.edu/people/jsavage/book/pdfs/ModelsOfComputation_Chapter6.pdf#page=37).

## 2. What crosses the cut

Let $N$ count the indicated forward merge comparators over all full groups, $`H_*`$ their hinge columns on the tag rows and $`B_*`$ the first-load rows of their matched reverse hinges in (12), paired in forward order. There are

```math
 N=Mh\lfloor q/w\rfloor w(1+\log_2 w)=(1-o(1))D\log_2 n.
```

The estimate uses $`w=\Theta(p)`$ and $`w/q=O(1/\log n)`$. From [the exact cancellation formula (2)](cuts.md#1-the-graph-and-the-loads),

```math
                 P_k=-2w H_*B_*+Y,\qquad \mathrm{rank}\,Y=O(D).       \qquad (16)
```

Indeed the only direct coefficients to the matched returns from saved merge hinges, apart from the final sorted wires, are $`-2w`$ on the diagonal of their gaps. In (12) the two returned expressions are affine in the previous tags and the **new** hinge. There is no additional direct dependence there on the saved hinge. All remaining dependence across the cut factors through the $`2w`$ final wires and at most $w$ marker ordering signals per group. The other parts of (2) cost at most $`1+d`$ in rank. This proves (16) even though many direct coefficients obtained by expanding affine operations can be dense.

## 3. Forward pivots on actual arrays

Select every comparator of (15) with $`s\ge2`$ and $`2\le j\le w-2`$, where

```math
                       i=as+b,\qquad j=w-s-as+b.
```

At each stride $j$ runs over the entire marker list, so only $`O(w)`$ of the $`w(1+\log_2 w)`$ comparators per group are omitted in total. We show that the selected columns of $`H_*`$ are independent.

Set $`\mu=2`$ and use items already in sorted order. Put the first $i$ items at $`1-2p`$ and those after index $i$ at $`-1`$. Move item $i$ through the three values

```math
                    \theta_j-1,\quad\theta_j+1,\quad\theta_j+3.
```

These are legitimate tag prices. Reset the anchor charges by (11) each time and keep every other group fixed. They give three rows of the original test list. The item order holds even at the extreme equalities. The merge depends only on the keys.

At the middle crossing price $`\theta_j`$ the item at original position $i$ and marker at original position $`w+j`$ meet precisely in (15). They have residue $b$ modulo $s$ and opposite residues within that class modulo $`2s`$ since their index difference is an odd multiple of $s$. Among original positions with residue $b$ modulo $s$ there are $a$ smaller items at the beginning and $a$ smaller markers at the end. Among the two alternating classes this gives exactly $a$ smaller keys each. The sorted-subsequence assertion places the pair at (15).

Over the whole three-price interval no earlier stage changes the moving key's order against another key in its residue class modulo $`2s`$, except possible equality at the ends. Indeed the only interior marker crossings can be with $j$ and $`j-1`$, neither in that class. Every earlier stride stays in a single such class. The earlier hinge values are affine throughout the interval by continuity, with fixed branches on its interior. Other comparisons of the same stage use disjoint wires. The hinge at (15) is the positive part of the moving difference or its negative. Its second difference with coefficients $`(1,-2,1)`$ is one. Applying these row differences gives a triangular minor with diagonal ones, so $`\mathrm{rank}\,H_*\ge N-O(D)`$. This uses price changes in one group at a time on a common row set. No separate gate count is assigned to different rows.

## 4. Reverse pivots on actual columns

For the very same selected comparator take distinct sorted items, the $i$ earlier ones strictly below $`\theta_j`$ and the later ones strictly above. Choose them away from all markers. Cross just the moving item through $`\theta_j`$ with a sufficiently small step on each side. Other groups can have arbitrary generic prices. The ordering argument above applies, with opposite outcomes at the selected comparison and no change at earlier comparisons. Choose anchor prices so that length $j$ strictly wins in this chain, and choose the mode offset so its mode strictly wins in $F$. All length and mode comparisons can be made strict with unchanged decisions on the two sides. Indeed every successive length increment can be independently adjusted, as can each mode offset. The marker sign is fixed and positive. Set the endpoints equal and strictly above $F$.

All comparisons in the relevant calculations are strict on the two sides. At two distinct ordered keys the difference of returned values is between one and $`2w-1`$ times the gap, since the larger key contributes the whole gap and the smaller contributes zero. Hence the reverse gate of (12) takes its first slot strictly on a forward non-swap, and its other slot strictly on a swap. This also applies to the separate networks with their own list sizes. The endpoint tie is unloaded by (13). The two prices therefore expose unique projected negative vertices. Their positive loads at every strict gate are forced even if a different compatible realization was chosen elsewhere for the same column. To see this, evaluate its payment at this exposing price. The final slack is zero, so every positively loaded slot there must win. Reverse induction using (1) fixes all loads since the sole persistent tie is unloaded.

The selected reverse gate has total load at least one on either side. First consider the **signed** derivative of $F$ with respect to that reverse hinge as a separate variable, fixing the branches at later gates. One of the two returned tags at this step goes to marker $j$ with coefficient $`+1`$ or $`-1`$ on the hinge. All subsequent reverse comparisons along that route act as permutations of tag inputs in this derivative by (12). Only marker $j$ of this chain is used by the winning length. Its group contribution has coefficient one. Thus the signed derivative has absolute value one. Second, by (13) the actual external load on this gate in $`h_Q`$ is the **sum** of the two nonnegative loads from $`P_F,N_F`$. Their difference gives that signed derivative since cutting the hinge output $`h_i=m_i-N_i`$ is equivalent to varying $`m_i`$ with $`N_i`$ fixed. This proves the load bound using the specified split.

All matched reverse gates for earlier forward comparisons have unchanged first loads. Their signs are fixed and their subsequent consumers in the reverse calculation have unchanged choices, including all length and mode decisions. Reverse induction gives the claim. The selected gate's first load changes from zero to at least one or conversely. Thus the two visible vertices must be distinct. Taking these column differences gives another triangular minor, proving $`\mathrm{rank}\,B_*\ge N-O(D)`$.

By the rank inequality for products, (16) has rank at least $`N-O(D)`$, proving (14). The forward minor and the final item-price minor of the serial proof persist simultaneously under sufficiently small tag-preserving perturbations by continuity. We can therefore require the full joint trace directions of that proof too. The column witnesses are fixed independently of these perturbations.

## 5. Finite verification and scope

Run `python3 -B "$d/merge.py"` in addition to [the earlier checks](chains.md#5-small-exact-cases). [The replay](merge.py) uses a single full group with $`p=w-1`$ and $`q=w`$, an insertion network for the initial small item sort, both real signs of the shared price in the scalar test and exactly the merge and return above. It checks both triangular differences, then contracts the mixed differences of the two actual slot losses directly and independently through the crossing expression. Ranks use exact integer elimination.

| Group size | Merge labels | Selected pivots each side | Visible columns used | Mixed payment rank |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 12 | 2 | 4 | 2 |
| 8 | 32 | 15 | 30 | 15 |
| 16 | 80 | 52 | 104 | 50 |
| 32 | 192 | 145 | 290 | 137 |

These column subsets certify lower bounds. The serial guarantee covers the entire visible list. The graph family changes only the order in the comparison of peaks. A different design could erase this particular large cut. The observation preserved after optimizing is the small upper bound for this projected support and the counting lower bound from its exposed faces. The unprojected target supplies additional refinements and is outside the example.
