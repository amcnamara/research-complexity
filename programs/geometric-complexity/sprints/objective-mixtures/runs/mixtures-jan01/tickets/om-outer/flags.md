# Large changes in facet dependencies along one flag

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author candidate.** Take the [one-vertex criterion](outer.md#2-one-exceptional-vertex) at `0ecf345819d40e0e27b8e8cfbecd9f173be4bd2f` for the [mixture table](../../../../MODEL.md). In **every** lift of its polar $H$ let $e(G)$ count the active inequalities in excess of codimension over a face $G$, using the whole inverse image. A simple polytope lift has zero excess everywhere.

For any fixed positive integer $L$, above any prescribed pure anchor, a lift of size $`O(D\log D)`$ must have a nested sequence of faces of $H$

```math
     G_0\subsetneq G_1\subsetneq\cdots\subsetneq G_L,\qquad
             e(G_{j-1})-e(G_j)=\Omega_L(D\log D)
             \quad(1\le j\le L).
```

The faces are specified by actual successive mixtures and the exceptional vertex. For any polynomial size the drops are $`\Omega(D)`$ with constants also depending on the degree. If even the first drop is always $`O(n)`$ on the binary tests below, the lift needs $`2^{\Omega(n)}`$ inequalities. In particular **simple extensions of this polar are exponentially expensive**, regardless of hidden vertices. These are restrictions on a representation of the polar. Simplicity of one of the original two lifts is a different hypothesis.

There is a direct statement for arbitrary joint factors. Only changes of **word increments** are used. Arbitrary variation of the negative vertex alone cannot supply the ranks. Actual kernel changes are permitted. The proof gives a finite tradeoff and a limit on multiplying its counts. These results leave the unrestricted order open.

## 1. Several tests on the same selectors

Write $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`D=n(n+1)/2`$. Use integers

```math
      m=gs,\quad g\ge1,\ s\ge2,\quad 1\le t\le r-2,\quad
      Lm+t\le r,\quad L-1\le r-t-2,\quad L\le t+2 .
```

Here $s$ is a group size and $t$ a selector count. The **mode bits** of the model stay $`(0,1)`$ on the tested words. The zero word remains the known common winner. All other words stay in the full table.

Take the prescribed anchor mask as a bank of $r$ fillers with distinct markers $`p_1,\ldots,p_L`$. Use $t$ real and dummy selector pairs shared by every stage. Stage $j$ has a fresh set of $m$ position pairs $`i^+,i^-`$, partitioned into $g$ groups of $s$ positions. This fits the $k$ labels. A choice at stage $j$ is an array $`\pi`$ of $tg$ independent permutations, one for each selector and group. In a group write $`\pi_a(i)`$ for the rank of $i$ in selector $a$, starting at zero. There are

```math
                        N=(s!)^{tg}
```

choices. Use the [ordered-pair masks](orders.md) within each group. For each ordered pair of distinct positions $i,l$ in the group take $`i^+,l^-`$, and for each selector $a$ take the real label if $`\pi_a(l)\lt\pi_a(i)`$ and its dummy otherwise. Of the $`r-t-2`$ fillers include exactly the **later** markers, and use unmarked fillers for the rest. The last two size conditions permit this. Average these masks uniformly over all groups and ordered pairs, writing $`\nu_\pi`$ for this distribution. Individual label frequencies are independent of the permutations.

A word at stage $j$ activates $`p_j`$, the real label of a single selector $a$ and no other selector label. In this stage only, set all pairs to $`(x_i,1-x_i)`$ with the ones of $x$ forming a subset $X$ of one selected group. Set the other labels to zero. The original anchor hits exactly its marker. Each earlier mask hits the marker and possibly a selector, so its loss is zero. Same-stage masks in unselected groups hit once or twice. The loss of the stage average is

```math
            \frac{I(\pi_a,X)}{g\binom{s}{2}},\qquad
 I(p,X)=\#\{(i,l):p(i)\lt p(l),\ i\notin X,\ l\in X\}.
```

This follows from the two orientations in [orders.md](orders.md#which-mixtures-suffice). No independence between stages of the added body is assumed.

Start at the anchor $`\lambda_0`$. At a node with previous mixture $`\lambda_{j-1}`$ use the children

```math
         \lambda_\pi=(1-\theta)\lambda_{j-1}+\theta\nu_\pi,\qquad
                 0\lt\theta\lt1 .
```

One sufficiently small positive weight keeps every new winning vertex of $Q$ in the old winning face, by strict gaps to finitely many other vertices. Impose the same nesting for the compact outer body whenever one is being used. One can take a common weight for the finite list of nodes at a level. Append the selected child as $`\lambda_j`$. The tests can all stay arbitrarily near the original anchor. At a child the stage loss is multiplied by $`\theta`$.

## 2. A rank test for active coordinates

Fix the whole nonnegative dictionary $`f(x,q)\in\mathbb R_+^b`$ of a successful joint factorization, or the corresponding slacks on fixed lifts of all sum columns. At this node take $q$ in the entire list of vertices winning the previous price. For one selector, group and position $i$ let

```math
       d(X,q)=f(X\cup\{i\},q)-f(X,q),\qquad i\notin X .
```

Here the words include all the data of section 1, suppressed in the arguments. Let $U$ be the span of **differences** $`d(X,q)-d(X',q')`$ for the same selector, group and position within each difference, allowing all such choices. Let $Z$ be the subspace of $U$ consisting of linear combinations of these differences for which the same combination of moment displacements is zero. Equivalently take the span of the pairs (factor difference, moment difference) and take its slice at zero moment difference. This works even if a single factor vector admits several descriptions.

Every vector in $Z$ is invisible to **every** valid row of the full table, by subtracting the entries. The same cancellation works with offsets depending arbitrarily on the row and negative column as long as they are independent of the word. Also, both $U$ and $Z$ vanish on the active support of **every earlier chosen row**, since both endpoints win with every listed $q$ at those rows. The definition removes any summand in $f$ depending only on $q$.

For $J$ a set of indices write $`h(J)=\dim(Z|_J)`$, with the bar denoting coordinate restriction. Then

```math
         \dim(U|_J)\le h(J)+g\binom{s}{2}.                         \qquad (1)
```

Indeed the change of single bits upon adding $i$ is fixed, say $`v_i=e_{i^+}-e_{i^-}`$. In differences of increments it cancels. For pairs the only changes remaining come from positions $l$ where the contexts differ. The mixed term between two positions is the off-diagonal part of $`v_iv_l^\top+v_lv_i^\top`$ read on unordered physical pairs. There is just one direction per unordered position pair in a group, independent of selector, negative vertex and other bits. The span of the paired differences therefore projects to at most $`g\binom{s}{2}`$ moment dimensions. Apply rank-nullity and restrict coordinates.

For any integer $`h\ge0`$ the number of children admitting **some** valid nonnegative coefficient vector with positive support $J$ and $`h(J)\le h`$ is at most

```math
               \sum_{i=0}^{h+g\binom{s}{2}}\binom bi .              \qquad (2)
```

**Proof.** At each such child choose a qualifying support $`J_\pi`$, with coefficients $`c_\pi`$, and any winning vertex $`q_\pi`$. Choose a basis of the coordinate functions on $U$ indexed by $`J_\pi`$ from within that set. Its index set $`B_\pi`$ has size at most the cutoff in (2).

For each selector, group and position, use $`d_\rho`$ for the increment at $`q_\rho`$ where $X$ consists of the predecessors of $i$ in $`\rho_a`$. Both endpoints are prefixes, so $`d_\rho`$ vanishes on $`J_\rho`$ by nonnegativity. For **every** other row we have the signed identity

```math
       c_\pi^\top d_\rho
          =\frac{\theta}{g\binom{s}{2}}
                         \big(\pi_a(i)-\rho_a(i)\big).               \qquad (3)
```

Adding $i$ creates an inversion for each missing predecessor under $`\pi_a`$ and removes one for each selected successor. The change is $`\pi_a(i)-|X|`$. The same vertex occurs in both columns, even if it loses at this row, so its deficit cancels exactly. Omission of losing columns could break this step.

If $`B_\pi=B_\rho`$, the vector $`d_\rho-d_\pi\in U`$ vanishes on this basis, hence on $`J_\pi`$. Equation (3) then forces every rank to agree. This proves (2). Different winning vertices, signed corrections in a kernel and high width on arbitrary decompositions have all been allowed.

## 3. How much rank is necessary

For fixed $L$ take $`t=\lfloor r/3\rfloor`$, $`s=\lfloor\sqrt r\rfloor`$, $`g=\lfloor r/(3Ls)\rfloor`$ at sufficiently large $r$. Then $`\log_2 N=\Theta_L(D\log D)`$ and the additive term in (1) is $`O_L(n^{3/2})`$. For $`b\le n^P`$ take $`h=cD`$ with sufficiently small fixed $`c=c(L,P)\gt0`$, rounded down. The log of (2) is at most $`(h+g\binom{s}{2})\log_2(b+1)`$ by padding index lists. This is less than half the log of $N$ for all large $n$. For $`b\le C D\log D`$ take $`h=cD\log D`$ with sufficiently small $`c=c(L,C)\gt0`$. Use $`k\log_2(eb/k)`$ for the log of the binomial sum to $k$ by weighting the expansion with $`(k/b)^i`$. Here $`b\ge\log_2 N`$ by the distinct active supports from (3), so $`k\le b`$. Again the exception count is at most $`\sqrt N`$.

Thus at every node all but at most $`\sqrt N`$ children force the indicated bound on **every** certificate. The spaces $Z$ for subsequent nodes vanish on all earlier active sets. The forced projected dimensions add as lower bounds inside the common kernel by choosing vectors independent on the respective supports and restricting any dependence to the earliest contributing support. The same argument applies to any fixed finite list of dictionaries by a union bound on the exceptions.

Alternatively take $`s=2`$ with the same formulas for $t,g$. Now $`\log_2 N=\Theta_L(D)`$, while $`g\binom{s}{2}=O_L(n)`$. Even one node where every child admits a certificate of rank $`h(J)=O(n)`$ forces $`b=2^{\Omega(n)}`$ by (2). This binary test requires only one stage to give the exponential obstruction.

## 4. What changes in the polar lift

Use the notation of [outer.md](outer.md#2-one-exceptional-vertex). Write $`Y=H^\circ+(0,1/\beta)`$ and divide its sections at zero and $`\delta`$ by $`\delta`$ to obtain $R,Q$. For each tested price $u$ let $`z_u=(\rho_u u,0)`$ be the last ray point, with $`\rho_u\gt0`$. Write $`G(u)`$ for the smallest face containing both $v$ and $`z_u`$. Its dual face in $Y$ consists of exactly the points $`(\delta y,0)`$ with $`y\in R^u`$. Equality at $v$ imposes height zero and equality at $`z_u`$ imposes the base support. Thus nested outer winning faces give the ascending faces $`G_j=G(u_{\lambda_j})`$ in the claim by polarity. Each horizontal test uses the fixed mask family.

Work in the affine hull of **any** polyhedral lift of $H$, including one with unbounded fibers. Use $b$ inequalities with slack list $`\sigma`$. For a face $G$ of $H$ let $`I(G)`$ be the indices tight on its entire preimage and let $`I_*=I(\{v\})`$. Define

```math
       e(G)=|I(G)|-\mathrm{codim}(\mathrm{preimage}(G)).
```

The codimension equals the rank of the tight normals since every other slack is strict at a relative interior point. This applies equally to the irredundant facets. Write $`I_j=I(G_j)`$. These sets are nested decreasingly inside $`I_*`$.

Here is a specific joint dictionary on $`I_*`$. For every word $x$ and every negative vertex $q$ the following function of a lift point with image $`(w,l)`$ is nonnegative,

```math
                     1-\delta w\cdot(p_x+q)+l/\beta .                \qquad (4)
```

Indeed $`(\delta(p_x+q),0)`$ belongs to $Y$ by simultaneous inclusion. The function vanishes on the preimage of $v$. By attained duality represent (4) exactly as $`f(x,q)^\top\sigma`$ with nonnegative coefficients supported on $`I_*`$. Choose once for every column. Evaluation at a lift of $`z_u`$ gives the joint row with coefficients $`\sigma|_{I_*}/(\delta\rho_u)`$. This follows from $`1=\delta\rho_u h_Q(u)`$.

Take **any** lift of the ray point. Its row support $`J`$ avoids $`I(G(u))`$. Only this inclusion is needed. For the previous price all endpoints in section 2 are winning sum columns. Their functions (4) vanish at both $v$ and the previous ray point, hence on the entire face $`G_{j-1}`$. Nonnegativity now forces **each** chosen column vector to be supported in $`I_{j-1}`$. This is why no assumption about the join of two inverse images is required.

Each vector in $Z$ therefore lives on $`I_{j-1}`$. It gives the identically zero combination of slack functions there by taking the corresponding differences of (4), since the total moment displacement is zero. For any of these active sets the dimension of the space of such identities is precisely the excess. Indeed all those slacks vanish together at a point, so a dependence of their linear parts is already an identity.

Restrict the identity space on $`I_{j-1}`$ to the coordinates outside $`I_j`$. Its kernel consists of exactly the identities on $`I_j`$, extended by zero. Since the new row support $J$ avoids $`I_j`$, we obtain

```math
                      h(J)\le e(G_{j-1})-e(G_j).                    \qquad (5)
```

Apply section 3 at each successive node. This proves the opening claim, including strictness of the inclusions by the positive drops. In a simple polytope extension the active facet normals at every face are independent, since this holds at each vertex. Using its facet list in (5) gives the stated exponential bound.

## 5. Limit and comparisons

**Why flag multiplication stops.** In this construction the different children can already be distinguished by the target faces alone. Each new target face consists of the words winning the previous mixture and the new one, then taking the hull. Distinct orders differ on a prefix, and every word of the stage wins at the previous mixture. Each step loses some word by choosing a nonprefix. Thus a tree allowing even adaptive choices of this sort has at most as many root-to-leaf paths as descending target flags. The [binary flag estimate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` gives at most $`D!(D+1)!`$ maximal flags. A vertex triangulation in the unit cube has at most $`D!`$ top simplices by integral determinants. Each flag lifts to a simplex flag by purity on the nested faces, and each top simplex has $`(D+1)!`$ flags. Allowing subflags multiplies by at most $`2^{D+1}`$. Consequently even these adaptive **path counts** have log at most $`O(D\log D)`$. This invalidates the attempt to obtain a larger order just by adding their logarithms along a balanced flag. The hidden-rank conclusion uses the sizes of actual restricted spaces, beyond the path count.

[GLUE](../om-glue/orders.md#two-charges-on-disjoint-indices) at `9ee395be7018ec7f097807ca41cb904496e44c75` uses a basis code on tied columns and obtains high ranks after arbitrary rank-$`O(D)`$ backgrounds at the counting budget. [DESCENT](../om-descent/binary.md) at `3146f021e9bf2c1244c48dad8dbe1745f98e5361` and [DENSE](../om-dense/prefixes.md) at `0ba16990e3e96968e890ef563460c1f16aaf2807` address negative-column motion, including simultaneous active and surviving hidden ranks. Here the increments are differences **within** a single negative vertex before comparing contexts. Their pair directions are shared by all selectors. This permits the small visible term in (1), no missing-dimension hypothesis, and the successive polar excess bound. The negative and word bounds may use the same physical indices.

The [earlier active-basis argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/incidence.md#the-positive-lift) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a` counts covers over lifted edges. [Kaibel and Walter, v2, section 3](https://arxiv.org/pdf/1311.3470v2#page=7) study the face incidence restrictions of simple extensions. I checked those comparisons, the program and semantic indexes for simple extensions, active ranks and flag volume, and both local citation directions under `arxiv:1311.3470` and `10.1007/s10107-015-0885-2`. Two S2AG citations and no S2AG references appeared. Coverage is partial, with arXiv 316 through 29 December 2026, the 10 November CS snapshot, July Crossref links and selected dated updates. Edition differences, priority and independent verification remain open.

[Flags.lean](Flags.lean) proves the inversion increment at an arbitrary context and a prefix, then the injection from a distinguishing index set given vanishing and the normalized increment identity. Its five declarations use at most `propext`, `Classical.choice` and `Quot.sound`. [flags.py](flags.py) tests the masks, pair displacements, earlier ties, optimizer nesting and signed increments by integer arithmetic on two-stage examples. Its box has one coordinate per stage, reading the difference of the joint occurrences of the first positive position label with the first real and dummy selector. This is realized by opposite signed pair slots. It checks 5,392 order flags and 5,664 increments, including 8,448 tied and 14,208 losing lower endpoints at the individual stage prices across vertices. The rank, lift, growth and flag arguments are hand proofs.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer
python3 -B "$d/flags.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Flags.lean"
)
```
