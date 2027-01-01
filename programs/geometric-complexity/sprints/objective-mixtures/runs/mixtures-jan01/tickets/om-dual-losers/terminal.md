# Terminal tests pay every vertex of the supplied negative body

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author derivation under the supplied [zero-function comparison premise](../om-switch-local/checks.md#what-the-external-input-supplies). Keep the [fixed uncentered physical body](../om-switch-local/local.md) with its reversed pair slots and [all direct mixtures](../../../../MODEL.md), $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$. Use the [loss and scope checks](payment.md). In particular the zero word wins on every mixture.

**Result.** At one finite real $`\gamma\ge1`$ the table

```math
               S_{\gamma H}(w,x,z)=G_x(w)+\gamma(h_H(w)-w^\top z)
```

has nonnegative rank at most $`\exp(O(\sqrt r\log(r+2)))`$. This uses the [shorter third-hit argument](../om-switch-outer/charges.md) at `59c81672946b11d903fca46c8842c83dd92fe508`. With just [the first depth count](../om-switch-outer/trace.md) at `d1ce277fa2acc517dd8cf9d358d5faa4d649c3df` the bound is $`\exp(O(\sqrt r\log^{3/2}(r+2)))`$. Both are for every pair of a word and a vertex of this very $H$, including all strict losers. No substitute negative polytope or prescribed factors are needed. These supersede the [exponential estimates](matching.md) here. The polynomial question is open.

## 1. A sufficient test on binary terminal data

Use [the notation and representative identity](conditional.md#3-one-representative-at-termination) at `f7042b78f0331f6d33998cf18176194b7d09e632`, including $`H_*=2dU_0`$ and $`C=16H_*+2`$. Consider one copy and length $`l\le d`$. Its binary endpoint data through $l$ record the positive integers $`q_j`$ and integer vectors $`v_j`$ on genuine steps. Use only binary strings with $`q_j\ge1`$ and $`\|v_j\|_\infty\le q_j`$ in the following two requirements. Their admissible arrays are

```math
 Y=\sum_{j=1}^l \alpha_j v_j,\qquad
 \alpha_l\ge1,\qquad C q_{j+1}\alpha_{j+1}\le\alpha_j\quad(j\lt l).   \qquad (1)
```

By the [leading sign estimate](conditional.md#3-one-representative-at-termination), every direct form $`b_x=L a_x`$, $`L=r(r-1)`$, has the same sign on **all** these arrays. Indeed the first nonzero integer pairing of absolute value at least one dominates the subsequent terms by the bound $`H_*/(C-1)\lt1`$ on the relative tail. This includes exact vanishing.

Suppose a polytope, possibly empty, in the cube of these bits, costing $`p_l`$ inequalities in a lift, has the following two properties.

1. It contains any such binary string admitting a positive multiple of a true mixture in (1).
2. If it contains such a binary string, every direct form is nonnegative on (1).

No restrictions on its other points beyond the cube are needed. One can also use a separate polytope for each copy. Then the full width after dilation is at most

```math
         \mathrm{poly}(r)+\sum_{\text{copies},l}p_l .                 \qquad (2)
```

This is a sufficient test. No assertion of necessity for arbitrary joint factors is used.

### Activation without repeating a lift on the cells

Start with the comparison epigraph. At height $`h_H(y)`$ all retained signals are exact by [componentwise minimality](refit.md#4-one-polynomial-refit-with-all-words-and-actual-losses). Use [the original rescaling inequalities (8)](dimension.md#4-one-polyhedral-lift-including-inexact-copies) for each copy and length, with $`a=A_l`$. Thus if $u$ is a raw bit at scale $`A_j`$, the added variables satisfy

```math
 D_0=\sum_{j\le l}(C A_{j+1}-A_j)_+,\qquad
 0\le e_u\le u,\quad e_u\le A_j-u,\quad
 0\le c_u\le a,\quad c_u\le u,\quad a-c_u\le A_j-u+D_0 .
```

Use a scaled Boolean failure flag $B$ for the integer bounds on the rescaled bits $c$, as in [the conditional proof](conditional.md#4-imposing-the-test-in-one-cone). Set $`D=D_0+A_{l+1}+\sum_u e_u+B`$ with all terms nonnegative. For one finite $K$ to be set below, use a single activation weight $`\omega`$ and a separate vector $z'$ in the scaled bit polytope,

```math
  0\le\omega\le a,\qquad a-KD\le\omega,\qquad
             0\le c_u-z'_u\le a-\omega .                            \qquad (3)
```

The membership at scale $`\omega`$ uses one homogenized lift of the test. At zero use its all-zero preimage. At positive scale division gives exact membership. No individual inequality inside this lift needs an error allowance.

On each vertex of a finite subdivision of the actual simplex into cells of graph affinity use true signals, $`e_u=\min(u,A_j-u)`$, $`c_u=\min(u,a)`$ and the minimum for each scaled conjunction. These satisfy the unrelaxed inequalities by telescoping. If $`a\gt0`$ and $D=0$, all scales through $l$ are positive and all original bits are endpoints. The supplied [endpoint identity (20), (27)](../om-switch-local/checks.md#what-the-external-input-supplies) holds even if the copy has no other success guarantee. In particular

```math
 R_0=w,\quad R_j=q_jR_{j-1}-A_jv_j,\quad
 A_j=\|R_{j-1}\|_\infty,\quad C A_{j+1}\le A_j,\quad R_l=0 .
```

Put $`P_j=\prod_{i\le j}q_i`$. Then $`w=\sum_j(A_j/P_j)v_j`$, and dividing all coefficients by $`A_l/P_l`$ gives (1). The first property of the test permits $`\omega=a`$, $`z'=c`$. At zero scale use zero. In all other cases $`D\gt0`$ and we may take $`\omega=0`$, $`z'=0`$ with $`K\ge a/D`$. Take the maximum over the finite vertex and system choices, including zero. Interpolate entire preimages on each cell. The heights remain exact and the test polytope is charged just once per system, independently of the number of cells.

Conversely at any nonzero graph contact take a genuine copy and its last positive scale. The [pointwise signal premise](../om-switch-local/checks.md#what-the-external-input-supplies) supplies these, and $`\|v_j\|_\infty\le q_j`$ follows from integrality and the contraction. The constraints force $D=0$ on this system, so (3) gives $`\omega=a\gt0`$ and $`z'=c`$ at every preimage. The resulting binary string is in the test. A positive multiple of the contact vector belongs to (1) by the same unrolling. Hence all direct forms are nonnegative there. At zero they vanish.

This is exactly the sufficient direction of [contact duality](contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd`. One multiplier over the finite rays and vertices pays every strictly positive deficit, and zero deficits were just checked. Dual multipliers of the homogeneous lift supply fixed columns and one common system of row slacks on all actual mixtures. This proves (2), with polynomial cost for the original comparisons, rescaling and links. The binary systems add no price directions to the model.

## 2. Applying both trace counts

Here is the transfer to (1) in detail. The underlying family estimate and depth arguments belong to [SWITCH, sections 2–5](../om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words) and [the shorter count](../om-switch-outer/charges.md). Their outer-body conclusion alone would not identify the width for the present negative vertices.

Use the fixed direct mode $01$ words containing a set $U$ of labels and possibly any of a disjoint set $D'$. Use $`1\le s\le k-2`$. Take the ordinary test to be the nonemptiness of the following polyhedron at fixed endpoints and membership flags of $D'$. Use **one** $`Y\ge0`$ as in (1) and weights $`\lambda_S\ge0`$ on $`S\subseteq D'`$ of size at most $s$. With $M$ and $`p_i`$ the homogeneous [mass and singleton forms](conditional.md#1-bound-and-coverage), require

```math
 \begin{aligned}
 \sum_S\lambda_S &\le F_U(Y),\\[0pt]
 \sum_{S\ni i}\lambda_S &\ge p_i(Y)-\sum_{j\in U}Y_{ij}
                   && (i\in D'),\\[0pt]
 \sum_{S\supseteq\{i,j\}}\lambda_S &\le Y_{ij}
                   && (i,j\in D',\ i\ne j).
 \end{aligned}                                                       \qquad (4)
```

As usual $`F_U(Y)=M(Y)-\sum_{i\in U}p_i(Y)+\sum_{\{i,j\}\subseteq U}Y_{ij}`$. Thus $`F_{U\cup W}(Y)\ge\sum_S\lambda_S g(|W\cap S|)\ge0`$ for all $`W\subseteq D'`$. Each occurrence may use different weights **and different arrays**. The integer sign property of (1) transfers every accepted reading to the entire common set (1). The other three modes follow on any nonnegative witness. In particular the ordinary test at the root's last optional set provides such a witness, even for the empty set.

### Polyhedral cost of a forced truth value

Use [the two alternatives in (6)](../om-switch-outer/trace.md#3-why-the-bit-has-a-small-polyhedral-description-at-contact). In (1) the coefficients of the $`\alpha_j`$ are affine in the supplied bits, including $`q_{j+1}`$. The lower bound one is a fixed constant. Keep $Y$ separate so multiplying the singleton condition by an optional flag leaves coefficients affine in flags too. Keep all pair budgets by nonnegativity of $Y$. Disable ineligible subsets of the whole list by the individual conditions $`(1-D'_i)\lambda_S=0`$ for $`i\in S`$, using $`D'_i`$ for membership. At binary inputs the resulting linear system $`A v\le b`$ has the intended meaning. With output $`0\le p\le1`$ use

```math
         A v\le p b,\qquad \mu\ge0,\quad A^\top\mu=0,\quad
                              b^\top\mu\le -(1-p).
```

A positive $p$ implies feasibility and $`p\lt1`$ implies infeasibility. Farkas' lemma supplies one side, with zero on the unused side. There are only finitely many binary inputs, so after this alternative has been taken one may cap all witnesses to retain one for every binary input. Products with bounded variables use [the same bit inequalities](conditional.md#4-imposing-the-test-in-one-cone) at scale one. This yields a bounded polyhedron with exactly the intended outputs on binary inputs and cost $`k^{O(s)}`$. No restriction is needed at its fractional inputs beyond the cube on the tested data. In particular the ordinary tests use no maximality or enumeration of actual winning vertices.

### Coverage

At depth zero use (4). At positive depth start with $`D^0=D'`$ and for $k$ rounds remove simultaneously every $`i\in D^a`$ whose child at the previous depth, on $`U\cup\{i\},D^a\setminus\{i\}`$, accepts. The output is (4) at $`D^k`$. At binary inputs all child outputs are forced by induction, so all updates can use Boolean conjunctions and complements and the final set is stable. The root uses empty $U$ and all labels optional. Require acceptance there. Each node uses at most $`k^2`$ child occurrences and $`k^{O(s)}`$ other inequalities, since only the ordinary test uses the two alternatives. Even for an unused child the forced output admits its appropriate witness at binary input. Thus the bit polytope at depth $h$ costs $`k^{O(s+h)}`$.

If accepted, each word either uses only final optional labels or has some first removed label in its optional part. In the latter case that child accepts and includes the entire word. This proves the second test property by induction using (4) and the common signs of (1). Early removals never discard an uncovered word.

For the first property fix any admissible $`Y=\beta w`$ with $`\beta\gt0`$ and any representing law for $w$. A mask missing $U$ contributes its optional intersection at its probability times $`\beta`$. A mask meeting $U$ has nonpositive singleton demand. Thus (4) holds whenever every missed intersection has size at most $s$, with empty weights optional.

* With at most $d+1$ masks by convex decomposition, [the original count (8)](../om-switch-outer/trace.md#4-nested-word-families) gives depth $`\lceil k\ln(d+2)/(s+1)\rceil`$. A stable rejection would permit a rejected child hitting at least a fraction $`(s+1)/k`$ of the remaining oversized missed masks. No new such mask can enter. After the indicated number of steps even one is impossible.
* The [third-hit count (2)–(5)](../om-switch-outer/charges.md#extra-mass-pays-for-splitting-an-intersection) gives depth $`\lceil7k/s\rceil`$. For clarity, splitting each missed intersection into blocks of size at most $s$ uses excess mass at most $`\beta T/s`$, where $T$ sums the probabilities of oversized misses times their optional sizes. Every mask with at least three mandatory hits pays at least its own probability times $`\beta`$ beyond the miss allowance. Thus rejection implies $`T\gt sG`$ with $G$ the probability of those three-hit masks. This is exactly the required input to the shorter argument. The normalization $`\alpha_l\ge1`$ is unaffected since the same $Y$ is used throughout.

For completeness, along a stable rejection path $T$ decreases weakly and $G$ increases weakly. At any available optional label with outstanding charge at least one, take the corresponding rejected child. Otherwise take the label of largest oversized missed incidence mass $`L'\ge T/k`$, assigning each newly hit oversized miss its probability divided by $L'$. This adds one unit total. Count charges as outstanding through the second hit. Write $P,R$ for the terminal charge masses on masks with one or two hits and at least three hits respectively. The step count is at most $`2P+3R`$ since each further hit used to justify a step consumes one of at most two subsequent contributions of that charge. Every label carries at most two units just before departure, including the new charges. Counting departing labels and final survivors gives $`(s+1)P\le2k`$. Each charge in $R$ was assigned once with divisor at least the final $T/k$, so $`R\le kG/T\lt k/s`$ using the final values. This contradicts the stated depth. The path is only a count in the proof. No masks, probabilities or charges are given to the test.

Both arguments work for the **same** set (1) at each occurrence, needing only a single true representative for acceptance. With $`s=\lceil\sqrt k\rceil`$ for the shorter count, or $`s=\min(k-2,\lceil\sqrt{k\ln(d+2)}\rceil)`$ for the original one, (2) proves the two width bounds.

## 3. Verification and scope

[Terminal.lean](Terminal.lean) checks the activation and input links, zero-weight case, endpoint rescaling, normalization, per-word quantifiers and sign transfer with two separately bounded tails. Seven declarations passed with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](terminal.py) test 1,326 interpolated preimages, 149,504 direct losses on two contractions of the same three abstract mask directions, and 39,366 splitting cases. Of 30,372 cases passing the scalar budget, 255 had an oversized missed intersection. These are arithmetic controls. They do not instantiate the graph or check an infeasibility conclusion. The bit polytope, caps, induction, cost and simultaneous transfer are hand arguments.

The [independent trace review](../om-check-trace/review.md) at `41e5c62236f68588a1cb318c09f50c37ba3776d3` concerns the original depth and the other orientation. [KERNEL's extra scalar](../om-kernel-radial/cap.md) at `a2ef4e669621964223f52c6be4d9ab61af7fe4ea` is specific to its centered body. There is no missing scalar here. Program and history comparisons for terminal membership and traces included a stale local index. Academic comparisons included citation records for arXiv `2411.03006` and DOI `10.1137/25M180130X`, with the [prior source limits](conditional.md#5-scope-and-checks). The retained [Hexagon v1 endpoint premise](https://hexagonmath.org/pdf/2612.00451v1#page=16) remains external. No independent verdict for this transfer or priority claim follows.

The [interval charge](../om-switch-outer/families.md) at `0194cabe6` applies with the same tilted-law calculation to any implementation explicitly paying all short subset slots at each successful interval. Indeed (1), rescaled to first coefficient one, has distance at most $`1/(C-1)`$ from $`v_1`$ in maximum norm by the tail bound. At a genuine first step of the tilted perturbation, multiplying by $`A_1/q_1`$ therefore puts the rescaled array within $`4/C`$ of the unperturbed law in maximum norm. This includes $`1/C`$ for the perturbation and $`1/C`$ for the original residual. The singleton and pair errors in its (3) remain $`O(k^2/C)`$ and the count is unchanged. A polynomial price by this route would require sharing or avoiding those slots or changing the certificate. No lower bound on unrestricted width follows.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/terminal.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Terminal.lean")
node graph/github_math.cjs "$d/terminal.md"
```
