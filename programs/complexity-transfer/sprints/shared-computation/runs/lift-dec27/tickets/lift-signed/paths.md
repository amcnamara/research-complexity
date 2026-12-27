# A fixed alphabet separates rank-one partitions from shared covers on the pyramid

**Candidate, all fields.** On the side-$`n`$ pyramid with $`B=n(n+1)/2`$ bits, lift every bit by an independent full Index table of length $m$. A binary covering rectangle DAG exists with $`O(n^2 m^3)`$ nodes including sinks. Yet for every fixed $`m\ge4`$, the minimum number $`\chi_K`$ of labelled rank-one summands over **any** field $K$ is $`2^{\Theta(n)}`$. The lower bound uses published site percolation estimates. For $`m>81`$ an elementary proof below gives explicit constants. At $`m=2,3`$ this particular rank ratio is bounded, with no conclusion about the true partition number.

This is a separation **within one lifted relation at a time**. It also applies to the individual regular pyramid component via a literal projection. Adding the other two components of the four-occurrence example changes the answer set and destroys the rank-one count lower bound.

## The relation and an upper bound

Use sites $`V=\{(x,t)\in\mathbb Z^2\mid 0\le x\le t\le H\}`$ for $`H=n-1`$ and $`n\ge2`$. The root is $`(0,0)`$ and the two children of $`(x,t)`$ at the next level have positions $`x,x+1`$. We orient paths from root to leaves. Raw bits $`z_v`$ must be true on the bottom, propagate truth from both children to their parent, and be false at the root. These are unit clauses and Horn triples. Alice has $`a\in[m]^V`$, Bob has $`b\in(\{0,1\}^m)^V`$. Read $`z_v=b_v[a_v]`$ and allow **any** false clause as answer, with no address in the answer.

A labelled partition over $K$ sums pointwise to one. Each nonzero summand $`u(a)v(b)`$ has one answer valid on its entire support. There is no coefficient bound. For the upper estimate a deterministic tree reads the root, then at a false site reads its children and descends to a false one if possible, or outputs the local clause. At most $`1+2H`$ queries are needed. A query has $`2m`$ outcomes, so the tree gives at most $`(2m)^{1+2H}`$ labelled disjoint rectangles.

For a shared cover use one entry per false site and its address. Read the two child bits in order, retaining only the current site's address and those just read. Branch by a binary Alice address tree followed by one Bob bit test per address. If a child is false point straight to its common entry, dropping every other test. Otherwise the local triple is false and the three addresses and table tests give a valid terminal rectangle. Include the initial root read with the alternative root-clause answer, and bottom entries with their unit answers. These are binary covers since the common child rectangle may enlarge the arriving set of pairs. There are $`O(m^3)`$ states per site even including address tests. No address projection is restricted at the source.

## A polynomial with a controlled set of surviving monomials

Let $`w=1-z`$ be the false bits. For $`S\subseteq V`$ let $`E(S)`$ consist of the bottom positions reachable by paths entirely in $S$, including both endpoints. Write $`w_S=\prod_{v\in S} w_v`$ and take over $K$

```math
P(w)=\sum_{S:E(S)\ne\varnothing}(-1)^{B-|S|}w_S. \qquad (1)
```

The top coefficient is one. The polynomial vanishes under the root violation $`w_{(0,0)}=0`$. For an internal violation the parent has value one and both children zero in $w$. Terms using either child die, and toggling the parent in a remaining set cannot change reachability. The two terms cancel, including in characteristic two. For a leaf $`v=(j,H)`$ fixed to $`w_v=1`$, the surviving supports are exactly

```math
\mathcal S_j=\{S\setminus\{v\}:E(S)=\{j\}\}. \qquad (2)
```

Indeed, for each set without $v$ the coefficient up to sign is the change in the existence of a path upon adjoining $v$. Earlier paths to a different endpoint cancel the pair even if a new path to $j$ is added.

At any level with $r$ reached positions the next candidates contain at least $`r+1`$ positions. Starting and ending with exactly one requires at least $H$ exclusions in $S$. Removing $v$ leaves monomials of size at most $`B-n`$. Thus a pointwise cube identity for the raw violations over $K$ has degree at least $n$. Multiply it by $P$ and in each term use the restriction of $P$ to the violation. If all cubes fixed fewer than $n$ bits the product could not recover the top coefficient by Boolean multilinear uniqueness. This is the open-path test of the [earlier internal review](https://github.com/amcnamara/research-complexity/blob/9be732e5f333c13f0c58b59e65ed0907d9ecb39b/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-sixteen/review.md#sparse-pyramid) in a complementary basis. For a small alphabet we need the locations of the exclusions, beyond their count.

## Exact rank on full tables

For a multilinear $Q$ with monomial support $`\mathcal S`$ write $`\downarrow\mathcal S=\{D:\exists T\in\mathcal S,\ D\subseteq T\}`$. Let $`M_Q`$ have entry $`Q(w)`$ on each lifted pair. Take a random subset $D$ including sites independently with probability $`p=1-1/m`$. Then

```math
\mathrm{rank}_K M_Q=\sum_{D\in\downarrow\mathcal S}(m-1)^{|D|} =m^B\Pr[D\in\downarrow\mathcal S]. \qquad (3)
```

For each $T$ present, its contributions are functions of addresses on $T$. Conversely, set all false tables outside $T$ to zero. For sites inside $T$ take alternating column differences between a prescribed one-hot false table and a zero false table. Monomials missing a site cancel. The result is the coefficient of $T$ times the indicator of the prescribed addresses on $T$. Hence the columns span the sum of all these function spaces. The constant and the first $`m-1`$ point indicators are a basis on each address set over any field. Their tensor products group by nonconstant positions $D$ with the dimensions in (3). This exact count extends the [earlier dimension bound, (1)](https://github.com/amcnamara/research-complexity/blob/8e2513b64b65d22aed04953c89eda27f1da1fde1/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/transfer.md) using full tables in both directions.

In particular $`M_P`$ has full row rank. Multiply a partition entrywise by $`M_P`$. Any summand with root or internal label dies. For a leaf summand one may substitute $`w_v=1`$ everywhere first, since the summand is zero off that event. Multiplication by the two factors only scales rows and columns. Rank subadditivity gives

```math
1\le\sum_{j=0}^{H} r_j\,\Pr[D\in\downarrow\mathcal S_j], \qquad (4)
```

where $`r_j`$ counts terms with that answer. The rank charged per term is attainable as a rank on a single valid rectangle. Fix one leaf address and the matching false table bit and leave everything else unrestricted. The restricted polynomial ignores that entire block, so no dimension is lost. A cover without an additive identity has no corresponding rank sum.

## An elementary bound for $`m>81`$

Suppose $`D\subseteq S\setminus\{v\}`$ as in (2). View the reached sites in $S$ as unit cells in the square grid, with horizontal and downward indices $`(x,t-x)`$. A step goes east or south. The reached cells are edge-connected. Orient their boundaries with the cell inside on the right and cancel shared edges. The remaining directed graph is balanced at each vertex. Choose a simple directed cycle containing the top edge of the origin cell, which survives. This works even at a corner where four edges meet, by decomposing the balanced graph into simple cycles.

The origin cell center is inside that cycle since the upward ray crosses just its top edge. All reached centers are inside, as center-to-center steps across shared edges never cross the cycle. Its length $`\ell`$ is at least $`2(n+1)`$ by the horizontal and vertical spans from the origin cell to the terminal cell. It has exactly $`\ell/2`$ outward edges facing east or south by closure. At most two lead outside the pyramid, from the unique reached leaf. The other such edges lead to unreached successors of reached sites, so their outside cells cannot be in $S$ or $D$. A missing cell pays at most twice. Each possible cycle thus requires at least $`\ell/4-1`$ specified absent sites. These sites are determined by the oriented cycle and the triangle alone.

From the fixed directed edge there are at most $`3^\ell`$ nonbacktracking choices. Summing, with $`\alpha=3m^{-1/4}`$,

```math
\Pr[D\in\downarrow\mathcal S_j]\le m\sum_{\ell\ge2(n+1)}\alpha^\ell =\frac{m\,\alpha^{2(n+1)}}{1-\alpha}. \qquad (5)
```

Thus at $`m=256`$ we have $`\chi_K\ge(16/9)^{n+1}/1024`$. The contour count follows the principle of [Durrett, Annals of Probability 1984, section 10](https://www.jstor.org/stable/2243349). Here the cluster is allowed to use any extra sites and has one exit, accounting for the two exceptional edges.

## Four addresses by a crossing estimate

Here are the external inputs to the sharper range. Both are published results used without rechecking their proofs.

* For independent **site** percolation on the oriented square grid with steps $`(0,1),(1,1)`$ the critical probability is at most $`0.7491`$, by [Balister, Bollobás and Stacey, 1994](https://doi.org/10.1002/rsa.3240050407), as quoted explicitly in [Grimmett and Holroyd, section 5 near Proposition 10](https://www.statslab.cam.ac.uk/~grg1000/papers/hill16.pdf#page=10). See also [Pearce and Fletcher, 2005, p. 5](https://ftp.gwdg.de/pub/misc/EMIS/journals/JIPAM/images/252_05_JIPAM/252_05.pdf#page=5). I used the explicit site estimate in these two accounts. The original publisher abstract displays a different bound for bonds. Use the ordinary two-successor grid after shearing the coordinates.
* Use [Hartarsky and Szabó, 2022](https://www.math-mprf.org/journal/articles/id1641/), [arXiv v3, sections 1.1–1.2, 3.1, Theorems 4.3 and 4.5, equations (13) and (14)](https://arxiv.org/pdf/2103.15621v3#page=12). In the supercritical regime a primal process from a finite set $A$ in one time layer has extinction probability at most $`e^{-\epsilon |A|}`$. For some drift $`v_*`$ and constants $`c,\epsilon,C>0`$, at time $s$ the probability that the primal from $A$ and an independent dual from $`B'+r_s`$ are both nonempty but disjoint is at most $`Ce^{-\epsilon s}`$ if $`\max_{a\in A,b\in B'}|a-b|\lt cs`$. Here $`r_s`$ is $`2s v_*`$ rounded to an integer within $`1/2`$. Primal paths require open sites after the start. Dual paths test the starting sites and exclude their last sites.

Take $`p=3/4`$. We claim that except with probability $`e^{-\Omega(H)}`$ there is an ambient path from a nonpositive position at time zero to a position strictly larger than $`H/2`$ at time $H$, open after time zero. Extend the independent sites outside the triangle for this estimate. Put $`s=\lceil H/2\rceil`$ and start at time $`H-2s`$ (zero or minus one). For $`v_*\ge1/2`$ use $`A=[-L,-1]`$ and $`B'=[1,L]`$ on integer positions with $`L=\lfloor\min(c/4,1/8)s\rfloor`$. For large $s$, $`2L\lt cs`$. The shifted final interval is strictly to the right of $s$. If $`v_*<1/2`$, interchange the two starting interval signs, and reflect the entire path by $`x\mapsto u-x`$ at elapsed time $u$. The steps are preserved and the reflected starts are negative and ends strictly to the right of $s$.

In the two time halves the primal and backward processes use disjoint site layers. The primal is empty at the midpoint with probability at most $`e^{-\epsilon L}`$. For the dual, first sample the open starting sites. From them a reversed primal run for $`s-1`$ steps suffices for a nonempty dual at time $s$ since the last step needs no site test. The reversed process has the same law up to reflection. Averaging the extinction bound over the sampled sites gives at most $`(1-p+p e^{-\epsilon})^L`$ for emptiness. The intersection estimate now joins the two paths with the claimed probability. If the first step started at time minus one, its endpoint at time zero is still nonpositive. This proves the claim. By symmetry there is a corresponding leftward crossing from the right.

For $`j\le H/2`$, suppose $D$ admits a completion $S$ as in (2). Choose a path in $S$ to $j$. Its pointwise maximum with the rightward crossing is again a path, since both steps belong to $`\{0,1\}`$. It starts at zero and stays inside the triangle. Every positive-time vertex taken from the crossing is in $`D\subseteq S`$. The new endpoint is larger than $j$, impossible. For $`j>H/2`$ reflect by $`x\mapsto t-x`$ and use the other crossing. This argument is uniform over all possible completions, even choices made after seeing $D$. The event of a crossing is increasing with site density. Equations (3)–(4) therefore give an exponential partition lower bound for every $`m\ge4`$, with one exponent independent of field and alphabet.

## Why this rank test stops at three

For $`p\le2/3`$ even the largest endpoint of paths from the origin rarely reaches the midpoint in space. Start instead with the whole nonpositive half-line occupied. After one layer the rightmost position has mean $`1-(1-p)/p\le1/2`$, by counting failures before the first open site from the right. Filling all gaps to its left before the next step would give expected two-step advance at most one. Keeping the gaps gives a **strict** improvement. This gap argument is related to [Bishir's half-line estimate as discussed by Pearce and Fletcher, section 4](https://ftp.gwdg.de/pub/misc/EMIS/journals/JIPAM/images/252_05_JIPAM/252_05.pdf). In layer one require position one open and zero and minus one closed. In layer two require two and one closed and zero open. The filled process reaches zero, but the real process cannot reach zero or above. This event has positive probability. The advance is integrable, for instance by testing disjoint two-site vertical paths to the left.

Fill gaps only after every two layers. The successive advances are then independent and identically distributed by translation and independence of future layers. Each is bounded above by two and has mean strictly below one. A small positive exponential tilt and Markov's inequality bound the chance of reaching at least half the time horizon by $`C e^{-cH}`$, absorbing a possible last step. Reflecting gives the same bound for reaching at most halfway from a **single** seed. Thus the chance of any path of length $H$ from one seed is exponentially small.

Take the extreme leaf $`j=0`$. Add the whole vertical left boundary to $D$, requiring the leaf itself absent in $D$. For a second endpoint some path must leave that boundary to the right at a site $`(1,t)`$ and then continue in $D$ alone. For the last $k$ layers force all those first-off-boundary sites closed. Together with absence of the leaf this has probability at least $`(1-p)^{k+1}`$. For earlier exits the conditional continuations have probabilities at most the unconditioned survival bounds, since forcing sites closed cannot help. Choose a fixed $k$ so the tail sum is below one half. Hence $`\Pr[D\in\downarrow\mathcal S_0]\ge(1-p)^{k+1}/2`$. By the attainable rectangle rank after (4), the global rank divided by the maximum labelled rectangle rank stays bounded for this matrix at $`m=2,3`$. A different partition lower bound is still possible.

## Verification boundary

[Finite replay](paths.py) computes every support and every downward closure through side five, verifies the cancellation, contour and crossing properties, and compares ranks by independent elimination on all table columns for sides two ($`m=2,3,4`$) and three ($`m=2`$) over both prime fields of orders two and three. [Lean](Crossing.lean) proves the deterministic crossing implication with the ambient path allowed to start outside and requiring smaller-set membership only inside the triangle at positive times. The rank, percolation and asymptotic claims are written proofs. No independent review or priority claim is implied.
