# Two representatives per count and an explicit subtraction

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [code](sections.py) · [arithmetic](Section.lean)

This is a sufficient test for **every** cut inequality. Success accepts. Failure of the sufficiency test leaves a case to cover elsewhere. A large group can have many different outside interactions and many different internal sums. We pay the excess of a weighted comparison on **split cuts**, even deep in a tree of such groups.

## Records and their meaning

Use [the registered fields](../../../../MODEL.md#the-registered-test) with $s=r$, $k=3s$ and width $w=dJ$. Subtract the two fields on each pair exactly, veto a negative entry, accept the all-zero difference. On the remaining arrays write

```math
 M=2\sum_e Y_e,\qquad H_i=s\sum_jY_{ij},\qquad Z_{ij}=s(s-1)Y_{ij}.
```

So $`M\gt0`$, $H=Mh$ and $Z=Mz$. Diagonals are zero. For any set $T$ put $`a_T=Z(E(T))-H(T)`$. The loss to check is $`MF(S)=M+a_S`$. The same comparisons work after dividing all these quantities by any one positive scale.

Choose a forest of binary trees on the labels, each label a leaf once. A node with leaf set $G$ stores at most $`C\ge2`$ records for each selected count. One record is an actual choice $`T\subseteq G`$, its cost $`a_T`$, its profile $`c_T(i)=Z(T,i)`$ outside $G$, and a subtraction $`d_T\ge0`$. At an outside set $U$ its corrected reading is

```math
             M+a_U+a_T+c_T(U)-d_T.                                \qquad (1)
```

The invariant is simultaneous. For **each** actual choice $`X\subseteq G`$ some convex combination of the stored records of that count reads at most $`M+a_{U\cup X}`$ for **every** outside $U$. The weights can depend on $X$ and the input. There is no auxiliary choice to be guessed at a Boolean corner.

A leaf keeps both possibilities with zero subtractions. For siblings take all pairs of records. Join $`T_A,T_B`$ by union, add their profiles on the remaining outside, and use

```math
      a_T=a_{T_A}+a_{T_B}+Z(T_A,T_B),\qquad d_T=d_{T_A}+d_{T_B}.
```

First substitute for the first child at the original second choice. For each resulting term substitute for the second at the new first choice, carrying along the first subtraction as a constant. This gives the product of the two distributions and proves the invariant before compression. It uses the actual crossing twice as context and **once** as a contribution. All histories reaching the same record share its downstream checks.

## Compression at one node

Within a count, coalesce equal outside profiles by keeping the least $`a_T-d_T`$. Stop if at most $C$ remain. Otherwise take the outside column of greatest range, breaking ties by index. This range is positive. Take the two records $L,R$ at the extremes, breaking ties by least corrected cost and then fixed order. For each record $T$ interpolate on that column, with weights $`p_T,q_T\ge0`$ summing to one. Keep just $L,R$. Replace both old subtractions by the same **total** subtraction

```math
 D=\max_T\left\{ d_T + p_Ta_L+q_Ta_R-a_T+
     \sum_{i\notin G}\big[p_Tc_L(i)+q_Tc_R(i)-c_T(i)\big]_+\right\}.   \qquad (2)
```

Endpoints include themselves in the maximum, so $`D\ge\max(d_L,d_R,0)`$. The positive parts are exactly the largest outside excess of this interpolation over all subsets. Hence its weighted reading after (2) lies below the old corrected reading of $T$ simultaneously on every outside set. This proves the invariant by substitution. See `twoEndpoints` and `compose` in [Section.lean](Section.lean).

At the $b$ roots take all tuples, sum corrected costs and add every actual inter-root crossing once and $M$ once. Require all readings nonnegative, including equality. Taking the roots in turn proves that every true reading dominates a convex combination of these final readings. Equivalently a strict loser forces at least one strictly negative final reading, however small the defect. This holds even on free inputs. On a success all retained records at every node must themselves have nonnegative corrected reading for **all** outside choices. Indeed keep that record, substitute its siblings and the other roots, and carry the inequality up the tree. This fact matters when a subtraction creates a zero.

## Where the bound is exact or affordable

If every subtraction is zero, the least final reading equals the least actual reading since every remaining tuple is real. This happens if at every nonleaf and count either there are at most $C$ distinct raw profiles or the profile and cost together vary on an affine line. In the latter case either the profiles coincide or the chosen column parametrizes that line. The weighted cost and crossing then agree exactly. Even within a group with interactions $`A+B(v_i+v_j)`$ and entries $`C_x+D_xv_i`$ to each outsider $x$, the row sum and the cost at a fixed count are affine in the sum of selected $`v_i`$. All its subgroups inherit the property.

For a different sufficient condition let $`\epsilon_G`$ bound the difference in raw readings of **any** two choices of the same count in $G$ on the same outside set, uniformly in that set. Each interpolated excess, including its cost term, is at most $`\epsilon_G`$ by taking the maximizing outside set in (2). Hence the largest subtraction at this node is at most the sum of the two child maxima plus $`\epsilon_G`$ (`additive` in the Lean file). A true minimum of at least $`\sum_G\epsilon_G`$ over the nonleaves suffices for success, even if every comparison uses positive corrections. One need never compute those sufficient bounds. The test uses (2) directly.

## A family with many split ties

Take $s=2lq$ for $`l\ge1`$ and $`q\ge4`$. Use $s$ rare options in $l$ pairs of groups of size $q$, plus $s$ markers and $s$ fillers. In each group take the scores $`v_i=2i-q+1`$ for $`0\le i\lt q`$ and put $`A=4q^2`$. Give each option pair the following weight.

```math
  W_{ij}=\begin{cases}
      A+v_i+v_j & \text{same group},\\[0pt]
      A-\frac{q-2}q(v_i+v_j)+v_i v_j & \text{partner groups},\\[0pt]
      A & \text{otherwise}.
   \end{cases}
```

All are positive. Each option row sums to $(s-1)A$, since the two linear contributions cancel and partner scores sum to zero. Complete each pair with one uniform marker and uniform fillers. Add the same total mass again on two uniform markers and uniform fillers. The pair data have full support and no compulsory single hit in any fixed cell of a mask. Every option has mean $1/s$. The option rows off their mutual pair are distinct, including between different groups, as witnessed by the varying within-group entries and partner slopes. Indeed the partner slope is $`v_i-(q-2)/q`$, which cannot equal one for integer $`v_i`$. A group and its partner are dependent, with nonconstant interactions in both directions.

Take all markers and any single option. There are always one or two hits, at mean $3/2+1/s$. After clearing to integers, increase by one the pair of option zero with a filler and the pair of option one with a marker. Decrease the two opposite pairs by one. All row sums are preserved, but the cut with option zero loses one unit. The center accepts at equality and the neighbor fails.

Use three trees for options, markers and fillers. Join paired groups first above the group level. Every node within a group has the affine property above. Every union of entire partner pairs has a profile determined by count, as do all marker and filler nodes. Thus $C=2$ works through arbitrarily many levels. For the specified labeling a fixed tree suffices. A circuit trying all $q$ with $`2q\mid s`$ and taking the OR of successes covers every displayed shape. Each mean and pair weight has polynomial bit length by direct counting. Clearing even the uniform completions costs $`O(s+\log s)`$ bits using the two filler binomials and the few group and marker denominators. [The replay](varied.py) exercises nontrivial interior interpolations and both signs of the boundary test.

## Physical cost

Write $K=C(k+1)$. There are fewer than $2k$ nodes with at most $K$ retained and $`K^2`$ incoming records each. There are at most $`K^b`$ final tuples. The forest may depend on the whole input through a charged deterministic circuit. A concrete default groups labels with equal rows off their mutual pair, by first representative in increasing order, balances each group and balances their list. Equality is transitive by symmetry of the three mutual entries. Another choice sorts increasing $`H_i`$ and splits at specified positions. Both take polynomial work. Use indexed arrays and multiplexers for every data-dependent read, including selection of the endpoints. No trial of all partitions is included.

A common denominator for all subtractions at a node is the product of the child denominators times the product of the positive integer ranges in (2) over the compressed counts. Pad unneeded factors by one. Each range and each raw profile sum or cost takes $`O(w+\log k)`$ bits. There are $`O(k^2)`$ factors in the entire forest. Subtractions in magnitude grow at most additively by the preceding bound with the trivial raw variation $`2(M+\sum_i H_i+\sum_e Z_e)`$. For all intermediates, including cross multiplication, it suffices to use

```math
       B=O\big(k^2(w+\log k)+b\log(2K)\big)
```

bits. No recursive product of denominators of different records at the same node is necessary. Use common-denominator numerators, scaling with the other factors by products omitting one range at a time.

One loose Boolean size bound including either default forest is

```math
       O\big(N+(k^{10}K^6+k^5 K^b) B^2\big).                       \qquad (3)
```

For instance, scan every pair of incoming records for equality and domination in each count, then all columns and candidates for each range, bill and retained slot. Raw sums can scan all $`k^2`$ pairs. Even scanning $O(kK)$ predecessor slots per incoming pair for both reads and rescanning $`O(K^2)`$ candidates for each output slot fits the first term. At the end read tuples in a fixed padded order, checking presence bits and computing all pair contributions directly from the selected labels. Unavailable slots never impose a test. Each integer operation uses schoolbook circuits of size $`O(B^2)`$. Fixed loops with binary counters generate the gates and wire indices in time polynomial in (3), including generation of the grid width by integer powers and bit lengths. Any extra forest selector or OR over multiple forests is charged separately.

Use the input box, four inequalities per AND (two upper, one lower and nonnegativity), and equations for NOT, constants and the one output. The count is at most $2N$ plus four times the gate count after conversion to AND and NOT, with constant-size coefficients. All logical choices are forced by the same corner, including the branch of an OR. Thus this sufficient branch has polynomial physical cost for polynomial $C$ and bounded $b$, or quasipolynomial cost for quasipolynomial $C$ and polylogarithmic $b$. Nothing in this accounting proves coverage of all genuine inputs.
