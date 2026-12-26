# Identical physical matrices, incompatible choices of copies

**Claim for a prescribed representation.** Even after pooling *all* uses at each physical gate, knowing its full proof-context matrix up to independent row and column permutations can miss a polynomial versus superpolynomial difference in the number of copies needed at a common width cap. Both sources here have polynomial **total** size. Both answers have small positive circuits. We also exhibit a way to share the auxiliary signals across the copies.

## Model and a gluing test

Use the [serial producer and prime tables](blocks.md) with one modification. The initial gate $`T_0`$ is a binary OR tree selecting one of $`2p`$ independent ports $`x_{j,b}`$, for $`j\in[p]`$ and $`b\in\{0,1\}`$. Each subsequent position chooses one of two new ports by a tagged AND with the preceding prefix, then ORs the two results. Copying a prefix makes a physical copy of its OR and both tagged AND gates. Each arm has one fixed predecessor copy. At the bottom allow separate OR trees, sharing their input leaves. Every physical gate must have at most $w$ prime rows or at most $w$ prime columns, with a common choice for all uses. We allow the [mixed rule](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table). The lower bound even ignores product tests. The upper bounds use all rows and need no repair. A single prefix copy cannot take a different predecessor on different suffixes arriving at the same arm.

Here is a general gluing criterion for **all rows** on this serial syntax and any fixed proof language. At a cut, a suffix determines a column, the set of prefixes completing it to a legal word. Cover the distinct columns by sets, allowing overlap. Use one set per proposed copy.

1. On restriction to each set of columns, require at most $w$ prime rows. Apply the same test to the tagged ANDs (restrict to prefixes ending in that tag) and at the initial OR tree to each subtree (restrict to its probe labels).
2. At the output take a single set containing the empty suffix's column. From each set at each positive cut, for each tag, restrict **every** column to prefixes ending in that tag and remove the tag. All resulting columns must belong to **one** set at the preceding cut.

These conditions are necessary and sufficient with the indicated copy bounds. For necessity collect the actual suffix columns at each copy. For sufficiency wire the witnessing pointers. Induction from the output places every actual column in its designated set. Dropping unused columns cannot increase the prime row count. Indeed, project a generating family of rows and it still generates, and every prime must occur in any generating family drawn from the rows. Row restrictions at subtrees and arms were checked explicitly. The criterion is a layered closed cover, related to [finite-state machine reduction, `2.1](https://www.cs.columbia.edu/~rmf/optimist.pdf#page=2). Here admissibility uses a whole matrix, and the cost counts gates.

For clarity, the positive implementation activates representatives generating the union of enabled rows. At an OR lift each active representative by its tag. At an AND combine each pair of active representatives. In either case replace each contribution by a union of contained parent primes and OR into those prime bits. Fixing the rest of a completed proof makes each child test a genuine context, so replacing one child at a time preserves existence, even at a reused child. A binary gate uses at most $`w^2+w^3`$ gates for these products and accumulations, including at most $`2w^2`$ for an OR. The output has one column. This is the [earlier row construction](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#building-the-tables-once) on the actual copies. There is no run-time search for the cover.

## Two charged sources

Take sufficiently large $p$, $`1\le t\le\lfloor\log_2 p\rfloor`$, and

```math
d=\binom p2,\qquad n=4p+2d,\qquad w=2(p-t).
```

After the probe, put $d$ binary control positions $`u_{a,c}`$ followed by $p$ binary data positions $`y_{j,b}`$. The producer output $`D=T_{d+p}`$ tests occupancy of every group. The word $`((j,b),c,s)`$ of a proof specifies a probe, controls and a data string. At control $a$ use the identity for zero and a fixed permutation $`\tau_a`$ of the indices for one. Write $`\pi_c`$ for their composition in forward order. Accept just when

```math
s_{\pi_c(j)}=b. \qquad (3)
```

Compare the identity list with a list of optional adjacent swaps realizing **every** permutation. One such list reverses the comparison order of bubble sort on $p$ positions. The forward sort makes passes on the first $`p,p-1,\ldots,2`$ positions, sending the largest remaining element to the end each time. Reversing its actual swaps reaches any desired ordering from sorted order. This uses $d$ positions.

Let $C$ test a collision in any group, including two different probes. Define bits $`L_{a,j,b}`$ indicating an enabled probe of sign $b$ reaching $j$ after the first $a$ controls. Start with $`L_{0,j,b}=x_{j,b}`$ and use

```math
\begin{aligned}
L_{a,j,b}&=(u_{a,0}\land L_{a-1,j,b})
 \lor (u_{a,1}\land L_{a-1,\tau_a^{-1}(j),b}),\\[0pt]
G&=\bigvee_{j,b}(L_{d,j,b}\land y_{j,1-b}),\qquad
E=\bigvee_{j,b}(L_{d,j,b}\land y_{j,b}),\\[0pt]
f&=D\land(C\lor\neg G)=D\land(C\lor E).
\end{aligned}
```

When occupied and collision-free, the input supports one proof and the two tests $G,E$ are opposite. Otherwise $D,C$ decide the output. The positive identity proves monotonicity on the whole cube. With $D$ as folded one cofactor, soundness and coverage force exactly (3), even after cloning, by the unique-proof inputs. Its enabled-proof bit is $`J=D\land E`$. OR with $`D\land C`$ as in [the first example](blocks.md).

Let $`M=\binom{2p}{2}+d+p`$. The following binary count works for either source, including the guard, and also for the positive redesign.

```math
\underbrace{2p-1+3(d+p)}_{D}+\underbrace{2M-1}_{C}+\underbrace{6pd+4p-1}_{G\ \text{or}\ E}+2 .
```

There is one additional unary NOT in the source, none in the redesign. A copied producer with $`c_a`$ copies of prefix $`T_a`$ has binary cost $`(2p-1)c_0+3\sum_{a=1}^{d+p}c_a`$ using whole initial trees. At least $`c_0`$ initial roots must be present even with shared subtrees. Multiply the copied producer count by $`w^2+w^3`$ for an upper bound on generating the proof test. Add $`2p-1+3(d+p)+2M-1+2`$ for the occupancy, collision test and final combination. This gives one exact output. None of the estimates uses an uncharged guard or an assumption that a promise input is supplied.

## What the physical matrices forget

Compare the **uncopied** producers. At every physical gate the two full matrices, including zero lines and multiplicities, agree up to independent bijections of their rows and columns.

* Through the control stages a prefix proof has a current probe index and sign. Each setting of the earlier controls permutes the probe labels. Rename the probe within that row by the permutation so far. For each setting of the later controls pull back the data string by the remaining permutation in that column. The entry becomes the identity-list test. For a tagged AND include its fixed control in the earlier part. At any initial subtree leave the probe alone and do the entire change on columns.
* After the controls, rename the probe in each prefix row by the full control permutation. This works also for each fixed data arm. Every literal leaf has one row. For a fixed control or data literal the same renaming on the remaining proof preserves the number of accepting contexts. For a fixed probe leaf use the data change.

At the intervening cuts the distinct columns are exactly all $p$-bit strings, tested by the $`2p`$ literal rows. Distinct columns are incomparable since they choose one sign per index. All $`2p`$ rows are prime. For a control arm, extending the suffix backwards by that tag permutes its string. Independent renamings hide this transition. A common relabelling must preserve every transition and therefore every feasible copy count.

## Upper bounds under the cap

In the identity case split the suffixes at each cut according to the values already exposed among the **last** $t$ data coordinates, reading from the output towards the probe. Each arm determines its next copy. This uses at most $`2^t`$ copies per cut. In the permutation case, carry the same fixed positions and values back through the data positions. Through the controls pull them back by the traversed permutations. This uses at most $`2^t\binom pt`$ copies per cut. Each pointer is fixed before evaluation.

At a copy, all nonconstant rows are tests of a single sign on one of at most $`p-t`$ free data coordinates. A test already answered on the prefix gives a constant row. If the full $`2(p-t)`$ tests occur, the all-one row is generated by two opposite tests. Otherwise even adding it fits the cap. This reasoning includes the OR subtrees and tagged ANDs. Hence the identity instance has polynomial total cost for every allowed $t$.

## Lower bound with all permutations

For the all-permutations list, for all large $p$ and the entire stated range of $t$, any permitted copying satisfies

```math
\max(c_0,c_d)\ge\left(\frac{p}{32t\log_2 p}\right)^{\lceil t/3\rceil}. \qquad (4)
```

Thus for $`t=\lfloor\log_2 p\rfloor`$ the necessary number of copies is $`p^{\Theta(\log p)}`$ including the preceding upper bound. Even a cap deficit growing arbitrarily slowly in this range forces superpolynomially many copies. At a constant deficit both cases have polynomial witnesses. Since $`n=\Theta(p^2)`$, the same polynomial distinctions hold in input length.

**Transport.** Put $`B=t\log_2 p`$ and $`q=\lceil t/3\rceil`$. If $`c_d\ge p^t`$ we are done. Otherwise some copy of $`T_d`$ receives a family $F$ of more than $`2^{p-B}`$ strings. Follow any word of controls back from that copy. Every string in $F$ reaches the **same** initial copy along this path. Write $H$ for the family of distinct columns there in the original probe coordinates. For every permutation $`\pi`$ some such $H$ contains $`\pi F`$, since inverses also range over all permutations. Ignore initial copies too small to contain an image. At all remaining copies the column count exceeds $w$ and all columns are prime. The row count of primes must therefore be at most $w$.

**Two alternatives for a receiving family.** For any family $S$ draw an edge on two different coordinates if at least one of the four patterns is missing from their projection. Choose a maximal matching in the graph of $H$.

1. If it has at least $q$ edges, retain $q$ disjoint missing-pattern pairs.
2. Otherwise let $V$ be the endpoints of the matching and $U$ its complement. We have $`|V|\le2(q-1)`$. Every pair in $U$ realizes all four patterns. As $`|U|\ge2`$, all its literal rows are nonempty, distinct and pairwise incomparable. Select one actual literal per prime row of $H$. At least $`2|U|-2(p-t)=2(t-|V|)`$ literals in $U$ are unselected. Each is the union of selected rows contained in it. No selected literal in $U$ can contribute, by incomparability. Hence the bit at each affected coordinate is determined on $H$ by the values on $V$, even if the union uses several different witnesses. There are at least $`t-|V|\ge q`$ such coordinates. Retain any $q$ of them.

**How often can a fixed copy work?** Take a uniform random permutation, used only for counting. If $`\pi F\subseteq H`$, the corresponding conditions pull back to $F$.

* A matching of size $l$ in the graph of $F$ would give $`|F|\le2^p(3/4)^l`$ by disjointness. Thus a maximal matching has fewer than $`3B`$ edges and its endpoints give a vertex cover of size below $`6B`$. In case 1 each of the $q$ pulled-back pairs must meet this fixed cover. Expose the pairs successively without replacement. Each conditional probability is at most $`12B/(p-2q+1)\le 24B/p`$ for large $p$.
* In case 2 expose the preimage $W$ of $V$ first. Fewer than $B$ coordinates outside $W$ can be determined on $F$ by $W$. Indeed deleting all such coordinates is injective on $F$. The $q$ preimages must fall among these coordinates. Conditional on $W$, their probability is at most $`(B/(p-|V|-q+1))^q\le(2B/p)^q`$.

Either way a single initial copy covers at most a $`(32B/p)^q`$ fraction. The union bound proves (4). This quantifies over arbitrary overlaps, copy assignments and wire choices allowed by the syntax. There is no assumption of disjoint families at different copies.

## What happens when auxiliary gates may be identified?

Equation (4) charges a **copied producer**, which needs separate physical roots to keep the allowed sets of contexts separate. Even the *actual bits* in a large valid representation can sometimes be supplied by a polynomial DAG if the producer syntax itself need not be built. Here is an explicit control for the same $w$.

Pair the last $`2t`$ data coordinates disjointly. At $`T_d`$ group strings by the $t$ parities within these pairs. The suffix stages $`T_{d+j}`$, $`j\ge1`$, can fix all still unread values among these $`2t`$ positions in their copy names. This costs at most $`2^{2t}`$ copies each and respects the width by the earlier argument. At the edge entering $`T_d`$ retain just the parities. All parity classes are reached in full. Transport the paired positions and their prescribed parities by each control arm. Any given transport is a bijection on words, so merging identical descriptions leaves the full parity class. This costs at most $`2^t p^{2t}`$ formal copies per control cut.

Each class has $`p-t`$ free bits. Its distinct literal rows are their two signs, with either one or two original literals per row. They are incomparable and prime. At a control cut a row bit is consequently a single $`L_{a,j,b}`$ or the OR of two such bits. At a tagged arm use the corresponding restricted terms of the recurrence. Within an initial subtree use just the probes present there. All choices together cost $`O((d+p)p^2)`$ binary gates by making every pairwise OR once per gate type and position. They supply exactly the required activations. Above this segment apply the ordinary row compiler to the polynomially many suffix copies with the designated $`T_d`$ bits already available. The parity assignments are fixed in wiring. No extra NOTs or simultaneous external outputs are needed.

Thus this second separation concerns the size of a common bounded-width **certificate** using explicit copies. The [block example](blocks.md) separately proves a lower bound on the number of distinct forced auxiliary signals. Neither is a lower bound on the best positive implementation of the target, or an obstruction to arbitrary redesign under a small-source assumption.


## Smallest test used here and verification

For $`p=4,t=1`$ the cap is six. If $`c_d=2`$, the identity list needs exactly **two** copies at the probe. The all-permutations list needs exactly **eight**. At either end, [enumeration](copies.py) over all 65,536 families found exactly twenty admissible families with at least eight words. Each has eight. They are the eight one-coordinate fixings and the twelve two-coordinate parity fixings. Columns are incomparable, so the check computes prime rows by union of strictly smaller rows. Two families covering the cube must be complements. For the two one-coordinate fixings all permutations together require the eight distinct images. For a complementary parity pair they require twelve. No receiving family can contain two different eight-word images, since no larger one is admissible. The earlier fixed-position construction gives eight. This is a finite computational result separate from the asymptotic proof.

Run `python3 -B copies.py` here, using [the pinned compiler import](blocks.py). It checks the actual row and column bijections for **every** original producer gate and all reachable permutations for $`p=3,4`$. It compares both source lists and the positive redesign, compiling the original, one fixed position and one fixed pair parity. The checks cover all 262,144 inputs at three coordinates. At four they cover 8,192 unique-proof inputs, the two endpoints and 28 one-port changes from one legal word. The generated all-swap instances with two copies at the end of the controls used eight and twelve probe copies for the two respective splits at four coordinates.

[Projection.lean](Projection.lean) checks the consequence of fixed pointers along a whole word. It checks that an omitted literal outside $V$ is determined by $V$ under the stated generating and pair-projection assumptions, the count giving at least $q$ such coordinates, pullback and lossless deletion. The count is on a list, instantiated by listing each index once. The routing model can take the stage as part of each gate and query and extend transitions off the relevant stages arbitrarily. The matrix interpretation, matching argument, probability estimates, resource counts and full theorem remain hand arguments. Lean 4.19.0 printed at most `propext` and `Quot.sound` for the six declarations. From the repository root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-sharing/Projection.lean)
```
