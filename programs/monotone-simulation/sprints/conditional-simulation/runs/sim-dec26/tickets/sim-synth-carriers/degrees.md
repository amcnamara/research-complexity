# Paying for incompatible stars with the same law of labelled degrees

**Additional sufficient hypothesis at the actual gap.** A winner may depend arbitrarily on the **labelled degree vector** of the low graph. The proof in the winning entry may depend on the whole graph. We can use a different placement for each candidate center, including stars centered at every vertex. This result requires enough density. A [converse for the placement rule](#the-low-density-control) shows why.

## Claim and price

Keep the [native model](demand.md#guarantee) and eventual ordinary size premise. Fix positive constants $`\beta,\gamma,c`$ and choose

```math
0\le\sigma\lt\min(\gamma,1/2),\qquad
\Delta=cN^{-\sigma}\lt1/6,\qquad
1/2+\Delta\le w/N\le 2/3 .
\qquad (10)
```

At each sufficiently large order $V$ assume **in addition** a list of $`L\le N^D`$ signed answers of maximum price $`s\le N^C`$, all rejecting every false graph at the **one** weight $`w+g`$, $`g=\lceil\sqrt{\log_2 N}\rceil`$. Entry $j$ names a center $`c_j`$ and a set $`E_j`$ of $`m_j\ge N^\beta`$ edges incident with that center. Repeated centers, overlaps and wildly different sizes are allowed. Require

```math
\begin{aligned}
&\forall \text{ labelled degree vectors }d\text{ of low true graphs},\space
 \exists j,\ \forall Y\text{ low true with }\deg(Y)=d,\\[0pt]
&\hspace{40pt}\exists\text{ an accepting proof in entry }j
 \text{ with } |T\cap E_j|\le m_j N^{-\gamma}.
\end{aligned}
\qquad (11)
```

Then every old native interval of span $`\lceil\sqrt{\log_2 r}\rceil`$ has a positive answer at one fixed polynomial degree, for all sufficiently large old edge lengths $`r=\binom v2`$. Use

```math
\eta=\tfrac18\min(\beta,1/2-\sigma,\gamma-\sigma),\qquad
V=\lceil r^{4/\eta}\rceil .
\qquad (12)
```

The gate and NOT bounds are [exactly (9)](stars.md#pay-the-positive-conversion) at this enlargement, so the size degree is independent of length. The proof uses only the additional list. For the opposite existence direction, positive bands at every start of that span supply a single zero-price answer at any allowed central start. No new ordinary-only upper bound is asserted.

### Why different placements are needed

In a threshold placement at an essential old positive word, every witness uses the dedicated center. For example take an old minimum clique with any one of its edges live on that star. Setting that edge to zero must destroy all witnesses, so none could have omitted that center. For a list naming every center there cannot be a common *labelled graph* with this property simultaneously for all centers and with clique number exactly $K$. The construction below gives a common **distribution on profiles**. The matrices of winning proofs on individual graphs can still differ.

## Data roles and spare vertices

Fix an old weight $`0\le a\le r`$. Use $r$ data groups and one reserve group at one distinguished vertex. Write

```math
b=2\left\lfloor\frac{V\Delta N^{-\eta}}{2(r+1)}\right\rfloor,\qquad
b_j=2\left\lfloor\frac{\min(m_j,V\Delta)N^{-\eta}}{2(r+1)}\right\rfloor .
\qquad (13)
```

Each group has $b$ different leaf vertices joined to the distinguished vertex by possible input edges. All leaves are distinct. Entry $j$ will designate $`b_j`$ positions per group in the manner described below. In particular $`b_j/r\to\infty`$ uniformly, because $`\min(m_j,V\Delta)=\Omega(N^{8\eta})`$ and $`r=O(N^{\eta/8})`$. In a data group test at least $`b/2+1`$ high positions. Ignore the reserve.

Use [TABLE's star layout (17)](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/forest.md#lay-out-the-data-and-reserve) and [LIMIT's record verification](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit). For clarity, the verifier of the increasing predicate on these positions counts the groups, guesses $`\lceil v/2\rceil`$ old vertices by membership bits and checks all their required pairs. It takes $`O((r+1)b\log V+r+v\log v)=o(V\Delta)`$ gates. Put each possible input value or consistent local gate assignment in the appropriate part, join compatible records across parts and demand output one. The distinguished vertex is a singleton connected to all records except for the prescribed links to the value-one input records, which are the leaves. Include separate input parts even for reserve positions. A transversal can use any accepting subword of the high positions. Increasingness gives exactly HC on the threshold bits.

Complete to $`K=\lceil V/2\rceil`$ parts with fully joined singletons. Call the resulting graph the core, of order $`p=K+o(V\Delta)`$. Put $`z=V-p`$. Every core vertex misses at most $`o(V\Delta)`$ other core vertices. Only $`o(V\Delta)`$ exceptional core vertices including the distinguished vertex and all record roles are needed. All other core vertices are padding singletons. The low filling has $`rb/2+a`$ high data edges and no high reserve edge. Thus its total internal core edge count $B$ and distinguished vertex degree within the core are known before the input. Only degrees of the leaf roles can vary on this layer, each by one.

Split the $z$ spares into $`t=\lceil16/\Delta\rceil`$ groups of sizes

```math
z_i=\lfloor(i+1)z/t\rfloor-\lfloor iz/t\rfloor,\qquad 0\le i\lt t .
```

Use all edges between groups and none within. Give each group two private padding singletons, all $`2t`$ different. No vertex of the group can meet either of its private singletons. A clique using $l$ spares misses $`2l`$ core parts and hence has size at most $`K-l`$. All other links between spares and core are available without changing the answer. This is the reason for using several spare groups at these higher densities.

## Cross links with an interchangeable center degree

Let $X$ be the number of cross links required, and $`\rho`$ their density. We have

```math
\begin{aligned}
X &= w-B-\tbinom z2+\sum_i\tbinom{z_i}2,\\[0pt]
\rho &= X/(pz)=2w/N-1+1/(2t)+o(\Delta).
\end{aligned}
\qquad (14)
```

Indeed $`B=\binom p2-o(V^2\Delta)`$, $`\sum z_i^2=z^2/t+O(t)`$ and $`p,z=V/2+o(V\Delta)`$. In particular $`3\Delta/2\le\rho\le2/5`$ eventually. All estimates hold for the same constants over the old weights. Set $`q=\lfloor\rho t\rfloor`$. Each private row links to the next $q$ spare groups cyclically, avoiding its own since $`q\lt t`$. This uses exactly $`2qz`$ links, gives every spare $`2q`$ such neighbors and gives these rows cross counts within one of $`qz/t`$ by the floor differences.

For the remaining rows write

```math
h=\left\lfloor\frac{X-2qz}{p-2t}\right\rfloor=\rho z+O(1),\qquad
D_0=p-1+h,\qquad W=\lceil\Delta z/4\rceil .
\qquad (15)
```

The error estimate uses $`0\le\rho t-q\lt1`$ and $`t=o(V)`$. Allocate row counts summing to $`X-2qz`$. Given any such counts between zero and $z$, assign the requested links successively along one cyclic list of the spares, continuing where the previous row ended. No row repeats a neighbor. Every spare receives its fixed number of links from this list, depending only on its position and **the total**.

Choose initial row counts as follows.

* Give the distinguished vertex $h$. Give each leaf $h$ plus the number of core links it misses with its variable link low. Its degree is exactly $`D_0`$ when low and $`D_0+1`$ when high. Give other exceptional core rows $h$.
* Reserve one ordinary padding singleton with count $`h+i`$ for each integer $`-W\le i\le W`$. The offsets sum to zero. Use two further disjoint groups of $`\lfloor p/8\rfloor`$ ordinary singletons with counts $h$ and $`h+1`$, respectively.
* Distribute the remaining total as evenly as possible on the remaining ordinary singletons. There are $`\Omega(V)`$ such rows since $`2W+1\le z/12+3`$, $`2t=o(V)`$ and the exceptional set is sublinear. The deviation from $h$ on these remaining rows is $`o(V\Delta)`$. Indeed the total to correct is $`O(V)+o(V^2\Delta)`$ by the number and size of the exceptional adjustments. Every count is in range since $`h\ge2W`$ and $`h+2W\le z`$ eventually.

All low degrees are in $`[D_0-W,D_0+W]`$. The exceptional and balancing rows have deviation $`o(V\Delta)`$. Private rows differ by at most $`z/t+O(1)`$. A spare in group $i$ has degree $`z-z_i+\rho p+O(1)`$, by the two allocations, so differs by at most $`z/t+o(V\Delta)`$. Here $`z/t\le\Delta z/16`$. Thus the low degree histogram is fixed, with a positive constant fraction at each of $`D_0,D_0+1`$. Only which leaves carry the two values can depend on the old word and fill.

To put **any** attained degree $`D_0+i`$ on the distinguished vertex, write its initial degree as $`D_0+e`$. Change the distinguished count from $h$ to $`h+i-e`$ and that reserved singleton's count from $`h+i`$ to $`h+e`$. Reapply the cyclic allocation. This swaps the two degrees and leaves every other degree unchanged. Neither the requested total nor the histogram changes. In particular no runtime degree computation is needed.

## From a degree vector to a fixed wiring

One draw selects $j$ uniformly, then a uniform labelling $d$ of the common degree histogram. Place the distinguished vertex at $`c_j`$, swapping its degree to $`d_{c_j}`$. The labels of its neighbors in the specified set form a fixed $`m_j`$-element set $`B_j`$.

Designate $`b_j`$ leaves per group. In each data group set half the **nondesignated** positions high, with all other nondesignated positions low. All reserve positions are low in the low graph. Among the designated roles the counts of degrees $`D_0+1`$ and $`D_0`$ on old weight $a$ must be

```math
n_+=rb_j/2+a,\qquad n_-=(r+1)b_j-n_+ .
\qquad (16)
```

If $`B_j`$ lacks these counts in $d$, buy the zero answer for this draw. Otherwise choose a uniform subset $`A\subseteq B_j`$ having exactly these counts and no other degrees. Map the designated roles uniformly bijectively onto $A$, **without** matching their individual degrees. Map all remaining unplaced roles to labels with their prescribed degrees in $d$. The counts match, and these remaining roles have known degrees. All choices precede the input.

In each data group choose one uniform designated position for the live pair $`(x_i,0)`$ and a uniform $`b_j/2`$ of the other designated positions as constant highs. The remaining positions receive genuine low pairs. In the reserve suppress the negative rail on $`a+g`$ uniform distinct designated positions. Use genuine pairs at all other fixed positions. Each choice of positions is independent across groups. Eventually $`a+g\le2r\le b_j`$. All original labels have one consistent substitution throughout the entry.

For any old input the physical graph computes HC through its threshold bits and has weight $`w-a+|x|`$ before reserve additions. If $x$ is false and $`|x|\le a+g`$, turn on $`a+g-|x|`$ suppressed reserve positions. The resulting graph is false at exactly $`w+g`$ and its genuine rails dominate all supplied rails. Thus **every** paid copy rejects, including on false inputs below $a$. No intermediate rejection is assumed.

## The surviving probability

Fix a true old word $x$ of weight $a$. Let $`\mu`$ denote the uniform degree-vector law above and $`G_j`$ the profiles with enough of each degree in $`B_j`$. The intersection of all $`G_j`$ has probability at least half eventually. Both degree classes have constant density while $`(r+1)b_j=o(m_j)`$. For either class its membership on the labels is uniform at the prescribed count. Generate independent indicators at that density and condition on their total, a mode of probability at least $`1/(V+1)`$. A binomial half-mean tail times $`V+1`$ is exponentially small in $`m_j`$ up to this polynomial factor. Union over both classes and all entries.

For fixed $j$ the actual low graph has degree-vector **subprobability** law exactly $`\mu`$ restricted to $`G_j`$, with the remaining mass aborted. Indeed, conditional on a chosen subset $A$, its degrees are a uniform reshuffle of its prescribed multiset. This follows from the blind random bijection even for a fixed pattern of high roles with the totals (16). Outside $A$ every prescribed value stays in place. The kernel from initial to final vectors is symmetric. For each possible transition via $A$, the reverse chooses that same subset with the same probability, since the two class counts in $`B_j`$ have not changed. The reshuffle probability is the reciprocal of $`\binom{n_++n_-}{n_+}`$ in both directions. Therefore the column sums equal the row sums, which are one on good profiles and zero elsewhere. This proves the law **without** assuming the winning entry is independent of the graph.

Use (11) on the **final** degree profile. For each good profile assigned to $j$, every resulting low true graph for this index admits a suitable proof. Fix one from the graph alone. Even conditional on the placement and entire low graph, the hidden live position for an old zero remains uniform among the $`b_j/2`$ designated low positions of its group. Each such choice has the same number and probability of compatible fills. The reserve sample is still independent. No positive request is lost, and only live zeros and suppressed reserve labels can lose negative requests. Their conflict probability is bounded by

```math
\frac{(2+a+g)m_j N^{-\gamma}}{b_j}
=O(r^2 N^{\sigma+\eta-\gamma})=o(1).
\qquad (17)
```

For the data term sum over disjoint groups before applying the price bound. For the estimate use $`m_j\le V`$ in (13). The exponent follows from (12). Thus each selected pair of good final profile and its winning index contributes at least half its profile mass conditional on drawing that index. Summing over the intersection of the $`G_j`$ gives success probability at least $`1/(4L)`$ per old true word on this layer.

Take $`8L(r+1)`$ independent draws and fix a successful list by the union bound $`2^r\exp(-2(r+1))\lt1`$. Each draw costs at most $`s+1`$ including the OR. All choices of indices, degree vectors, placements, permutations, masks and samples are constants in this nonuniform circuit. No table of all profiles is purchased, and the winning map is not computed. Apply [the block and exact selector step](stars.md#pay-the-positive-conversion) since $`g\ge\lceil\sqrt{\log_2 r}\rceil`$. This proves the claim.

## The low-density control

For **full stars** the power cutoff in (10) is sharp for the OR of raw positive placements up to constant factors. This is an obstruction to that rule under the ordinary size premise. It is compatible with the possibility of unrestricted positive redesign. Keep every vertex as a candidate center. Write

```math
J=\max(0,\,2w-V(K-1)).
\qquad (18)
```

At **every** central start, eventual ordinary polynomial HC size gives a list with the winner chosen by the labelled degrees and at most $`\lfloor J/(K-1)\rfloor`$ requests on its full star. In fact each entry only uses ordinary HC on subgraphs and a guard. To see this choose a minimum-degree vertex $j$ with deterministic tie breaking. If its degree is below $`K-1`$ or any witness avoids it, deletion works at price zero. Otherwise all vertices have nonnegative excess above $`K-1`$. In a witnessing $K$-clique through $j$, some other vertex $i$ has excess at most $`J/(K-1)`$ by summing over the other members.

Include the deletion branch and one branch per possible $`i\ne j`$. The latter keeps at $j$ only the edges to $i$ and to neighbors of $i$ other than $j$. These decisions use outside pairs, available in both signs. The retained set of neighbors has size $`\deg(i)`$ for this witness and contains all $`K-1`$ other clique members. Use genuine low constants on dropped edges, multiplying the positive rail by the retention flag and ORing the negative rail with its opposite. Test ordinary HC on the subgraph by paired simulation. Require all outside pairs and all retained pairs to be defined, via $`x_e\lor z_e`$ guarded by the drop flag as necessary. This preserves soundness everywhere. The branch just chosen needs at most the stated number of star negatives. The list costs $`O(V^2(N^A+N))`$ gates under ordinary exponent $A$. It works for all true words at weight $w$ with the same center on each profile.

For fixed $`0\lt\gamma\lt1/2`$ and $`w/N\le1/2+O(N^{-\gamma})`$ this gives fraction $`O(N^{-\gamma})`$. In particular, if $`w/N\le1/2+N^{-\gamma}/8`$ the fraction is at most $`N^{-\gamma}`$ eventually, by (18). If $`w/N\le1/2+O(1/V)`$, the absolute bound is constant, say $h$. One can have **zero** price by purchasing copies for every subset of at most $h$ exceptional links, setting them low and demanding all other retained links high. This preserves the witness by guessing precisely its absent retained links. Pay a factor at most $`\sum_{i=0}^h\binom{V-1}i`$, polynomial at fixed $h$. This also covers $`\gamma\ge1/2`$.

Under any [coherent raw rewiring and negative masks](stars.md#even-paying-separately-for-many-placements-can-fail), each branch is false or a conjunction. Once every outside pair is defined, all retention flags are fixed. Each required remaining pair has at most one possible high rail and its value is fixed on success. Thus each copy produces an OR of polynomially many conjunctions. Correctness even on the old minimum layer requires exponentially many such conjunctions by the clique exchange there. At polynomially related orders this excludes polynomially many paid copies with polynomial branch budgets. Even if branch gates are shared, there must be distinct gates for the distinct nontrivial branch outputs covering the minimum cliques. At any of these low densities the mere existence of degree-dependent winners yields no general transfer by this rule. The higher density in (10) and the requirement on which information can select the winner in (11) both matter.

## Checks

[Profiles.lean](Profiles.lean) checks the symmetric kernel marginal, the winning mass sum, the two-row capacity swap and the low-density averaging. With the [pinned Mathlib replay](demand.md#checks), substituting `Profiles.lean`, the four declarations reported only `propext`, `Classical.choice` and `Quot.sound`. [profiles.py](profiles.py) checks 46,872 transitions for 4,144 good and 1,736 aborted profiles, 14,976 conditional live placements and 7,020 degree and anchor examples. It checks cross-link arithmetic in 24 even and odd templates with synthetic degree deficits, including 32,688 degree swaps. These are row arithmetic checks, without assuming those deficits came from a verifier. Run `python3 -B profiles.py`. The graph construction, realization of the kernel, degree estimates, circuit costs and asymptotic implications are hand arguments.
