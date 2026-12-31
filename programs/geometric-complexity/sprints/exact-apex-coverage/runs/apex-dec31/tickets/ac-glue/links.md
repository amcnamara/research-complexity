# Both inputs cover a smaller family, with a common graph inside both

**Decision on simultaneous faces.** One physical comparison suffices for all the actual incident patches after polynomial replacement of a supplied covering graph. Even the entire nonnegative identity of the incident word can be assigned to one fixed comparison on the adjoining high chambers, with stable supports globally. Each input of the first comparison separately has to pay for a smaller wall family under the edge and jump bounds below. In the replacement their active ancestor sets **overlap by at least the full smaller minimum**, even after cancelling shared addition paths. Adding the two costs without a bound on reuse fails. The growth of $L(k)$ remains open.

## The graph and the two stages

Use $`k\ge2`$, $`N=1+k(k+1)/2`$, $`e=(1,0)`$, and $`c_x=(0,p(x))`$ with singles and distinct unordered pair products of binary $x$. Write $`H_x=e-c_x`$, $`C=\mathrm{conv}\{c_x\}`$, $`K=\mathrm{conv}(C\cup\{e\})`$, $`X=\{w:H_x w\ge0\ \forall x\}`$. The price is $`w=(a,y)`$. A simple $x$ wall has $`H_x w=0`$ and all other inequalities strict. Generic excludes equalities of any two vertices of one wire whose difference is outside $`\mathbb R H_x`$. Use the [sprint model](../../../../SPRINT.md) of raw prices and zero with binary addition and maximum, counting physical gates once with unrestricted depth and reuse, no output, randomness or error. Coverage is a nonpoint exposed face of some maximum everywhere required. A superscript $w$ on a polytope denotes its exposed face.

Start with any size $s$ covering graph. Apply [the replacement lemma](completion.md) at `73fde964254b18222f9331105723debe48bfb7c7` with $`D=s2^s`$ and $`2^b\ge2D`$, taking $`b=O(s+1)`$. The resulting comparison $Z$ has inputs with polytopes $U,V$. On a dense relatively open subset of every simple $x$ wall its signed input gap locally is

```math
                         h_U-h_V=m_x H_x w,\qquad 1\le m_x\le D.             \qquad (1)
```

Here and below the multiplier can depend on the patch. Indeed the sum $P$ of all original maximum polytopes has a segment face there. Its lattice length in direction $`H_x`$ is the range of its first coordinate, hence an integer at most $D$. The replacement adds a translate on these walls and $`H_x v\gt0`$ for the fixed direction $v$ in the lemma. On **every** simple price generic for the replacement, the earlier faces are points. Otherwise such a face would supply a protected edge. A required terminal face cannot become a point by passage to a limit of the covered patches, by finiteness and closedness of exposure for a fixed vertex. Its endpoints are the two input points and persist along the wall. This extends (1), including orientation and bounds. It suffices throughout to approach through dense generic patches, also when the old and new exclusions differ.

The first stage has one and only one nonpoint maximum at these generic prices, namely $Z$. The [stable extension](stable.md) keeps this graph and appends further maxima. There can then be several nonpoint maxima. One fixed additional last comparison switches strictly on every generic simple patch and carries the adjoining word's whole identity. These two assertions use different stages.

**Exact subtraction.** Write $`P_*`$ for the sum of all maximum polytopes in the first stage. We have $`P_*=P+B+P_{\rm early}`$ where $B$ is the paid sum in the lemma and $`P_{\rm early}`$ sums all earlier maximum polytopes. By the [exact subtraction review](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md), coverage gives

```math
 P+C=Q+K,\qquad Q=P\cap(P+C-e),\qquad
 P_*+C=(Q+B+P_{\rm early})+K .
```

Further augmentation adds its maximum polytopes to both sides. There is no cost inference for $Q$. Conversely any missed generic simple price in an original graph has an open missed patch, since all wire faces are points there. The first-stage replacement still misses a dense relatively open part of that patch. In particular the prescribed-accuracy controls in the review keep their failure on walls of weight at least two. No margin is lost, however small. Arbitrary extra maxima, including the $`2^j-1`$ breaks from the [folding example](../../../../TRANSFER.md#failure-test-for-b), can be supplied before replacement. They are paid in $s$ and counted in $P$. The proof uses no bound on how many breaks occur outside the local interval.

## What the input faces must do at a pair tie

The next argument applies to **any** ordered input pair with (1) on dense simple patches and no input edge parallel to a nonzero integer vector of max norm at most $2D$. The earlier graph need not come from the replacement.

Let $q$ tie the apex with exactly $x,z$ in the base. In the relative interior of that stratum take $q$ generic within the intersection of the two hyperplanes. Then all differences in each exposed input face lie in $`\mathrm{span}\{H_x,H_z\}`$, by excluding the finitely many proper equality sections. Use directions $`t_x,t_z`$ on which $`(H_x,H_z)`$ read $(0,1)$ and $(1,0)$ respectively. In $`U^q,V^q`$ the faces exposed by $`t_x`$ are points $`u_x,v_x`$. Any nonpoint one would have an edge parallel to $`H_x`$. The same holds for $z$. Small positive displacements give the corresponding incident patches by finiteness, so (1) and continuity yield

```math
 u_x-v_x=m_x H_x,\qquad u_z-v_z=m_z H_z .                                   \qquad (2)
```

In particular $`V^q`$ cannot be a point. Otherwise $`u_z`$ beats $`u_x`$ in direction $`t_x`$ by $`m_z`$.

Suppose $`U^q`$ is a point $u$. Now $`V^q`$ contains $`u-m_x H_x`$ and $`u-m_z H_z`$. By the two exposing directions each point of $`V^q`$ has the form $`u-\alpha H_x-\beta H_z`$ for $`\alpha,\beta\ge0`$. On an interior mixture $`a t_z+b t_x`$ with $`a,b\gt0`$, every exposed point satisfies

```math
                   a\alpha+b\beta\le \min(a m_x,b m_z).
```

Thus $`\alpha,\beta\le D`$. The exposed vertices at the two ends of the mixture are distinct, so some interior direction exposes an edge. Indeed a unique vertex would persist locally and be constant on the connected interval. The edge endpoints differ by an integer vector of max norm at most $2D$, a contradiction. Therefore **both** input faces are nonpoints. Both expose an edge surviving restriction to $`H_x^\perp`$, since an edge parallel to $`H_x`$ is forbidden.

For an exceptional $q$ on this stratum, take nearby generic $`q'`$ in the same stratum. Every vertex exposed at sufficiently close $`q'`$ belongs to the corresponding face at $q$. In particular each face at $q$ still contains a segment with difference in the indicated plane and nonzero $`H_z`$ coefficient. The same incident argument works on the link of a larger tie. Any chosen pair of its base words can be isolated there. The negative product of their two Hamming distances is a quadratic on binary words, zero at precisely the pair and negative elsewhere. Absorb its constant into the apex coordinate and use a sufficiently small perturbation. Faces at the perturbed price lie in the original tie faces. The ordered pair is unchanged through all these incidences.

## A smaller family in each actual ancestor set

Fix $`2\le m\lt k`$. Choose an anchor coordinate $i$, $m$ other free positions and a pattern on the remaining $`t=k-m-1`$ positions $J$. There are $`2^t`$ such patterns $d$. Use the center $`q_d`$ tying the apex, the singleton $`x=\{i\}`$ and all words $z$ with $`z_i=0`$, $`z_J=d`$. In Boolean coordinates $`X_h`$, give base minus apex the value

```math
        -X_i\sum_{h\ne i}X_h-(1-X_i)\sum_{h\in J}(X_h-d_h)^2 .              \qquad (3)
```

Each square in (3) reduces to an affine function on its bit. This is an allowed quadratic with the stated zeros. The center is a price used in the proof, never an extra input to a graph.

Let $T$ send a smaller price $`(a',y')`$ to the perturbation with $`a=y_i=a'`$, the free singles and their internal pairs equal to $`y'`$, and all other entries zero. Thus $`H_x T=0`$ and $`H_z T=H'_{z_{\rm free}}`$ for the indicated subcube. Each coordinate of $T$ is a raw input or zero, including the two copies of $`a'`$. On every smaller simple wall, $`q_d+\epsilon T w'`$ is a pair tie for all sufficiently small $`\epsilon\gt0`$. The difference exhibited by (2) and the subsequent input-face argument survives $`T^\top`$ because its $`H_z`$ coefficient is nonzero. In particular **each** of $`T^\top U^{q_d}`$ and $`T^\top V^{q_d}`$ exposes a nonpoint at every smaller simple wall. We used the generic two-word argument before projecting. Nontriviality in the larger space alone would not suffice.

For a slot, retain its ancestors through both inputs at sums, both at tied maxima and only the attaining input at strict maxima at $`q_d`$. Replace strict maxima by the retained child. Count distinct retained additions and tied maxima once each. This graph on $`T w'`$ has the corresponding projected polytope. The face operation distributes through additions and through the attaining inputs of a maximum, and linear images distribute through both operations. Equivalently the exposed face at the perturbed price is the face of the center face in the perturbation direction. These are finite polytope identities. A nonpoint at the slot requires a nonpoint at some physical maximum by induction. Hence for the resulting two sets of physical gate labels

```math
                    |A_d|\ge L(m),\qquad |B_d|\ge L(m).                     \qquad (4)
```

This is a full smaller-wall charge with no affine or per-occurrence overhead.

## A common charged subgraph, even after additive cancellation

For the replacement above there is one particular wire $`R^+`$, independent of the anchor, pattern and free positions. Its own retained set $`C_d`$ at each center satisfies

```math
               C_d\subseteq A_d\cap B_d,\qquad |C_d|\ge L(m).                \qquad (5)
```

The claim holds also for the pair obtained by the specific cancellation below. No assertion of indispensability of these supplied gates is needed.

**Vanishing at a multiple tie.** Use the radius $`R=R^+-R^-`$ of [the replacement](completion.md#unit-multiplicity-at-the-final-maximum), with its integer scaling, before the final displaced copies. We first show that $`R(q)=0`$ whenever $`\dim P^q\ge2`$. The fixed direction $v$ is transverse to all edges of $P$. Its two extreme vertices on $`P^q`$ are unique and there is a third vertex of strictly intermediate $v$ reading. Choose a direction $l$ exposing that third vertex there. At $`l-\tau v,l,l+\tau v`$ on this face, for a sufficiently large fixed $`\tau`$, the three vertices occur in order. For small $`\delta\gt0`$ these same vertices are uniquely exposed on $P$ at $`q+\delta(l-\tau v),q+\delta l,q+\delta(l+\tau v)`$. Thus the original summed support has three distinct affine rates and at least two distinct cuts along this short line segment. Its cuts are among the original physical cuts. A positive radius at $q$ would stay bounded below at the middle price by continuity, contradicting the prefix interval (1) in the replacement proof.

At a two-word apex tie, $`P^q`$ contains segments in both required directions by finiteness, closure and the incident simple patches. Thus $`R(q)=0`$. Yet $R$ is positive densely in $`H_x^\perp`$. The positive slot $`R^+`$ must expose a nonpoint after restriction to that hyperplane. Otherwise $`R^+`$ would be locally affine there while $`R^-`$ is convex, so the nonnegative difference vanishing at $q$ would vanish on a relative neighborhood by midpoint concavity. At a generic pair tie the exposed differences are in the two-row plane, hence some difference has nonzero $`H_z`$ coefficient. As above, passage to a limit keeps such a segment at exceptional prices. Applying (3) and $T$ to this **one** slot proves $`|C_d|\ge L(m)`$.

**Where the paths go.** In the last eight copies use separate physical maxima, shared input slots for $R$, and the signed implementation in the replacement proof. In the positive displacement copies, the coordinate with index $h$ at dilation $p$ has positive and negative slots

```math
                p w_h+j v_h R^+,\qquad j v_h R^-,\qquad j=2,3 .
```

All $`v_h\gt0`$. Use addition chains without simplifications. At $`q_d`$ we have $`R=0`$ by the multiple tie, so the signed price in both copies is $`p q_d`$. In at least one old maximum a nonzero slope is exposed there. Indeed the old sum has a nonpoint face. In the positive slot of that maximum follow a representation of this slope, taking both inputs at sums and an attaining input at a maximum. At least one coordinate occurs, since the slope is nonzero. At every physical cross sum the positive slot of the attaining input is present. Thus the copied maximum has an attaining path to $`R^+`$. This argument uses existence of an exposed nonzero slope, with no need to choose a unique supplying gate across prices.

Now expand each of $U,V$ by following **only additions**, stopping at physical maxima and raw inputs. Subtract the resulting multiplicities label by label, putting positive and negative remainders on the respective sides. These are ordinary positive sums and have the identical signed difference. They still have no protected edges. This cancellation can be paid for by addition chains since paths in a binary graph of size $S$ have multiplicities at most $`2^S`$. Rebuilding both sums costs $O((S+N)(S+1))$ and does not copy the stopped maxima.

The positive component of each displaced $F$ is the sum of its copied physical maxima. Its negative component uses only additions from input negative slots, since this holds at each signed maximum. The two positive displacement copies just discussed have net coefficients $3p$ and $-2p$ respectively in (7) of the replacement proof. Each copied maximum in them therefore survives on its own side after the stated cancellation, because the copies use distinct physical labels. In both graphs the path to $`R^+`$ is retained at $`q_d`$. All exposed ancestors of that wire are consequently retained on both sides, proving (5). The same argument holds before this cancellation. Even at the nearby two-word prices the paths exist by the same reasoning. An attaining path carries a translate of the ancestor face into the slot face by the sum and hull rules. The overlap is visible at the required contacts.

This tests the cancellation of identical physical labels above the first encountered maxima. Factoring hidden summands, changing the supplied circuits or removing redundant presentations of the same projected edges may change the count.

## Rate and exact limitation

Let $A(k)$ minimize total physical size including the last comparison over pairs with (1) on dense simple patches for some integer $`D\ge1`$ and **all** earlier wires free of edges in integer directions of norm at most $2D$. Then

```math
          L(k)\le A(k)\le O\big((L(k)+N+1)^{15}\big).                       \qquad (6)
```

The first inequality follows by density and closedness, the second by the replacement at the stated $b$. The stable extension is optional in (6). In particular a stretched exponential lower bound for $A$ transfers with the same power of $k$ in the exponent.

Equation (4) charges both sides. By (5) the actual union in the supplied example is **at most** $`|A_d|+|B_d|-L(m)`$. Thus a general small-overlap claim even after the stated cancellation fails. The construction pays a polynomial overhead and does not refute a claim specific to a minimizer.

For a quantified alternative, let $`m=\lfloor k/2\rfloor`$ and count just one side per pattern in a minimizing pair for (6). One may select smaller subsets of retained gates if they still give a full projected cover at their physical cost. If each gate occurs in at most $`B_k`$ selected sets, summing gives

```math
                     B_k A(k)\ge 2^{k-m-1} L(m).                             \qquad (7)
```

It would suffice to justify such simultaneous selections with $`B_k\le 2^{k-m-1-c k^\delta}`$ for some fixed $`c,\delta\gt0`$ on all sufficiently large sizes. Then (6) gives $`L(k)\ge 2^{\Omega(k^\delta)}`$. More generally, if $`2^{k-m-1}/B_k`$ exceeds each fixed polynomial along an unbounded sequence of sizes, (6) and (7) exclude every polynomial bound on $L(k)$. No such saving is proved. The same radius slot is available at every pattern in (5), although its retained subgraph can depend on the pattern. Charging different restrictions still requires bounding how often **individual** physical gates can matter, or finding a different cost after redesign.

## A change of actual supplier inside one wall

Take $`k=2`$ and write prices $(a,x,y,h)$ in coordinate order. The price $(0,0,0,-1)$ has three base words incident with the apex. Test the following seven maxima in order with the indicated common ancestor and repeated input.

```math
 \begin{aligned}
 M&=\max(x,y),& E&=\max(a+M,x),& F&=\max(a+M,y),\\[0pt]
 G&=\max(a,x),& G'&=\max(G,G),& G''&=\max(2a,2x),& I&=\max(a,y).
 \end{aligned}
```

The local graph covers every simple incident patch near that center. Take prices equal to the center plus a sufficiently small positive multiple of the given direction. The table lists every nonpoint maximum and its jump in units of the required primitive row. The first two directions are different patches of **one** wall. Here the comparison generating a new gap tie changes from $E$ to $F$. On the third patch $`G'`$ inherits its jump even though its two inputs are identical.

| Direction | Original suppliers and lengths | Replacement length |
|---|---|---|
| $(0,-2,-5,0)$ | $E$ gives $1$ | $1$ |
| $(0,-5,-2,0)$ | $F$ gives $1$ | $1$ |
| $(3,3,-2,0)$ | $`G,G',G''`$ give $1,1,2$ | $4$ |
| $(3,-2,3,0)$ | $I$ gives $1$ | $1$ |

The wall normals here are the forms $a,a-x,a-y$. Direct comparison of the wire terms, including the three terms of $E,F$ after expanding $M$, gives the stated genericity. The missing fourth base word is strictly below near the center. The graph does not cover its wall in general. The simultaneous result for arbitrary numbers of words comes from the proof above.

[Exact replay](links.py) evaluates the signed auxiliary comparisons as ambient linear rows on the four infinitesimal rays. It checks all old jumps and both corrected continuations, and requires a full row identity at every auxiliary tie. It specializes to these gap rows and three protected directions, with one set of parameters and common denominator clearing for the test. A preliminary constant $`\lambda=5/2`$ failed at comparison 138 on the first patch, exposing a fold with rows $a$ and $-a$. The checked choice for zero-based prefix index $j$ is $`5/2+2^{-(15+2j)}`$. Each patch had 4,152 comparison visits. Respectively 237, 235, 228 and 231 were identities. These are visits, not a gate count. This replay does not prove the universal exclusion of bad coefficients or the entire positive-slot implementation.

## Evidence boundary

[Links.lean](Links.lean) checks the rectangle and short-edge inequalities, incompatibility of three ordered rates with one cut under the stated piece condition, the midpoint contradiction, projected height and finite overlap count. [Bands.lean](Bands.lean) is described in [the stable extension](stable.md). Both passed on Lean 4.19.0 with the mathlib revision in [the parent](completion.md#scope-checks-and-attribution). The thirteen further axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The fan geometry, path accounting, genericity and asymptotic implications are written arguments. There is no independent verdict or claim of priority.

The [published parity wall control](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) permits earlier even jumps. The [ordered comparison argument](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports/winning.md) counts newly strict comparisons on one history. Here the observations are the two full projected input fans and their shared exposed ancestors. Neither earlier result supplies the multiplicity saving in (7). The [parent comparison](completion.md#scope-checks-and-attribution) records literature and coverage gaps.

```sh
ticket=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue
python3 -B "$ticket/links.py"
node graph/github_math.cjs "$ticket/links.md" "$ticket/stable.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Links Bands
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$f.lean" || exit 1
  done
)
```
