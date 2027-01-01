# Many equations on the inequalities of three winning faces

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use the [triple restriction and one-way transfer](contacts.md). The [simultaneous cut bounds](common.md) alone allow generic subspaces with high connectivity. Here the lift must also have **localized linear dependencies** at many different sizes. They occur after one common face restriction. The sets of inequalities come from actual changes of winner, without any assumption on how many other changes there are.

## Result

Assume $`a,H(R)\le C N^2\log N`$ for a lift with $a$ inequalities, for fixed $C$ and sufficiently large $N$. Put $`L=1+a/N^2`$. Use the one parent face $G$ and set $J$ of $`\Theta(N)`$ bits in [the simultaneous incidence bound](incidence.md). Delete the inequalities tight everywhere on the preimage of $G$. Let $M$ denote its space of slack differences on the remaining indices. An equation below means a vector in $`M^\perp`$, so it gives a linear combination of these slacks constant across that entire preimage. Equivalently the inequality normals have that dependence on directions in the affine hull of the preimage. We never count the deleted indices again.

Take any integer $t$ with $`C_1L\le t\le |J|/4`$ and **any** two disjoint lists of $t$ bits each in $J$. Use $`s=\lfloor |J|/4\rfloor`$ more bits of $J$ disjoint from them as the third list. Here $`C_1`$ can be a sufficiently large absolute constant. For each signed permutation $Q$ identify the second list with the first by $Q$. On $G$ take the entire winning face at any generic positive law on the newly tight triples, including the old tight triples. Any earlier maximizations by laws supported there are allowed. Write $`I_Q`$ for the remaining inequalities tight on the whole resulting preimage. Use $`I_+`$ and $`I_-`$ for any two such choices at $`Q=I,-I`$ respectively. Fix those choices first.

* Each set has size $`O(tNL)`$.
* Except for a fraction $`O(L/t)`$ of signed permutations $Q$, for **every** choice at $Q$ there are $`\Omega(tN/L)`$ independent equations supported on $`I_+\cup I_-\cup I_Q`$. They stay independent even when read just on $`(I_+\cup I_-)\setminus I_Q`$. For $`t=\Theta(N)`$ the exceptional fraction is at most $`\exp(-\Omega_C(N))`$.
* For powers of two $t$, in each translate of the family of $`2t`$ cyclic shifts with one sign reversal on wrap, at most $`O(L)`$ shifts are exceptional. This conclusion uses the same baseline pair, even if neither baseline belongs to the translate.

In particular at counting cost one needs **at least order $N$ independent equations supported on $`O(N\log^2 N)`$ coordinates**, as well as the analogous conclusion at every larger scale up to linear $t$. The parent does not depend on the scale or the three lists. Different tests can reuse equations.

The lift need not be simple. If it is simple in its affine hull, at any one point of the parent preimage at least $`\Omega(tN/L)`$ members of the three sets **in union** are slack for a nonexceptional $Q$. Otherwise deleting the slack members leaves some dependence on the active normals, contradicting independence after dividing out the parent normals. This applies also after [perturbing the bounds](basis.md#perturbation-and-the-quantifier-over-contacts) and choosing the parent anew. No statement about the original joint factors follows from perturbing the body.

### Why a short equation is natural

At the parent, a signed triple on $J$ reads a signed sum of its three shifted edges minus $`3g/2`$ on directions, where $g$ is the common opposite entry. Its full winning preimage costs $`O(NL)`$ additional active indices by [incidence](incidence.md#statement). Choose nonnegative multipliers there, dropping the parent indices, with the convention that the slack change paired with the multipliers gives the negative price change. All four patterns sum to the same functional $`6g`$ on slacks for **every** bit triple in $J$. Thus differences of the four-multiplier sums for any two triples are equations of support $`O(NL)`$.

For instance, these equations alone span at least $`\Omega(N/L)`$ dimensions. If their rank is $k$, some $`k+1`$ sums span all the sums. Nonnegativity confines every contributing multiplier to the union of their supports. The four signed readings on each triple span all its shifted edge coordinates by adding and subtracting, and on $J$ these have rank $`\Omega(N^2)`$ since the deficit is $`o(N^2)`$. Thus $`(k+1)O(NL)\ge\Omega(N^2)`$. This argument does not bound the size of the union supporting those independent equations. The three-face bound below puts **many equations together on one short list**.

## Accuracy on a small group of mergers

On parent directions let $`f:M\to X`$ read two $`t\times s`$ tables $`(U,V)`$ of shifted edge differences across the first and third and across the second and third lists. These physical readings are linear in the slack differences even with free equations and unbounded fibers, by boundedness of the projected body. Use the usual entrywise inner product on $X$. Write

```math
 d=ts,\qquad G_Q=\{(U,QU)\},\qquad S_Q=G_Q^\perp=\{(U,-QU)\}.
```

Let $`M^Q`$ be the directions of the full preimage for the chosen completion at $Q$. It consists exactly of the vectors in $M$ vanishing on $`I_Q`$, by taking small steps of both signs at a relative interior point. The opposite-copy equations and [the simultaneous bound](incidence.md#balancing-dimension-and-actual-lift-costs) give, with $`\delta=O((1+H(R))^{1/3}\log N)`$ as in that proof,

```math
     f(M^Q)\subseteq G_Q,\qquad
     \dim f(M^Q)\ge d-e,\qquad e=O(t\delta),\qquad
     |I_Q|\le 25ta/\lfloor N/2\rfloor .                              \qquad (1)
```

Here is why the small **incremental** error suffices. In the full parent coordinates take the scalar and the shifted edges meeting the two lists of length $t$. Let this be the observed list. The parent directions projected there have codimension at most $`p_0\le17t\delta`$ by the basis and degree choice in that proof. If $`m_0`$ is the number of parent bits, the new tight equations have rank $`r=\binom{m_0}2-\binom{m_0-t}2`$ in the full coordinates. They involve only the observed list. Their solution space there projects onto $`G_Q`$, since the shifted edges of the first list with the third remain free. On parent directions these equations have rank at least $`r-p_0`$. Inside their kernel the projected physical directions of the chosen face thus have additional codimension at most $`p_0+8t\delta`$ by the dimension loss bound $`r+8t\delta`$. Projection can only decrease this additional cost. Also the observed image of the kernel has codimension at most $`p_0`$ inside the full observed solutions, by intersecting with the parent image there. Hence $`e=\lceil42t\delta\rceil`$ works. In particular $`e=o(d/L)`$ uniformly. On every branch a sufficiently small positive mixture from the preceding exposing law realizes the new face on the original body.

## Comparing with two fixed lists

For each $Q$ take a linear lift $`A_Q:S_Q\to\mathbb R^{I_{\rm rem}}`$ of the cross normals to coefficients supported on $`I_Q`$, where $`I_{\rm rem}`$ is the set remaining after the parent restriction. This means

```math
          \langle A_Q x,v\rangle=\langle x,f(v)\rangle
                           \qquad (x\in S_Q,\ v\in M).
```

The right side vanishes on $`M^Q`$, so it factors through the listed coordinates. Extend the resulting linear forms from their image, making a linear choice on a basis. These are signed coefficients for counting rank after choosing the **actual** maximizing faces. No signed objective outside the mixture family is needed.

The two baseline normal spaces are complementary in $X$. On their direct sum use the map $A$ made from their two lifts. It is supported in $`F=I_+\cup I_-`$ of size $`h=O(dL)`$. Write $`b_i=A^\top e_i`$ for each $`i\in F`$. We have $`A^\top v=f(v)`$ for all $`v\in M`$. For a further choice of face put

```math
 Z_Q=\mathop{\rm span}\{b_i:i\in F\setminus I_Q\},\qquad
 r_Q=\dim Z_Q-\dim(Z_Q\cap G_Q).
```

By (1), $`Z_Q`$ contains $`f(M^Q)`$ and thus has dimension at least $`d-e`$. In particular $`h\ge d-e`$. On $`S_Q`$ the difference $`A-A_Q`$ takes values in $`M^\perp`$ supported on the three lists. Restricted to $`F\setminus I_Q`$ it has rank **exactly** $`r_Q`$, since its rows there are the restrictions of the $`b_i`$ to $`S_Q`$, with kernel of restriction on $X$ equal to $`G_Q`$. All lift choices give the claimed equations once $`r_Q`$ is large.

## How many further choices can avoid this cost?

For each selected $Q$ choose $`p=d-e\ge d/2`$ independent members from $`Z_Q`$'s indicated list. The common indices for two different choices $`Q,Q'`$ are independent in both lists, so their number is at most

```math
                 r_Q+r_{Q'}+\dim(G_Q\cap G_{Q'}).                    \qquad (2)
```

Indeed intersect $`Z_Q\cap Z_{Q'}`$ successively with the two graph spaces. The two losses are at most $`r_Q,r_{Q'}`$, respectively.

Call a signed permutation bad if some allowed choice has $`r_Q\lt d^2/(16h)`$, and use one such choice for each. Take $k$ bad permutations with pairwise graph intersections of dimension at most $`u=d^2/(16h)`$. If $`k\ge16h/d`$, averaging (2) over a uniform ordered pair with replacement gives

```math
 \frac{p^2}h\le \mathbb E|\text{common indices}|
   \lt \frac pk+\frac{2d^2}{16h}+u
   \le \frac{d^2}{4h}.
```

The first inequality sums squared frequencies over the actual $h$ indices, as in [the overlap proof](overlap.md#an-incidence-calculation-with-two-spaces-per-pairing). The strict inequality uses the off-diagonal comparison, or just the positive extra terms when there is only one choice. This contradicts $`p\ge d/2`$. Thus fewer than $`16h/d=O(L)`$ bad choices can be so separated.

When $t$ is a power of two, let $P$ be cyclic shift with one sign reversal on wrap. The $`2t`$ different powers have pairwise disjoint graph spaces off zero. Indeed $`P^t=-I`$ and for $`0\lt i\lt2t`$, $`\gcd(i,2t)`$ divides $t$, so a vector fixed by $`P^i`$ must also equal its own negative. Left multiplication by any fixed signed permutation preserves this transversality. This gives the translate claim. For general $t$, the same argument acting just on the first $`t'`$ positions for a power of two $`t/2\lt t'\le t`$ would leave the other positions fixed, so one cannot ignore the resulting intersection.

Use the smaller threshold $`r_Q\ge d^2/(64h)`$ for the general conclusion. For each fixed signed permutation $T$ consider all $`Q=T(P^j\oplus I)`$ using the shift of size $`t'`$. Project the list of vectors $`b_i`$ by keeping the first $`t'`$ rows of the first table and the first $`t'`$ rows of the second table after applying $`T^{-1}`$. This **one projection for the family** takes the graphs onto the disjoint graphs of the small shifts. The intersections of the projected spans with these graphs have dimension at least $`d'-e`$ for $`d'=t's`$ by (1). More precisely the image of $`f(M^Q)`$ already has that dimension or greater. The excess of the projected $`Z_Q`$ modulo its projected graph is at most $`r_Q`$. The same count at $`d'\ge d/2`$ therefore leaves fewer than $`16h/d'`$ exceptions at the smaller threshold, for each $T$. Averaging over uniform $T$ makes each $Q$ uniform and proves the fraction $`O(L/t)`$. Choose $`C_1`$ large enough that this is less than half throughout the stated range.

For the exponential estimate use a maximal separated family of bad choices at the original threshold and intersection cap $u$. Each bad choice has intersection dimension greater than $u$ with one of the fewer than $`16h/d`$ selected graphs, counting itself if selected. For one fixed graph and a uniform second signed permutation this dimension is at most $s$ times the number of cycles $Z$ of a uniform permutation of $t$ positions. Each cycle fixes at most one scalar per column even with signs. For $`z\ge1`$,

```math
       \mathbb E z^Z=\prod_{i=1}^t(1+(z-1)/i)
                    \le\exp((z-1)(1+\log t)).
```

Insert each new position either as a new cycle or after one earlier position. At step $i$ exactly one of the $i$ slots starts a cycle. Thus for $`v=u/s=\Omega(t/L)`$ with $`v\ge1+\log t`$, taking $`z=v/(1+\log t)`$ bounds the tail by $`(\mathrm e(1+\log t)/v)^v`$. At $`t=\Theta(N)`$ this is $`\exp(-\Omega_C(N))`$, still so after the union bound.

## An actual three-bank check

Use both physical signs for each variable in the three lists, with old tight scores zero. Let the cross-edge entries be $`U/4,V/4`$ from the first and second lists to the third, and $`-Z`$ between the first two lists. Multiply each entry by the product of its two physical signs, putting zero elsewhere. Bound all variables by one in absolute value, and for each pair $i,j$ from the first two lists, column $b$ and $`\theta=\pm1`$, impose

```math
                   |U_{ib}-\theta V_{jb}|\le2(1-\theta Z_{ij}).
```

This bounded lift costs $`O(t^2s)`$. If the match sends $i$ to $j$ with sign $`\theta`$, the physical triple using signs $`(+,-\theta,+)`$ at $`i,j,b`$ is tight under that labeling. Its score is

```math
            \theta Z_{ij}+(U_{ib}-\theta V_{jb})/4
                         \le (1+\theta Z_{ij})/2\le1.
```

Average with any strictly positive masses on these $d$ triples. The full winning face has matched entries $`Z_{ij}=\theta`$ and $`V=QU`$. At zero tables and all unmatched entries zero, only the indicated bounds on $Z$ and both coupling inequalities on matched pairs are tight. Small arbitrary first-table changes with $`V=QU`$ are feasible. This isolates the linear test with a smaller tight list than the generic completion above. There is no claim about small $H$ or joint cost.

For $`A_Q`$ use the difference of the two coupling normals at each matched position divided by two. Compare with the two diagonal choices. Every moved position contributes $s$ independent discrepancies **outside** the tested face's tight set, and every fixed position contributes zero. Indeed the baseline coordinates on moved positions and their images all survive there, and the two diagonal lists are a basis in the cross readings. On fixed positions the same signed baseline lift applies.

## Scope, evidence and gap

For a generic subspace of remaining slack differences of dimension $`\Omega(N^2)`$, any $`o(N^2)`$ coordinate functionals are independent. The parent space has at least this dimension by [incidence](incidence.md#statement), so the required short equations exclude that case. For instance evaluation of successive monomials at distinct real points gives precisely such independence. Even starting with full independence up to the dimension **before** the parent restriction is impossible. The deleted set then has size equal to the lost dimension and any further list up to the new dimension stays independent by extending the deleted set. This separates the new condition from the [cut-only control](common.md#intersection-and-scope). The bound permits many overlapping local dependencies. It does not price their reuse across different parent restrictions, so unrestricted lifts remain open.

[Relations.lean](Relations.lean) verifies the two-space intersection charge, monotonicity of dimension loss under projection, the difference-of-lifts relation and restriction identity, and the numerical mean bound. [Overlap.lean](Overlap.lean) proves the uniform second-moment inequality used with the baseline index universe. All five printed checks in the new file under Lean 4.19 at trust zero with warnings as errors use only `propext`, `Classical.choice` and `Quot.sound`. [relations.py](relations.py) tests exact active lists and equation ranks on 4,282 signed matching choices with three columns, the cycle polynomial on 46,233 permutations, and 372 signed shift comparisons. Use [the earlier commands](contacts.md#evidence-and-scope). The face reduction, observation list, simultaneous choice, probability estimates, geometric interpretation and asymptotics are hand proofs.

The signed shifts and pairwise incidence charge build on [SWITCH, sections 1–3](../om-switch/intersections.md#1-signed-matches-define-disjoint-spaces-of-changes) and [DENSE on triples](../om-dense-triples/spaces.md#a-consequence-after-projection) at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. Here two **actual** lists of length $`O(tNL)`$ replace the full inequality universe in the count. The charge is on sparse equations on three faces of one parent, distinct from [dimension lost in the projection](shared.md). For comparison with the fixed-image simple-extension result see [the prior check of Theorem 3.3 and both citation identifiers](basis.md#checks-context-and-gap). The semantic shortlist for simple extensions and linear dependencies of slack coordinates did not establish an equivalent statement. No external simple-extension premise is needed. Priority is unresolved.
