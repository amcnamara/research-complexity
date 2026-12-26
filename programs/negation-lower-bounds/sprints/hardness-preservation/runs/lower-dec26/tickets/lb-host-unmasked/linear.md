# Longer intervals and local linear tests inside the signed source

**HOST · family · conditional construction.** We strengthen [the raw construction](consensus.md) in two ways. The difference between endpoint weights can now be

```math
D=\lfloor L/\ell^6\rfloor,\qquad L=\log_2 n,\quad\ell=\log_2 L.
```

Also, the signed source may test sums of many bits inside a clause. As before, the compiled answer uses only positive raw variables in an OR of terms. Each term is an AND of requirements, each requirement an OR of positive CNFs. We use the same prime $`m=\Theta(L^2\ell^3)`$ and one exponent across all addresses. Depth refers to these five layers before replacing each connective by binary gates.

Here is the precise **unconditional conversion**. At one weight $p$ let $`f_p`$ be any OR of ANDs of ORs of the atoms described below, of total description length $S$. There is no monotonicity assumption and no promise on other weights. There is an increasing raw output $`A_p`$ of binary size at most $`(S+1)n^{O(1)}`$ with these properties.

1. It is zero below $p$ and agrees with $`f_p`$ at weight $p$.
2. If $`|Y|\le p+D`$ and $`A_p(Y)=1`$, there is some $`Z\subseteq Y`$ of size $p$ with $`f_p(Z)=1`$.

Thus the same interval assembly as [before](consensus.md#from-signed-cnfs-to-odd-cuts) yields $`u=\lfloor m/(D+1)\rfloor`$ with one polynomial price when polynomial sources agree with the seed on the respective slices. The existence of these sources is a hypothesis. The second property also permits [tests confined to the boundary](boundary.md#what-an-inexact-test-would-suffice-to-do).

## Atoms and local data

Use the parameters

```math
b=\lfloor L\rfloor,\qquad B=\lfloor L/\ell^2\rfloor,\qquad
a=\lceil 3\log_2 m/\log_2\ell\rceil.
```

Use a partition of all positions into $`G=O(\ell^5)`$ regions $H$ of size at most $bB$. Consecutive regions suffice. The partition can be chosen separately for each source term. Each atom is a test

```math
\left[\sum_v d_v x_v\bmod m\in R\right]
```

for arbitrary coefficients modulo $m$ supported in at most a fixed constant number of these regions and any $`R\subseteq\mathbb Z/m\mathbb Z`$. This includes both signs of every literal, and for example arbitrary tests of the weight of a subset of one region. A fixed number of such tests can also be combined in one atom by using a vector of residues of constant dimension. Only the single-sum case is needed below.

Within each region fix $a$ rows, each a partition into at most $2B$ cells of size at most $b$. They have the property that every set of $`1\le u\le 2D`$ positions in the region touches more than $`u/2`$ cells in some one row. In particular at least one cell meets it exactly once.

For existence first put the positions independently and uniformly in $B$ cells in each row. For $`u\ge2`$ and $`j=\lfloor u/2\rfloor`$, failure in one row has probability at most

```math
\binom Bj(j/B)^u\le(\mathrm e j/B)^j\le\ell^{-u}
```

eventually since $`j\ge u/3`$ and $`\mathrm e D/B\le\ell^{-3}`$. The chance of failure in every row is at most $`m^{-3u}`$. Sum over at most $`m^u`$ sets at each size. Singletons always pass. Split every oversized cell into parts of at most $b$ positions. The new number of cells is at most $`B+|H|/b\le 2B`$ and splitting cannot reduce occupancy.

## Few outer choices

A term fixes a size $`q_H`$ per region with $`\sum_H q_H=p`$. For each row of that region, color the possible vectors of cell counts of total $`q_H`$ so that distinct vectors at distance at most $2D$ in the sum of absolute differences have different colors. The term fixes **one color** in each row. Greedy coloring takes at most

```math
1+\binom{2B+D}{D}^2
```

colors. Indeed the positive and negative parts of an adjacent difference each have sum at most $D$, and specifying both determines the neighbor. A color needs $`O(D\log_2\ell)`$ bits since $`B/D=O(\ell^4)`$. A set of at most $D$ cell names in the row can be specified for this same price by the same count of nonnegative vectors of sum at most $D$.

Call a row vector feasible on $Y$ if it has the prescribed color and sum and all counts are at most the corresponding counts of $Y$. Include a requirement per row asking for existence. It is an OR over the vectors of the AND of positive lower thresholds on individual cells, each implemented in CNF on at most $b$ bits. All positions belong to a region with at least one row. Thus the guards imply $`|Y|\ge p`$. For $`|Y|\le p+D`$, each region has excess between zero and $D$ over $`q_H`$. Each row has **at most one** feasible vector, since each would be obtained by reducing the same actual counts by total at most $D$. Under the guards let $`c_T`$ be these unique counts, where a cell $T$ includes its row identity.

The outer term never specifies the joint count array. In fact the row vectors may be incompatible with one another as descriptions of an input. The rest of the construction deals with just this possibility.

## Every possible placement of the excess

Inside the term take an AND over guesses. One guess marks at most $D$ cells in each row of every region. Require the tests below for **each** guess. They can all be concatenated in the AND of requirements. A guess is used to specify which tests to wire, with no need to check that it is correct. At low weight every passing row is tight. At a heavier input through $`p+D`$ there is one useful guess, namely the cells whose actual count exceeds the unique feasible count. The size bound on the marked sets follows from the regional excess.

In a region let $U$ consist of positions whose cell is marked in every row. There are fewer than $2D$ such positions. Otherwise $2D$ of them would occupy at most $D$ cells in each row. Assign each position outside $U$ to one of its unmarked cells by a fixed rule. These assigned parts are disjoint even though the cells overlap.

Define predictions for every coordinate of the region as follows, for use when the unmarked cells are tight. Predict each position outside $U$ by its actual value. For $U$, start with the count equations on all the cells, using right sides $`c_T`$. In any nonempty set of positions still to be predicted, some cell has exactly one remaining position. Fix such a cell using only the guess and the partitions. For that position use the count of the cell minus the sum of its other predicted bits, modulo $m$. Remove the position and repeat.

At weight $p$ every guess gives the original bits. This follows by induction since each $`c_T`$ is then the actual count. In general use the same chosen equations even if other equations would disagree. For each guess and fixed local counts, each predicted bit is an affine form modulo $m$ in the outside bits. Indeed substitution uses only addition and subtraction. The circuit will have no sequence of data gates for these substitutions.

## One OR of CNFs per linear query

Take any modular linear query on the predicted bits, involving only a constant number of regions. The following implementation works on the whole input cube, with the stated interpretation guaranteed when the guards pass, $`|Y|\le p+D`$, and **all unmarked cells in the guess are tight**.

* OR over the count vectors with the fixed colors and totals in the touched regions only. Include in each alternative all cell lower bounds for those vectors. Under the guards within the stated weight range this forces the same local vectors in every use. Now substitute the affine forms. The query tests a constant plus a linear combination of outside bits against a set of residues.
* Group the linear combination by the assigned parts of unmarked cells. OR also over a residue for each such cell with the prescribed combined result after adding the constant. These two OR choices form one list of alternatives.
* For each used unmarked cell $T$ require that $`Y\cap T`$ contain a $`c_T`$-subset whose contribution on the part assigned to $T$ has the selected residue. This is an increasing predicate on at most $b$ raw variables. Use the [CNF of losing sets](consensus.md#each-group-request-is-an-or-of-positive-cnfs). AND these CNFs and all the cell lower bounds together as **one branch**.

A tight cell has exactly one possible subset, the actual intersection. Thus the query then has precisely the claimed interpretation in both directions. Its local choices can differ from those of every other query. With a wrong guess at higher weight the query may have quite different behavior.

For each guess include all the following requirements.

1. At every position the prediction must belong to $`\{0,1\}`$, and must be zero or the actual raw input bit must be one. Use two requirements, adding a raw singleton alternative to the latter.
2. In each region the predicted sum must equal $`q_H`$ modulo $m$. Since $`|H|\le bB\lt m`$ eventually and the bits must be binary, this tests the exact sum.
3. For each clause of the chosen source term, require the OR of its atoms on the predictions. Merge the ORs with the lists of alternatives in the query implementation.

Each test in 1 and 2 is a linear query on one region, with the extra singleton in 1. Those in 3 use the regions allowed for each atom individually, however many occur in the clause. In particular the score does not have to buy separate global profiles for all possible choices in these clauses.

## Correctness and price

Take the outer OR over region sizes, row colors and source terms. Below $p$ the guards fail. At weight $p$ use the sizes and colors of the input. All guesses recover the actual bits, and each true source term passes the corresponding tests. Conversely, at any accepting term through $`p+D`$ use the guess of the actual excess cells. Every unmarked cell is tight, all uses are on the same affine predictions, and conditions 1 and 2 produce a subset of the input of **exactly** size $p$. Condition 3 implies that this subset satisfies $`f_p`$. This proves both claims, including at $p$ and when no input realizes the original list of row vectors. The proof uses only the selected equations and the checks on the predictions.

The log count of outer data choices and also of guesses per term is bounded by

```math
O(G\log_2 m+GaD\log_2\ell)=O(L).
```

For a query, choosing count vectors and contribution residues in its constant number of regions costs at most $`O(aB\log_2(m+1))=O(L)`$ bits. This enumeration is local to the individual alternative lists. All CNFs on $b$ bits have size $`O((b+1)2^b)`$ here. Multiplying the numbers of terms, guesses, local choices and gates per choice, including all actual binary wiring, gives the claimed $`(S+1)n^{O(1)}`$. All weights and addresses together incur only a polynomial factor in $m$. No mask inputs, signs, linear forms or count signals are supplied to the compiled circuit. Even the modular operations on coefficients are done before choosing the wiring.

### How many profiles can remain implicit?

Use the same regions and partitions in every term for this observation. From a fixed row in each region take all its nonempty cells across the regions. At least $`m/b`$ disjoint cells result. Remove the at most $k$ cells meeting the identity witness and pair the rest, dropping one if necessary. Choosing one fixed bit of one cell per pair along with the witness gives $`2^{\Omega(m/L)}`$ true words of a single weight with different count arrays. The guards of some single outer choice accommodate $`2^{\Omega(m/L)}`$ of them because the log count of choices is $`O(L)`$. At their weight the actual count arrays are forced. The same holds with a single source term as well if the common-partition sources are correct on that slice. This does not require a choice of all joint arrays in any individual gate list.

## Relation to earlier arguments and tests

[BAND's count decoder](https://github.com/amcnamara/research-complexity/blob/4ae0de811a5311caaa00a8a4a2ac81d592da6459/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/buckets.md#partitions-and-advice) already uses separating partitions, compressed row labels, and unique feasible counts. It propagates parity constraints through many rounds of positive gates. Our change is to quantify over all locations of surplus, fix an elimination order from these locations, and substitute the resulting linear expressions **before wiring**. Local CNFs then evaluate whole linear queries in parallel. In [the previous HOST approach](https://github.com/amcnamara/research-complexity/blob/0a3542eac97431ea3b2077803bd224a41a102316/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-alternation/signals.md#exact-negative-signals-from-small-deletions) a single test can use an arbitrary positive function of supplied counts after small deletions. None are used here.

[Linear.lean](Linear.lean) verifies linear reconstruction by contradiction on the set of positions without an expression. Closure under addition and subtraction, availability of cell sums and the isolation property suffice. It also checks the count difference, exact total and tight-cell arithmetic. Its largest axiom list is `propext`, `Classical.choice` and `Quot.sound`. Reduction of the integer expressions modulo $m$, construction of the partitions, gate implementation and asymptotics are hand arguments.

Run `python3 -B linear.py` here with [consensus.py](consensus.py). [The control](linear.py) takes a six-position region modulo seven, three rows of four cells and $`D=2`$. It checks the row labels, evaluates the actual positive clauses for local residues and tests all 1331 marking patterns at all 64 exact words. At 80 tests the unresolved triple has one position with no cell initially isolating it from the other two. In 3671 higher cases with the correct guess, 3239 feasible arrays have no common realization. There are 491 nonbinary predictions and 2620 binary contained predictions of wrong total. All surviving predictions have the asserted containment and size. No case here independently needed the raw containment check. A separate weighted residue is checked in every case.
