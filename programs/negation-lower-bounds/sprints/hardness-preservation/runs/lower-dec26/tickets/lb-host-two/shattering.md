# One region must answer many independent pair questions

**HOST · family · candidate necessary condition for arbitrary cyclic interactions.** Keep [the fixed strip, promises and partitions](exterior.md#model). Put $`b=\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$ and let $G$ be the number of regions, so $`G=\Theta(\lambda^5)`$ and $`m\le Gb=O(m)`$. Use [the thick pool draw](fibers.md#the-local-experiment), conditioned on $`m/12\le|P|\le m/8`$, a valid polynomial image and the stated distance of every witness from $P$. The conditioning has probability tending to one. All further exceptions in the eligibility estimates have probability $`2^{-\Omega(c)}`$ or smaller.

Fix **any** class $`\mathcal C`$ of pivotal winners of mass at least $`n^{-A}`$ under this draw for constant $A$. For each region $i$ use the following matrix.

* The rows are the words $`x_i`$ occurring there in members of $`\mathcal C`$.
* A column $`(j,y_j)`$ asks about any other region and any word occurring there in the class.
* Give the entry value one if the two words occur **together** in some member of $`\mathcal C`$.

Write $`v_i`$ for the VC dimension of these rows. Thus $`v_i`$ columns can be chosen that realize **all** $`2^{v_i}`$ answer strings by varying the word on region $i$. We can also turn some zeros into ones before measuring $`v_i`$, with the proviso below. The choices can differ by orientation.

**Claim.** Either there is a required loser obtained from one member by changing only one region, using a row from the class and passing **all** columns at the unchanged other regions in that orientation, or

```math
 v_i=\Omega(k) \quad\text{for at least }\Omega(G)\text{ different regions }i .
 \qquad (1)
```

For the original matrices such a loser has *every* pair in the projections of the same class. Pairs not touching the change are preserved outright. Distinct pairs may have different witnesses to membership, but all those projections must fit one word. This is stronger than finding a different losing word for each tested pair.

**Application.** In a correct cover take $`\mathcal C`$ to be the winners accepted by one dense term, or any dense subclass. At least one term has this mass for a price $`n^A`$ OR. For a column $`(j,y_j)`$ one may use the more permissive entry saying that **all clauses of the term on the pair** pass. Any intermediate entry rule between the projection and this one works too. A loser in the first alternative would pass the whole term, including all unary clauses. Hence (1) holds even if the rules for different regions minimize their VC dimensions separately. There is no bound assumed on the number of clauses per pair, no common ordering, and no exclusion of cycles.

In particular the sum of the VC dimensions for individual ordered pairs is $`\Omega(kG)`$. In each of the indicated regions some one neighbor contributes $`\Omega(k/G)`$. Indeed split any shattered list of tagged columns by its tag. Each sublist is still shattered. All these are necessary tests, not a count of physically present gates.

## Short labels under a given inside distribution

We give the comparison explicitly because the order of sampling matters. Compare [Bottesch, Gavinsky and Klauck, v1 Theorem 37](https://arxiv.org/pdf/1508.05189v1#page=22). We need small error averaged over a prescribed row distribution **for every fixed column**. We do not need a message that is correct on all columns at once.

For any distribution $`\sigma_i`$ on words of region $i$, there is a distribution on labels with decoders for the matrix with the following property. For each fixed column the probability of an incorrect answer, averaging over the random label map and a row drawn using $`\sigma_i`$, is at most $`\epsilon`$. Extend the matrix by zero for words outside the row or column set. Include a bit indicating a valid row. The cost in bits is

```math
 O(1+(v_i+1)(\lambda+\log_2(1/\epsilon))) .
 \qquad (2)
```

To verify this, first fix a distribution on columns. Sample $`a=\lceil(2b+2)/\epsilon\rceil`$ columns independently. A pair of rows disagreeing on more than $`\epsilon`$ mass agrees on the sample with probability at most $`\exp(-\epsilon a)`$. There are at most $`2^{2b}`$ pairs. Fix a separating sample. For valid rows the number of patterns is at most $`\sum_{q\le v_i}\binom aq`$ by the Sauer bound. For completeness, on deleting the last coordinate count the union of the two projections once and their intersection once more. The intersection has dimension at most $`v_i-1`$ since shattering there permits both extensions. Pascal induction with one pattern at dimension zero gives the bound. A pattern identifies a representative row agreeing off at most $`\epsilon`$ column mass. Invalid rows use the added bit. This proves (2) since $`\log_2 a=O(\lambda+\log_2(1/\epsilon))`$.

For the fixed row law use finite minimax on the vector of average errors per column. If the convex hull of the error vectors did not meet the box of errors at most $`\epsilon`$, a separating linear functional against the downward closed box would have nonnegative coefficients. Normalizing gives a column distribution contradicting the preceding construction. Thus a random map and decoder work as claimed. For a draw of this map and a random row $`x_i\sim\sigma_i`$, resample $`x_i'`$ independently from $`\sigma_i`$ conditional on its label equaling that of $`x_i`$. For each fixed column, the two answers disagree with probability at most $`2\epsilon`$ since their decoded answers agree and both rows have marginal $`\sigma_i`$ for that map.

## Many regions must be sensitive to resampling

Fix a sufficiently large constant $B$ to be chosen below and put $`\epsilon=2^{-Bk/G}`$. We have $`k/G\gg\lambda`$. Take the cheaper of (2) and the exact word, padding to fixed length $`a_i`$ for region $i$. In particular

```math
 a_i\le |H_i|,\qquad a_i\le C_B(v_i+1) k/G
 \qquad (3)
```

where $`H_i`$ is the set of positions of region $i$. An exact word gives the row validity bit for free.

Take a full eligible group $U$ in [the intersection bound](fibers.md#most-words-of-the-same-label-miss-a-pivot), with $`d=|U|=\Theta(m/\lambda)`$, local pool $D$, $s$ inside ones, $`t\ge\eta c`$ pivots and at most $c$ points of $W$. Use that bound's fixed constant $`\delta`$, decreased if necessary to be below $`1/4`$. Suppose

```math
 \sum_{H_i\subseteq U}a_i\le\delta d/4 .
 \qquad (4)
```

For each inside region take $`\sigma_i`$ uniform over subsets of $`D_i=D\cap H_i`$ of the actual size $`s_i=|X\cap H_i|`$. Choose the random maps independently by region using only $`D_i,s_i`$. Form a label on the entire local slice using all sizes $`s_i`$ and these labels together. A table of maps for every possible local pool and size can be sampled before the draw. In particular the maps do not consult the exterior. Include in the menu the versions also recording the exact words of any

```math
 R=\lfloor\delta d/(4b)\rfloor
```

inside regions or fewer. There are at most $`2^G`$ versions and the sizes use $`O(G\lambda)=o(d)`$ bits. These fit the intersection bound. $`R=\Theta(G/\lambda)`$ since $`Gb=\Theta(m)`$.

For the observed label, let $`q_i`$ be the chance a resample from $`\sigma_i`$ with the same label contains $`K\cap H_i`$. On the entire $s$-slice of $D$ the regional words are independent conditional on their sizes, and this persists when conditioning on the separate labels. Hence for any list of at most $R$ exact exceptions the inclusion chance in (1) of the intersection bound is precisely the product of the remaining $`q_i`$. Except for probability $`2^{-\Omega(c)}`$ over the draw and maps, **more than $R$ indices have $`q_i\lt1/2`$**. Otherwise make these indices exact. The product would be at least $`2^{-G}\gt(15/16)^t`$ eventually since $`G=o(c)`$. We use one common sample of the maps in all versions.

## The targets can overlap and form cycles

Suppose $`X\in\mathcal C`$ and there is no loser of the specified type. For each such index $i$, change **only** this region by the indicated resampling. With probability greater than $`1/2`$ a pivot disappears, giving a required loser, since the local pool and regional weight are preserved. The new row is valid. Some one answer to a column $`(j,X_j)`$ must then change from one to zero. Consequently each such $i$ has a fixed neighbor $`j(i)`$ with answer disagreement probability at least $`1/(2G)`$ over the resampling. Call the directed edge bad. This is a statement about the actual words and the local label map at $i$.

Keep $R$ sources and assign each one bad edge. There exists a set of at least $`R/4`$ of the sources with all their assigned targets **outside that set**. Mark each vertex independently with probability $`1/2`$ and keep the marked sources with unmarked target. Each directed edge qualifies with probability $`1/4`$ including in two-cycles. Distinct edges can have the same target.

Now enumerate possible retained sets and their assigned targets in advance. There are at most $`(G+1)^G=2^{o(c)}`$ choices. For each specification **average over the regional sizes**. Given only $`P,S,s`$ and the exterior of $U$, dominate the entire inside distribution by $`16^c`$ times the uniform $s$-slice on $D$ as in [the local experiment](fibers.md#the-local-experiment). Under that reference slice first condition on all regional sizes and then on all non-source words in $U$. The source laws are now exactly the independent $`\sigma_i`$ with no further cost. We have dropped the class-membership requirement and are bounding just the bad-edge events for the fixed specification. Those events are defined also on invalid rows by the zero extension above.

For each fixed target, the expected disagreement probability over its independent source and map is at most $`2\epsilon`$. Thus by Markov the chance of a bad edge is at most $`4G\epsilon`$. Multiply over the retained sources. Restoring the single comparison factor, the probability of this specification on an eligible group is at most

```math
 16^c(4G\epsilon)^{R/4}.
 \qquad (5)
```

Choose $B$ so large that this is at most $`2^{-3c}`$ eventually. This is possible since $`R k/G=\Theta(k/\lambda)=\Theta(c)`$ and $`\log_2 G=o(k/G)`$. All enumerations and grouping costs fit. This multiplication uses neither independent pair outcomes in an accepting word nor independent targets.

## From groups to the term

If (4) holds on any eligible group, the probability that the word belongs to the class and has such a group is $`2^{-\Omega(c)}`$ by the argument above, including the errors in the label bound. Eligibility and membership do not depend on the maps, so averaging over them is sufficient. There are $`\Omega(k/c)`$ disjoint eligible groups except on an event of the same small order. Since $`n^{-A}=2^{-o(c)}`$, there must be a draw with all these groups violating (4). Sum to obtain $`\sum_i a_i=\Omega(m)`$. By (3) and $`Gb=O(m)`$, at least $`\Omega(G)`$ regions must have $`a_i=\Omega(m/G)`$, giving $`v_i=\Omega(m/k)=\Omega(k)`$. This proves (1).

The same argument permits **any** other random label for a region satisfying the fixed-column error comparison at the indicated rate. In particular it permits guessing an entire regional answer string from a lossless code when that is cheaper. These labels are used in the proof only.

## Checks

[Shattering.lean](Shattering.lean) checks the answer comparison, the independent source selection by counting, and the product bound with exact exceptions. [The finite check](shattering.py) tests 2,040 sample patterns, 15,069 label comparisons, 2,880 substitutions and 16,739 directed graphs with one target per source. The three Lean reports use at most `propext`, `Classical.choice` and `Quot.sound` at trust zero. The VC, minimax, conditioning and asymptotic steps remain hand arguments. No independent verdict or priority claim.
