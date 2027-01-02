# Positive pair arrays where every row distinguishes at most two bits

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate method obstruction.** Even with a free choice of profiles after reading the whole input, the [overlapping columns](selection.md) at `68824fa2d9ff018ec5c13d29ae8bfbf7fbef89f0` miss some genuine inputs. More generally, in **any** additive split into nonnegative word functions of the profiles below, at least one term must see $`\Omega(\sqrt k)`$ rows on an infinite sequence. This holds even when every loss in mode $`01`$ is strictly positive. The proof charges what one term must see, regardless of how many terms are available. A long chain of exact deductions requires a separate test.

## Profiles and target

A profile names a set $I$ of labels. It sees a word through its counts in the cells of equal

```math
 \left(D_v,\ (\mathbf1_{v=i},Y_{iv})_{i\in I}\right),
 \qquad D_v=\sum_{u\ne v}Y_{uv},\quad Y_{vv}=0 .
```

A term may use **any** function of this view. Its coefficients, the row set and that function may all depend on the full encoded input. Each term can choose its own profile, with no restriction on the choice rule. Cell counts include the bits of named labels. A profile can therefore express any test from the predicate list of [the construction](selection.md#a-linear-lift-with-observable-choices) with at most as many names as predicates. Pair entries in this view are decoded integers. Giving each unnamed label an independent identifier would be stronger.

Take $`m\ge3`$, $`G\ge1`$, $`q=Gm`$, $`r=2Gm^2`$, $`k=3r`$, $`n=12r`$. Use $q$ underlying bits, grouped into $G$ groups of $m$. Each label bit in the [grid model](../../../../MODEL.md#the-registered-test) will be a constant, an underlying bit or its complement. Write $`J_i`$ for the number selected in group $i$ and $`g(j)=(j-1)(j-2)/2`$. For a pair array $Y$ write $`\mathcal L_Y`$ for its unnormalized loss. It is linear in $Y$ and equals $g$ of the hit count for a single mask.

We construct a genuine positive integer array $Y$ and a four-edge change $`\Delta`$. Write $`Y^\sigma=K Y+\sigma\Delta`$ for $`\sigma=0,1,-1`$ with a power of two $`K\ge2`$ fitting the fields as specified below.

* On the substituted words the losses are exactly
  $`\mathcal L_{Y^\sigma}=2K\sum_{i=1}^G g(J_i)+\sigma`$. Off this set they are strictly positive.
* The unperturbed and plus arrays are genuine, and the minus array has precisely the former ties as violations. All pair entries are positive throughout. Only four unsigned bits need change to encode either unit step from the tie.
* On these substituted words each named row distinguishes at most two underlying bits. Formally every function of the view on $b$ rows is a function of at most $`2b`$ underlying bits. This holds on all three arrays.

The two scales of interest are $`G=1`$ for the additive bound and many groups for controlling exact reweighting. The interaction within one large mask will be distributed over separate pairs of copies. The extra masks making this possible have zero loss throughout the substitution.

## Making and moving the edges

For each underlying bit $i$ and each $j$ in its group, including $i$, introduce a direct label $`d_{ij}`$ and an opposite label $`\bar d_{ij}`$. Their values are $`x_i`$ and $`1-x_i`$. Call $`c_i=d_{ii}`$ the center, with opposite $`\bar c_i`$. The two labels at each position are twins in the sense of this substitution only.

For each $i$ add an anchor $`a_i`$ of value one, a set $`D'_i`$ of $`m-2`$ private zeros and a further private zero $`z_i`$. Use an additional common pool of $r$ zeros and assign zero to every unused label. There is room since $`2qm+qm+r=5qm\lt k=6qm`$. Let $P$ be a common set of $`r-m`$ pool zeros. For each group include twice the mask consisting of all its centers and $P$. For each bit also include twice

```math
                 \{\bar c_i,a_i\}\cup D'_i\cup P .
```

This last mask hits once or twice. It balances the incident weight of the two center labels and their edges to $P$.

Write $`e_{uv}`$ for one undirected edge. Suppose $`a=c_i`$, $`b=d_{ij}`$ with $`j\ne i`$, and $s$ is a direct label for a different bit. Move an interaction away from $a$ by the following signed change:

```math
             e_{bs}+e_{a z_i}-e_{as}-e_{b z_i}.                        \qquad (1)
```

To do so use the same $`r-2`$ core labels in four masks, namely $`\bar c_i`$ and $`r-3`$ common pool zeros. Complete them by the four pairs in (1), with the indicated signs. Core edges and edges to the core cancel. Each of the four masks separately hits once or twice. All incident sums are unchanged by (1).

For each unordered pair $`i,j`$ in a group, apply twice the move from $`c_i`$ to $`d_{ij}`$ opposite $`c_j`$, then twice the move from $`c_j`$ to $`d_{ji}`$ opposite $`d_{ij}`$. The original edge of weight two between the centers becomes an edge of weight two between the two leaves $`d_{ij},d_{ji}`$. The only other changes are within the edges from bit $i$ to its private zero and similarly for $j$. In particular the surviving edges **between** underlying bits in this signed description form a matching.

Here and below an orbit of a mask means its images obtained by independently switching all direct and opposite labels of each underlying bit it touches. Such switching just complements that bit in the substitution. For every subtracted mask also add a whole orbit with its subtracted multiplicity. This pays every negative coefficient, so the resulting representation is a genuine list of masks with nonnegative integer weights. Each orbit has size at most four and still contributes zero loss on the substitution. Its pair array is invariant under flipping any one underlying bit's labels. A row outside that bit therefore sees identical entries on the two twins at every position of the bit.

## Completing the array

Use these additional masks, again with zero loss on all substituted words.

1. Give every pair positive weight. For two variable labels that are not already opposite copies of a common bit, append the opposite twin of the first. For a pair consisting of one variable label and a zero, or two zeros, append an anchor. In all other cases the current hit is already one or two. Complete with distinct unused constant-zero labels and add the whole orbit. For two direct and opposite labels of different bits, the appended label is still needed.
2. Enforce copies. Within each bit take every pair consisting of a direct and an opposite label. Include the pair padded with $`r-2`$ pool zeros, and also the pair with each anchor padded with $`r-3`$ pool zeros. For each constant zero include a variant of this last mask whose padding contains that zero. Use the same padding choices for all pairs. Put weight $G$ on every listed mask. This list is invariant under each switch.
3. Enforce constants. Fix $`r+1`$ constant zeros. With each anchor take every $`(r-1)`$-subset of these zeros. With two particular different anchors take a padding of $`r-2`$ zeros containing a prescribed zero, for every constant zero. Give all these masks weight $G$.

A word on which every mask in steps 2 and 3 hits once or twice is a substituted word. Indeed at most two of the $`r+1`$ reference zeros can be on, since three fit in one tested subset. Some tested subset avoids both. Hence every anchor is on. The two-anchor tests now force every constant zero off. With constants fixed, the two copy tests force each direct and opposite pair to sum to one, and consequently all direct copies within a bit agree. Thus any other word costs at least $G$ in $Y$. This proves the loss assertions for $Y$.

For the boundary step take those two anchors $`a,c`$ and two of the reference zeros $`f,h`$. With a common core of $`r-2`$ other reference zeros, add the two completions $`ac,fh`$ and subtract $`ah,fc`$. This realizes $`\Delta=e_{ac}+e_{fh}-e_{ah}-e_{fc}`$. The subtracted masks occur in step 3, so $`Y^+`$ is genuine. On every word the change in unnormalized loss is $`(x_a-x_f)(x_c-x_h)`$ in label coordinates, hence at most one in absolute value and exactly one on the substitution. Since $`K\ge2`$, all pair entries remain positive and no other word violates. The ties and unit claims follow.

All masks and weights can be generated in polynomial time. For example step 2 uses $`O(q^2m^2 k)`$ masks and step 3 uses $`O(qr^2+k)`$. Each takes $`O(k^2)`$ additions into the array. Before scaling all integers have $`O(\log k)`$ bits. Take $`K=2^l`$ for any $`l\ge1`$ with $`K\max Y_{ij}+4\lt 2^{dJ}`$, allowing $l$ up to $`dJ-O(\log k)`$. Use fields $`(K Y_{ij}+2,2)`$ at the tie. Increment the first field for a positive edge change and the second for a negative one. All are even before the change. Scaling and encoding use polynomial bit work. The loss statements apply to every encoding, even with cancellations.

**Why two bits suffice per row.** The degrees of the twins agree by the initial balance, the zero incident changes in (1), and the switch invariance of the remaining additions. The four-edge change affects only constants and preserves all degrees. A variable label can distinguish its own bit by being named or by the entries of its row. It can distinguish at most one other bit by the matching. For an anchor or zero, only its own private links to one bit can distinguish any twins. Common padding sees both orientations equally. Therefore all twins outside at most $`2|I|`$ exceptional bits share their respective profile cells. Every such pair contributes one selected label to its cell regardless of the bit. The assertion follows for arbitrary functions of the counts.

## How many rows one contribution must see

At either genuine array suppose the unnormalized loss on the substituted words is a sum of any finite number of nonnegative functions. Each function can use its own profile of size at most $b$. This includes every proposed count column with a nonnegative coefficient, since its loss is invariant under permutations within its cells. The hypothesis can even be weakened to dependence on any $`2b`$ underlying bits per term.

Compare the word with all underlying bits zero to a random word choosing exactly one bit uniformly and independently in each group. For each term the probability of seeing any difference is at most $`2b/m`$ by the union bound. Hence the average term is at least $`1-2b/m`$ times its value at zero. Summing,

```math
              (m-2b)(2KG+\sigma)\le m\sigma .                           \qquad (2)
```

Thus $`2b\ge m`$ at the tie, and even with $`\sigma=1`$ the same integer conclusion holds if $`2KG+1\gt m`$. With $`G=1`$ this requires $`\Omega(\sqrt k)`$ rows **in a single contribution**. It allows arbitrary overlaps and input-dependent choices. It excludes the particular polynomial and quasipolynomial menus in [selection](selection.md). It gives no enumeration bound on a different circuit that chooses many rows together.

**What a replacement law can change.** At the tie, every mask used with positive weight in **any** realizing law has zero loss on all the tied words. Its substituted count has the form $`c+\sum_i b_i x_i`$ with integer coefficients. On each group independently, the variation on singletons and pairs is an integer, and these variations sum to at most one. A group with zero variation has every coefficient zero by comparing a singleton with a pair containing it. On the possible remaining group each coefficient is in $`\{-1,0,1\}`$ by the same comparison. Signs cannot mix. If two nonzero coefficients occur, there can be no zero coefficient, by comparing their pair to a zero singleton. With just one nonzero coefficient, or none, the count already hits once or twice on the whole subcube. Otherwise it is $`J_i`$ or $`3-J_i`$ on some group $i$, since the singleton and doubleton counts must be one and two in some order. Both yield the same loss. Setting just that group empty and taking singletons elsewhere now shows that exactly $`2K`$ units of unnormalized weight must pay for this group's full loss. Changing the law does not eliminate any of the groups.

## Scope and comparison

The [RATIONAL count counterexample](../cc-rational/counts.md#a-common-failure-for-the-two-branches) at `aabdb159be0572738c121f945943f4ce277dc39d` also lets the observer choose rows from the whole input, for a support and a rank rule. Here the projected word hides all but two bits per row, and the functions of the resulting count profiles are entirely arbitrary. The [ADVERSARY tie construction](../cc-adversary/caps.md) at `90a5560f5d045e9281d4c8c43c461e8e15b16d0e` and [unit repair](../cc-adversary/repairs.md) at `e2fb753a16d674711b5401492d15a6cb9fa3ff22` give neighboring inputs with a related trade. The new use of (1) is to move each interaction while adding only masks with identically zero loss on the substitution. I found the related arguments in the shared program index. Priority remains open.

[Views.lean](Views.lean) checks the trade identity, unit bound, finite exceptional-set estimate and aggregation of term bounds under the stated inputs. Use [the same Lean invocation](histogram.md#verification-and-sources) replacing `Histogram.lean` by `Views.lean`. All four axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B hidden.py` here. The [exact check](hidden.py) verifies 30 moves of weight two, incident balance, row exposures on 258 rows, and the loss identity on 88 substituted words in three small configurations. Two include the positive reservoir, the third omits just that optional step. The universal assertions, in particular the classification off the substitution, use the hand arguments. No bound on arbitrary separators or on selectors that break equal profiles follows.
