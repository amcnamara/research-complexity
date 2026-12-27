# One weight versus two adjacent weights

## A single weight repairs the local test

Use the [fixed split and model](https://github.com/amcnamara/research-complexity/blob/673a0d156855b58db1a7f39ce151304c2b2170a7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/fixed.md#conventions-and-forced-decisions) and only the assigned overlap promise. If no minimal true input is missed, reject all proofs. Otherwise suppose **all** missed minima have the same weight $`h\lt p`$. Accept exactly supports of size at most $h$. Every produced support this small satisfies $f$ and contains a missed minimum, hence is itself such a minimum. Conversely all those minima occur and are accepted. Therefore [the local rectangles (2)](https://github.com/amcnamara/research-complexity/blob/41554a79c32d0fcef99a112cf2a4c6370a6785f6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/local.md#what-one-matrix-can-do) with cutoff $`h+1`$ agree at every occurrence. The total upper bound (3) applies, polynomial at constant $d$. The [single-weight identity example (4)](https://github.com/amcnamara/research-complexity/blob/41554a79c32d0fcef99a112cf2a4c6370a6785f6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/local.md#a-sharp-obstruction-even-on-every-proof) still precludes the desired bound at logarithmic $d$.

## Two consecutive weights already suffice for failure at zero

Here is a strengthening of [the two physical cuts](https://github.com/amcnamara/research-complexity/blob/673a0d156855b58db1a7f39ce151304c2b2170a7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/fixed.md#four-essential-arms). Retain exactly its $n=8k$ raw coordinates and $`p=4k+1`$, now with even $`k\ge2`$. The two weights will be $`p-2,p-1`$. Furthermore **every** proof of **every** minimal true input of $L$ will have no repeated label, including minima above the low band.

Use the $`N=2^{k/2}`$ words that are constant on each consecutive pair of positions. All word choices in the construction now range over these words. Grouping positions into blocks of two implements each product by choosing a bit per block and using both positions. Mismatch tests select a block and two different bits there. Inputs themselves remain independent.

* Keep arm 1 generating $F(u,v)$. In arm 2 replace each old mismatch term for $u,v$ by the support
  $`E^+(u,v)=F(u,v)\setminus\{z_{1,u_1}\}`$, $`u\ne v`$.
  Simply include the matching $Z$ choices except at position one in the block products. Let $f$ be the upward closure of arms 1 and 2. Its minima are precisely $F(u,u)$ and the listed $E^+(u,v)$ by the same $X,Y$ containment test. They have weights $`4k,4k-1`$.
* In arm 3 keep $Q$ and its ordinary mismatch contexts generating $`B(w;u,v)`$. Add a single alternative **context** on the other wire of this AND, the product with support
  $`C_*=R'(0^k)\cup Y(0^k)\cup\{r_{1,1}\}`$.
  This uses $`2k+1`$ labels disjoint from every $Q$ proof. With any row its weight becomes $p$. Write $`W_*=X(1^k)\cup Z(1^k)\cup C_*`$. It is false for $f$, since position two has no matching $x,r$.
* For arm 4 produce exactly the $p$-subsets other than $`W_*`$. In the positive prefix recurrence for $H$, keep two classes at each weight, according as no selected label or some selected label is outside $`W_*`$. Start with the empty selection in the first class. Omitting the next label preserves the class. Taking it ANDs the raw label into the proof and moves to the second class if it is outside. OR incoming alternatives and output the second class at weight $p$. The classes are fixed by label identities, with no negative input tests. Each proof selects distinct labels. This arm covers every high input except $`W_*`$.

In an ordinary arm 3 context, $w=u$ gives a strict superset of $E^+(u,v)$. With $`w\ne u`$, distance is at least two, so the crossed support has weight at least $`4k+2\gt p`$ and is false for $f$ by the mismatched position. It contains a strictly smaller $p$-subset accepted by $L$. Thus **none** of the ordinary arm 3 products produces a minimum of $L$. Every other type of proof uses distinct labels. This proves both the stronger multilinearity assertion and exactness of the four-arm OR for $L$. The two kinds of low minimum, $`W_*`$ and the word of all labels outside $X$ again witness that all four arms are essential.

The costs $s,b$ remain $`O(k^2)`$. At $P$ each diagonal is forced and at $Q$ every ordinary crossed entry with $`w\ne u`$ is false for $f$. On the matching entries of $Q$ the support is still the optional $F(u,v)$ seen at $P$. The [coupled argument (1)](https://github.com/amcnamara/research-complexity/blob/673a0d156855b58db1a7f39ce151304c2b2170a7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/fixed.md#why-changing-the-rule-fails) therefore gives

```math
 R_P+R_Q\ge N=2^{n/16}. \qquad (11)
```

Taking arms 1 and 2 OR the ordinary threshold instead gives the cheap redesigned producer as before.

## How much inconsistency would a local completion need?

This is a diagnostic on the same two tables. The assigned rule still requires **zero** disagreement. Allow for this paragraph a separate answer per complete proof, subject to the same soundness and coverage. Let $`h_*`$ count distinct optional **low** supports on which some proof is accepted and some rejected. This is the quantity that can be positive when a test uses a branch identity. Here each diagonal word has a unique arm 1 proof and no other proof. So all $N$ diagonals must be accepted even with this relaxation.

Suppose the two counts together are at most $q$, $`1\le q\le N`$. Mark indices $u$ where any ordinary matching entry at $Q$ accepts for some $`v\ne u`$. At most $`R_Q`$ indices are marked, by the false crosses. Give each marked word its own singleton class. Assign each remaining diagonal to one rectangle at $P$ covering it. This partitions all indices into at most $q$ classes. Each ordered off-diagonal pair within a class gives a different $F(u,v)$ accepted in arm 1 and rejected in every matching ordinary context of arm 3. Therefore with $`N=aq+c`$, $`0\le c\lt q`$,

```math
 h_*\ \ge\ \sum_i N_i(N_i-1)
 \ \ge\ (q-c)a(a-1)+ca(a+1)
 \ \ge\ N^2/q-N . \qquad (12)
```

The middle bound balances the class sizes $`N_i`$ by moving one element from a larger to a smaller class whenever sizes differ by at least two. The last bound is Cauchy–Schwarz. For the two cuts alone the balanced partition attains equality in the integer bound. Accept exactly pairs in a common class in arm 1, all of arm 2, and nothing in arms 3 or 4. This covers every missed minimum. For $`q=2^j`$ use the first $j$ block values as classes. Even inside arm 1, each fixed class gives a rectangle, since both sides must individually use only labels allowed by its prefix. Other internal arms need at most one, as do the grouping ORs and shared leaves. For $`q\lt N`$ this is deliberately **inadmissible** for the ticket by (12).

Compare [TRANSFER's high-support count](https://github.com/amcnamara/research-complexity/blob/7146a594a707ffb867b94b755dbe5694b0e57b26/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/controls.md#a-superpolynomial-contrast-in-the-entire-price). There a diagonal partition forces many different high supports to accept, which one common rule can do. Here it forces disagreements on optional low supports because a second matrix charges for the matching answers. [The earlier tag comparison](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/overlap.md) instead imposes exact acceptance for the whole target under redesign and counts disagreements on minimal words. These are different obligations.

[layers.py](layers.py) checks the altered supports through $n=64$, including the prefix-class counts, and the high-arm recurrence, all four arms and every cube input at $n=16$.
