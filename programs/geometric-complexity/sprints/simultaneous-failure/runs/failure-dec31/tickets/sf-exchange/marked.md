# One choice of surviving positions for all retained vertices

**NORMALIZE · [Faces](../../../../../../OBLIGATIONS.md) · structural necessity, by hand.** Mark a set of surviving positions once on a common restriction. Give each mark a space of possible signed corrections. If the number of marks is below the loss forced by a joint minimum, some retained vertex has a signed witness. On every nonempty sublist of active marks it detects, the dimension available to them must strictly exceed their number, even modulo the full spaces it misses. For an opposite contribution of ordinary rank $r$, this leaves at most $r-1$ exceptional active marks at that vertex. No single mark needs to serve the entire vertex list.

## 1. One common payment

Use [the contact argument, (13)–(18)](contacts.md#2-an-unavoidable-signed-contact) at `0d030bbbfef4b6dfd46ca5dd4773cbd84eed4177`, with its assumptions and notation. In particular $`s=j(n)`$ is a record for minimum joint width divided by $`n^3`$. A tested presentation has width $`s+e`$. Fix any one common restriction by faces and projections with target $`C_{n-d}`$. The retained positive body is its sum with the retained negative body. On one finite list of price rows including all retained positive facets use all matched positive vertices $`r_i=q_i+c_i`$ and the same two nonnegative lists

```math
      T_i=Uz_i=S_i+H_i,\qquad S_i=Uv_i .
```

Here $`T_i,S_i,H_i`$ are the positive, negative and target slacks. Let $I$ be positions with zero coefficients throughout the positive list and $J$ the rest, allowing some of the zeros to stay in $J$. For columns $`u_j`$ of $U$ put

```math
 \begin{aligned}
 K&=\mathop{\mathrm{cone}}\nolimits\{u_j:j\in J\},& L_i&=K+\mathbb R T_i,\\[0pt]
 A_i&=\{j\in J:T_i-\delta u_j\in K\text{ for some }\delta\gt0\},& M_i&=U_{*,I}(v_i)_I .
 \end{aligned}
```

Thus $`S_i-M_i\in K`$ and $`0\le M_i\le S_i\le T_i`$. The set $`A_i`$ permits any surviving representation of $`T_i`$. All of those positions can be positive in one representation by averaging. Write $`V(w)`$ for the coordinate subspace of price columns supported on $`\mathrm{supp}(w)`$.

Choose a finite list $P$ of marks. Each mark $a$ names one $`j(a)\in J`$ and any linear subspace $`F_a\subseteq V(u_{j(a)})`$. Repetitions count with multiplicity. The list can depend on the entire restricted pair. It is then held fixed. Write $`P_i=\{a:j(a)\in A_i\}`$.

**Claim.** Suppose

```math
 |P|\lt\Delta=|I|-e-(s-j(n-d)),\qquad
 \Delta\ge |I|-e-3ds/n .                                            \qquad (20)
```

There are a vertex $i$ and a signed price combination $f$ with

```math
 U_{*,J}^\top f\ge0,\quad f^\top T_i=0,\quad
 f^\top M_i\le f^\top S_i=-f^\top H_i\lt0 .                         \qquad (21)
```

Call $`D=\{a\in P_i:f^\top F_a\ne0\}`$ the detected marks. Set

```math
 B=\mathop{\mathrm{span}}\nolimits\{u_j:j\in J,\ f^\top u_j=0\}
       +\sum_{a\in P_i\setminus D} F_a .
```

Then every nonempty $`X\subseteq D`$ satisfies

```math
       |X|\lt\dim\left(B+\sum_{a\in X}F_a\right)-\dim B .            \qquad (22)
```

The following exclusions hold even when $D$ is empty.

```math
      S_i\notin L_i+\sum_{a\in P_i\setminus D} F_a,\qquad
      M_i\notin L_i+\sum_{a\in P_i\setminus D} F_a .                 \qquad (23)
```

Indeed $f$ is nonnegative on this entire sum.

## 2. Proof of the strict dimension inequality

Choose one vector $`d_a\in F_a`$ per mark so that the dimension of

```math
          B'+\mathop{\mathrm{span}}\nolimits\{d_a:a\in X'\}
```

is as large as possible **simultaneously** for every sublist $`X'\subseteq P`$ and every $B'$ obtained as a span of any survivor columns plus a sum of any marked spaces. To see this, use independent real coordinates in fixed bases of the $`F_a`$. For each choice of lists one maximal minor is a nonzero polynomial, with the empty minor allowed. Include a fixed basis of $B'$ in the matrix. The product of all these finitely many polynomials is nonzero, hence there is a real choice where none vanish. This includes the eventual space $B$ in (22), although $f$ has yet to be selected.

Use [the contact test](contacts.md#2-an-unavoidable-signed-contact) with $`D_j=\mathop{\mathrm{span}}\nolimits\{d_a:j(a)=j\}`$. Its total dimension charge modulo the generators is at most $`|P|`$. By (20) some $`i,f`$ satisfy (21), with $f$ annihilating every $`d_a`$ for $`a\in P_i`$. Here the inequality for $`M_i`$ uses $`S_i-M_i\in K`$.

For any nonempty $`X\subseteq D`$, the vectors $`d_a`$ for $`a\in X`$ are independent modulo $B$. A dependence with nonzero coefficient at $a$ would let us omit $`d_a`$ while preserving their entire span with $B$. Replacing it by a vector of $`F_a`$ with nonzero reading under $f$ would then increase that dimension, since $f$ annihilates the old span. This contradicts the simultaneous choice for $`X,B`$. The same nonzero reading shows that the old span is proper in $`B+\sum_{a\in X}F_a`$. This proves (22). No ranks from different vertices are added.

## 3. Charge exceptions by the local opposite rank

Take $E$ to be any space containing all $`M_i`$, for example their column span, of dimension $r$. Give mark $a$ the space $`F_a=E\cap V(u_{j(a)})`$. At the vertex in (21) set

```math
 E_i=E\cap V(T_i),\qquad
 B_i=\mathop{\mathrm{span}}\nolimits\{u_j:j\in A_i\},\qquad
 r_i^*=\dim(E_i+B_i)-\dim B_i .
```

All active spaces lie in $`E_i`$ because $`T_i\ge\delta u_{j(a)}`$ for some $`\delta\gt0`$. We have $`B_i\subseteq B`$ since $f$ is nonnegative on $K$ and kills $`T_i`$. Also $`M_i\in E_i`$ has strictly negative reading. Therefore

```math
                   |D|\lt r_i^*\le r .                              \qquad (24)
```

For nonempty $D$ this follows from (22) applied to $D$ and dimension modulo the larger space $B$. For empty $D$ use $`M_i\notin B_i`$. Thus **some** deletion of fewer than $`r_i^*`$ active marks leaves the failure (23). In particular fewer than $`r_i^*`$ active marks can individually support all of $`M_i`$, since each such mark is detected. Full opposite nonnegative rank does not alter (24).

There is a version for a single physical position. Take $`E=\mathop{\mathrm{span}}\nolimits\{u_l:l\in I\}`$. At the vertex furnished for **this** choice, some $`l\in I`$ has $`(v_i)_l\gt0`$ and $`f^\top u_l\lt0`$. Every active mark whose price support contains $`\mathrm{supp}(u_l)`$ is detected. More generally $`u_l`$ itself lies outside the sum in (23). Here $r$ can be larger than the ordinary rank of the opposite contribution. The vertex and witness in the two tests can differ.

For different groups in a partition of $I$, allow a separate list of marks for each group and use the span of that group's contributions for its $E$. Count all lists together in (20). Some group has negative reading on its contribution at the same vertex by (21). Apply (22) just to its detected marks to obtain (24) for that group, since its contribution belongs to its local space and has nonzero reading. There is no simultaneous assertion of a negative reading for every group.

**What would suffice.** A single branch with $`d\ge1`$, one list $P$ and an absolute $`c\gt0`$ would suffice if

```math
                  |I|-e-|P|\ge c d n^2
```

and at every vertex with $`r_i^*\gt0`$ one has $`M_i\in L_i+\sum_{a\in P_i\setminus D'}F_a`$ for **every** deletion $`D'\subseteq P_i`$ of fewer than $`r_i^*`$ marks. Indeed (23)–(24) rule out (20), so $`c d n^2\le s-j(n-d)\le 3ds/n`$. This would give $`s\ge cn^3/3`$ on the same record sequence. The assignment of spaces and marks is common. Splits of the opposite contributions and exceptional marks in this test may vary from vertex to vertex.

## 4. Adverse cases and scope

The difference between pointwise coverage and this test is already visible if every active support misses at least one nonzero entry of $`M_i`$ and $E$ is a line spanned by $`M_i`$. All its active intersections are then zero, even if the union of the supports covers the entire column. This observation concerns the subspaces at one vertex. It supplies no adverse pair.

At the [full prefix experiment, §§3–4](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`, differencing two nearby exposing prices on the whole parent can make the comparison multipliers vanish on both retained lists, as in [the contact argument, §5](contacts.md#5-application-to-the-exchange-test-and-limits). It does not force a large union $I$. At the closed endpoints, [RED's ordered test](../sf-annihilator/closed.md) at `c690375fc48caa2b6edc34f3022ee48181a15c73` satisfies both numerical margins on the tested parents but fails further genuine price requirements. [MINIMA's reordering test](../sf-branching/survivors.md) at `cff21faef0dcc69340c98f947453851837f42161` locates necessary cancellation at target zeros on positions surviving even a chosen path. Neither gives active supports for the **retained** opposite columns on the entire pulled-back facet list. In particular changing negative winners cannot be identified with one fixed translation. The price combination in (21) is also allowed to read a deleted generator negatively.

The [coded one-hot test](../../reports/2026-12-31-103034-coded.md) at `30b7d940e4fe8671704bf25182d850ebc7869a84` removes preselected common additions with few edge directions and retains sparse marks. Its one-hot payload is insufficient for the independent full word test. [The binary projection](projection.md) retains all words on a smaller target, still without a bound on directions of an arbitrary cheap presentation. The tests apply afresh after replacement and use actual excess $e$ in (20). The separate physical cost of ordinary padding is at most $`a+2b`$ and the minimum joint record is a separate comparison. I have no proof of either the required net loss or the coverage condition on one branch. The [decision](../../../../SPRINT.md) remains open.

**Prior and coverage.** Compare [Rado's independence criterion](https://doi.org/10.1093/qmath/os-13.1.83) as stated in [Characterization of matchable sets and subspaces via Dyson transforms, Theorem 1.6](https://arxiv.org/pdf/2507.10937#page=4). The usual sublist dimension inequalities characterize existence of independent representatives. Here one list works for the ranks of every relevant quotient before the separating vertex and detected sublist are known. Strictness comes from the residual nonzero reading. The proof above is direct. The [earlier overlap test, after (12)](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-overlap/result.md) at `58acd1d1a146f24d5403c680af6bd4d423ac4e0d` assumes independence for short sublists in a different model. I checked the program and semantic indexes and searched the [same academic snapshot](exchange.md#6-sources-and-coverage). The original journal text was not accessible. The DOI did not resolve in the citation sample and the modern arXiv identifier had no S2AG link or outgoing Crossref results there. I checked the displayed modern statement. Priority remains open.

[Marked.lean](Marked.lean) verifies the replacement argument for independence and the strict finite-dimensional count, applied here in the quotient by $B$ inside the span in (22). Both print only `propext`, `Classical.choice` and `Quot.sound`. The simultaneous minor choice, contact lemma application, quotient interpretation and transfer to the tree are hand arguments. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-exchange
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Marked.lean")
node graph/github_math.cjs "$d/marked.md"
```
