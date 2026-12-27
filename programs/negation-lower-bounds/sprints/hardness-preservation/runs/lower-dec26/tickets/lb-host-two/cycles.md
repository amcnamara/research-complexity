# A cyclic comparison with fully charged subset tests

**HOST · family · control on a different relation.** At the [same sizes and weight](exterior.md#model) a polynomial OR can enforce one long sum exactly, even together with all the following features.

* Some positive fraction of the positions lie in isolated regions.
* There is a dense term with a complete graph of true suppliers in both directions at typical accepted words. Even its pair **projections** shatter more than $k$ columns per ordered active pair.
* There are exponentially many different rows accepted at one exterior of a cut, with exponent linear in the cut size on the smaller active side.
* Replacing the marginal on the complement of the isolated regions by a small mixture of arbitrary independent blocks can lose at least $`(1-o(1))k`$ bits, even on a dense subclass.

The example tests whether the [exterior cost](conditioning.md), [many accepted rows](fibers.md) and [shattering](shattering.md) by themselves conflict with polynomial price. Its relation is defined below. Separating the original two promises would require additional work.

## A consequence for the seed itself

First, as an application of [the accepted rows bound](fibers.md#consequences-for-accepted-rows-and-protocols), a polynomial OR **cannot** meet the promises if each term on the slice just requires arbitrary unary conditions on its regions and

```math
          \sum_i f_i(X_i)\in T,\qquad \log_2(1+|T|)=o(m/\lambda)
```

uniformly. Here the $`f_i`$ are arbitrary and take values in a common abelian group per term. This includes vectors of arbitrarily many equalities by taking a product group. At a fixed exterior of any group of regions, every accepting inside word has one of at most $`|T|`$ partial sums by cancellation. Its partial sum determines its entire row since its unary conditions pass. The required cut has $`d=\Theta(m/\lambda)`$ and needs $`2^{\Omega(d)}`$ distinct accepted rows. This exclusion even allows free local calculations and target lists. Additional genuine pair conditions can destroy the partial sum argument.

## Relation and encodings for the control

Put $`b=\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$ and take $`G=\lceil m/b\rceil`$ regions of nearly equal size. Fix the first $`\lfloor G/128\rfloor`$ regions to all zeros by unary tests. Their size is $`\Theta(m)`$ and at most $`m/64`$. Write $E$ for the union of the remaining $H$ active regions.

All logical bits below are represented by a pair of positions with exactly one occupied. Read the first position as the bit. Require zero at all unused positions. Use precisely $p$ pairs. In each active region put

1. an $a$-bit string of markers for each other active region, where $`a=\lfloor p/(4H(H-1))\rfloor`$,
2. an $`r_i`$-bit encoding of one integer register $`z_i`$ of $s$ bits.

Here the $`r_i`$ split $`p-H(H-1)a`$ as evenly as possible, $`u=\lfloor\sqrt L/8\rfloor`$, and $`s=u\lceil k/u\rceil=(1+o(1))k`$. These fit since each active region needs at most $`2p/H+2`$ positions, $`r_i=\Theta(b)`$ and $`s=o(a)`$ with $`a=\Theta(b/G)`$. Require the following.

* Between each two active regions the facing marker strings are disjoint bitwise. Use a disjunction of two negative literals for each coordinate.
* The register sum is zero modulo $`2^s`$.

Use a systematic binary linear encoding within each region. The first $s$ bits are the register itself. Each additional bit is the parity of a prescribed subset of those bits, checked by requiring even weight on that subset together with the additional bit. Choose the matrix so that on **every** set of at least $`r_i/4`$ of the encoded bits the kernel of the selected rows has dimension at most eight. Indeed, use independent uniform binary rows after the identity. For any fixed eight-dimensional subspace and row set the probability all selected rows annihilate it is at most $`2^{-8(r_i/4-s)}`$. There are at most $`2^{8s}`$ choices of subspace by listing bases, and $`2^{r_i}`$ row sets. The bound $`2^{-r_i+16s}=o(1)`$ even permits forbidding dimension eight. Fix the matrices in the nonuniform description. This redundancy is only used for the comparison with block products.

## Encoding the sum in the stipulated clauses

For context, [Hambardzumyan, Pitassi, Sherif, Shirley and Shraibman, v1 §§2.3–3, Fig. 2](https://arxiv.org/pdf/2309.06554v1#page=9) use digit vectors, carries and squared lengths in protocols for ExactlyN. A number-on-forehead player can see all other inputs. Here each check sees at most two regions, so we expand a square into unary and pair contributions and account for their full truth tables.

Write the registers in base $`B=2^u`$ with $`D=s/u`$ digits. Use a top-level OR over guesses of the following data. There are no extra input positions for guesses.

* Guess carries $`h_0=0,h_1,\ldots,h_D`$ between zero and $`H-1`$. The last is free. Put $`t_j=B h_{j+1}-h_j`$ for digit $`0\le j\lt D`$.
* Group consecutive digits into chunks of at most $`\lfloor\sqrt L\rfloor`$ digits, using a full chunk whenever possible. Within a chunk let $`v_i`$ be the digit vector of register $i$ and $t$ the corresponding target. Guess each of the signed integers
  $`C_i=\langle v_i,v_i\rangle-2\langle v_i,t\rangle`$ and $`C_{ij}=2\langle v_i,v_j\rangle`$ for $`i\lt j`$. Keep only guesses satisfying
  $`\sum_i C_i+\sum_{i\lt j} C_{ij}+\langle t,t\rangle=0`$ per chunk.
* Guess also the weight of the raw register bits in each chunk of each region.

Check every guessed weight by a unary count. For every $`C_i`$ and $`C_{ij}`$ forbid each assignment of the guessed weights that gives a different value. If the pattern to forbid on one side has support $A$, its mismatch test is $`[|X\cap A|\ne |A|]`$ on that side, since the weight already agrees. For a pair use the disjunction of the two mismatch tests. These are actual subset counts, including for zero weights. The encodings, markers, pair occupancies and fixed zeros use only the same allowed syntax. All clause families are conjoined within the term for the guesses.

On verified guesses the checked zero is exactly $`\|\sum_i v_i-t\|_2^2`$. Hence every digit sum equals its target. Multiplying by $`B^j`$ and adding telescopes to $`B^D h_D`$. Conversely a register total divisible by $`B^D`$ has all the required zero output digits. Ordinary addition supplies the carries in range by $`H(B-1)+(H-1)\lt HB`$, and the actual values supply all other guesses. In particular any accepted tuple fixes a unique consistent transcript of guesses.

Each scalar or weight needs $`O(\sqrt L+\lambda)`$ bits including its sign if needed, by the digit and carry bounds. The transcript costs

```math
 O\left((s/u)\log_2 G + G^2(1+k/L)(\sqrt L+\lambda)\right)=o(L).
```

Here $`G=O(\ell^5)`$ and $`k=O(L\ell^{3/2})`$. Each pair table uses at most $`2^{L/4}`$ entries from at most $`L/8`$ bits per side. Even listing all subset descriptions, allowed sets, partitions, parity rows, literals, occurrences and wires, a polynomial in $m$ overhead per entry and term suffices. Total price is at most $`n^{1/4+o(1)}`$, also summed over these weights. Free Boolean predicates merely let us omit the table expansions.

## Which projections are enforced?

Under the uniform law $`\pi`$ on the relation, the registers are uniform subject to the sum, and every proper subtuple is independent uniform. The facing marker bits are independently uniform over $`00,01,10`$ across unordered pairs and coordinates, independent of the registers. Some transcript has mass at least $`2^{-o(L)}`$.

The **whole** relation has exactly the same one- and two-region projections as if the sum condition were dropped. Any two registers extend to total zero since $`H\ge3`$. Thus even a tuple with a wrong total, valid encodings and disjoint markers passes all of these projections at once. In contrast, the projections of **one transcript class** enforce the entire relation including the sum. A tuple fitting all projections of this class passes every unary and binary check of that term. It is essential to take projections after choosing the class.

For the dense transcript above, fix a compatible register tuple. On any ordered active pair, vary the marker subset at the source and use as target words the $a$ different singletons in the facing string. Put all other markers at zero. Compatibility in the transcript projection is exactly absence of that singleton at the source, since a disjoint pair extends by zero markers. Even the most permissive relation satisfying the pair clauses has the same entries here. Thus each orientation shatters at least $`a\gg k`$ columns.

With conditional probability $`1-o(1)`$ given the transcript, every active pair has at least $`a/4`$ markers of each of the three types by binomial tails. The two asymmetric types give at least $`a/4`$ true-supplier arrows in each direction in [the directed test](exterior.md#directed-dependence-in-the-actual-accepting-term). Removing a small constant fraction of positions in whole regions and $`O(k/L)`$ arrows still leaves a complete directed graph on all remaining active regions. At each cut with $j$ active regions inside, $`1\le j\le H/2`$, keep that exterior and the registers fixed. Vary the source bit with its complementary bit at any subset of the $00$ markers of the crossing pairs. These yield at least $`2^{j(H-j)a/4}=2^{\Omega(jb)}`$ distinct rows all accepting this column. To distinguish two rows, turn on the exterior marker facing a difference, maintaining its pair occupancy. Precisely one row still passes. The active positions are the ones counted here.

## Comparing with arbitrary block products

For every mixture $Q$ of $`N=2^{o(k)}`$ products on $E$ with blocks of size at most $`\lfloor mc/(4096k)\rfloor`$, there is an event on $E$ with probability $`1-o(1)`$ under $`\pi`$ **even conditioned on any event of mass at least** $`n^{-A}`$ and probability at most $`2^{-s+o(k)}`$ under $Q$. Each component may choose its own blocks and arbitrary laws within them.

In each component combine blocks into two sides, each with at least one third of the $`\sum_i r_i`$ positions carrying the first bit of an encoded pair, excluding markers. This is possible since a block has $`o(p)`$ positions and $`\sum_i r_i\ge3p/4`$. Assign each register to one side seeing at least $`r_i/4`$ of its first bits, ensuring both sides have registers. In detail each side sees at least a quarter in at least two registers, since one register contributes $`o(p)`$ bits. Choose distinct representatives first and assign the rest by majority.

Take the **product of the two true marginals** on these sides by sampling two independent full words under $`\pi`$. For any successful assembly, each decoded register differs from the corresponding register of its assigned sample by bitwise XOR with some element in the kernel for that fixed selection of encoding rows. Thus there are at most $`2^{8H}`$ possible tuples of offsets to try, fixed by the split. For any fixed tuple, the assigned registers from each side form a proper subtuple of its sample. All assigned registers together are therefore independent uniform, and this remains true after fixed bitwise offsets. Their sum modulo $`2^s`$ vanishes with probability $`2^{-s}`$. Consequently the product of the two true marginals assigns the relation probability at most $`2^{8H-s}`$. This argument allows a block to split any number of pairs of positions.

For a side $J$ of a component require that its actual probability $`Q_J(x_J)`$ be at most $`2^h\pi_J(x_J)`$, where

```math
 h=\lceil \log_2 N+(A+1)L+\lambda\rceil=o(k).
```

The probability of failure under $`\pi`$ is at most $`2^{-h}`$ by summation. Impose both tests for all components and intersect with validity on $E$. This loses at most $`2N2^{-h}`$ under $`\pi`$ before conditioning. On the intersection each product is bounded by $`2^{2h}`$ times the product of the two true marginals for its split. Average over the mixing weights to get $`2^{2h+8H-s}=2^{-s+o(k)}`$ as claimed.

The large loss is therefore compatible with an inexpensive cover. The example does not show that this loss is unavoidable in a proof specific to the planted pivot. In particular it does not test how much the exterior helps predict a **particular** hidden part of the polynomial image.

## Verification

[Cycles.lean](Cycles.lean) verifies the telescoping carry identity, the expansion of one coordinate and the zero total criterion for all columns. The three axiom reports at trust zero use at most `propext`, `Classical.choice` and `Quot.sound`. [The finite test](cycles.py) checks 350 weight-restricted mismatches, 54,784 tuple and carry choices, the pair projections, 384 splits with offsets and 254 marker columns. The encoding existence, costs and probability estimates are hand deductions. No independent verification or priority claim.
