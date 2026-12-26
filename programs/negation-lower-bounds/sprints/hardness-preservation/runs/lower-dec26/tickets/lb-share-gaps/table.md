# Exact graph thresholds on all the active layers

**Candidate theorem.** At every sufficiently large fixed K3 length with $`r\ge1.99Q`$, one deterministic graph threshold on each tree word realizes every named single-bit pin exactly, simultaneously at all weights. The thresholds may vary arbitrarily between tree words. We first prove existence including the Boolean word capacities. The [implementation](cost.md) then prices a single ordinary nonuniform DAG.

Use [the fixed K3 parameters](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). The graph has $w$ vertices, $`Q=\binom w2`$ edges and a target clique of size $`k=\lceil w/2\rceil`$ with $`e=\binom k2`$ edges. The two branches use $`r=2m(2^j-1)\le2Q`$ tree bits in all, where $m$ and the depth parameter $j$ are polylogarithmic in $w$. Put $`N=r+Q`$ and ignore the original suffix. We reinstate it at the end. A row is an individual tree word. Its answer in graph column $s$ is one if and only if $`s\ge\tau`$, where $`0\le\tau\le Q+1`$. In dual coordinates we count zeros and rejections, with dual threshold $`Q+1-\tau`$.

## 1. The nominal data

Let $`p_s`$ be the fraction of original $s$-edge graphs containing the clique, and $`\pi_s=p_s-p_{s-1}`$ for $`1\le s\le Q`$. The increments are nonnegative by a random ordering of the edges. For the two branch votes take constant acceptance on agreement at one, constant rejection on agreement at zero, and on disagreement distribute the thresholds with probabilities $`\pi_s`$. This gives K3's exact totals and tree incidences in expectation. It also gives each named graph incidence by edge transitivity. In fact we can replace each seed by the [ordinary cyclic replacement](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/price.md#a-small-ordinary-replacement-for-every-seed), which preserves every branch profile and individual pin by disjoint composition. Use these replacements throughout, including for the supply of agreement words.

Write $`B_s=\binom Qs`$, $`C_h=\binom rh`$ and let $`D_h`$ count disagreement words at tree weight $h$. For a fixed edge let $`P_l`$ count pivotal assignments with $l$ ones in the other $`N-1`$ bits. Under the nominal data
```math
P_l=\sum_{h+s-1=l} D_h\pi_s\binom{Q-1}{s-1}. \qquad (10)
```
Indeed a threshold $s$ on one word contributes just this binomial denomination at that index, and $`P_l`$ is the difference of the two pins. The dual formula uses $`\rho_s=\pi_{Q+1-s}`$, the increase of the rejection fraction at $s$ missing edges.

## 2. Word supplies for three operations

We specify all reservations before rounding. Use the following operations in either orientation. All modifying sets are disjoint, except that a word explicitly assigned threshold one in step 3 can later change to zero or two. Reservations on different tree layers are disjoint by weight. In the following, tree weight $h$ is in the orientation of the operation.

* **Constant changes.** A change of one constant answer adds or deletes a winner at every graph count. Reserve singletons of either agreement type. To transfer one incidence from $i$ to $l$, reserve a pair related by moving the one at $i$ to the zero at $l$, winning on the source and losing on the destination. Exchange the constant answers.
* **Column zero.** Use separate agreement-at-one words. To add at zero alone change threshold one to zero, and to delete change zero to one. To move an incidence, force both votes to one on both members of a pair, avoiding the exchanged bits just as for disagreement. Start the source at threshold zero and the destination at one, then interchange these. The supply of initial threshold-one words will come from the pivotal quotas.
* **Interior columns.** To delete only at column $s$, change threshold $s$ to $`s+1`$. To add there, reverse the change. Use singles of each kind and pairs with thresholds $s$ on the source and $`s+1`$ on the destination. Interchanging their thresholds changes only the two specified tree incidences at column $s$.

Here are the details ensuring there is no assumption of an independent supply at every entry of a table.

For constant changes we use [the paired cylinders in the ordinary construction](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/price.md#exact-large-adjustments-with-a-polynomial-number-of-comparisons). In opposite branches expose a positive pivot at the departing bit and a negative pivot at the arriving bit. The two branch votes are then both one at the source and both zero at the destination. Positions in the same branch use two such transfers through an opposite-branch position. These are disjoint pairs of actual words. For the interior columns force disagreement avoiding the two exchanged positions, as in [the paired-color construction](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/middle.md#1-make-a-preliminary-table). It suffices to use opposite-branch pairs here too. Force each branch by fixing the two root inputs avoiding its single designated position. A vote needs only a path.

In a cylinder all fixed choices, including disjoint tags, take $`O(mj^2)`$ bits. For clarity, use $`100j^2`$ tag positions in distinct seed blocks. The exposures use at most $`5j^2`$ blocks. Choose the other tag bits greedily to avoid all previously assigned patterns, using identical free tag bits on paired words. There are exponentially many choices in $`j^2`$ and polynomially many reservations. The source and destination of a pair have the same free positions and the same fixed weight. At every rank used for changes both $h$ and $`r-h`$ are at least $`w/3`$ eventually, as also checked below. Prescribing each bit costs at most $`O(\ln w)`$ in negative log probability on its layer. Thus even after tagging each cylinder has at least
```math
C_h\exp(-O(mj^2\ln w))=C_h\exp(-o(w))
```
completions. The exceptional locations of the ordinary seed pivots can be fixed identically on all completions.

For a reserved pair of disagreement cylinders use a joint distribution of the two thresholds with the required marginal on each. Start with identical thresholds and exchange mass $`\min(\pi_s,\pi_{s+1})`$ from each of the diagonal entries at $`s,s+1`$ to the two off-diagonal entries. Use dual colors when needed. Round these joint colors jointly on the common free bits, and round single colors on each unpaired cylinder and on the remainder of the disagreement layer. The rounding preserves the number and all incidences for each color up to polynomial error, as detailed in [the cost proof](cost.md). Thus at a designated interior column each type of change has supply at least
```math
C_h\exp(-O(mj^2\ln w))\min(\pi_s,\pi_{s+1})-\mathrm{poly}(n). \qquad (11)
```
Substitute $`\rho`$ in dual coordinates. We reserve only the two interior columns for each total in step 5. Adjacent columns can use a common color on **different** cylinders.

Whenever signed count and incidence changes at a tree layer obey the sum condition and have magnitude at most $B$ per entry, first correct the count using singles. Every remaining incidence discrepancy is at most $`2B`$ and the discrepancies sum to zero. Route excesses to deficits as above. This uses $`O(rB)`$ units, even charging both steps through the opposite branch.

## 3. Match all the edge differences first

On each tree layer after the preliminary rounding, trim the number of words of color $s$ to exactly
```math
c_{h,s}=\max(0,\lfloor D_h\pi_s\rfloor-n^{12}) . \qquad (12)
```
The rounding errors per color are below $`n^{12}`$ for large $n$. Remove only polynomially many words, losing at most polynomially many instances of (11). Make the removed words constant losers if $`h\le r/2`$ in ones, constant winners otherwise. This choice matters at both ends. Mark pairs touching a removed word unavailable for later changes. The number and each incidence for each color are still within polynomial error.

The unused part of each $`P_l`$ is a **nonnegative integer** by (10). Each unused unit is realized on an agreement-at-one word of tree weight $l$, changing its threshold from zero to one, or by the same operation in dual coordinates at tree zero count $`N-1-l`$. This changes the answer at just one graph column. Use the direction with smaller tree weight. If both weights are at most $`N/2`$, split the units evenly between directions, to within one. Use dedicated cylinders. No indexed difference interferes with another.

To check the quotas, put $`a=\min(l,N-1-l)`$. The amount still required is at most a polynomial times $`W_a=\binom Q{\min(a,\lfloor Q/2\rfloor)}`$ since each missing color count is polynomial. A nonzero crossing requires $`a\ge w/2-1`$ by the first possible graph win and loss. At the split the two possible ranks in their respective coordinates differ by at most one. For $`a\le Q/2`$ the tree supply exceeds $`B_a`$ by a factor at least $`1.99^a`$ before cylinder costs. From $`Q/2`$ to $`(N-1)/2`$ the smaller tree distance to an end is at least $`.49Q`$, and $`F(1.99,.49)\gt1`$ against $`\ln 2`$. Thus these changes fit. This step will also supply the one-sided rounding reserve at column one.

**Reserve part of these quotas for the last rounding.** For each total weight treated in steps 5–6, with its chosen orientation, weight $d$ and columns $`s,s+1`$, put $`L=B_s+B_{s+1}`$. Assign $L$ units at index $`d-1`$ to a separate group for column one. At index $d$ assign $`n^4 L`$ units per type to the additions and pair destinations for column zero. Set aside equal room for the unchanged sources and deletions. Give any excess units their own cylinder. These requirements use just the parameters of the columns, independently of the errors to be corrected.

Here is why these allocations fit. At the tree rank $`d-s`$ the counts in (12) before trimming at both colors $s$ and $`s+1`$ exceed $`n^{12}`$ by the supply estimates of step 5, which use only the nominal profiles for this assertion. Consequently the unused quota is at least $`n^{12}\binom{Q-1}{s-1}`$ at index $`d-1`$ and at least $`n^{12}\binom{Q-1}s`$ at index $d$. Both denominations exceed or equal $`B_s/Q`$, and $`L\le(Q+1)B_s`$. There are $`O(n^2)`$ types per column and at most two neighboring totals per orientation requesting units at a given index. Each request therefore uses a vanishing fraction of the unused quota, even after splitting. The index in this orientation is always at most $`N/2`$. The unchanged members of the pairs and the deletion groups fit by the same tree capacity estimate.

## 4. Move both ends together

Write $`D,Y_i,M`$ for the signed polynomial deficits in [equation (3)](transport.md#how-to-use-the-lemma-for-all-the-pins). Here $D$ is the count deficit polynomial, distinct from the disagreement layer sizes $`D_h`$. These are deterministic errors now. We check the required inputs to the two interpolation calculations.

* At $`J\lt J_0=e+\lfloor .20Q\rfloor`$ ones, all participating tree ranks are below $`r/2`$. On disagreement words at $`h+s=J`$ the difference from the nominal prescription in count or an individual incidence is at most polynomial and at most $`2C_h p_s`$ by (12) and the direction of trimming. Multiply by $`B_s`$. The threshold-one correction at this index costs at most a polynomial times the corresponding sum at $`h+s=J+1`$ using $`\pi_s\le p_s`$. Therefore the [source bound (4)](low.md#input-to-the-calculation) holds and errors vanish below $`e-1`$.
* At $`v=N-J\lt b=\lfloor .99 w\rfloor`$ zeros the same argument uses the dual rejection fraction. All participating ranks are in the dual half of the tree. The [fixed-size rejection bound](high.md#a-lower-tail-bound-at-fixed-missing-edge-count) gives precisely the hypothesis for (6). For the original one-incidences, take the difference of the total and the dual zero-incidences, which costs only a constant factor. The errors vanish below $`w/2-1`$ zeros.
* Throughout the rest of the cube the raw absolute error in each statistic is at most a polynomial times $`W_{\min(J,N-J)}`$. Each color contributes only polynomial rounding or trimming error at fixed tree weight, and the agreement corrections are confined to their own extremes of graph weight.

Apply [the simultaneous transport](transport.md#how-to-use-the-lemma-for-all-the-pins) to these two ends of the counts and all but the last tree incidence. The low quotient uses original tree weights from $`e-1`$ to at most $`(.78+o(1))Q`$. The high quotient uses tree zero counts from $`w/2-1`$ to at most $`Q+b-2`$. The two supports are disjoint and their shifted binomial rows avoid the opposite end. Round within each support as prescribed and define the last incidence by the layer sum. The [low](low.md#the-two-capacity-estimates) and [high](high.md#constant-row-costs) estimates show all these integer corrections fit in the constant-change cylinders even with the polynomial cost of routing the last incidence. Implement them. The whole table still has the correct graph differences. The remaining deficits vanish outside
```math
J_0\le J\le N-b . \qquad (13)
```

## 5. Size of each remaining correction

In (13) write $`v=N-J`$. We use two adjacent interior columns, counted in ones if $`J\le N/2`$, in zeros otherwise. Denote the weight in that direction by $d$, and the columns by $`s,s+1`$.

**Regular range, $`v\ge .10Q`$.** In original ones take the graph column nearest to
```math
e+(Q-e)\frac{J-e}{N-e}
```
and its neighbor, using either rounding to consecutive columns. This leaves both tree distances from the endpoints linear in $Q$. The original graph columns have at least $`e+\Omega(Q)`$ and at most $`Q-\Omega(Q)`$ ones. For each such original count $t$ and its bounded shifts, forcing one particular clique and deleting a uniform edge gives
```math
B_t\pi_t\ge(1-o(1))\frac et\binom{Q-e}{t-e}.
```
Indeed the forced clique is unique with probability $`1-o(1)`$. A second one changing $l$ vertices requires at least $`l(k-1)/2`$ additional edges at density bounded away from one, against at most $`w^{2l}`$ choices. See also [the previous bound (23)](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/middle.md#2-where-to-reserve-the-changes). Consequently (11) times the corresponding graph binomial has lower log rate
```math
F((N-e)/Q,(J-e)/Q)=F((N-e)/Q,v/Q). \qquad (14)
```
This follows by Stirling, splitting $`J-e`$ in proportion to $r$ and $`Q-e`$. Bounded shifts cost polynomial factors.

The count and directly treated incidence errors are exponentially smaller. For the transported terms this follows from (5), (7) and their rounding estimates, using either argument of (14). The scale $`W_{\min(J,N-J)}`$ also has strictly smaller rate. For $`J\le N/2`$ use $`F(2.74,.20)\gt .71`$. For higher $J$ use the strict comparisons at the end of [the high remainder estimate](high.md#size-of-the-remainder). The margins are uniform. In particular the polynomial subtractions in (11) and (12) are harmless.

**Near the full graph, $`b\le v\lt .10Q`$.** Use missing-edge columns $`U,U+1`$ from [the first adjustable columns](high.md#the-first-adjustable-graph-columns). Their tree zero counts are at least $`(.49-o(1))w`$. By (9), the weighted supply in (11) is at least $`S_v\exp(-o(w))`$. The raw errors and (8) fit with a factor $`\exp(-\Omega(w))`$ to spare, including any polynomial factors.

**Graph moment and last tree coordinate.** The regular scale in (14) increases up to $`J=(N+e)/2`$ and decreases thereafter. Use the prefix recurrence (3) up to that point and its suffix version afterwards. For a regular suffix reaching the small-zero range, the latter contributes at most polynomial times $`B_{\lfloor .10Q\rfloor}\exp(.028Q)`$, of rate below $`F(2.74,.10)`$. This follows also from $`F(2.74,.10)-F(1,.10)\ge .10\ln(2.74)`$ by the ratio of binomials. For the small-zero range itself use the suffix version and (8)–(9). This bounds the graph moment with the same exponential slack. The last tree incidence follows by the sum relation. Converting a triple of original deficits $`(D_J,M_J,Y_{i,J})`$ to zeros and rejections gives $`(-D_J,M_J-QD_J,Y_{i,J}-D_J)`$, writing $`D_J`$ here for the coefficient of $D$. Thus all estimates remain sufficient in the chosen orientation.

## 6. Exact integer repair of one total weight

Use signed deficits $`a,m,y`$ for count, graph moment and tree incidence vector at weight $d$ in the chosen direction. Thus $`\sum_i y_i=da-m`$. The moment $m$ is divisible by $Q$ by transitivity. Take the following target corrections in units including graph multiplicities.
```math
u=(s+1)a-m,\qquad v'=m-sa.
```
Their sum is $a$ and their moment is $m$. Give the first column tree vector $`(d-s)u`$ on the first coordinate alone and the second the rest of $y$. Each sum is its tree weight times its count.

Divide each column by its own binomial, then round its count **upward**, even for negative changes. Round all but the first incidence to nearest integers and use the first to enforce the sum. Make these changes by (11) using the slack proved above. Write $`u',v''`$ for the actual weighted changes. Then
```math
t=\frac{su'+(s+1)v''-m}{Q}\in\mathbb Z,\qquad 0\le t\le B_s+B_{s+1}. \qquad (15)
```
This uses $`Q\mid iB_i`$ and the two one-sided rounding errors.

At tree rank $`d-1`$ change $t$ thresholds from one to two. Only graph column one changes. Use the dedicated $L$ rows from step 3. The residual moment is now zero. The remaining count and each incidence error have magnitude at most $`3nL`$ for large $n$. Indeed the initial roundings change each weighted count by at most its binomial, each first incidence by at most $`2r`$ times its binomial and the column-one operation costs at most $`QL`$ in any entry. Their sums now obey the layer condition at tree rank $d$, regardless of which $t$ words were used.

Use the column-zero singles and pairs of step 3 to fix these final integers. The $`O(n^2 L)`$ changes fit within the $`n^4 L`$ instances per type. This prescribes an integer threshold on every tree word. All these last operations change just one graph column of the affected word. They can therefore be made for every total in (13) independently, including across the change of orientation. The graph differences were needed for (3) before the last step. Their final exactness follows afresh from the full pin equalities.

Every layer now has the correct integer total, graph moment and each tree incidence. Edge transitivity gives each graph incidence by division by $Q$. Subtracting incidences from totals gives the other pin direction. Convolving with the free suffix restores all full-cube pins, using the unpinned totals for a suffix coordinate. This proves the theorem.

[Finish.lean](Finish.lean) checks the binomial divisibility, the overshoot bound, the final incidence sum and the one-column property. [stress.py](stress.py) tests the signed arithmetic through both orientations and both transports on 36 synthetic arrays with 756 individual weight repairs. The script assumes the needed supplies. The actual K3 capacity and selection arguments are hand proofs.
