# Independent tight cuts on a product of parabolas

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · author argument for the [fixed grid](../../../../MODEL.md) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e`. No external theorem is required. Independent review and priority are open.

## The family

For $r\ge3$ put $m=r-2$. There are $m$ anchors, $r$ data labels indexed from zero, one marker and $f=r+1$ fillers. With

```math
 a_i=2\cdot3^i,\quad T=\sum_i a_i=3^r-1,\quad
 s(U)=\sum_{i\in U}a_i,\quad \Sigma=\{s(U)\mid U\subseteq [r]\},
```

the $2^r$ codes are distinct even integers. Use the zero-based interpretation of $[r]$. I construct a single affine map of the $2m$ parameters $`(t_j,v_j)_{j=1}^m`$ into pair arrays, writing $`v_j=t_j(t_j+1)`$ on the curves. Its mass and **all singletons** are fixed. For the cut selecting anchor $j$, the marker and exactly $U$ among the data, the loss in the construction's unnormalized units is

```math
 L_{j,U}=v_j-(2t_j+1)s(U)+s(U)^2
         =(t_j-s(U))(t_j-s(U)+1)                                    \qquad (1)
```

with the last equality on the curves.

* At **every** $`t\in\Sigma^m`$ there is a genuine law with all pairs strictly positive. These $`2^{mr}`$ inputs have different lists of ties. Each anchor has exactly one zero among its designated selections. Every other designated loss is strictly positive. The marker and data frequencies are exponentially small.
* Replacing just $`t_j`$ by $`t_j-2^{-r^2}`$ and updating $`v_j`$ gives a forbidden input. There is one common scaling onto the signed grid. Any cancellation giving the same integers has the same status.

[Earlier counting](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-count/review.md) at `73872aca1394ae00683fcb160400af9c2cb94c65` gives more distinct zero sets over all mixtures. The issue here is how many can coexist on a low-dimensional, low-degree family with alternating grid violations. The construction below also has a small common lift.

## Frequencies

Use units of mass, dividing by $M$ for probabilities. Write $`C_i=a_i^2+a_i`$ and set

```math
 W=\sum_i(2C_i+1)+2\sum_{i\lt k}a_i a_k,\qquad R=r^2 W,\qquad
 M=2^{r^2+1}R .
```

Write $c$ for the marker, $A_j$ for anchor $j$, $H$ for singleton masses, $Z$ for pair masses. Prescribe the nonfiller entries by

```math
\begin{aligned}
 H_i&=1+2a_i(T+1), & H_c&=R+\sum_i C_i, & H_{A_j}&=M-mW,\\[0pt]
 Z_{ik}&=2a_i a_k, & Z_{ci}&=C_i, & Z_{A_j i}&=1+2a_i(T-t_j),\\[0pt]
 Z_{A_j c}&=H_c-mW+v_j, &
 Z_{A_j A_k}&=M-2mW+W.
\end{aligned}
```

Indices in each pair are distinct. Use the following affine completion with all sums on the right over nonfillers. For each filler $p$ and distinct filler $q$,

```math
 Z_{up}=\frac{(r-1)H_u-\sum_{w\ne u}Z_{uw}}{f},\qquad
 Z_{pq}=\frac{r(r-1)M-2(r-1)\sum_u H_u+2\sum_{u\lt w}Z_{uw}}{f(f-1)} .
```

This gives mass $M$ and each filler singleton $`(rM-\sum H_u)/f`$ by row sums. It is exactly the moment rule for completing any nonfiller mask uniformly to size $r$. Expanding the cut on the nonfillers gives (1). Its constant is $`M-H_{A_j}-H_c+Z_{A_j c}=v_j`$. Each data bit has coefficient $`a_i^2-(2t_j+1)a_i`$ before adding data pairs.

## Realization for every combination of codes

Fix the unique bits $`b_{ji}`$ with $`t_j=\sum_i a_i b_{ji}`$. The law will choose an absence bit for each anchor. For each data event we may prescribe different amounts of absence for different anchors in the same mass. This is simultaneous. Use an interval of the given length, assigning each absence to its own initial segment. Joint absences are corrected later.

**Data events of total mass $W$.** Use precisely the indicated data and marker.

1. For $i\lt k$ use data $i,k$ without the marker with mass $`2a_i a_k`$. Anchor $j$ is absent exactly when $`b_{jk}=1`$. Thus the higher digit controls the pair.
2. Use datum $i$ alone without the marker with mass one and all anchors present.
3. For each $i$ add one event of mass $`C_i`$ without the marker and one of mass $`C_i`$ with it, both with datum $i$ alone. Put $`a=a_i`$, $`b=b_{ji}`$, $`l=\sum_{k\lt i}a_k`$, $`u=\sum_{k\lt i}a_k b_{jk}`$ and
```math
             \Delta=(2b-1)a^2+a+2a(u-bl).
```
Use absences of mass $`\max(0,\Delta)`$ without the marker and $`C_i+\min(0,\Delta)`$ with it. Since $`2l=a-2`$ and $`0\le u\le l`$, the correction lies in $`[0,C_i]`$ if $b=1$ and $`[-C_i,0]`$ if $b=0$.

For each anchor its designated selection has one or two hits throughout. In a pair event the higher datum and the anchor together give one. In step 3 without the marker, absence is allowed only for a selected datum. With the marker, absence is compulsory for a selected datum. Step 2 is immediate.

These events give exactly $`H_i,Z_{ik},Z_{ci}`$. For the linear coefficient, let $`w=\sum_{k\gt i}a_k b_{jk}`$. The joint mass of absence and datum $i$, less $`Z_{ci}`$, is

```math
             2a(w+bl)+\Delta=(2t_j+1)a-a^2.
```

This proves the anchor–datum formula. Also, among events without the marker the total absent mass at anchor $j$ is $`t_j(t_j+1)`$. Indeed its designated loss is zero, that absent mass is the constant in the polynomial on data subsets, and the linear and pair terms just computed sum to $`-t_j(t_j+1)`$ at the selected subset.

**Correction using the marker only.** Use mass $R$ with no data. For every two anchors, if their joint absence so far is $d$, assign mass $W-d$ with precisely those two absent. For each anchor, raise its total absence to $mW$ by events missing only that anchor. This is possible since the initial absence was at most $W$ and received at most $(m-1)W$ more. The mass just used is at most $`m^2W\lt R`$ by counting absences. Spend the rest with all anchors present. Finally take mass $`M-R-W`$ with all anchors, no marker and no data. These steps preserve every designated tie. The absence totals give the specified anchor singletons and anchor pairs. Absence together with the marker has mass $`mW-v_j`$, giving the claimed marker pairs as well.

The nonfiller count never exceeds $m+2=r$. Complete uniformly. Every pair occurs, including anchor–datum pairs by step 2 and filler pairs by the last event. This proves genuineness of the entire product. No observation of the hidden law is needed to define the array.

## Grid and immediate sign cost

Multiply the displayed masses $Z$ by $`K=f(f-1)2^{2r^2}`$ to form decoded integers $Y$. This also clears the specified perturbations. The fields have $`dJ\ge d^3/4`$ bits, whereas $`\log_2(KM)=O(r^2)`$, with ample room even for the affine combinations below. At a perturbed coordinate with step $`\delta=2^{-r^2}`$ the selected loss in (1) is $`-\delta(1-\delta)`$. A negative edge would already suffice for exclusion. In fact all entries stay positive for large $r$. Before completing, changes are at most $`(2T+2)\delta`$ per pair. The completion formulas multiply this by at most a polynomial in $r$, and the original positive entries were at least $`1/(f(f-1))`$.

Hold every parameter but one at a code. On that one curve the required and forbidden points alternate $2^r$ times. Any **fixed** list of real polynomials on decoded pairs, with arbitrary Boolean use of their three-way signs, needs sum of degrees at least $`(2^r-1)/2`$. Indeed on each disjoint interval from a forbidden predecessor to its required point some nonconstant restricted polynomial has a root, and restriction at most doubles degree. Ignoring one end interval also suffices. Identically zero restrictions give constant signs. For adaptive batches with total degrees bounded by $`d_j`$ in round $j$ along every history, the number of final point or interval pieces is at most $`\prod_j(4d_j+1)`$ by the same root count inside each current interval. It must be at least $2^r$. In particular polynomial degrees and batch sizes require $`\Omega(r/\log r)`$ rounds. This uses only the actual grid signs, removing the local-soundness assumption of [the earlier sign test](split.md#4-a-different-obstruction-that-permits-sharing). Direct tests on the individual bits escape this argument.

## A tradeoff for adaptive polyhedral cells

Consider a union of $q$ acceptance regions in **decoded** pair space. Each is the projection of at most $s$ affine inequalities with at most $u$ extra real variables beyond the decoded coordinates. Permit strict inequalities, arbitrary real coefficients, equations for free, unbounded fibers and unrelated choices across regions. Require the union to contain all product points above and miss **every forbidden grid point**. Allow all other points freely. Set $`S=s+4m+2`$. For large $r$,

```math
        2^{m(r-1)}\ \le\space
        q\min\left(2^S,\sum_{i=0}^{2m+u}\binom Si\right).\space
                                                                    \qquad (2)
```

As usual take zero beyond the binomial range. For a polynomial number of regions and inequalities, $`u=\Omega(r^2/\log r)`$. With no auxiliary variables and polynomially many inequalities per region one needs $`q\ge2^{mr-O(r\log r)}`$. A deterministic binary affine comparison tree on decoded pairs, even with sharing of subtrees, thus requires depth at least $`mr-O(r\log r)`$. Unfold paths to accepting leaves. If depth exceeds $mr$ the assertion already holds. For three-way signs divide the leading depth bound by $`\log_2 3`$. A single fixed list of polynomially many affine cuts cannot generate enough cells on the $2m$ parameters, consistent with the one-dimensional test.

**Why finite grid soundness is enough.** Fix a region accepting a nonempty collection $J_0$ of product points. In its affine span of dimension $`h\le 2m`$ choose a maximum-volume simplex with vertices from $J_0$. Use its $h+1$ barycentric coordinates. All of $J_0$ lies in $`[-1,1]^{h+1}`$ by replacing one simplex vertex at a time and taking volume ratios. Restrict the lifted region to this affine span and box and relax strict inequalities to weak ones. The projection $P$ is a nonempty polytope. At the simplex vertices keep witnesses satisfying all original strict inequalities. Any convex mixture of a relaxed feasible point with **positive** weight on the simplex therefore satisfies the original system at suitable preimages.

For every designated loss in construction units, throughout $P$ one has

```math
                      L_{j,U}\ge -e,\qquad e=1/(10m).                 \qquad (3)
```

Indeed these affine readings on the simplex are between zero and $`B=T(T+1)`$ by (1). Suppose a point with coordinates $`\gamma`$ violates (3). Mix with weight $`\tau=2^{-r^2}`$ on some simplex point. The result remains strictly negative since $`\tau(B+e)\lt e`$. Choose that simplex point to put the mixture on the dyadic mesh $`2^{-2r^2}`$ in barycentric coordinates. Round each entry of $`(1-\tau)\gamma`$ **up** to this mesh. The total increase is less than $\tau$, so add the remaining amount to any coordinate, retaining the mesh since the new sum is one. The nonnegative increments divided by $\tau$ give the simplex point.

Each original simplex vertex has decoded integers divisible by $`2^{2r^2}`$. Hence this feasible mixture has integer entries of magnitude at most $`(h+1)KM`$, inside the registered signed fields. Its mass is still $KM$. Either it has a negative entry or its negative cut forbids it. This contradicts soundness and proves (3) without conditioning any bound on the precision of the lift.

**Counting vertices.** For each tuple in $J_0$ minimize the sum of its $m$ chosen losses on $P$, using the corresponding fixed selections. The sum is zero at that tuple, so its minimum is nonpositive. At a minimizing vertex every chosen loss lies between $-e$ and $(m-1)e$. At any point of the affine span, for a fixed anchor, the reading as a function of the tested code $a$ is a monic quadratic $`a^2+\alpha a+\beta`$ by (1) and the barycentric sum. At most two codes have readings of absolute value at most $1/4$. Indeed for three codes $a\lt b\lt c$ the chord value at $b$ exceeds the middle value by $`(b-a)(c-b)\ge1`$. Thus one vertex can serve at most $2^m$ tuples.

Every projected vertex exposes a distinct nonempty face upstairs. In dimension at most $h+u$ every such face is determined by at most $h+u$ independent active equations in the affine hull, by taking a basis of the tight normals at a relative interior point. There are at most $S$ inequalities after the box. This gives both counts in (2), including with lineality. Sum over regions.

## Matching controls on the product family

There is a lift in decoded pairs using $2mr$ inequalities for the convex hull of the product arrays. Use independent copies of the polygon $`\mathrm{conv}\{(t,t(t+1))\mid t\in\Sigma\}`$ and the displayed affine map. To add the next weight in increasing order let $B$ be the new sum of weights. The old codes are closed under complementation in the old sum, so the new half is their reflection in $B/2$. Every old point has first coordinate at most $B/2$. Starting from zero, the step on an old point $(x,y)$ is

```math
      0\le w\le B-2x,\qquad (x',y')=(x+w,y+(B+1)w).
```

The endpoint map sends $`(x,x(x+1))`$ to $`(B-x,(B-x)(B-x+1))`$. The relation is linear and covers exactly the convex hull of old and reflected points. This is the [reflection method](https://arxiv.org/pdf/1011.3597#page=5) of Kaibel and Pashkovich, Section 3, with the [earlier parabolic instance](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-thresholds.md) at `18c5ee4c42549440eb9ad71603465ca2408e01bf`. Here the codes skip integers.

With a polynomial inequality budget one can also attain $`O(r^2/\log r)`$ auxiliary variables. Group $`\lfloor\log_2 r\rfloor`$ successive steps and retain just the two coordinates at block boundaries. Each block relation on its two endpoints has at most $`2^{O(\log r)}`$ facets, by exposure upstairs. One explicit generation method eliminates the internal variables using all minimal positive dependencies among the inequality normals on those variables, after eliminating equations. These suffice by Farkas, since the nonnegative kernel is generated by its extreme rays. Enumerate subsets of the $`O(\log r)`$ rows and solve the one-dimensional kernels with sign check. Keep external equations. Coefficients of each step have $O(r)$ bits, and minors of block systems have polynomial bit length. Including the grid scaling, the entire system can be generated in polynomial bit cost. Thus (2) gives the correct order of necessary auxiliary dimension here at polynomial inequality count.

The affine image consists entirely of genuine mixtures. One may homogenize with one nonnegative mass variable to include zero and all positive scales. The zero scale forces every step to stay at zero. Add the $2N$ cube bounds and the decoding equations to include **every encoding** of these inputs and miss all forbidden corners. This restricted construction leaves general required inputs open. Conversely (2) does **not** charge an arbitrary lift acting on the individual bits. Its affine slice and rounding use decoded coordinates. No unrestricted lower bound for $p$ or $B(n)$ follows.

## Checks and prior scope

[Exact replay](packed.py) compares actual atoms to all predicted moments and filler classes on 372 laws, exhaustively for $r=3,4$ and on a deterministic sample through $r=8$. It tests 76,512 designated cut readings and 1,006 strict negative displacements. [Packed.lean](Packed.lean) checks the singleton ranges, effective coefficients, loss factorization, strict displacement, mixed loss, three-code exclusion and reflection arithmetic with Lean 4.19 at trust zero. Only `propext`, `Classical.choice` and `Quot.sound` occur. The simultaneous realization, mesh choice, cell counting and lifts are manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal
python3 -B "$D/packed.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Packed.lean")
```

Compared the papers on reflection relations and [small cyclic lifts](https://arxiv.org/abs/1401.8138), the program searches on subset sums, oscillation, sign degree and zero lists, and both the preprint and publication identifiers for arXiv 1011.3597 and 1401.8138 in the [same offline snapshots](conditional.md#checks-and-attribution). The small-lift mechanism is inherited. The simultaneous prescribed frequencies, true grid exposures and quantitative rounding for arbitrary accepting regions are the claims here. Sparse forward and reference coverage and other possible precedents on low-dimensional sections leave attribution open.
