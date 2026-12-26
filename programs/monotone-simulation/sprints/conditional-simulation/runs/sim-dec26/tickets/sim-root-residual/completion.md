# Which parts of the numerical test can be removed?

Use the [balanced comparison](balanced.md#a-problem-on-the-seed-alone) under the two stated circuit premises, with true size $l$, false size $`q=l+g`$, $`1\le g\le s=r-1`$, $`r=\Theta(L)`$, $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`\tau=\log_2\ell`$ and $`\lambda=\log_2\log_2 m=\tau+O(1)`$. All bags in this note are sets of whole physical terminal blocks. Write the base-two log of their raw cost as

```math
 c(S)=\sum_{j\in S}\log_2\binom{a_j+g_j}{g_j}.
```

There are three different simplifications. The first applies to both versions of the raw criterion. The second is an equivalence for the basic version. The third uses additional comparisons among ordinary refinements and applies even with refinements on both sides.

## A small gap makes the entire terminal affordable

Suppose $`c(S),c(T)\le ML`$ and the union $`U=S\cup T`$ leaves gap $`h'=g-g_U\le\alpha L/\lambda`$. The log cost on **all** blocks is bounded by

```math
 c([B])\le 2ML+\log_2\binom{k+s}{h'}
 \le (2M+3\alpha/2+o(1))L .
 \qquad (1)
```

Indeed recording the actual positions of the $`h'`$ deletions in the remaining high blocks determines the choice there. For $`h'\gt0`$ use $`h'\log_2(\mathrm e(k+s)/h')`$, increasing up to $`k+s`$. At the upper endpoint the logarithmic factor is $`(3/2)\tau+\log_2\lambda+O(1)`$ since $`k=\Theta(L\ell^{3/2})`$. For zero remaining gap there is no extra cost. A single bag is the special case $`T=S`$. This argument needs no balance of individual blocks.

Consequently, when comparing existence of polynomial prices, one can drop the small-gap test entirely. Whenever any such comparison could use it, the full bag fits after a **fixed** increase of the capacity exponent. No offered full word can be a genuine true extension, since it would be contained in the false terminal. Thus that bag gives advantage one. Otherwise the gap test was inactive. This works for the optional subclass and cover versions as well. It uses the raw cost. A test that charges only already pruned offers need not satisfy (1).

## One high word and only positive packings

Here use the **basic** raw criterion. Take every low in the complete domain, with no optional subclasses, covers, or deletion of offers by a new graph. Keep the simultaneous matching requirement. For given numerical prices it suffices to include **all** bags of cost at most the largest allowed log capacity. There are at most $`2^{O(L)}`$. Restricting a surviving family to a smaller menu preserves survival, including when the smaller menu repeats indices. Conversely if every high fails, the all-bag test accepts all lows and rejects every high. If some high survives the largest menu, put the negative law there. The numerical lower guarantee is zero for all smaller menus regardless of the law on the nonempty low domain. This last argument is about the guarantee and does not predict the actual output of gates away from their promises.

The following test is equivalent to the uniform basic criterion of [the execution assertion](balanced.md#equivalence-with-a-test-on-actual-rows). Fix the same individual bound $`b_0`$. We ask whether for some fixed $`\zeta,H,M,D,J`$ and all sufficiently large lengths one can **exclude** the following data.

* Take items 1–3 of [the seed problem](balanced.md#a-problem-on-the-seed-alone) and a **single** high word $y$ of the prescribed profile containing $C$ inside $`C\cup E`$ with $`h(y\cup W)=0`$. Here $h$ is the increasing seed. No positive test at another weight is required.
* In each bag of cost $`c(S)\le ML`$ give a nonempty set of low-count subwords of $`y|_S`$. For every chosen value and every other bag give a chosen partner there agreeing on the intersection.
* At each chosen value and each of the specified matched pairs, with union $U$ and exact low projection $z$, there are **more than** $`n^J`$ minimal true words of the low profile realizing $z$, at mutual distances greater than $`DL`$ outside $U$. They contain $C$ and use no positions outside $`C\cup E`$. Different specifications may use different families.

Call this the positive packing condition on one high word. It asks for no other high words, no high packings, no tests of the remaining gap and no supplier. Only polynomial lists of witnesses are needed to exhibit the data at any fixed prices, since even the **product** of the counts for two particular bags is bounded by $`n^{2M}`$.

**Exclusion suffices.** Project an actual remaining comparison to the seed data as in [the restriction](balanced.md#from-the-seed-to-actual-executions), taking $`\eta\le\zeta`$ and $`P=4H`$. Any high surviving the all-bag positive test at these prices supplies exactly the forbidden data, up to restoring fixed positions. Thus absence proves perfect separation at these prices. The argument only needs the actual false root containing the high terminal and the common stock. In this direction no extended trace is needed.

**Conversely, completing the negatives.** Suppose exclusion fails at every choice of constants. Fix any proposed basic prices, a fraction $`\eta`$ and a start allowance $P$. Let $`M_0,D_0,J_0,\alpha`$ bound their raw exponents, distance factors, packing exponents and gap factors respectively. Increase these constants slightly to absorb roundings. In the failure of exclusion use

```math
 \zeta=\eta/16,\quad H=32(P+1),\quad M\gt 2M_0+3\alpha/2+1,\quad\space
 J\gt J_0+1,\qquad D\gt 32(D_0+J_0+2).
 \qquad (2)
```

Take the data at an arbitrarily large such length. Restrict the menu to costs through $`M_0L`$. No individual bag or matched pair in this restriction leaves gap at most $`\alpha L/\lambda`$. If one did, (1) would have put the full bag in the original larger menu, where it has no possible true extension.

Take $`2b_j`$ fresh positions from $W$ in each changing block $j$, grouping them in $`b_j=a_j+g_j`$ pairs. More precisely enlarge the block by those positions, using disjoint allocations, and remove them from the common stock. Write $`E',W'`$ for the enlarged region and reduced stock. Costs and the displayed low and high counts have not changed. Only $`O(k)`$ stock positions are used, so $`|E'|\le\eta m/8`$ and $`|W'|\ge16(P+1)m/\lambda`$. Let $`Q=y\cup W`$. This single pool is false.

At a retained specification on $U$, two of the separated low words alone imply

```math
 d_U=\sum_{j\notin U}b_j\ \ge\ \sum_{j\notin U}a_j\ \gt\ DL/2 .
 \qquad (3)
```

The sums here are over the changing blocks. Stable bits contribute no distance. Keep $y$ on $U$ and on the stable positions. In each other changing block take one position from each fresh pair. Every resulting high word offers the same $z$ and lies in $Q$ even after adjoining $`W'`$. The choices give a binary cube of dimension $`d_U`$ with distances doubled. A maximal subfamily at binary distances above $`\lfloor d_U/4\rfloor`$ has at least $`2^{d_U/8}`$ members. Indeed balls through that radius have size at most $`(4\mathrm e)^{d_U/4}\le 2^{7d_U/8}`$ by the binomial sum. Equations (2)–(3) give more than $`n^{J_0}`$ actual negative alternatives at terminal distances above $`D_0L`$. This works at every retained specification. The alternatives for distinct specifications need not agree.

Use the positive test OR of positions outside $Q$ for [the two caps](stationary.md#two-caps-give-the-converse), including all the new high alternatives and the original $y$. The replay and [balanced assignment](balanced.md#from-executions-to-the-seed) with $`E',W'`$ realize these and every indicated low under a single supplier. Its degree is bounded independently of the packing, distance and capacity constants in (2), since the supplier does not list the words. This fixes a sufficient supplier degree **before** asking for the proposed uniform prices. Every integer start in [the dense interval](balanced.md#from-executions-to-the-seed) gives the same comparison on terminal words. It exceeds the entire allowance of exceptional starts.

Use a fixed low law, for example uniform on the union of the chosen witness lists, and put the high law at $y$, lifted at each start. All smaller menus have simultaneous survival on this same high, now including **both** packings and the gap. If desired, give all the high alternatives positive mass of total less than half the proposed inverse-polynomial advantage, keeping the rest on $y$. This gives the same failure of the lower guarantee, with all lists in the supports. Thus the basic criterion implies exclusion.

These constructed samples are easy for arbitrary positive separators. The OR outside $Q$ separates them. They are even easy with positive subclasses. Split the lows by an outside position and include that singleton **block** in the corresponding comparison. The balanced raw price for a single block is polynomial by $`m^{a_j}=n^{o(1)}`$. No high in $Q$ offers a genuine projection there for that class. This explains why completing the negatives around one word does not decide the refined problem.


## Refinements selected after a projection

There is a separate reduction on the **same instance and laws**. It requires one additional round of comparisons with singleton bags. It replaces the negative packing guards by positive packing guards on smaller positive classes. It gives a sufficient test with a potentially smaller survival event. It does not assert equivalence with a menu whose refinements are fixed before the projected value is known.

Fix one exact retained value or matched pair $z$ on the blocks $U$. Use every positive class $`\mathcal A_{z,i}`$ and every negative class $`\mathcal N_{z,j}`$ in [local (1)](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#restrict-both-sides-by-the-same-projection), including the option of one unrestricted class. Since all the high words here offer $z$, we can pin the blocks of $U$ to it. Call the residual weights $t$ and $`t+h'`$. Keep fixed $`e=\lfloor D_0L\rfloor`$ and $`K=\lceil n^{J_0}\rceil`$. On the positive side of the new test use the distance cutoff

```math
 e_+=2(2e+r).
```

For each $i$ retain the original positive packing requirement, strengthened to this cutoff. Also allow a polynomial list of covers of $`\mathcal A_{z,i}`$ by polynomially many ordinary pieces per cover. The tests of membership may depend on $z$. For $y$ to use this $i$, **each** cover must have **one** piece satisfying both conditions below.

1. Its low residuals have more than $K$ members at distances above $`e_+`$.
2. In **every** remaining physical block some projection of that same piece is a subword of the high word on that block. Different rows of the piece can witness different blocks.

These conditions use only low extensions and physical offers. To implement a cover, OR over its pieces. On a piece with a failed packing use the positive-side ball guard accepting that piece and rejecting **all** negatives offering $z$. For a piece with the required packing, use AND over remaining blocks, OR over offered singleton projections, of an ordinary existence test for a low row of the piece realizing the singleton. This is positive on the supplied signs of the two projections. On a low input use its own piece and its own projections. On a high with a simultaneously good list every accepted cover has the indicated piece. AND the cover gates within each $i$ and OR over $i$ at the original entry comparison, including the original positive-side test. Apply the usual descending matching to these modified entries. There is no free sign or piece label on the data.

**Simulating every former high packing requirement.** Consider a negative class at $z$ with packing at most $K$ at distance cutoff $e$. Choose at most $K$ residual members whose balls of radius $e$ cover it. For each centre $A$ on that list use the following separate cover for **every** low class at $z$.

* Put all residuals $x$ with $`|x\setminus A|\le e`$ in one piece. They have distance at most $`2e+h'`$ from $A$ since $`|A|=t+h'`$. Thus its diameter is at most $`e_+`$ and the piece fails condition 1.
* For any other $x$ take the first $`e+1`$ positions of $`x\setminus A`$ in a fixed order. Partition by their histogram over remaining blocks. There are at most $`\binom{B+e}{e+1}=2^{O(L)}`$ choices for $B$ total blocks, with no such piece if too few positions exist. In the piece of histogram $b$, each low word uses at least $`b_j`$ positions outside $A$ in block $j$. For condition 2 to hold it is necessary that the high residual also have at least $`b_j`$ such positions there, **for every block**. Summing gives at least $`e+1`$ outside $A$, impossible for any high residual in the ball around $A$.

Consequently if $y$ belongs to any negative class with small packing, the cover from one of its centres fails for every $i$. This gives the same implication as requiring that **all** negative classes containing $y$ have large packings. Use a trivial cover for unused indices. One can also include any other polynomial family of centre choices depending on $z$. On a surviving high, each such choice must leave a piece with a large positive packing and simultaneous singleton offers for its histogram. No claim of joint realization by a single low word is made.

**Price.** The list of centres as a function of $z$ is paid. On a small class select a padded list of up to $K$ centres with flags and realizing rows, using a universal row to check coverage. The small-packing bit can itself be computed by complementing the existence of $`K+1`$ separated rows. Use a prefix selector for a valid list on the small side, allowing an empty list on an empty class. These are a fixed number of nested quantified blocks on polynomial length descriptions. Computing the pieces, testing positive packings and selecting the corresponding ball guards add another fixed number. The [quantifier price and evaluator](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#circuit-and-price) apply, with dual signs only on projected values. Let $H$ bound one such signed comparison including the evaluation. In the parent slot price multiply this local cost by at most

```math
 O\left((1+I)(1+J)(1+K)\left(1+\binom{B+e}{e+1}\right)(1+BR_0)\right),
 \qquad (4)
```

where $I,J$ bound the two class counts and $`R_0`$ is the common slot range enlarged for the $B$ singletons. For singleton capacities one can use $`m^{b_0\ell^{3/2}}=n^{o(1)}`$. Forcing the signs of a possible singleton value uses the earlier count graph. In fact these singletons could even be explicitly enumerated. Thus the price remains polynomial without multiplying by the total number of possible $z$ or by the number of laws. For the basic criterion this simulation adds a choice of low piece **inside** a projection comparison, which is why the earlier one-word equivalence and this implication have different scopes.


## Verification

[Completion.lean](Completion.lean) proves the full price implication given the component bounds, the order implications, the room for packing, histogram summation, and the numerical near and far alternatives. [completion.py](completion.py) checks 20,736 suffix cost inequalities, 698,027 doubled distances, the binary ball bound through dimension 600, and 4,455 histogram failures with separate low witnesses permitted for each block. These are finite controls. The asymptotic estimates, lifting and selection arguments are hand proofs. Neither reduction proves the requisite positive packing or its impossibility for the actual fixed seed.
