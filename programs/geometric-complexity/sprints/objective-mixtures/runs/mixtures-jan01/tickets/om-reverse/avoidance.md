# Which factors must still work away from the charts?

**Necessary condition for [transfer](../../../../../../OBLIGATIONS.md).** Give the observer all the [fixed-winner charts](charts.md) with winners $W$. Even granting unlimited nonnegative copies and sums of their literal slack rows, plus arbitrary functions of the negative vertex alone, an exact positive lift needs $`\Omega(D_m\log D_m)`$ other target-dependent indices for polynomial $`\lvert W\rvert`$. This counts distinct indices across a single representation. They can be hidden factors **already used** on the charts. It gives an additional cost only to the extent that those indices are missing.

The argument has two parts. First, a single complementation makes factorially many actual facets avoid $W$. Second, those facets require different supports even after deleting all indices of the two kinds just described. The order of the total lower bound for a full pair stays the same. No lower bound for the mixture test follows by reversing $`B\le V`$.

## A common choice avoiding all marked words

Use $`C=C_m`$, $`D_m=m+\binom m2`$, $`p=\lfloor m/16\rfloor\ge3`$ and $`t=m-8p-1`$. Assume

```math
 2(p+1)\lvert W\rvert\le 2^p .
```

This holds eventually for any polynomial list in $n$ if $`m\ge n^\epsilon`$ for fixed $`\epsilon\gt0`$. Then **at least** $`M=(p!)^t/2`$ distinct facets of $C$ miss every word in $W$. In particular $`\log_2 M=\Omega(D_m\log D_m)`$ by the last half of each factorial.

**Source of the facets.** We use the base face in [cv-target-rows](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-target-rows/facets.md#where-the-extra-equalities-come-from) at `75ff62e00cfef754f903a8a77798960d42293bf3`. No edge or second part is needed. The critical fact is that on the **entire ambient cube**, the slack of every chosen facet has strictly negative coefficients on every pair among the same $p$ payload bits, before complementation. Here is the check.

* The face has $t$ ordinary modes and auxiliary modes for permutations of the payload. Ordinary mode selects a single indicator. Auxiliary mode selects a switch and a permutation matrix with allowed positions $`\{1,2,3,i,i+1,i+2,i+3\}\cap[p]`$ in row $i$. There are at most $7p$ matrix bits. Require switch plus sum of indicators equal to one and all row and column sums equal to the switch. Unused bits vanish. Squared residuals expose the face since they are affine in moment coordinates. Every mode leaves all payload bits free.
* Assign an independent order to each ordinary mode. Position $`d_i`$ is linear in the mode indicators and matrix entries. On the face the slack $`\sum_i(2d_i-1)x_i-(\sum_i x_i)^2`$ is nonnegative and zero precisely on prefixes, by summing the first odd integers. The ordinary tight chains identify the order array.
* Any affine reading vanishing on these chains has a quadratic expression in the payload with common pair coefficients and singles affine in the mode. Take the increment at label $i$. It equals its single coefficient plus the sum of pair coefficients with predecessors. Put any distinct $`i,j,k`$ first in the six possible orders in auxiliary mode, keeping the rest increasing. These positions are allowed since each remaining label moves by zero to three places. The alternating sum kills the single coefficient, as each position indicator occurs equally with both parities. The predecessor terms leave the difference of the pair coefficients at $ik$ and $ij$. Hence all pair coefficients agree. After subtracting a multiple of the displayed slack the reading is affine in the payload in each mode and vanishes on a spanning prefix chain. This proves codimension one on the face.
* A relative facet is the intersection with an ambient facet. Indeed some containing ambient facet must cut the face properly, by the face intersection property. Its restriction is a positive multiple of the displayed slack by codimension one. Taking the two-bit difference inside a single mode fixes each ambient payload pair coefficient, since no quadratic term can change that coefficient in another mode. Thus the assertion holds on arbitrary settings of the outside bits, even illegal modes. Distinct traces give $`(p!)^t`$ distinct ambient facets.

**The avoidance step.** On any fixed outside setting the normalized slack on a payload subset $X$ has the form

```math
 H(X)=h+\sum_{i\in X}l_i-\lvert X\rvert^2\ge0 .
```

The modular terms cancel from $`H(X)+H(Y)-H(X\cup Y)-H(X\cap Y)`$, leaving $`2\lvert X\setminus Y\rvert\lvert Y\setminus X\rvert`$. Two incomparable sets cannot both have zero slack. Thus each outside setting admits at most $`p+1`$ tight payloads, independently of the extension.

Complement a common subset of the payload bits on the target. This is an affine symmetry of the binary moment hull. For a fixed facet and $`w\in W`$, at most $`p+1`$ out of $`2^p`$ complementations put $w$ on the image facet. The union bound over $W$ and averaging over the **same** complementation for the entire family prove the claim. Only target facets move in this counting argument. Neither the supplied $Q$ nor its lift, nor the marked words, need any symmetry.

## The charge on simultaneous columns

Fix any nonempty polytope $Q$ and any single nonnegative dictionary $`F_i(x,q)`$ on every word and every vertex of $Q$. For each of the retained facets $H$ write its slack as $`s_H(x)=h_C(u_H)-u_H(p(x))`$. Suppose the dictionary admits nonnegative certificates for these necessary rows of an exact pair,

```math
 s_H(x)+T_H(q)=\sum_i a_{Hi}F_i(x,q),\qquad T_H(q)=h_Q(u_H)-u_H(q). \qquad (2)
```

A full positive lift supplies them by the [same preimage argument](cone.md). This holds for every redesign, any free equations and unbounded fibers, with the cost of the negative lift charged separately. Equation (2) also permits arbitrary nonnegative offsets attaining zero. All row choices below are simultaneous only in the dictionary. Signed corrections along its kernel are unrestricted provided the final coefficients are nonnegative.

Delete these indices from the count.

1. Functions of $q$ alone.
2. Functions for which, at **each** $q$, the set of zero words is empty or contained in a proper target face meeting $W$. A different face is allowed at every $q$. This includes every nontrivial nonnegative sum of actual chart slacks, even with a nonnegative function of $q$ added. Vanishing would force a tie at each positively weighted chart direction.

Write $k$ for the number of remaining indices. At a winning $`q_H`$, every active function vanishes on **every** word in $H$ by nonnegativity. No function of the second kind can be active there, since the only proper face containing a facet is the facet itself and $H$ misses $W$. The coefficients are shared over all $q$. Thus these indices are absent from the whole row.

Let $`S_H`$ be the support on the remaining $k$ indices. If $`S_J\subseteq S_H`$, then at $`q_H`$ every retained term of row $J$ vanishes on the words in $H$. Its omitted terms are constant in the word. Therefore every word in $H$ minimizes row $J$ on this slice, since all remaining terms are nonnegative everywhere. In (2) the minimizers on **every** slice are precisely the words in $J$, even if $`q_H`$ loses for $J$. Consequently $`H=J`$. In particular,

```math
 2^k\ge M,\qquad k\ge t\log_2(p!)-1 . \qquad (3)
```

This charges a possible shortage of suitable indices in a proposed fixed dictionary. If $`k_0`$ old indices survive the two deletions and the old columns are unchanged, at least $`\max(0,\lceil\log_2 M\rceil-k_0)`$ further indices are necessary. Changing the columns requires recounting. For example, for any polynomial number of ordinary affine inequalities on the visible sum with nonzero target slope one can include a minimizing word for each slope in $W$ before applying the bound. Those visible rows then contribute nothing to (3). A factor that vanishes on a whole slice but varies on another can evade the second deletion.

## How much variation must survive?

For each remaining index take the function $`G_i(x,q)=F_i(x,q)-F_i(0,q)`$. Let $`\rho`$ be the dimension spanned by these functions **modulo** the space of readings linear in $`p(x)`$ and independent of $q$. Then

```math
 M\le\sum_{j=1}^{\rho+1}\binom kj . \qquad (4)
```

Indeed the positive coefficients on $`S_H`$ give a dependence of the images of the $`G_i`$ in this quotient, by subtraction in (2). Decompose it into minimal nonnegative dependences. This is possible by subtracting a positive multiple of a minimal one to erase at least one index and iterating. A minimal support has a one-dimensional dependence space, since a second independent relation would allow perturbation up to a first zero while keeping the other coefficients nonnegative. Thus it has size at most $`\rho+1`$ and specifies a single positive ray.

Each component applied to $F$ is an affine target reading plus a function of $q$. At $`q_H`$ it is nonnegative and vanishes on $H$, so its target slope is zero or a positive multiple of the slope of $`s_H`$. At least one slope is nonzero since their sum gives the facet slope. Such a component identifies $H$ independently of which $`q_H`$ was used. Counting supports proves (4). For polynomial $k$ this requires $`\rho=\Omega(D_m)`$ by bounding the sum by $`(k+1)^{\rho+1}`$. At $`k=O(D_m\log D_m)`$ it requires $`\rho=\Omega(D_m\log D_m)`$, since the logarithm of the sum is $`o(k)`$ if $`\rho+1=o(k)`$ by the binomial estimate. High width and large $`\rho`$ are permitted.

**Scope.** The earlier [rank review](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md) checks related circuit counts on specified target traces. The [direct order argument](../om-outer/orders.md) at `f3effb935e7cd1b30d4b230afdbd4c7a2c67639f` counts different prefix supports with changing offsets inside the original cone. Here the factorial count is **outside** the grant of tested chart rows and after the deletions. The switched facet argument and the required number of remaining indices are author deductions. The uncharged possibility is reuse of arbitrary hidden factors of the old dictionary across all these obligations. No lower bound on their *additional* number follows when the old supply is already adequate.

[Lean checks](Avoidance.lean) cover uniqueness at each weight, the bound on bad flips for one word, averaging after the finite union bound, and support inclusion with word-independent terms at an arbitrary common negative vertex. All four declarations report only `propext`, `Classical.choice` and `Quot.sound`. The ambient face proof, geometric interpretation and (4) are by hand. No independent check of these deductions or priority claim.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-reverse
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Avoidance.lean")
```
