# Many independent readings on one winning face, after removing short dependencies

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [direct table](../../../../TRANSFER.md#1-the-actual-table) · 1 January 2027, author result.

**Decision.** Every counting-cost real capacitated flow lift, even with arbitrarily many nodes, real capacities, balances and an arbitrary real affine image, requires
```math
                           f(Q)\ge 2^{\Omega(r/\log^3 r)}.
```
In particular, if $p$ denotes the number of charged arc variables after eliminating entirely free arcs, **every** such presentation satisfies
```math
                    p+\eta(Q)\ \ge\ p+f(Q)\ \ge\space
                    \Omega\left(\frac{r^3}{\log^2 r\ \log\log r}\right).                 \qquad (1)
```
The actual inequality count for the presentation is between $p$ and $`2p`$. All mixtures, new vertices, ties and losers remain in the direct bill. The stronger [path estimate](paths.md) applies separately to unit uncapacitated flows. TUPLE already excludes flows of size $`O(n^{3-\epsilon})`$ for fixed $`\epsilon\gt0`$ by [its product test](../tp-tuple-budget/girth.md) at `c0ab8f06873545021d002c0383e1be6e0a996544`. The explicit logarithmic losses, the large direct fractional price and the simultaneous statement below use a different restriction.

**Unrestricted result.** Put $`r=\lfloor n/12\rfloor`$, $`d=\binom{3r}2=\Theta(D)`$. Suppose $`f\le r^C`$ and take **any** polynomial-size real lift or deficit representation, using the notation of [the certificate test](toggle.md#unrestricted-implication) at `dc64d5d0023761a85583d2b9aaf03b40b0318291`. Thus $M$ is the direction space of slack or factor coordinates, $P$ maps them to changes of losses on the mask layer, $`H=\ker P`$, $`\ker A=M`$ and $W$ has row space $H$. At one common law, for every representative there with positive support $I$ and complement $J$,
```math
 \begin{aligned}
   G_{l_1}(A_J)&=\Omega(d), & l_1&=\left\lfloor\frac{c r}{\log^2 r\ \log\log r}\right\rfloor,\\[0pt]
   G_{l_2}(W_I)&=\Omega(d), & l_2&=\left\lfloor\frac{c r}{\log^{65} r}\right\rfloor .
 \end{aligned}                                                                         \qquad (2)
```
Here $`G_l`$ is the maximum nullity on a restriction of columns with every at most $l$ columns independent. Constants depend only on the polynomial exponents. The two restrictions use disjoint coordinates. On the first one even the image on actual mask readings has the required rank. The second one retains that rank in the quotient of [the grid argument](toggle.md#one-bit-excludes-an-entire-list). In particular this applies when simplex containment is replaced by any polynomial numerical contact payment with excess. It does not imply a super-counting charge for general dense matrices.

## The stronger primal test

Fix an integer $t$ with $`f\lt(3/2)^t`$. For a sufficiently large absolute constant $K$ put
```math
                 q=\lceil K(t+1)\log(2t+2)\rceil,\qquad
                 b=\lfloor r/(100q)\rfloor .
```
We use $`q=o(r)`$ and $`r/q\gg\log r`$ in the sense that the ratio to $`\log r`$ tends to infinity. The primal argument also works for fixed $t$ by taking $K$ large. A bank below is a set of $q$ freely variable logical bits, with separate physical labels for its activity and for both signs of its bits. Only one bank on each of two sides is active at a time.

Select the following labels, called the reserve. All other labels are off in these words. Include two pins valued one. On each side use $b$ banks, each with an indicator of being active and $q$ pairs of literal labels. Both labels of each pair are zero when the bank is inactive, and are opposite when it is active. On each side also take $`m=\lfloor r/20\rfloor`$ extra labels. Each is the union of one or zero of the **positive** or activity events from each bank on that side. These events from distinct banks are disjoint. There are fewer than $`r/2`$ reserve labels. The union choices will be made below. This defines a family of ordinary binary words in mode $`01`$.

Use masks consisting of one fixed label outside the reserve, a subset $S$ of reserve labels and padding to size $r$ from a disjoint pool of $`r+2`$ labels. All choices fit. Each price row for $S$ is the uniform average over such padding. Hence any layer quadratic evaluates here as a quadratic in membership of $S$, because the remaining count is $`r-1-|S|`$. Write $R$ for this fixed linear restriction map, determined before any union choices. The word loss on such a row is $`g(|S\cap Y|)`$ for active labels $Y$ and $`g(h)=1-h+\binom h2`$.

Let $T$ consist of the reserve sets tight on every word, meaning there are one or two hits. Write $`V_T`$ for the space of reserve quadratics vanishing on $T$. The following two properties hold at the **same** test.

1. Given up to $`2^{c_0 r/q}`$ subspaces of the reserve quadratic space, each of dimension at most $`c_0 r/q`$, the unions can be chosen so $`V_T`$ meets each space trivially. A sufficiently small absolute $`c_0\gt0`$ works.
2. For **every** choice of the unions, at any law on the tight rows, the differences of winning vertices have rank $`\Omega(d)`$ after restricting readings by $R$. This still holds on adding any other rows tight on all the reserve words to the support of the law. In the representation notation, if $F$ is its set of winners, then $`\dim R P M_F=\Omega(d)`$.

In particular the small spaces can be chosen after seeing the representation. Property 2 forces the rank of distinctions between actual winners. The many vertices of [the polygon example](shadow.md) alone would not force such a rank.

## Tight masks detect assignments in many banks

For the first property write a reserve quadratic in the form
```math
           F(S)=c-\sum_{i\in S} a_i+\sum_{\{i,j\}\subseteq S} B_{ij},
           \qquad B_{ii}=a_i,\quad B_{ij}=B_{ji}.
```
These are unique coefficients since all subsets are available. For $`F\in V_T`$ the following row rules hold.

* A pin $p$ alone and with each other label gives $`a_p=c`$ and $`B_{pj}=a_j`$. An identically zero label has single coefficient zero by using both pins and that label. For two disjoint nonpin events the entry is zero by inserting both with a pin. Thus zero events have zero rows, and disjointness applies also to pin pairs with a zero event.
* For a partition of one by label events the sum of their rows is the pin row. Insert an outside label and subtract the two tight evaluations to get the rule on outside columns. On inside columns it follows from disjointness and the diagonal definition.
* A label that replaces a subcollection of a partition by its union consequently has the sum of their rows. Compare before and after replacement. This holds for repeated labels too when the two occurrences can be exchanged in a partition.

Take as primitive labels the bank indicators and positive literals on both sides. The restriction $C$ of $B$ to them determines every row and column. Indeed the pin is the sum over the bank indicators on one side. Negative literals are differences of the bank indicator and a positive literal. For a union label refine each bank as needed by the corresponding literal and its opposite. The chosen parts then belong to a common partition. Thus for a union label $i$ with primitive indicator vector $`X_i`$ and a primitive $j$,
```math
                             B_{ij}=X_i^\top C e_j.                              \qquad (3)
```
The same row rules recover $c$ and the singles, so $`C=0`$ forces $`F=0`$ on $V_T$.

Choose the extra labels independently. In each bank on the relevant side choose uniformly among its $`q+1`$ primitive events, then toss a fair coin whether to include that event. Consider one prescribed space. Maintain the kernel within it of (3) from the labels already exposed, taking one new label on each side at a step. If the current kernel has only $`C=0`$, declare the process done. Otherwise use any member with $`C\ne0`$. Choose a nonzero entry of $C$ and the side of its row. In the bank of that row, selecting that primitive and toggling its coin changes the prescribed right side in the chosen column by a nonzero amount. The left side is fixed. Even after exposing all other choices in this step, the probability of a dimension drop is at least $`\theta=1/(2(q+1))`$ when first conditioning only on the past, then averaging the choice in this bank.

Count each drop as a success and count every step after completion as a success. If $Z$ is their number, conditional expectation gives $`\mathbb E2^{-Z}\le(1-\theta/2)^m`$. A nonzero survivor in $`V_T`$ would require fewer than the starting dimension $s$ in successes. Its probability is at most $`2^s\exp(-m/(4(q+1)))`$. Taking a union over the specified spaces proves property 1. This argument tests actual coefficients against **primitive** labels. It never has to determine an arbitrary $C$ by learning all its entries from random pairs.

## Cross entries add at the same face

Fix a pair of banks on opposite sides. For any reserve quadratic take the rectangular array of its $B$ entries between the $`q+1`$ primitives of the two banks. Consider the subspace of $`R P M_F`$ whose arrays for all **other** opposite-side bank pairs are zero. Call its image in this one array $U$. I claim
```math
                              \dim U\ge(q+1)^2/2.                                \qquad (4)
```
Then bases in each such array have lifts that together are independent by projecting onto each individual array. There are $`b^2`$ pairs, proving property 2.

Specialize the words to the chosen active pair. On each side give its first $t$ positive labels the same $t$ variables, one per label. For each remaining positive label independently choose either zero or one of $`1,y_1,\ldots,y_t`$, by selecting a uniform member of this list and using it with probability one half. The negative literals remain their complements in the active banks. Other banks are inactive. Every union label is now a constant or a copy of one event. The tight set enlarges to $`T'\supseteq T`$.

Take an arbitrarily close law using generic positive weights on the old support and all the rows of $T'$. Every extra old row is tight on these words too. Keep old strict losers out and avoid each vertex equality that is not identical on this enlarged list. Every winning difference on the new list thus restricts by $R$ to a member of $`V_{T'}\cap R P M_F`$. At this restriction the indicators of the two active banks are pins. Inactive labels have zero rows. The two copies of each logical bit have equal rows by the partition rule. All reserve labels are constants or signed literals, so the symmetric matrix $Z$ on a pin and the $t$ positive representatives determines every coefficient as above. Its size is $`t+1`$. In particular the winning differences just obtained have all other cross arrays zero, and their chosen array belongs to $U$. In the randomly assigned positions of this array the entries are
```math
                              X_i^\top Z Y_j,                                    \qquad (5)
```
with independent left and right vectors distributed as zero or a unit vector in $`t+1`$ dimensions by the stated rule.

### Why a small array space cannot work

Suppose $`\dim U\lt(q+1)^2/2`$. Start with its annihilator. Keeping only the equations supported on the randomly assigned square loses at most $`2(t+1)(q+1)`$ dimensions, leaving at least $`q^2/4`$ for large enough $K$. Echelonize for distinct **last** nonzero entries in lexicographic order. For $`L=\lfloor q/32\rfloor`$ there are $L$ first indices with $L$ pivots each, since otherwise there are at most $`2qL`$ pivots. At each selected row $i$ the equations become
```math
          X_i^\top Z \left(Y_j+\sum_{s\lt j} c_{ijs}Y_s\right)+A_{ij}(Z)=0,
```
where $`A_{ij}`$ is linear in $Z$ and uses only earlier $X$ vectors and the $Y$ vectors. This is the rectangular form of the [last-pair argument](directions.md#polynomial-lists-with-many-retained-bits), using the DENSE pivots cited there.

First expose the right vectors in order. For fixed $i$ the displayed shifted vectors span except with probability at most $`(t+1)\exp(-L/(2(t+1)))`$. At codimension $s$, at least $s$ unit vectors lie outside the previous span. For each of them at least one of it or zero stays outside after the prescribed shift. Thus the expected remaining codimension contracts by factor $`1-1/(2(t+1))`$ per pivot. Take a union over the $L$ rows.

For good right vectors expose the left vectors in order. In a selected row let $D_0$ be the remaining matrix space. For zero and a unit vector $`e_h`$ the two equation maps on $`D_0`$ have difference of rank equal to the rank of $`Z\mapsto e_h^\top Z`$ there, since the shifted vectors span. The sum of their ranks bounds that rank from above. Summing over $h$, the row maps together determine $Z$. The expected dimension after this row is therefore at most $`(1-1/(2(t+1)))\dim D_0`$. The total failure probability is at most
```math
                  (L(t+1)+(t+1)^2)\exp(-L/(2(t+1)))\lt1
```
for the chosen large $K$. Thus some specialization forces $`Z=0`$ whenever (5) comes from a winning difference. The space $U$ was fixed from the **original** law before these choices. No simultaneous probability estimate over new winners is required.

At that specialization all new winning differences vanish on **every** reserve row. Perturb their law by a common small positive fraction toward each subset of the $t$ positive representatives, using the same padding rule. One actual vertex wins at all those rows, since these differences remain zero and outside gaps persist. The specialized words give exactly the usual subset table with the perturbation factor. Thus the [fractional rectangle argument](directions.md#the-simultaneous-restriction) forces $`f\ge(3/2)^t`$, a contradiction. This proves (4). Each pair may use its own specialization because its differences all belong to the original $`R P M_F`$. The independence step adds ranks of projections with disjoint supports, without summing bills for different laws.

## Lifts and the one certificate split

Consider first a representation from (2), and write $p$ for its length. Take the list of lines $`R P x`$ for minimal dependencies $x$ on at most $l$ columns of $A$, ignoring zero images. There is only one line per such set, hence at most $`(1+p)^l`$ lines. Choose
```math
                  l=\left\lfloor\frac{c_1 r}{q\log(2p)}\right\rfloor
```
for a sufficiently small absolute $`c_1`$. Property 1 handles all these lines.

Take generic positive weights on $T$ and any additional tight rows, avoiding accidental zero evaluations of the listed dependencies. If a listed dependency has zero average on this law, it vanishes on all reserve rows in $T$, so its image under $RP$ is zero by property 1. Every vector of $`\ker A_J`$ is supported on the zero coordinates of the representative, so it has zero average by the pairing identity. Its space contains $`M_F`$ because the nonnegative winning columns are zero on $I$. Hence the image on $`\ker A_J`$ under $RP$ has dimension $`\Omega(d)`$ by property 2. Eliminate coordinates along the kernel of $RP$ as in [the deletion argument](toggle.md#physical-consequences-and-limitations). The image is preserved until the map is injective. No minimal dependency of size at most $l$ can remain. This proves the primal conclusion with $`t=\lceil K_0\log_2 r\rceil`$ for a sufficiently large fixed $`K_0`$.

To obtain **both** conclusions of (2), take the union with the [dual grid rows](toggle.md#the-masks-and-the-rank-that-has-to-survive). Choose one reserve pin for the grid's background, absent the rest of the reserve there. Use one grid word pin as the fixed external label of the reserve masks, absent all other grid labels there. Use padding disjoint from both. The combined special labels fit inside $r$ for large $r$, leaving more than $`r+2`$ padding positions among $`3r`$. Every grid row is tight for the reserve words, and every reserve row is tight for each grid probe used at the chosen law. The auxiliary rank probe of the grid argument has its own separate law. The selections of the random unions and of the incidence array concern fixed matrices and maps, and can be made independently. Generic positive weights satisfy all the finitely many avoidance conditions at once. The two conclusions apply for **every** support at those weights, even for the difference span of deficit columns where the columns need not span the entire slack face. This is why it suffices to impose the support split once.

The [large cross rank at the certificate](../tp-tuple-budget/cut.md#2-why-many-different-spaces-are-needed) at `872fa6bb14539ee15163ba7e15a0af83d62b8591` can also be retained at counting cost under its support-rank input. Use its third, disjoint set of prefix labels, of size less than $`r/10`$ for large $r$. On each family of masks include a fixed pin of each other probe with all of that probe's remaining labels absent. Each outside hit is exactly one. Each probe still has two pins of its own that are off in its own defining masks. In this version the reserve padding starts after **two** fixed external labels. Its averaged readings are still quadratic. The grid and prefix mixed entries on their own masks are unchanged. The prefix count permits any extra tight rows and uses precisely (3) of [the contact input](toggle.md#the-input-from-actual-word-contacts), so the same choice of law can carry its large ranks for the prescribed menu of systematic coordinates. There is no addition of these bounds over the menu.

### Direct use on interval presentations

For the primal part alone let
```math
                Q=\pi\{x:Ax=b_0,\ x_j\in I_j,\ 1\le j\le p\}
```
with any real affine output, intervals closed at finite ends, and one or two paid bounds per original variable. Here $A$ denotes this presentation matrix. Free variables are allowed in the argument, counted in $p$ when listing columns. Map changes in its kernel to changes of pure losses using the linear part of $`\pi`$. Use property 1 with this map and the same count of minimal dependencies.

Take the full preimage of the winning face at the resulting law. Let $J$ consist of the variables with neither endpoint fixed identically on this preimage. There is one preimage point strict at every finite bound on $J$, by averaging finitely many witnesses. Directions in $`\ker A_J`$ allow both signs of small moves there. Therefore they have zero average change. Differences of preimages of winners are supported in $J$. The preceding proof gives $`G_l(A_J)=\Omega(d)`$ also here, with no boundedness requirement on fibers. This is the interval interpretation of [TUPLE's earlier test](../tp-tuple-budget/flow.md#1-a-necessary-condition-on-every-presentation) at `c4945cf85ddd1956ae4112d0e95c2ea9c61abe01`.

## From nullity to a physical price

For the cases in [TUPLE's matrix estimate](../tp-tuple-budget/regular.md#source-and-derivation) use the bound recorded in [the dual application](toggle.md#physical-consequences-and-limitations). In particular for regular column matroid, even allowing $`o(d)`$ exceptional columns and $u$ extra equations or rank-$u$ perturbation as there, the primal statement gives
```math
                 (1+u)p=\Omega\left(\frac{r^3}{\log^3 r\ \log\log r}\right)
```
for polynomial $f$ and polynomial $p$. This follows directly from (2) and the upper bound $`o(d)+O((1+u)(1+p\log(2p)/l_1))`$. For the unmodified regular case and $`p=O(d\log r)`$ we may use $`t=\lfloor c_2 r/\log^4 r\rfloor`$ instead. If $`f\lt(3/2)^t`$, then $`q=O(K c_2 r/\log^3 r)`$ and the upper bound on nullity is smaller than the required constant times $d$ for sufficiently small $`c_2`$. Thus $`\log_2 f=\Omega(r/\log^4 r)`$. This conclusion uses the primal proof alone. It does not require the dual selection theorem at that growing $t$.

### Saving one logarithm on sparse systems

Suppose first $A$ has at most two nonzero entries per column. Split each row with $s$ nonzero terms into a chain of $s$ equations, carrying the running sum of the first $j$ terms in a free variable for $`1\le j\lt s`$. At the final term impose the prescribed right hand side. Empty consistent equations may be dropped. The new matrix $A'$ still has at most two entries per column and now at most three per row, with at most $`3p`$ columns. New variables are uniquely determined by the old ones and the projection ignores them. For a direction-space application, projection onto old coordinates identifies the two kernels. In the interval application these extra variables require no endpoint bounds.

In the graph on columns joined when they occur in one row, the maximum degree is at most four. Every minimal dependent support is connected, since a disconnected dependency can be restricted to a component. Each connected set of size $s$ is the visited set of a walk of length $`2(s-1)`$ by traversing a spanning tree. Thus there are at most $`3p\sum_{j=0}^{l-1}16^j`$ minimal supports of size at most $l$. The same simultaneous restriction works with
```math
                         l=\lfloor c_3 r/q\rfloor ,
```
for small enough $`c_3`$ since $`r/q\gg\log r`$ and $p$ is polynomial. When using the support $J$ of the representation argument, take its union with every new coordinate for the restriction of $A'$. For the interval version take all new coordinates as free. All circuit lines are projected by the original reading map after forgetting the new coordinates.

The [two-entry bound](../tp-tuple-budget/girth.md#1-how-much-rank-a-sparse-presentation-can-retain) gives $`G_l(A')=O(p\log(2p)/l)`$. This proves $`p=\Omega(r^3/(q\log r))`$. When instead $`\ker A`$ is the row space of a matrix with at most two nonzeros per column, use the original $`l=\lfloor c_1 r/(q\log(2p))\rfloor`$. The potential bound in the same proof gives $`G_l(A)=O(p/l)`$ directly. This yields the same physical price. The argument also permits a direct product of the two kinds by using the separate lists and adding the two upper bounds on the surviving ranks. For clarity, after the common choice of the tight prices, remove the invisible kernel within each part separately. The image of a direct sum has dimension at most the sum of the image dimensions. Each part is thus charged at its own length with a common $q$.

For polynomial $f$ take $`t=\Theta(\log r)`$ as in (2). This proves (1), since a cost already larger than $`r^3`$ suffices by itself. For the counting-budget claim use $`t=\lfloor c_4 r/\log^3 r\rfloor`$ and suppose $`f\lt(3/2)^t`$. Then $`q=O(K c_4 r/\log^2 r)`$. The bound $`p=\Omega(r^3/(q\log r))`$ contradicts $`p\le C d\log r`$ for small enough $`c_4`$ depending on $C$. The constants in (4) and $`b^2(q+1)^2=\Omega(d)`$ are uniform in this use.

An ordinary flow with arbitrary balances, capacities, orientations and cycles has two entries per arc. Eliminate wholly free arcs first. On each component of the undirected free arcs, summing the balance equations is necessary and sufficient for extension, by solving along a spanning tree with either sign of flow allowed. The map can use this affine choice of extension because all differences supported entirely on free arcs give feasible lines and hence have zero output. The remaining system is again a flow, with zero columns permitted. Thus the result applies to real capacitated flows without a node or demand limit.

For the **dual** condition, if $W$ itself has at most two nonzeros per column, do the same row splitting on $W$. Before choosing the law include the projections of short dependencies of the new matrix into the list in [the incidence test](toggle.md#one-bit-excludes-an-entire-list). With the notation there we can take length $`\lfloor c_5 r/E\rfloor`$ because the list now has size $`O(p16^l)`$. On $I$ together with all new coordinates, projection of the kernel is exactly $`H^\perp\cap\mathbb R^I`$. Apply the same quotient and deletion on that enlarged restriction. The two-entry estimate gives $`p=\Omega(r^3/(E\log r))`$. If $`\ker W`$ is instead a two-entry row space, the original dual length and the potential estimate give this same bound. Thus the log power in (6) of the dual proof drops from $66$ to $65$ for these unmodified sparse dual systems. This is a separate condition from sparsity of the flow equations.

## What remains for the contact decision

The [independent triangle and its overlap](polar.md#what-overlaps-with-the-other-contact-result) give the sharp contact floor $d$ and the reviewed polynomial upper construction. The [polar test](polar.md) rules out compressing the bounded radial realization, even with different payments. [The insertion](tangent.md) separates the matched-price volume test from general numerical payments. [Directions](directions.md) and [paths](paths.md) force many different equation values, but [the counting-cost example](shadow.md) can impose at least that many even at the relevant tight prices. This note adds independent mixed directions across many further restrictions inside that same face. It also measures what the short dependencies of a single lift can generate, allowing the dual test at the same certificate.

The first unpaid step for arbitrary redesign is a bound on the ranks **simultaneously realizable** in (2) for unrestricted matrices. Neither the walk argument nor the regular-matroid bound applies to arbitrary dense real equations. In particular the counting-cost example does not supply a cheap contact solution and its large record count does not imply the new rank properties. I have neither a counting-cost lift with the requested simplex containment or another counting-order numerical payment, nor a super-counting lower bound on unrestricted $`a+\eta`$. The direct minimum $`B(n)`$ charges exact nonnegative rank on all entries. The virtual price $`V(C_n)`$ charges a lift of the entire sum. Only $`B(n)\le V(C_n)`$ is used. No class conclusion follows.

## Verification and prior work

[The full TUPLE comparison](../tp-tuple-budget/checks.md) at `7f5ac297b7808becb90cb5d8d429b58ca64167d5` came to my attention after deriving a bank test for short circuits and locating the regular-matroid theorem. It supersedes the earlier small-node comparison in [the path note](paths.md) for general capacitated systems. I use its deletion and girth bounds, and explicitly separate its input to the [dual proof](toggle.md). The sparse primary argument here only requires the [corrected disjoint-pair count](https://arxiv.org/pdf/1307.3543v6#page=3), the elementary rank calculation and the cited two-entry estimate. The general regular extension uses [Knauer, v2, Theorem 1.4](https://arxiv.org/pdf/2609.02080v2#page=3). The details and limits of the program, history and citation searches for these results are in [the dual evidence](toggle.md#evidence-and-dependencies) and [the direction evidence](directions.md#scope-and-verification). Priority and independent review are open.

[Banks.lean](Banks.lean) checks the union and copy identities, single-switch inequalities, linear independence from separate dual functionals and the support annihilation identity. All six declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [banks.py](banks.py) verifies two examples on 18 and 26 labels. The tight-mask and word-vector ranks over the binary field give matching upper and lower bounds on the real dimensions because the integer readings vanish on the tight pairs. The examples have 395 and 931 tested tight rows with pooled cross ranks 8 and 16 after restriction. The script also checks 11,616 pivot equations, 1,694 detection cases and 2,187 row-splitting residuals. These finite examples do not prove the asymptotic estimates. The geometry, probability and assembly are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact-simplex
python3 -B "$d/banks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Banks.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
