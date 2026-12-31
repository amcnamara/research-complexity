# Every bounded projection of the tested winning faces can be exact

**Supervisor adverse test · faces.** Fix $`p\ge0`$ and take $`d\ge p+4`$. At all singleton-hit prices of [the preceding counterexample](block-contacts.md) one pair of total width $`O(2^p d^{p+2}+d^3)`$ can have the following properties simultaneously.

* It contains the whole required sum and has the correct support difference. In each tested face it contains every required translation.
* On **every** set of at most $`p+2`$ labels, keeping height, singles and their internal pairs, the projected winning faces agree in **both** directions.
* The negative, positive and target winning faces have exactly the same direction space at each test. The negative faces can be pairwise disjoint. Even at the prescribed contact prices all required crossing labels occur, with one fixed dual per price and the earlier small variation on disjoint probes.

Nevertheless, at a singleton price, a projection on $`p+3`$ labels already fails, by an explicit positive gap. This is a polynomial budget for each **fixed** $p$. The example is a test of an inference on projected bodies. Neither (1) nor the full tagged sum is satisfied by virtue of these observations.

## Why test dimensions here?

The genuine list projection gives $`H=K+J`$ with $`K=\mathrm{conv}(\{0\}\cup\{b_X:X\subseteq[d]\})`$ and $`b_X=(1,c_d(X))`$ using singles and pairs. It follows from [eligible perturbations](../tickets/uw-cones-boundary/boundary.md#3-which-costs-survive), with no extra condition at the original limiting price. At $`z_A`$ the target winners are the apex and the words hitting nonempty $A$ exactly once. On that face maximize height. Project the resulting top onto the labels outside $A$. The target projects to $`C_{d-|A|}`$ and the positive face to its sum with the corresponding projection of the top of $`J^{z_A}`$. Exposing twice and projecting cost only equations. A unique negative winner here therefore forces at least $`(3/2)^{d-|A|}`$ positive inequalities by [Kaibel and Weltge](https://arxiv.org/pdf/1307.3543v6#page=3). More generally [GEOMETRY (1)](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/faces.md) already forces almost full dimension on that projected addition for polynomial positive width and linearly many remaining bits. See also the sharper conditional [EXTRACT comparison](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/existence.md). No new dimension lower bound is claimed here.

## Strengthen the restricted test

Use the bounded positive lift of [block contacts, (C)–(D)](block-contacts.md#the-lift-and-the-shared-coordinates), with variables $`h,x,y,u,s`$ as there. Write $`H_0`$ for its output and $Z$ for its moving box. The output is $`(h,x,y)+Z(u)`$. At every tested price $`z_A`$ all maximizing preimages have $`u=A`$. First add a guard on the same variables, then strengthen the lift by conditioning on small sets of labels.

For the guard form a scalar $E$ by the expression
```math
 E=h-\sum_i u_i x_i+2\sum_{i\lt j}u_i u_j y_{ij}.
```
Use auxiliary variables for the displayed products. For the product of a selector $`u_i`$ with any variable $v$ in the unit interval use the bounds $`\max(0,u_i+v-1)\le w\le\min(u_i,v)`$. Apply twice for two selectors. These variables are exact whenever $u$ is binary, even at fractional $x,y$. Add
```math
 \left|\sum_i u_i x_i-h\right|\le E,\qquad
 \left|\sum_i u_i y_{ij}-x_j\right|\le E\quad(j\in[d]),\qquad y_{jj}=x_j .
```
This costs $`O(d^2)`$ rows including all product bounds. All word witnesses over binary corners satisfy these bounds since $`E=(1-t)^2`$ for the integer count $`t=u\cdot X`$ and $`|1-t|\le(1-t)^2`$. All bottom witnesses have $E=0$.

For each $`P\subseteq[d]`$ of size at most $p$ impose membership in the convex hull of its restrictions to $`h=1`$ with the singles of $P$ fixed in each binary pattern, together with the bottom $`h=0`$. Use separate combination variables but identify the averages of **all original lift variables** with the same point. Each convex hull costs at most $`(2^p+1)O(d^2)`$ inequalities by homogenizing the inequalities and equations per piece with a nonnegative weight. Require the weights to sum to one. A zero-weight copy contributes zero by boundedness. This is the standard [Balas comparison](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/rank.md). Keep the original inequalities, so their old duals with zeros appended still work. Call the strengthened image $`H_p'`$. All word and apex witnesses over binary corners used before survive in every hull, so $`K+Z\subseteq H_p'`$ and all tested supports are unchanged.

Put $`F_A=K^{z_A}`$, and let $`\pi_T`$ retain height, singles on $T$ and their internal pairs. Then
```math
 \pi_T (H_p')^{z_A}=\pi_T(F_A+Z(A))\qquad (|T|\le p+2).                \qquad (E)
```

Take $`P\subseteq T`$ fixing all but at most two labels. At a winning point every positive-weight piece in this decomposition wins. The bottom is immediate. On a top piece the residual coordinates satisfy
```math
 1-\sum_{i\in A}x_i+2\sum_{i\lt j\in A}y_{ij}=0 .                    \qquad (F)
```

Since $`u=A`$, (F) makes $E=0$. Thus $`\sum_{i\in A} x_i=1`$, all pairs within $A$ are zero, and $`\sum_{i\in A} y_{ij}=x_j`$ for every $j$. In particular a fixed one in $A$ forbids every other hit. For the at most two unfixed labels use the four probabilities $`y_{ij},x_i-y_{ij},x_j-y_{ij},1-x_i-x_j+y_{ij}`$ or the obvious one-label marginal. They are nonnegative by the box bounds. All pairs involving a fixed label are already forced. Each assignment of positive mass hits $`T\cap A`$ at most once, and hits exactly once if $`A\subseteq T`$ by the expectation. In every other case a missing hit can be filled outside $T$. This proves (E) by mixing, with the reverse containment given by the original words.

## What can be shared across all prices

The direction space of $`(H_p')^{z_A}`$ equals $`\mathrm{span}(F_A)`$. To see this, subtract the constant $`Z(A)`$. For an arbitrary top winner use the equations following (F). Write $`B=[d]\setminus A`$. The vectors $`b_{\{i\}}`$ for $`i\in A`$ supply the selector singles and height with coefficients $`x_i`$. For every $`j\in B`$ add $`b_{\{i,j\}}-b_{\{i\}}`$ with coefficients $`y_{ij}`$ summed over $`i\in A`$. This supplies both the cross pairs and the outside singles. Each outside pair axis is a four-term difference obtained by varying its two labels at any fixed selector. These differences use hit words of weight at most three. The bottom adds only zero. All generating words are present, proving equality.

Now add the same zonotope $`D=\sum_{1\le|X|\le3}[0,b_X]`$ to both $`H_p'`$ and $Z$. This costs $`O(d^3)`$ rows for both copies together. At $`z_A`$ all generators have nonpositive price and precisely the small hit words tie. Thus $`D^{z_A}`$ spans exactly $`\mathrm{span}(F_A)`$. Adding this face preserves (E), and makes **both** direction spaces equal to the target one. Distinct negative faces are disjoint since in any decomposition a winning point requires the distinct unique $Z$ winner. These conclusions also hold with any positive scaling of the common summand.

Each [previous hit edge](block-contacts.md#which-edges-and-payments-survive) remains a subsegment of an edge after translation. Choose an exposing price for just that edge inside the old face, so close to $`z_A`$ that all winning summand vertices still win at $`z_A`$. Avoid ties among generators nonparallel to the edge by genericity in its perpendicular hyperplane. The exposed sum is the old edge plus a vertex and possibly a parallel segment. Perturb the price slightly toward negative height to expose its lower endpoint. The price can be chosen inside $N$ after this perturbation because strict exposure of the original edge forces every other base label to lose by comparison on the original translates. To check the last assertion, at the exposing price the translated apex and chosen base word tie, while all other translates by that same corner lose. The upper endpoint loses to the lower throughout the interior of $N$. Taking the old subsegment with a constant added endpoint preserves its lifted payment differences. Keep the old dual with zeros on the extra restrictions and append the product certificate for the common summand. This retains the $`O(d/\log d)`$ variation bound, using one pair of witnesses per hit across probes.

## Where the next label fails

Let $`A=\{1\}`$, $`m=p+2`$ and let $B$ be $`m+1`$ labels outside $A$. At height one put $`u=e_1`$, $`x_1=1`$, $`x_i=1/m`$ for $`i\in B`$ and zero on other singles. Set $`y_{1i}=x_i`$ for $`i\ne1`$ and all remaining pairs to zero. The product variables are exact and $E=0$. The fixed pivot $`e_1`$ makes the [old slot witnesses](block-contacts.md#a-missing-face-on-four-labels) affine in these singles and pairs, and valid by the same identity for any box-feasible choice with this selector fixed. In particular the pair contribution at a test with selector bit $e$, other selected mass $t$ and selected outside pair sum $P$ is $`et+2P`$, with oriented debit $`(1-e)t`$.

For each conditioning set $P'$ let $`s=|B\cap P'|`$. Give mass $`1/m`$ to each of the $s$ words with that one outside label and the selector. In the remaining mass $`(m-s)/m`$ keep just the selector fixed at one and put single value $`1/(m-s)`$ on each remaining label of $B$, outside pairs still zero. This obeys the box bounds since $`m-s\ge2`$. These pieces have the required fixed patterns and average to the very same lifted point, including all product and slot variables. Thus it wins at $`z_A`$ after all restrictions.

In the height and $B$ projection the valid target inequality
```math
             \sum_{i\in B}x_i-\sum_{i\lt j\in B} y_{ij}\le h
```
fails by $`1/m`$ after subtracting the unique $Z$ winner. Indeed $`1-t+\binom t2\ge0`$ at every integral cardinality $t$. Adding $`D^{z_A}`$ to both projected faces preserves at least this support gap in the displayed direction because support functions add. This proves failure at $`p+3`$ even after aligning all direction spaces.

**Scope and checks.** Compared at `c7bb97921230be8ec868702663fd1f6531e743e6`. The clique inequality is classical, see [the published Padberg comparison](../../../../parity-of-optimization/runs/parity-dec31/tickets/po-lattice-flags/flags.md). The proof above checks the needed version directly. [Earlier mask evidence](../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-mask-test/result.md) tests local marginal records on a different tree. Here every tested face projection through the stated size is exact on a single pair, and the unrestricted costs stay open. Priority and independent verification open. [Replay](local_contacts.py) checks 638 conditioning sets, 246,482 residual slot identities, 494 two-bit laws, 119 span ranks and 5,456 binary corners. [Lean](LocalContacts.lean) checks five local steps on hit mass, atoms, residual capacity and the separating inequality. The convex hull, exposed edges and width count are hand arguments.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/local_contacts.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/LocalContacts.lean"
)
```
