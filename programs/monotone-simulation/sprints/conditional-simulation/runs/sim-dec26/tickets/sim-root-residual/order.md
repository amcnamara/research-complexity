# How much can the positions of the common values move?

Here return to the **original** [fixed K3 seed](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/patch.md#model-and-fixed-seed). There is an additional restriction on simultaneous true extensions which uses their actual polynomial origin. The central assertion is a count. A match may use just a fixed positive fraction of the positions. Their displacement can change by a total of order $`L\ell`$, which exceeds the order $L$ radius in the ball guard. The count does not require matching a prescribed ordering exactly.

## A count on the fixed family

Keep $`k=\Theta(L\ell^{3/2})`$, $`c=\Theta(k/\ell)`$, $`L=\log_2 n`$, $`\ell=\log_2 L`$. A generator is a polynomial of degree below $c$ over the field of order $m$, evaluated on the integers $`1,\ldots,k`$. There are fewer than $m$ such positions. Every minimal true terminal equals the **set** of values of at least one generator.

A reference is any ordered list of at most $k$ records $`(a_i,u_i)`$ of a field value and a position in $`[k]`$. There is no hypothesis on the order, repeats or source of the list. Fix constants $`0\lt\theta\le1`$ and $`\Gamma\gt0`$. Say a generator $P$ fits the reference if for some subsequence $`i_1\lt\cdots\lt i_v`$ with $`v\ge\theta k`$ there are **distinct** positions $`p_1,\ldots,p_v\in[k]`$ satisfying

```math
 P(p_j)=a_{i_j},\qquad d_j=p_j-u_{i_j},\qquad\space
 \sum_{j=1}^{v-1}|d_{j+1}-d_j|\le \Gamma L\ell .
 \qquad (1)
```

The differences are integers. There is no order constraint on the chosen $`p_j`$. In particular this permits reversals inside the matching. The absolute displacement at the first match can be as large as $`k-1`$.

**Claim.** At most $`n^{B_0}`$ different generators fit any one reference, with $`B_0`$ fixed by $`\theta,\Gamma`$ and the family constants. This also bounds the number of distinct minimal true words with any such generator. No separation hypothesis is needed to prove this count.

### Incidence inequality

For a relation $`R\subseteq[k]\times\mathbb F_m`$ with $N$ pairs, consider all generators whose graphs meet $R$ in at least $t$ pairs. Put $`d=c-1`$. If $`t^2\gt dN`$, their number $M$ satisfies

```math
 M(t^2-dN)\le N(t-d).
 \qquad (2)
```

Here and below we use this when $`t\gt d`$. For each generator keep exactly $t$ incidences. Distinct generators share at most $d$, since their nonzero difference has at most that many roots. The sum of the $N$ incidence multiplicities is $`Mt`$. The sum of their squares is at most $`Mt+M(M-1)d`$. Cauchy–Schwarz proves (2) for $`M\gt0`$ and the empty case is immediate. This is [Corrádi's inequality, Rao lecture 3, Lemma 2](https://homes.cs.washington.edu/~anuprao/pubs/CSE599sExtremal/lecture3.pdf#page=1). The graph uses **positions and values together**. The same argument on unordered images would have no such pair intersection bound.

### Describing the displacements

Pad the reference to $k$ indices, leaving the added records unavailable for matches. Define

```math
 w=\left\lfloor\frac{\theta^2 k}{64c}\right\rfloor,\qquad
 t=\lceil\theta k/2\rceil,\qquad B=\lceil A L\rceil .
```

We have $`w=\Theta_\theta(\ell)`$. Take $`\kappa\gt0`$ with $`w\ge\kappa\ell`$ eventually and a fixed $`A\ge\max\{1,16\Gamma/(\kappa\theta)\}`$. Partition the reference indices into $B$ contiguous intervals as evenly as possible. Eventually $`B\lt k`$.

From any match in (1) extend its integer displacements to every index by holding the previous value, using the first value before the first match. This extension has total variation at most $`T=\Gamma L\ell`$. In each interval take the displacement at its left endpoint, divide by $w$ and round **down**, even for negative values. Call these integers $`h_1,\ldots,h_B`$.

* They satisfy $`|h_1|\le k`$ and $`\sum_{j\lt B}|h_{j+1}-h_j|\le T/w+B`$. Bound each rounded difference by the unrounded one plus one and telescope the portions of variation. There are at most
  $`(2k+1)2^B\binom{\lfloor T/w\rfloor+2B}{B}=2^{O_{\theta,\Gamma}(L)}`$
  choices by recording signs and absolute differences with slack.
* At most $`T/w`$ intervals have internal variation above $w$. They contain in total at most $`(T/w)\lceil k/B\rceil\le\theta k/4`$ indices eventually. At a match in any other interval the displacement differs by at most $`2w`$ from $`wh_j`$.

For each description take the union over the unpadded records in interval $j$ of the pairs $`(p,a_i)`$ with $`1\le p\le k`$ and $`|p-u_i-wh_j|\le 2w`$. This gives a relation with

```math
 N\le k(4w+1),\qquad
 (c-1)N\le\theta^2k^2/16+ck\le\theta^2k^2/8
```

eventually. At least $t$ chosen matches supply **distinct** incidences in that relation. Thus $`t^2-(c-1)N\ge\theta^2k^2/8`$. Formula (2) bounds the number of generators for this description by $`O_\theta(w+1)`$. Multiplying by the number of descriptions proves the claim.

For example, take the reference to be a given length-$`k`$ sequence with its own positions. If deleting in total at most $`\Gamma L\ell`$ entries of the two sequences leaves the same sequence, the matched offsets change by no more than the total number deleted. This supplies (1) with $`\theta=1/2`$ eventually. The reference could instead order the common core in any given way, use positions from one chosen realization, and ignore all the other values.

## Cutting and moving pieces of a match

Here is a consequence allowing **arbitrary jumps** at a limited number of cuts. It applies even if the first and last positions of the pieces are unknown. Put $`\tau=\log_2\ell`$. Fix the source list of values $`a_1,\ldots,a_k`$. As in (1) match at least $`\theta k`$ of them in index order at distinct target positions $`p_j`$. Allow a split of the matched sequence into $b$ nonempty consecutive pieces, with $`b\le\beta L/\tau`$ for fixed $`\beta\gt0`$. In each piece $h$ choose a sign $`\epsilon_h=\pm1`$. Count only internal changes, requiring

```math
 \sum_h\sum_{\substack{j,j+1\text{ in}\\ \text{piece }h}}
 \left|(p_{j+1}-p_j)-\epsilon_h(i_{j+1}-i_j)\right|\le\Gamma L\ell .
 \qquad (3)
```

For each $b$, fix beforehand at most $`2^{O(L)}`$ permutations of $b$ symbols. Require that the relative order of the **first** target positions of the pieces belong to this list. The other target positions need not be ordered, even within each piece. The number of distinct target generators is still polynomial.

Indeed take the $b$ first matched source indices, the unordered set of their $b$ target positions, the relative order and the signs. Beside the permutation there are at most $`2^b\binom{k}{b}^2`$ choices. Their log is $`O(b\log_2(\mathrm e k/b))=O_\beta(L)`$ by monotonicity up to $k$ and $`\log_2(k\tau/L)=O(\tau)`$. Summing over $b$ still costs a polynomial. From these data make one reference. From a first source index $I$ up to the next such index, exclusive, with corresponding first target $P$, put

```math
 u_i=P+\epsilon_h(i-I).
```

Ignore the prefix before the first anchor and use the final rule through the end. Here reference positions can range from $`-k`$ to $`2k`$. The proof of (1) is unchanged on allowing these integers, replacing the initial count $`2k+1`$ by $`4k+1`$ and keeping the incident target positions in $`[k]`$. Each first matched displacement is zero. Inside each piece the variation is precisely its contribution to (3). The jump to zero at the next piece is at most that same contribution by the triangle inequality. Thus (1) holds with twice the constant, proving the count. There is no charge for the unspecified cut locations besides the first indices already counted.

For $`b=O(L/\ell)`$ allow **all** orders since $`\log_2(b!)=O(L)`$. At the larger limit $`b=O(L/\tau)`$ one may for instance allow all orders obtained by recursively splitting a list into consecutive parts and swapping the two parts at any binary node. Encode a plane binary tree by its preorder leaf and internal-node bits, and one swap bit per internal node, for fewer than $`3b`$ bits. Both examples permit independent reflections of the pieces. No bound on the jump between consecutive pieces is imposed. Without some bound on the permutation list the above count at the larger limit would be insufficient.

## Applying the count to terminal projections

Fix a block bag or pair at the usual polynomial raw prices, with an exact value $z$ on its union $U$. Use any polynomial number $`n^F`$ of reference lists at this $z$, fixed across the conditional low class but allowed to differ across projections. Call a low terminal covered when **some** generator giving its image satisfies (1) for one of the lists.

* If every extension is covered, the number of distinct low terminals at $z$ is at most $`n^{F+B_0}`$, so the positive packing test suffices there. For this assertion the lists need not be constructible or supplied to the circuit. The test can use just the number of actual extensions as in [the earlier terminal count](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/overlap.md#actual-extension-with-a-small-number-of-terminals). In particular, if for every high word one affordable bag has such covers at **each** of its offered values, the all-bag numerical comparison has advantage one. The lists may even be chosen after fixing that high word, as long as the count bounds the entire indicated positive class.
* More generally, if the lists have ordinary polynomial descriptions as functions of $z$, form the subclass of actual low rows covered at their own projection. Membership has polynomial ordinary size. One quantified block suffices to check a generator, equality of its image with the terminal and the match in (1) using the list. The [all-length price](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#choosing-among-more-than-polynomially-many-contexts) applies at a fixed degree. Thresholds and integer bounds can be hardwired. For this subclass all its exact projections have small positive packing. One positive test accepts it and rejects **every** actual high. This gives at least its low probability as directed advantage on the original pair of laws. OR the tests for polynomially many bags or matched unions to cover the corresponding union of events. One can use the whole union as a bag at the product of the two raw capacities. A list depending on an extra $`O(L)`$ bits selected separately on each low row is allowed by counting all their possible values. The bits do not enter the data wires.
* For the [small total projection ranges](support.md#consequences-at-a-fixed-price), even an arbitrary table of polynomially many references per **supported** projection fits that ordinary price, with an empty default for all other projections. At larger ranges the first, whole-class version still holds without any representation condition. The partial-mass conclusion would need an additional argument for an arbitrary unpriced table.

Thus at the prices required for a hard law, no mass of at least the requested inverse polynomial size can have a shared positional description of this form with the stated ordinary cost. This is an implication of the numerical test itself on **actual minimal true words**. It has no assumption about the distribution of polynomial coefficients.

## A restriction on the remaining packings

There is also a conclusion about every surviving large pack in the full domain. Fix any desired exponent $J$, distance factor $D$, and constants in (1). Start with a separated family of more than $`n^{J+B_0+2}`$ low residuals at some $z$, with distance above $`DL`$. Choose one full generator for each resulting terminal and use its own ordered sequence as a reference. Put a directed edge from this terminal to any other if **any** generator of the other fits that reference. Each outdegree is at most $`n^{B_0}`$. In every induced subgraph some vertex has at most $`2n^{B_0}`$ neighbors ignoring direction, by averaging the total outdegree. Repeatedly retaining such a vertex and removing its neighbors and itself gives more than $`n^J`$ vertices with no edge between them for large lengths. The separation of the original residuals remains.

In particular take $`\theta=1/8`$. The [common core](balanced.md#a-problem-on-the-seed-alone) has more than $`k/4`$ positions. Between any two retained words choose the indicated generator of the first and **any** generator of the second. Match any $`\lceil k/8\rceil`$ distinct common values, using one occurrence of each on either side and ordering by position on the first. The integer displacements must have total variation **above** $`\Gamma L\ell`$. This is true in either direction with its respective chosen reference. The statement does not quantify simultaneously over every possible reference generator of the first word.

The same thinning works using (3) in the edge rule, with an enlarged $`B_0`$ and any fixed menu of the indicated orders. Even with these cuts and independent changes of orientation, a retained pair has no matching satisfying (3) for the listed orders. One may include all permutations at the smaller limit and the binary-tree orders at the larger limit in this single rule.

Requiring the numerical comparison at the larger initial exponent still costs a single polynomial. Thus the unresolved one-word test in [the completion argument](completion.md#one-high-word-and-only-positive-packings) can demand this extra property of each supplying positive list, separately at each selected value and matched pair. The partner choices are unaffected. The same conclusion applies to the smaller lists on the probability supports from [the support argument](support.md#consequences-at-a-fixed-price) when using its larger cutoffs. Counting common **values** alone does not bound their displacement in the two orders. I do not have an exclusion for families with these large order changes.


## Verification

[Order.lean](Order.lean) derives (2) from the two moment bounds and checks the signed rounding step, the relation window, reflection and reset arithmetic, integer retention and the final thinning charge. [order.py](order.py) checks 16,807 signed sequences, 1,545 partial matches including repeats on the reference side, 63,890 matches with cuts and orientations, all 2,223 nonempty uniform set families on ground sets of sizes one through five, and 4,096 directed graphs on four vertices without loops. These controls concern the counts. The polynomial intersection argument, asymptotic choice of parameters and application to the positive circuits are hand proofs.
