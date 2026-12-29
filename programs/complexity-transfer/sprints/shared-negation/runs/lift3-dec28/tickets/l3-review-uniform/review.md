# One interval at every width

**CHECK · circuit · confirmed.** The [uniform calculation](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/uniform.md) gives both assigned upper bounds and the stated literal caps. I checked the linked parent `l3-joint-operands` at `51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a`. All 25 ticket files and the [result](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-joint-operands.json) match the default pin. Only the questions below receive a verdict.

I froze the adverse test and exposure before inspection. I had reviewed the [previous all-budget bound](https://github.com/amcnamara/research-complexity/blob/799403e877bde559ed06c6eb1d52d21765f54b8e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-width/review.md), [shared projections](https://github.com/amcnamara/research-complexity/blob/32caac989876363cf7284d1ffa17d79a2432ab55/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-sharing/review.md) and [block and terminal claims](https://github.com/amcnamara/research-complexity/blob/a042a075381153cdc05a28ab2ddb6c6ea7add351/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-blocks/review.md), and knew the proposed cheaper exchange. My tests looked for an extra rank or label loop, incompatible histories, omitted data suppressing valid replies, width-dependent failure estimates, and losses from rounding at either end of the NOT budget.

| Question | Outcome for all sufficiently large sizes |
|---|---|
| Fixed binary matrix with $n$ columns, at most $`Cn`$ rows for fixed $`C\gt0`$, fixed mark $v$, one interval $`[a,a+g)`$ | Exact positive span decision for both signs in $`n^{7/2}2^{g+O_C(\sqrt{\log_2 n}+\log_2(1+g))}`$ gates, uniformly over $`0\le a\le n`$ and $`1\le g\le n`$ |
| Fixed Lift2 graph, both full closures, at most $k$ NOTs | $`\log_2(2C_k(P)+1)\le(7/2)\ell+w+O(\sqrt\ell+\log_2(1+w))`$ for $`w=1+\lfloor P/2^k\rfloor`$ and every integer $`k\ge0`$ |
| Same graph, each integer $`16\le g\le\ell`$ | $`P^{7/2}2^{g+O(\sqrt\ell)}`$ total gates and at most $`\lceil\log_2(1+\lfloor P/g\rfloor)\rceil`$ NOTs simultaneously |
| Literal cap $`P^b`$ at fixed $`b\gt7/2`$ | $`K_b(P)\le\ell-L+O_b(1)`$, including $`15/4,4,8`$ |

All choices are deterministic and nonuniform after fixing. The first bit computes $`[v\in\mathrm{span}_{\mathbb F_2}(A_X)]`$ on $`a\le|X|\lt a+g`$. Inputs are just permissions. Count physical binary AND and OR gates once, and on the graph also every unary NOT, including all shared producers and any input complements. Constants, wires, fan-out and depth are free. No rank, nullity, signs of inputs, or auxiliary flags are given. The interval decision has no obligation outside its interval. The graph bit has none in the gap.

## Where the width enters

I used the following dimensions throughout the [scan](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/blocks.md), [multiple replies](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/bundle.md) and [decoder](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/decoder.md). Here $M$ denotes the common random linear observation to avoid confusing it with the constant $C$.

```math
\begin{aligned}
u&=\lceil\log_2(n+2)\rceil,&
s&=2^{\lceil\log_2\max(\sqrt n,g)\rceil},&
p&=2^{64}s,\quad H=\log_2 p,\\[0pt]
\Lambda&=8s,& N&=4s\lceil(n+\Lambda+1)/(4s)\rceil,&
t&=16u+1,\\[0pt]
f&=2\lceil\sqrt{48u}\rceil,& d&=2f+6,&
q_0&=g+d+2f+6,\quad q=q_0+\lceil\log_2(4q_0)\rceil .
\end{aligned}
```

Fix one promised mask for the analysis. Write $`x,W,\rho`$ for the count, true enabled span and dimension at a prefix. For the $N$ independent binary rows of $M$, require surjectivity on $W$ through row $`\max(0,\rho-s)`$ and injectivity through $`\rho+s`$ on $W$ enlarged by the mark and next column when present. Summing nonzero left and right kernel probabilities over prefixes gives $`5(n+1)2^{-s}`$.

Each of $p$ versions independently mixes consecutive blocks of $`4s`$ rows by random invertible matrices and then mixes between consecutive midpoints, including the shorter outside blocks. Both the transformation and its inverse move support by at most $`8s-2`$. The common event is imposed before drawing these versions. For a cut in one block with ranks $`l,U`$ at the ends, the image left over after killing the earlier rows has dimension $`U-l`$. On it the first $j$ mixed rows have the distribution of a uniform rectangle conditioned through an invertible ambient draw. Counting subspaces in the kernel on the shorter side bounds loss of $h$ by $`4\cdot2^{-h^2}`$ before conditioning, and $`16\cdot2^{-h^2}`$ after, since invertibility has probability above a quarter. At midpoint $m$ the common event gives $`l+2s,U\ge\min(m,\rho)`$. Thus the first mixing misses ideal rank by at most $`f/2`$ at the new endpoints, and the next by at most $f$ at all cuts, except with probability $`32(n+1)(N+1)2^{-48u}`$ per version.

For count and rank indices $`w',r`$ use the first $r$ mixed rows $T$ acting on base coordinates, auxiliary matrix $E$ of size $`N\times d`$ and a name $R$ equal to zero or a base unit. A row represents

```math
Y\in W,\qquad Z=MY,\qquad T(Z+Ez+R)=0,\qquad
J=(r-\Lambda,r+\Lambda],\qquad \text{label}=Q(Z_J,z).
```

Here $Q$ is a binary linear map to $q$ bits. Pad the boundary with zeros. Inverse bandwidth puts the first $`e=\max(0,r-\Lambda)`$ units in the row space. For $`\rho\le r+g-1`$, the inequality $`r+\Lambda\ge\rho+s`$ shows that $`(Z_J,z)`$ distinguishes all pairs for a fixed name. This also holds through changes retaining the early units. With rank loss at most $`2f`$ on $W$, the homogeneous dimension is at most $`g-1+d+2f=q_0-7`$. The bounds use no restriction on the dimension lost by mapping coefficient vectors to their span.

Take $t$ independent lists $E$ and $t$ independent maps $Q$ per system. At true rank, full ambient row rank makes each auxiliary draw uniform in the missing quotient of dimension at most $`2f`$. Thus the chance of no onto list is at most $`2^{-6t}`$. Every eligible list has a strict majority of injective maps on its kernel except with probability at most $`2^{-2t}`$ per list by a nonzero difference count. At each such good map every asserted flag must refer to a genuine pair at its label. At true indices all flags must be exact for every list at its good maps. Presence and both values of every stored bit are separate flags. A complete row requires presence and some value for each required field. Injectivity makes even separately provided flags consistent there. No individual claim is needed at a colliding map.

## Can histories create a false witness?

I checked two operations from [the earlier label calculation](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/labels.md) under the weaker guarantee of missing flags.

1. To add fibers, gate each operand by complete common data. For presence use the labels. For each coordinate separately use the words consisting of label and that bit. For every linear form OR the attainable values and add the two value sets by binary parity. Retain an output word just when every form admits its prescribed value. Separation by a linear form gives the affine hull of the sumset, including the empty case via the zero form. The true observed image for the summed name is affine or empty, so no invented observation lies outside it. At true indices an onto old list gives equality by taking any first preimage and subtracting it from the desired pair. Start long sums with the zero name. This reasoning allows the actually supplied sets to have holes. In dimension $k$ splitting the last input coordinate gives two smaller transforms and a linear pass over $`2^k`$ entries, shifting values by the last coefficient. For the reverse transform fix the last word bit and AND the two coefficient requirements with that shift. Each transform spends $`2\cdot2^k`$ binary gates per level. With two forward transforms, a reverse transform and six gates per form for parity, $`6(k+1)2^k`$ gates suffice for one observation, $`k=q,q+1`$.
2. To change address, hold the lists, maps and guessed coefficients fixed. Genuine survivors below have the same difference space bound at both ends. The difference of old auxiliary values vanishes, as does that of installed values. A fixed translation cancels. At good maps each nonzero difference has two nonzero addresses. Independently mix these by invertible binary matrices and replace one old digit at a time with the new one, carrying data and the destination address. For $i$ replaced digits, vanishing of the retained old part and installed new part has probability at most $`2^{-(q-i)}2^{-i}`$ per difference. Thus the chance of any collision is at most $`q2^{q_0-7-q}\lt1/64`$, using $`q\le2q_0`$. At each digit an old cell sends its fields to the two candidate cells gated by the corresponding destination bit flags. At a successful route each surviving cell carries only one underlying pair, so both the new address and any reliable payload stay valid. Vote per flag on $t$ routes **before** OR over guesses, then vote over old maps **before** OR over old lists. This order prevents a faulty minority from using a different guess to spoil each route.

### The physical scan

The active invariant and the literal interval with $j$ steps of overhang left are

```math
0\le x-w'\le g-1,\quad \rho\le r+x-w',\quad r\le\rho+d,\qquad
I(r,j)=(r-\Lambda,r+\Lambda+j].
```

At the empty prefix initialize the true indices with all mathematical rows by constants. A long row contains the auxiliary bits, the literal interval and one encoded coordinate of each length-$s$ group of $Z$ for this version. At a block entrance start with $`j=0`$ and restore $s$ literals using at most two groups. A missing group can supply a fixed zero word. Indeed at an entrance $`i\lt n`$ divisible by $s$, $`r\le i`$ and $`i+s\le N-\Lambda`$ by divisibility. After each physical permission, even a skip, $`I(r+\delta,j-1)\subseteq I(r,j)`$ for $`\delta=0,1`$. Every history merged at the same indices thus has the same meaning, including the last partial block. Labels see only $J$ and the auxiliary bits.

* Allow skips unconditionally. A skip of an enabled column spends one unit of count slack. For inclusion at the same rank require permission and membership of the column $V$. Add the unit tables for $MV$, require a complete long row with auxiliary zero and literal agreement with $MV$ on $J$, OR over labels, vote over maps per list and OR over lists. The equation enforces agreement on the early units too, so enlarged injectivity forces $`Y=V`$. At the true indices membership suffices by the onto list. These copy operations at a good new map use a good old map since the old kernel is contained in the new one.
* Also allow inclusion with a rank increment whenever permitted. For each new auxiliary value $c$ and coefficient $`\lambda`$ add the common correction $`\lambda MV+E'c`$ to every name using the old system. On complete rows with old auxiliary zero install $c$ and translate by $`\lambda V`$. Linearity updates all stored data. Check the additional equation directly on the new boundary. The earlier equations already hold. Surviving differences lie in both kernels. On the true increment every desired image splits as an old one plus $`\lambda V`$, yielding a complete old preimage on an onto list. Apply the protected routing above.
* Use positive prefix and suffix thresholds $`x\ge w'`$ and $`|X|-x\ge a-w'`$ at the new prefix. Before guards, incoming counts are in $`[x-g,x]`$ and ranks in $`[\rho-g,\rho+d+1]`$ in new-prefix notation. Residues modulo $`g+1,g+d+2`$ therefore admit one interpretation each. Suppress out-of-range indices. Require an incoming branch. The lower rank inequality has already survived all branches and the count tests give the needed label range. For each name vote over maps on existence of some label. Require all these votes at one list. The images of the unit names span the equation space, so that list certifies $`r\le\rho+d`$. True indices always pass. This proves the invariant without relying on the destination rank upper bound to justify its own test.

For the final mark repeat the membership test and OR over active slots. On a reliable version the true path supplies completeness and every active slot is sound. This includes zero marks, dependent columns, singleton intervals and intervals clipped by the maximum weight.

### A change of projection at fixed rank

Eliminate the early units to leave $`r-e`$ independent rows on $J$ at each endpoint. Replace them one by one by random boundary rows, then by destination rows, padding to $`2\Lambda`$ moves. With $j$ random rows at a stage, ambient independence fails with probability at most $`2^{-\Lambda}`$ by the $`j+\Lambda`$ free coordinates after quotienting. Retained rows have rank $`l\ge\min(r,\rho)-f-j`$ on $W$. On their kernel the boundary sees every difference by the early units. Hence the random rectangle has shape $`j\times(\rho-l)`$ and gives total rank at least $`\min(l+j,\rho)-f`$ except with probability $`4\cdot2^{-f^2}`$. This uses the corresponding endpoint on each half of the path, without conditioning on earlier stages.

With retained rows $D$, dropped row $`a_1`$ and new row $`b_1`$, choose a boundary vector $U$ with $`DU=0,a_1U=1`$. For name $R$ use the old sum for $`R+E'c+\lambda U`$, test old auxiliary zero and $`b_1(Z+E'c+R)=0`$, then install $c$ without changing $Y$. Conversely $`\lambda=a_1(Z+E'c+R)`$ works for every desired new pair at true indices. For a padded move take $`U=0`$ and omit the new test. Differences on each branch again belong to both kernels. This establishes the change for common fields and each linear observation of $Z$ separately. Only presence, boundary and auxiliary bits enter the common completeness test at these moves. A missing or contradictory separate bit cannot veto any other reply.

## A single set of reliable versions

At the [network](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/network.md) set $`B=\lfloor s^2/(256p(H+1))\rfloor`$ and let $K$ be the least odd integer at least $`8p/B`$. Choose a list of $K$ sources with replacement for each vertex. For a fixed set $S$ of at most $`s/4`$ sources, any one list hits it on at least half its entries with probability at most $`2^K(s/(4p))^{K/2}\le2^{-K}`$. A union over source sets and choices of $B$ lists costs at most $`2^{2p-KB}\lt1`$. Fix lists working for every such $S$.

Suppose at most $B$ versions are bad and at most $B$ changes between good endpoints fail across **both** networks together. These failures cover all prefixes in the trial. Let $`A(S)`$ consist of bad versions, recipients of a failed list edge and vertices whose list hits $S$ on at least half its entries. This is increasing with $S$ and has size at most $`3B`$ for $`4|S|\le s`$.

Use binary paths replacing digits in order. I pessimistically lose every path through a failed digit edge's tail at its level, whichever exit the path takes. Also lose paths touching $`A(S)`$ anywhere. At any given vertex and level the unused digits of both endpoints form a complementary word of length $H$, uniquely identifying the pair. Thus a tagged vertex costs at most $p$ pairs. If $`D(S)`$ consists of destinations losing at least $`s/4`$ paths, then

```math
 |D(S)|s\le 4p\big(3B(H+1)+B\big)\le s^2/16 .
```

Iteration of $D$ from the empty set is increasing by monotonicity and stabilizes at $`S_*`$. All unavailable vertices lie in it since paths end there. Outside it fewer than $s$ sources are lost even counting every source in $`S_*`$ as well. Counting failures by tails can only enlarge the exceptional set obtained by iteration. This choice is simultaneous across blocks and never wired into the circuit.

At an available vertex rebuild common data by strict list votes per flag, including indices, from the actual scans at the block start. A majority of list positions comes from outside $`S_*`$ and those changes work. Every positive vote has reliable support. Even when the supports differ, all active reliable sources in that slot agree on the indices. Require both indices, and attach bits only at identical indices, name, list, good map and label of a complete common row. This identifies a single pair. At true indices every required vote succeeds.

For each sender extract its own two group symbols at level zero. At level $i$ a vertex has at most $`2^i`$ possible senders. For a given sender the previous vertex is determined by restoring the last replaced digit. Send the bundle to both next neighbors using the change proved above. Induction along any unmarked path from outside $`S_*`$ preserves the separate observation, including exactness on the true path. Intermediate switches may lie inside $`S_*`$. They use the rebuilt fields independently of their damaged scan and of other replies. At a reliable destination match each arriving bit to the original complete row. Every reliable bit now concerns that same row. The induction would fail if all incoming replies had to be present to use one good reply.

### Recovering with omissions

For $`p/2`$ checks choose 64 distinct neighbors per position independently across positions. The probability of a set of $j$ positions touching at most $`60j`$ checks is bounded by

```math
\binom pj\binom{p/2}{60j}(120j/p)^{64j}
\le\big[e^{61}120^4(j/p)^3\big]^j\le 2^{-60j}\qquad(1\le j\le2s).
```

The sum is below one. Fix such expansion. The binary check kernel has dimension at least $`p/2`$. Pick $s$ independent coordinates and a linear section of their projection. This supplies systematic codewords with one linear observation per sender.

Each incident check predicts a position from all its **other** positions by adding their value sets. An empty sum gives zero. A missing summand gives the empty set. Retain each value with at least 33 votes. Given an exceptional set $`E_0`$ of size at most $s$, let $`E_1`$ consist of positions with at least 32 checks touching some other exceptional position. Everywhere else at least 33 checks use only safe summands. They forbid a wrong majority and, in the exact case, certify the correct value.

Take $`R\subseteq E_1`$ of size $`\min(|E_0|,|E_1|)`$. Among incidences of $`E_0\cup R`$, the excess above one per touched check is at most four times the union size. A multiply touched check contributes at most twice its excess. Each member of $R$ accounts for at least 32 incidences there, so $`32|R|\le8(|E_0|+|R|)`$. Unless $`E_0=\varnothing`$, this excludes $`|R|=|E_0|`$. Hence $`3|E_1|\le |E_0|`$ in all cases. After $`1+\lceil\log_2 s\rceil`$ rounds every flag is safe, exact in the exact case. Prefix and suffix sums at each check give every prediction with work linear in its degree. Two value flags take a constant number of positive binary gates per addition. All 64-way threshold votes cost constant size per position. Both groups cost $`O(p\log_2(2s))`$ per receiving row.

Use the systematic results for the extension and require complete long rows again. The extra fields are attached at the receiving address, with no need to repopulate colliding maps. This proves renewal on each good destination map. Combined with the ordinary scan, it proves simultaneous correctness outside $`S_*`$ up to the final version vote.

## Fixing and charging the same circuit

For one mask the mathematical differences above are fixed by the equations, independently of actual flags. A majority failure for routes costs at most $`2^{-2t}`$. The unions use $`O(n^2)`$ prefix and rank pairs, $`O(s)`$ stages per change and polynomially many lists and maps in $u$. Even a factor $`2^{d+1}`$ for guesses is harmless. **No union over labels** is needed. A version fails with probability at most $`n^{-10}`$ eventually conditional on good common forms, with independence across versions. Between good endpoints the same estimate holds per directed occurrence conditional on all versions, using fresh independent interiors across occurrences. Choices can be reused over prefixes. Answers themselves need no independence.

Uniformly $`B=\Theta(s/u)`$, $`K=O(u)`$ and both $p$ and $`p(K+2H)`$ are eventually at most $`n^2`$. By the two conditional unions the failure per trial is at most $`5(n+1)2^{-s}+2n^{-8B}\le2^{-B/2}`$. Take the least odd $`F\ge16n/B`$ independent trials and vote. The probability of error at that mask is at most $`2^{F-BF/4}\le2^{-2n}`$ eventually. Union over at most $`2^n`$ masks fixes a deterministic circuit for the given matrix, mark and interval. This does not ask for advice about the mask.

Here is my independent count using [the slot convention](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/price.md) and [physical operations](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/width.md). Allow factors polynomial in $`u+g`$ for the slot pairs, maps, lists, address length and small votes. Set $`R_*=(1+g)^{O(1)}2^{O(\sqrt u)}`$, enlarging absolute constants as needed. Then $`2^{q+d}\le 2^g R_*`$, and $`Fp=O(nu)`$.

* For one physical position in one version the long row length is $`O(s+n/s)`$. There are $`O(n)`$ additions for one dense correction per guess, then one addition per name. The two transforms and the digit stages each use $`2^q`$ cells up to polynomial factors, with linear work in fields per cell. This gives $`2^gR_* n(s+n/s)`$ including initialization or mark testing when needed.
* Rank flags select both signs of a shifted dense constant in $`O(ns)`$ gates. For a unit name use one equality for each offset and shared prefix and suffix ORs for its two strict ranges. For a moving $U$ each absolute coordinate is in the boundary at only $`O(s)`$ ranks. Select its two signs there and use the outside ranges for zero. Interior lists and maps are fixed per stage across ranks, as in [the equation path](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/change.md). Thus rank selection has no extra factor of $n$ per name or per label.
* A directed change with $l$ separate fields costs $`2^gR_*ns(s+l)`$ including its $`O(s)`$ stages. Since $`l\le2p`$ and $`p=2^{64}s`$, both networks together cost $`2^gR_*pns^2`$ per renewal per trial. This includes the list votes, matching the one-hot indices and selecting the designated predecessor by wiring. Extraction scans $`N/s`$ groups per row. Decoding and selecting offsets add $`O(p\log_2(2s)+s^2)`$ per row, within the same bound.

There are at most $`\lceil n/s\rceil\le3n/s`$ renewals since $`s\le2n`$. Including positive count thresholds and both final votes gives

```math
\begin{aligned}
 &2^gR_*Fp\big(n^2(s+n/s)+\lceil n/s\rceil ns^2\big)+O(n^2+Fp^2+F^2)\\[0pt]
 &\qquad\le 2^gR_*(n^3s+n^4/s)+O(n^2+Fp^2+F^2)
 \le n^{7/2}2^{g+O_C(\sqrt u+\log_2(1+g))}.
\end{aligned}
```

In the middle expression absorb the logarithmic factors into $`R_*`$. In the last inequality use $`\sqrt n\le s\le2(\sqrt n+g)`$. At widths above the square root the extra factor is polynomial in $`1+g`$. This accounts also for a single partial block at the largest width.

## Separate verification on the fixed graph

Keep the entire [labelled Lift2 experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) fixed before circuit choice, including all split trees, matching, requests, fillers, constants and singleton charge at the first core vertex. Write $`P=16v_0`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Use the [column of a local tuple](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector) $z$ at vertex $i$ with charge $`c_i`$,

```math
 c_i e_*+\sum_{e\ni i}e_{e,z_e}.
```

With $`2v_0`$ edges this gives $`4v_0+1`$ rows. A coherent selection sums to $`e_*`$ by edge cancellation and the singleton charge. Its witness persists in any superset. On the other side set a functional to one on $`e_*`$ and to each common table entry on its edge-address unit. It kills every allowed column by the vertex parity, hence all enabled columns in every subset. The target is excluded. This uses the same target and bit for both full closures.

For raw weight $x$ and width $`1\le g\le P+1`$, append $P$ **zero columns** and enable the first $`P-g\lfloor x/g\rfloor`$. The span is unchanged and the padded weight is $`P+(x\bmod g)`$. Apply the interval circuit once with $`n=2P,a=P`$. For the [selector](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/transfer.md#the-two-signs-and-one-shared-selector) compute positive thresholds by the usual recurrence for the count in successive prefixes, costing $`O(P^2)`$ gates. With $`D=1+\lfloor P/g\rfloor`$ leaves before rounding, pad the search tree to a power of two. At each level gate each midpoint test by its parent. Thresholds beyond $P$ are false. One NOT of the OR of all right children, ANDed separately with each parent, supplies all left children. There is one live parent, hence one live child. At the end cumulative ORs of leaves supply every padding bit. This costs $`O(D)`$ more gates, including exactly $`\lceil\log_2 D\rceil`$ NOTs in this implementation.

For budget $k$ use $`g=w=1+\lfloor P/2^k\rfloor`$. Then $`P/w\lt2^k`$ gives $`D\le2^k`$ even at divisibility boundaries. At $`k=0`$ a single leaf suffices with $`w=P+1\le2P`$. Above the bit length $`w=1`$. Taking the logarithm after doubling the entire cost and adding one changes the upper estimate by a bounded additive term. This proves the all-budget bound with one absolute overhead. For $`16\le g\le\ell`$ the logarithmic width term is absorbed by $`O(\sqrt\ell)`$, proving the simultaneous prices.

For fixed $`b\gt7/2`$ take $`c=\min(1,(b-7/2)/2)`$ and $`g=\lfloor c\ell\rfloor`$. Eventually this is in the last range. The cost is $`P^{7/2+c+o(1)}`$ with $`7/2+c\lt b`$, so it meets the literal cap. The selector uses $`\ell-L+O_b(1)`$ NOTs. In particular $`c=1/8`$ already works for all three specified caps. The argument leaves the literal $`7/2`$ endpoint open.

## Evidence and limits

Run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-uniform/verify.py` from the checkout. The [driver](verify.py) reads the pinned Git objects, compares the published pin when present, and uses a temporary Lean build. I used Lean 4.19.0 and the sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, with trust level zero and warnings fatal.

* [Recovery.lean](Recovery.lean) proves the incidence count, contraction from expansion, correctness of the actual votes over sets of values and iteration for $`3^h\gt s`$. The hypotheses include degree, expansion, the word identities and initial flag guarantees. It uses [CheckFlags.lean](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/CheckFlags.lean).
* [Traffic.lean](Traffic.lean) proves the binary path congestion bound, the marked-pair and receiver counts and a stable exceptional set even with whole failed tails marked. It uses [Paths.lean](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/Paths.lean) and assumes the monotone unavailability bound, fault budget and scale. Across the five pinned and two new files the 29 axiom reports used at most `propext`, `Classical.choice` and `Quot.sound`. Graph existence, circuit realization, the scan, probabilities and total price remain hand proofs.
* [switches.py](switches.py) models injective changes at 64 vertices with split voting supports and four row identities. Of 12,128 protected observations, 1,120 cross a damaged but available switch. All 12,128 arrive in exact mode. Allowing omissions leaves 4,840 silent with zero false values. Reusing a stale scan loses 160 exact flags and requiring the entire bundle loses 5,856. This tests the conditional interface on a directly checked small fault pattern.
* [scales.py](scales.py) checks 24,476 merged state and mark tests for binary two-row, three-column matrices. Dropping the literal comparison admits 6,476 spurious cases. The two transforms and the parity gates match direct affine span closure on all 65,812 ordered pairs of subsets for word lengths zero through three, with the claimed gate count. It checks 315 large integer parameter choices and 424,024 weight cases across 776 selector trees. These tests and the rerun of the four pinned Python files are finite checks.

### Comparison

The [prior sharing argument](https://github.com/amcnamara/research-complexity/blob/32caac989876363cf7284d1ffa17d79a2432ab55/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-sharing/review.md) pays separately for all ordered pairs. The [earlier width result](https://github.com/amcnamara/research-complexity/blob/799403e877bde559ed06c6eb1d52d21765f54b8e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-width/review.md) had leading degree four. Here common data are rebuilt before switching, which allows many observations per change. Constant code rate also removes the growing ratio of versions to group length in the [preceding price](https://github.com/amcnamara/research-complexity/blob/51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/width.md). These two changes matter separately.

[Sipser and Spielman, Section V, Theorem 11 and Proposition 12](https://cs-www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf) treat parallel correction of a received word with a bounded-degree circuit estimate. Here an observation can be absent or assert both signs, and check degrees can vary. [Pătraşcu, Section 2, page 5](https://arxiv.org/pdf/1010.3783#page=5) gives the coordinate rule for butterfly paths. I used that rule with two exits and counted congestion directly. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give a general monotone interval simulation with a degree increasing with interval length and any fixed additive saving in NOT count for monotone families with polynomial circuits. The present width dependence uses the fixed binary span representation.

After the freeze I checked lexical and semantic matches in the program and historical indexes, academic titles, current web matches, primary statements and both citation directions. The local index and some vectors were stale. Coverage included S2AG CS of 10 November 2026 with citing years from 2020, July Crossref links, arXiv changes through 25 December and partial OpenAlex updates on 26 December. The two expander DOIs `10.1109/18.556667` and `10.1109/SFCS.1994.365734` were unresolved locally. The searches for `arXiv:1010.3783` and `10.1137/09075336x` gave no S2AG references. For `arXiv:2612.00464` and `10.48550/arXiv.2612.00464` S2AG resolution was missing. Edition matching, newer citations and external priority remain open.

The verdict covers the single fixed mark and the direct full decisions only. Other claims in the parent, later revisions, simultaneous production for many marks, restricted central reductions, lower bounds and class consequences are outside this review.
