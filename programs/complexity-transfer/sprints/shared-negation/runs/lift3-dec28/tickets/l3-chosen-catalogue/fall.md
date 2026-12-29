# One count reverses a link at every placement

**REDESIGN · compare · candidate.** Take the compensated comparisons of [moving permissions](../l3-moving-corrections/pins.md) at `a15e2ee4b6cb92feb4a704ea1966c3cae4926585`. Fix the permission allowance $`A\ell`$ before the sufficiently large hard-piece constant $C$. There is **one** full decision with $`O(P^6)`$ physical gates and at most $`\lceil\ell\rceil-17`$ actual NOTs for which the following holds.

Choose **any** of those direct installations after the circuit, its order and all its gates. Allow every control weight, any successful carrier base containing a coherent row, any order of the extra carrier permissions, any passing left and failing right, arbitrary fixed exterior padding keeping zero, and any order of the small trials. No placement list enters the construction. On the prescribed hard draws, with probability $`1-o(1)`$, **only a vanishing fraction** of centers can pass the moving test with at most $`A\ell`$ pins and side variation $`o(P/\ell)`$. This works even for **all** integer lags $`1\le\lambda\le\ell`$. In fact we give a permitted negative at which the actual NOT word strictly **falls** from the first positive. This rules out obtaining a growing improvement from such order by postponing the placement choice.

Here the variation condition is on both averages in [(7)](../l3-moving-corrections/pins.md#counting-all-surviving-centers), for polynomially many specified side marks and taps. They can be chosen with the installation. For choices after the draws use the simultaneous version below. The quantifier is uniform over installations followed by the draws. A simultaneous event over all placements chosen after the randomness is unnecessary and is not claimed.

## Experiment and test

Use the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the labelled ordered split family, matching, requests, constants and the singleton charge on the first core vertex. Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and $`q=2^{32784}`$. Require a deterministic nonuniform decision accepting all supersets $U$ of coherent binary edge rows and rejecting all subsets $V$ of common two-entry table columns at the prescribed parities. Outside these closures either answer is legal. Count every binary AND, OR and unary NOT, including input complements, once per physical gate with free inputs, wires, constants, depth and fan-out. Use zero error and the literal $`P^8`$ cap. Retain simultaneous induced packing, full-alphabet Index lifting and connected rational Tseitin degree as the three [lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing).

Use the [three-piece placement](../l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep) with [direct permissions](../l3-product/product.md#the-map-and-constants). Each task uses all the sockets of its owners, both cycle edges at each socket, all internal links, padded zero for omitted labels and one unit tree at a reserved socket. Enable zero at every tuple vertex, and one nonzero star per permitted logical tuple on exactly its retained incidences including the unit if chosen. Other tuple incidences are pinned to zero. Retained cell and chosen unit trees use even parity, with unused incidences zero. One anchor copies the unit to a request edge. Use the stem with a forced source, copies and one binary sum junction. The decision is

```math
                  C_R\lor(C_L\land Q\land\bigwedge_j D_j).
```

Indeed coefficient sums agree at each cell. Odd total at the unit propagates through the task. A solution fills the trees by even leaf parity. An inconsistency survives maximal exterior padding and gives covering tables by adding the active affine equations and routing offsets for the fixed charge. The long stem lets any logarithmic region omit an equality, but prevents an internal source response with zero exterior. Thus the tested signs are in $`X=U\cap Z`$ and $`Y=V\cap Z`$ for the original $`Z=\{F_-=0,F_+=1\}`$. Enlarging a diagnostic region below leaves that definition intact.

Use $`h=\Theta(P/\ell)`$ fresh tasks with $`T=\lceil C\ell\rceil`$ owners each and $`N=\Theta(P)`$ additional nested permissions on the linear carrier $Q$. Start them at top and in turn replace each fresh top by one coherent row $e$, independently with the [hard law](../l3-moving-corrections/pins.md#a-failure-retaining-any-chosen-positions). Write $`x=x(t,i)`$ for the post-step positive at prefix $i$, $`z=x(t,i+2\lambda)`$ and $`y(f)`$ for the word with a failed fresh substitute $f$ at prefix $`i+\lambda+|e|-|f|`$. These have total weights in progression of step $`\lambda`$. Use the old interior centers $`b\le i\le N-b-2\lambda`$ with $`b=b_*+\lambda`$, $`b_*=O(C\ell)`$ bounding the permissions and at least $`\ell`$.

Write $p$ for the actual inputs of the physical NOTs as a binary integer, earliest digit most significant, and $G$ for the decision. For each ordinary side mark use its own NOT ancestor word followed by the mark, and for each included NOT its own earlier ancestor word followed by its input. Let $E$ be the joint vector. The [interleaved argument](../l3-moving-corrections/pins.md#physical-accounting-and-the-comparison) requires $`2p+G`$ nondecreasing along each tested link with equal $E$. A falling first digit traces through positive gates to a falling raw source unless stopped by such a mark, an earlier fixed sign or a required ordered observation. The implication covers either path test there, including link-dependent cuts and arbitrary sharing. We attack this necessary inequality itself.

## Enlarge a pinned failure

Fix side groups, one history and a center. At the left endpoint $`i-b`$, require the comparison vector to reach its pre-step value, calling this positive test $H$. Each constant comparison substitutes digits at the actual NOTs and compares lexicographically, correct by the first different digit. For any proposed pins $`B_0,B_1`$ guessed zero and one test

```math
            H(d\setminus B_0)\land\bigwedge_{j\in B_1}d_j.
```

This costs polynomial size of fixed degree even for interleaved circuits. The hard law makes the chance that such a test accepts the row but no failure at most $`2^{-\kappa C\ell}`$. Indeed deleting an accepted fraction greater than that repeatedly would OR-cover the coherent rows below the direct exponential price. The number of guesses is at most $`2^{O(A\ell\log_2(2+C/A))}`$ with the physical constants fixed. Take $C$ sufficiently large relative to $A$. The union over steps, centers and integer lags still costs $`o(1)`$. If $`H(e)=1`$, the correct guess thus supplies a failure $`f_0=d\setminus B_0`$ with $`H(f_0)=1`$ and all selected bits preserved.

Let $s$ be the number of sockets and $r$ the number with three retained logical edges. Then $`s\ge r\ge 2(T-1)`$ by connectivity, and $`|e|=s`$. **For every such failure** there is an extension $`f\supseteq f_0`$ still failing and keeping the pins, with

```math
          |f|-|e|-\lambda\ \ge\ rq^2/2 .                    \qquad (1)
```

* If some socket has no permission, keep that socket empty and fill everywhere else except $`B_0`$. The missing odd total precludes success. At least $`(r-1)q^2+(s-r)q`$ permissions are available before the clamp for large $r$, since any socket holds at most $`q^3`$ and the full sizes are $`q^3,q^2`$.
* Otherwise separate the odd-demand target from the span of enabled columns over the binary field. The functional has coefficient one at demand. Its coefficients on edge cells give a table per edge, so every enabled tuple has incident table sum equal to the demand indicator. Enable **all** tuples with this parity except $`B_0`$. The same functional witnesses failure. At a socket of degree $d$, constant tables permit the entire list by nonemptiness. With a nonconstant table, every choice on the other edges has a completing label, giving at least $`q^{d-1}`$ tuples.

In both cases subtract at most $`A\ell`$ clamps, $s$ row permissions and $`\lambda`$. Since $`(s-r)(q-1)\ge0`$, $`r\to\infty`$ and $`C\ge A+1`$, (1) follows. This argument needs no restriction of the lifted alphabet and no balance premise on its columns.

A stable center has $`E(x(t,i-b))=E(x(t-1,i+b))`$. All coordinates are increasing by the first differing digit. The first corner gives $`H(e)=1`$ and $`H(f)=1`$ by extension. The compensated prefix stays within the tested interval. The second corner bounds it from above. Consequently $`E(x)=E(y(f))=E(z)`$. The extension is allowed even when that original comparison used many raw observers.

## The physical word

Compute a graph on **all logical sockets** of the fixed host. At a socket recognize every nonzero tuple role described above, for either choice about an optional edge or unit, by the corresponding raw port. Use an undirected logical edge when each end has some enabled role using it. Compute reflexive transitive closure by positive gates. Let $M$ count distinct enabled role ports at sockets whose component has at least $`\lceil\ell^2\rceil`$ sockets. This costs $`O(P^3)`$ gates by transitive closure and triangular unary counts for all rows. It uses no marks. The threshold works for every fixed $C$ eventually.

On a direct task no edge to the outside is active, since omission of a link pins its incidences to zero on that side. A complete coherent row makes the entire connected carrier active and every added permission counts once. The fresh task contributes zero even at top. Exterior components remain unchanged. In particular

```math
               M(x)-M(y(f))=|f|-|e|-\lambda.                   \qquad (2)
```

Use the [reviewed width-seven implementation](../l3-review-windows/review.md#application-with-the-graph-fixed) with the [64-cycle split grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets) at `de55634e3846fbf18b511be095f06b05d4f2645f`. Let $u$ be the floor of the sum of affine boundary dimensions divided by seven, with zero dimension for empty lists. All cuts are positive, and given exact index flags one positive $`O(P^6)`$ computation decides the full promise. The number of slots is at most $`\lceil v/8400\rceil`$.

The change from $x$ to $`y(f)`$ gives

```math
                    u(y(f))\le u(x)+rq+d_*+1                  \qquad (3)
```

where $`d_*`$ is the fixed maximum group boundary size. First change only the fresh permissions, then decrease the carrier, which cannot increase the rank. Each whole owner, including its half trees for skeleton links, belongs to a single group. Apart from the group of the one contacting anchor, the active fresh subsystem inside a group is independent of the remaining vertices there. Indeed every edge between them is pinned to zero on its active end. The only exception could be the request at that anchor. Thus the boundary list is a product on disjoint coordinates with the pins fixed. The active subsystem always has the zero solution. If the other factor is empty, the dimension remains zero. Otherwise the dimensions add. The only varying active boundary coordinates are the cuts of retained links, at most $q$ per trivalent socket since the host splits each value tree just once. Charge the anchor group in full, even when it also touches the core or other tasks. This proves (3) with slack for rounding. It would be unsafe to charge all boundary dimensions of every touched group to the varied tuples.

Fix $`a=2^{24}`$ and put

```math
                         n=u+\lfloor M/a\rfloor .
```

Select its exact binary label by the [flagged threshold tree](../l3-window/proof.md#price-including-selection). The physical NOT inputs in level order are its digits. Split the sum by ANDing lower thresholds for both summands at guesses adding to the selected index. Only the true split passes. Recover $u$ and use its single full calculation. This takes $`O(P^2)`$ additional gates including all sums and sign selection. No term is multiplied by a count of possible layouts. The room in capacity **per input port** is

```math
         \frac1{16\cdot8192}-\frac1{16\cdot8400}-\frac1{2^{24}}
                     =\frac{1139}{8808038400}\gt0.
```

Hence even with ceilings this fits $`2^{\lceil\ell\rceil-17}`$ slots eventually. By (1)–(3), $`n(y(f))\lt n(x)`$, since $`q\gt100a`$ and $`r\to\infty`$. More precisely for any integer $`1\le t'\le\ell`$, the fall exceeds $`2t'`$ eventually. This also proves reversal for **any** realized word of the form

```math
      p=t'\big(J+\lfloor n/t'\rfloor\big)+d,\qquad
       0\le d\lt t',\qquad J(y(f))\le J(x)+1.                 \qquad (4)
```

The last digit block can be reindexed arbitrarily. This stronger form will allow a test for hard intervals on the **same** physical word. No correctness of a hypothetical arbitrary reindexing is presumed.

## Quantifier on the cuts

For each stable center the displayed failure contradicts the necessary first-link inequality, for **every** pin set of the given size. If $`v_E,w_E`$ are average vertical and horizontal changes, the number of unstable centers is bounded by

```math
                   (N+1)v_E+2bhw_E.
```

Charge the vertical comparison at the left endpoint first, then at most $`2b`$ centers per change along the pre-step line. Dividing by $`h(N-2b-2\lambda+1)`$ proves the claim, uniformly for small actual variations. With no sides, even a deterministic chosen path works if at every fresh comparison some socket can be left empty while keeping the pins, as happens here since $`A\ell\lt s`$. In that case start with only the pinned ones.

For adaptive side choices let $`S=\sum_j(r_j+1)2^{u_j}`$ for groups with $`r_j`$ ordinary marks and $`u_j`$ ancestor-closed NOTs. A budget $`s_*=o(P/\ell)`$ implies each variation is at most $`2s_*`$. Even after the draws, among $`P^{O(s_*+1)}`$ possible choices the probability of losing $`\epsilon h`$ steps to failed pin searches is at most $`P^{O(s_*+1)}2^h P^{-\delta\epsilon h}`$ for some fixed positive $`\delta`$. This follows by conditioning at each step and including all centers and lags at that step in the union bound. Choose $`\epsilon\to0`$ slowly. This is the simultaneous account of [the earlier proof](../l3-moving-corrections/pins.md#choosing-the-side-wires-after-the-successful-path). It does not permit an unrelated side budget per link. The same proof works for any predetermined family of side selections with log cardinality $`o(h\log P)`$ and the stated actual variations.

The obstruction is to extracting **these** ordered links. It does not preclude proving other inequalities, shrinking the negatives to a different test, or using another kind of compensation. The genuine carrier change in (2) is essential. Horizontal variation alone could be linear on this implementation. No general bound on the whole hard-interval packing follows from reversal.

[Fall.lean](Fall.lean) checks the fiber bound given completion and the rounding argument in (4), including arbitrary suffixes. [fall.py](fall.py) tests small parity, pin and rounding instances. The host, controls, laws, selector and asymptotic deductions are mathematical arguments.
