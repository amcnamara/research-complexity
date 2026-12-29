# Join the middle weights with small lists of prefix solutions

**WINDOW · circuit · candidate.** For the [central test (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement), take $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`M=16P`$, $`16\le g\le\ell`$, $`h=g`$ and $`m=M+2g`$. Fix the binary matrix with ordinary columns $`B_1,\ldots,B_{2M}`$ and a marked vector $t$ of height $m$. The input is only the ordinary mask $T$. On
```math
         M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le7g
```
there is one deterministic nonuniform circuit for $`[t\in\mathrm{span}(B_T)]`$ with **only binary AND and OR**, of size
```math
                    M^5\,2^{37g+O(\sqrt{\log_2 M})}.                    \qquad (3)
```
Inputs, wires, constants, fan-out and depth are free. No ranks, witnesses, signs of mask entries, validity bits or layer numbers are supplied. Both answers are required, with zero error. The three global conditions in (1) are permitted without further assumptions. In fact this construction uses just the upper nullity bound and the weight interval. Even the lower bound on nullity is unnecessary.

## Why an incorrect guess is dangerous

At any exact weight $a$ one can supply the sign zero of position $i$ by the positive threshold that there are at least $a$ ones elsewhere. Together with the original bit these signs permit ordinary two-rail elimination in $`O(M^3)`$ gates. At every higher weight all those apparent zero signs are high, including at every one. A count guard $`[|T|\ge a]`$ leaves this problem intact. Consequently a successful lower-weight guess needs a stronger soundness argument.

The replacement keeps possible **prefix solutions**. An understated count at one prefix need not identify which enabled columns were missed there. On the actual input all solutions from those guesses belong to the same larger system, which has bounded nullity after a change of equations. This common space controls how much data are stored.

## Parameters and fixed choices in one trial

Put $`n=2M`$, $`A=M+g-1`$, and set
```math
 \begin{aligned}
 u&=\lceil\log_2(n+2)\rceil,\quad r=\lceil\sqrt{20u}\rceil,\quad b=7g+r,\\[0pt]
 d&=b+6,\qquad q=g+b+d+6,\qquad p=16u+1 .
 \end{aligned}
```
There are three kinds of constants, sampled here just to prove existence. All their entries are independent fair bits.

1. Take a matrix $C$ of shape $`A\times m`$. Put $`D_i=CB_i`$ and $`t'=Ct`$.
2. Take $p$ matrices $`E_j`$ of shape $`A\times d`$. A prefix may use any one of these lists of auxiliary columns.
3. Take $p$ linear maps $`H_l:\mathbb F_2^{n+d}\to\mathbb F_2^q`$. They will label vectors by short binary strings.

Use the same choices throughout one trial. Let $\mathcal R$ be the list of $`t'`$, zero, every $`D_i`$ and every column of every $`E_j`$, retaining duplicate names if convenient. It has $`O(M)`$ entries. All these are public constants. For any matrix or vector the notation $`[w]`$ on the left or in a subscript on row data means restriction to the first $w$ rows.

## The true sets for the analysis

Fix a lower layer $`a\in[M,A]`$. At prefix $`1,\ldots,i`$ and guessed count $`0\le w\le a`$, impose the increasing guard
```math
             |T\cap[i]|\ge w,\qquad |T\setminus[i]|\ge a-w.             \qquad (4)
```
It includes a prefix count and a suffix count, from shared positive tables. If $`|T|=a`$, the only live count is the exact one at every prefix. On all masks of the promised sizes, **every** live count satisfies
```math
                    w\le |T\cap[i]|\le w+g-1 .                          \qquad (5)
```
A mask below $a$ has no live root at the end.

For a live pair and auxiliary choice $j$, define the linear map on vectors $`(x,z)\in\mathbb F_2^{n+d}`$ with $`\mathrm{supp}(x)\subseteq T\cap[i]`$ by
```math
               (x,z)\longmapsto (Dx+E_j z)_{[w]} .                     \qquad (6)
```
Write $`S(i,w,j,R)`$ for the fiber at $`R_{[w]}`$, for $`R\in\mathcal R`$. These are mathematical sets of solutions on the **actual enabled prefix**. Nothing in (6) asks which $w$ positions a computation kept. The following three properties suffice for this one mask, simultaneously at all pairs satisfying (5).

* The rank of the real columns through row $w$ on the enabled prefix is at least $`w-b`$.
* For each pair some $j$ makes (6) onto. The choice can change with the pair.
* At every pair and for **each** $j$, strictly more than half the $`H_l`$ are injective on the kernel of (6). The good maps can change with the pair and $j$. Such a map is injective on **each** fiber, without requiring it to separate different fibers.

The circuit never tests any of these properties or selects a certified good choice.

## A positive table with two distinct guarantees

For each $`a,i,w,j,R,l`$ store a table over $`\alpha\in\mathbb F_2^q`$. A row has a presence bit and, for each of the $`n+d`$ coordinates, one flag for each of its two possible values. The exact row of a set $S$ records presence of any vector in $S$ labeled $\alpha$ by $`H_l`$, and existence of such a vector with the indicated value for each flag. All flags of an empty row are zero. Order tables entrywise. Throughout the calculation require the following.

1. On a promised mask and a live pair, the stored table is **at most** the exact table of $`S(i,w,j,R)`$. On a dead pair all entries are zero.
2. If $`|T|=a`$, at the live pairs it is also **at least** the exact table.

An upper bound is on separate bits. In particular it does not assert that an arbitrary choice of a value in every coordinate of a colliding row gives a solution. If the labeling is injective on the kernel, every nonempty true row has just one possible vector. A stored row below such a table, when present and complete in every coordinate, then describes exactly that vector. A row with missing coordinate flags can be suppressed by AND with the OR of both signs for each coordinate, and with presence. This costs linear size per row and never loses a represented complete vector.

At $`i=w=0`$ initialize exactly with $`x=0`$ and all $`2^d`$ choices of $z$, for all names, subject to (4). Other indices at $`i=0`$ are dead. For every next state take the OR of two branches and apply (4) to every bit.

* **Skip.** Copy the table of $`i-1,w`$ unchanged. All vectors are already padded to ambient length. This branch is allowed even if $i$ is enabled.
* **Include.** If $`w\ge1`$, require the input bit of $i$ and use $`i-1,w-1`$ as the old pair. Use the update below. Otherwise give zero.

Use all names and lists in both branches. A dead source, with every presence zero, contributes nothing. On an exact-layer live path the appropriate branch has a live source. For soundness, skipping always copies a subset of the allowed vectors and inclusion can only use a genuinely enabled variable. In particular one need never feed the assertion that position $i$ is disabled.

## Changing the auxiliary columns in a single step

Fix a destination list $j$, name $R$, and an old list $k$. Choose a bit $\lambda$ and a vector $`c\in\mathbb F_2^d`$ by parallel enumeration. The intended new value of $`x_i`$ is $\lambda$ and the new auxiliary vector is $c$. On the first $`w-1`$ rows we want the old real coordinates with **old auxiliary vector zero**, at the right side
```math
                         R+\lambda D_i+E_j c .                         \qquad (7)
```
This is the sum of the name $R$, optionally the name $`D_i`$, and at most $d$ further single-column names. We always include the term $R$, even for the zero name.

At one fixed old label map $`H_l`$, add the old tables for these names, one at a time. To add two tables enumerate pairs of labels $\alpha,\beta$. Send the pair to label $`\alpha+\beta`$ by linearity. Demand both complete presences. For a coordinate give sign $s$ by OR over the two pairs of signs with sum $s$ of the AND of their flags. Gate by complete presences and OR into the indicated output row. The cost per table addition is $`O((n+d)2^{2q})`$. A chain of at most $`d+1`$ additions suffices. In particular there is no enumeration of a tuple of $d$ labels.

At a good old map all intermediate partial sums are in the fiber of (6) at their respective partial right sides, with the old pair and list. The map is injective on every such fiber, even though a partial right side might have no name. Induction shows that every retained complete row encodes a genuine partial sum. Indeed at each addition, all contributions to the same label are the **same vector** by the fiber property. This justifies the coordinatewise OR. On the exact layer, adding the exact input tables this way retains every actual sum.

For each resulting complete row require all old auxiliary values zero. Replace them by $c$ and write $\lambda$ at coordinate $i$, formerly zero. Test the single new equation in row $w$ of (6) for the new list and target. Send the surviving vector to each new map's table at the label it computes. On a complete vector any fixed linear bit is computed on both signs by a chain of binary parity steps using only AND and OR. Computing a label, testing its equality to a fixed string and routing coordinates this way is positive in the table bits. **All outputs require the complete presence of a source row**, even for a constant equation. OR over the enumerated $\lambda,c$ and all source rows.

For each individual destination table bit take the strict majority of these results over the old maps $l$, **before** the OR over old lists $k$. Implement by positive threshold tables. There is no need for any common good majority across lists. Nor is there a need to know the good maps. For a good map all sent vectors are true destination solutions because (7) enforces the first $`w-1`$ equations and we checked the last one. Therefore every bit exceeding the true destination table is zero in a majority. The majority is bounded above by that table. Taking the OR over old lists preserves the upper bound, even if an old map (6) was far from onto. The skip and inclusion rules now prove guarantee 1.

For guarantee 2 take the true count and the actual inclusion branch if $`i\in T`$. Choose an old $k$ for which (6) is onto. Given any destination solution, erase its new coordinate and set old auxiliary values to zero. The remaining vector lies in the old fiber at (7). It is a sum of old solutions for the listed terms. Choose arbitrary preimages for the terms after the first, and add them to that remaining vector to obtain the first preimage. This also works for repeated names and gives the requested sum in characteristic two. Every good old map passes this vector through all additions and sends the destination solution to **every** new label map, including colliding ones. Thus every required flag survives the majority at this one $k$. If $`i\notin T`$, skip alone copies all solutions. Induction proves guarantee 2.

## The one final decision

At $`i=n,w=a`$ use one fixed auxiliary list, say the first, and name $`t'`$. For each label map test whether any complete row has $`z=0`$ and satisfies **the original equations** $`Bx=t`$. Use both signs of each linear form computed from the flags as above. Take the strict majority over label maps. On a negative any good map gives only genuine vectors supported in $T$ and hence no accepting row. On a positive of weight $a$ any actual solution gives a complete accepting row for every good map. The check of the original equations removes any need for $C$ to be invertible. OR over $`M\le a\le A`$. On a negative every putative low-layer computation has been bounded, including when all its naive complementary rails would have been high. On a positive its exact layer suffices.

## Simultaneous guarantees and deterministic wiring

Fix **one** promised $T$. On an enabled prefix of size $s$, the original column rank is at least $`s-7g`$ since a dependence extends by zeros. Given a basis of that span, its images in the first $w$ rows of $C$ are a uniform binary rectangle of shape $`w\times d_0`$, $`d_0\ge s-7g`$. For a uniform $`i\times j`$ rectangle with $`i\le j`$, the probability that rank is below $`i-r`$ is at most $`4\cdot 2^{-r^2}`$. Indeed, if $`r\le i`$, union bound over $r$-spaces in the left kernel. There are at most $`4\cdot 2^{r(i-r)}`$ choices by counting ordered bases and using $`\prod_{\nu=1}^r(1-2^{-\nu})\ge1/4`$, and each is killed with probability $`2^{-rj}`$. For larger $r$ the event is empty. Transpose when appropriate. Thus for $`w\le s\le w+g-1`$ the first property fails with probability at most $`4\cdot2^{-20u}`$ per pair. There are at most $`2^{2u}`$ pairs for all anchors together.

Condition on a good row choice. At each pair at most $b$ dimensions need to be filled for surjectivity. In the quotient, the $d$ extra columns of any one list are independent uniform samples. A union bound over nonzero functionals gives failure probability at most $`2^{b-d}=1/64`$. All $p$ lists failing has probability at most $`2^{-6p}`$, per pair.

For every fixed choice of the lists the kernel in (6) has dimension at most
```math
                 s+d-(w-b)\le g-1+d+b=q-7 .
```
A map misses injectivity there with probability at most $`2^{-6}`$ by union bound over nonzero vectors. The chance that a majority of the $p$ maps miss it is at most $`2^p 2^{-3p}=2^{-2p}`$ at each pair and list. No independence between different pairs is assumed. Therefore the probability that **any** of the three properties fails on $T$ is at most
```math
             2^{2u}\big(4\cdot2^{-20u}+2^{-6p}+p\,2^{-2p}\big)\lt1/16
```
for all sufficiently large orders. One trial is a single monotone circuit once its constants have been drawn. Take $`2n+1`$ independent trials and compute their majority. For each promised mask its failure probability is at most $`2^{2n+1}(1/16)^{(2n+1)/2}=2^{-2n-1}`$. Union over at most $`2^n`$ masks proves the existence of fixed wiring exact on every required mask. This last majority is across **whole decisions**. Earlier majorities are inside each decision. No random bits or auxiliary advice about a mask remain.

## Gate price

One prefix and suffix threshold table pair costs $`O(n^2)`$ gates and suffices for (4) in all trials. There are $`O(g M^2)`$ states including all anchors, and $`O(M)`$ names per state. Per destination name the following bounds include the actual data routing.

* There are $`p^2`$ ordered list pairs and $p$ old maps. Each has $`2^{d+1}`$ choices of new coefficients. The partial sums cost $`O((d+1)(n+d)2^{2q})`$ for each such choice.
* A test and redistribution from $`2^q`$ old labels to $p$ maps, each with $`2^q`$ labels, costs $`O(p(q+1)(n+d)2^{2q})`$ for that choice. This allows direct equality tests, conjunctions for all flags, OR trees, the update and the new equation. In particular the transition does **not** multiply two variable matrices of order $M$ per right side.
* Separate majority tables of size $`O(p^2)`$ per routed bit and OR over lists, skips and all guards fit the same bound with polynomial factors in $u$. All intermediate signals are reused with free fan-out. There is no call to a signed decision primitive.
* Rechecking $m$ original equations on each final row costs $`O(gp2^q M^2)`$ per trial over the anchors. The final majority of whole decisions uses $`O(M^2)`$ gates.

Since $`p,d,q,g=O(u)`$, the result including $`2n+1`$ trials costs
```math
           O\!\left(M^5 u^{O(1)}2^{d+2q}\right),\qquad
                    d+2q=37g+5r+30 .
```
This proves (3). At $`g=\lfloor\ell/128\rfloor`$ or any diverging smaller width we have $`s=O(M^{11/2})=o(P^6g^2)`$. More generally for $`g\le c\ell`$ the bound is $`P^{5+37c+o(1)}`$. One can fix any $`0\lt c\lt1/37`$ for the literal eighth-power comparison. Nothing requires a polynomial degree growing with the requested saving.
