# How many discrete choices can replace the missing readings?

[Continuous case](width.md) · [Dictionary](faces.md) · [Exact tests](discrete.py)

For $r$ missing port products, let $`b\le r`$ arbitrary additional real readings be fixed before the objective. The old readings and these $b$ readings can be repriced without restriction. Also allow an arbitrary real function of the label selected from a fixed list by a message. For a family of probes with coefficients in $`\{-1,0,1\}`$, the minimum number of messages to preserve **exactly the maximizing labels** is

```math
3^{r-b}.
```

For equality of the individual scores with every product coefficient in the integer interval $`[-A,A]`$ for a nonnegative integer $A$, the minimum is $`(2A+1)^{r-b}`$. Both minima optimize over the choice of the $b$ readings. Neither uses continuity. A fixed-length binary message must pay the ceiling of the base-two logarithm. The list may be defined implicitly with arbitrary sharing. Storage and running time remain unpriced.

## Four labels per product

Take all the old readings of the two-port display and $r$ of the missing third products. More generally designate any $r$ cross products in the full mixed face with **at least one undesignated alternative exit in each matching row**. Repeated bits and repeated matching rows are allowed here. All other products, even between bit rows, may stay visible. This tests up to $`(m-1)|J|`$ products together. Write $`w_i=x_i y_i`$ where $i$ indexes the designated pairs, so the same bit may have several names.

Choose the alternative exit once for each row. For pair $i$ take four configurations with no internal pairs. Vary its bit from zero to one, keeping all other bits zero. Vary its row between the alternative and its own exit. Other rows take their alternatives. Index the four by $`(x_i,y_i)`$. On these four labels all other designated flags vanish. Define the following linear function of a score table $H$,

```math
\Delta_i H=H_{00}-H_{10}-H_{01}+H_{11}.
```

Every old coordinate has zero difference. Indeed the only changing matching row contains one choice, so each within-row entry is affine in $`y_i`$. Entries internal to bit rows depend on the bits only, and the product on the alternative exit uses another, fixed bit. Other rows' flags are fixed. Only the missing product itself has difference one. Its normalized XOR has difference $`-2`$. This is an identity on the original host labels, independent of any lift.

For a ternary word $`t\in\{-1,0,1\}^r`$ take the score

```math
H_t=\sum_i\big(t_i w_i-\mathbf 1_{\{t_i=1\}}y_i\big).
```

Every summand is nonpositive and all-alternative configurations attain zero. On square $i$, for $`t_i=-1`$ only corner $11$ loses. For $`t_i=1`$ only corner $01$ loses. For zero all four tie. Thus **any** simulated score with exactly the same maximizing labels has $`\mathop{\mathrm{sign}}\nolimits(\Delta_i G_t)=t_i`$ for all $i$. There is no assumption on the size of its strict gaps. With a fixed list of distinct pairs, the dense probe is printable in $`O(n^2)`$ coefficient slots, also when other exits of the same row are designated.

## Eliminating arbitrary real prices

Let $v$ be the old readings, $f$ the $b$ fixed additional readings and allow

```math
G_t(\omega)=\ell_t(v(\omega),f(\omega))+g_{q(t)}(\omega).
```

Here $`\ell_t`$ is affine and all its coefficients and the message $`q(t)`$ can depend arbitrarily on $t$. The function of a label once the message is known may do arbitrary work, including selecting completions. No other objective information can reach this function. Write $D$ for the matrix with columns $`\Delta f_l`$, where $`\Delta`$ lists all $r$ differences. Define $`p=\mathop{\mathrm{rank}}\nolimits D\le b`$.

Choose $p$ pivot rows $U$ so restriction to $U$ is injective on the column space. Restrict the tests to words zero on $U$. For a fixed message $`\Delta G_t`$ lies in a fixed translate of the column space. Its pivot entries must vanish because of the four-way ties. This determines the **entire vector** uniquely, so the same message cannot serve two of the $`3^{r-p}`$ words. Conversely keep $b$ actual products as the fixed readings. Supply the remaining $`r-b`$ trits, using the label function for their product terms. All exit terms stay in the free old price. This gives the exact claim for these probes. A table indexed by a trit word need not be stored explicitly.

For integer **scores** use $`H_a=\sum_i a_i w_i`$ with $`a_i\in[-A,A]\cap\mathbb Z`$, allowing any additional old linear terms. Then $`\Delta G_a=a`$ is required for exact representation, even up to a constant. The same pivot argument gives $`(2A+1)^{r-p}`$ messages. Sending the remaining coefficients suffices. This version works even when **every** cross product is missing. In the square for pair $i$ choose any other bit as the alternative for every row. Only $`x_i`$ can be nonzero, and its designated row alone can choose it. Other flags may be one, but the other products vanish. The same squares give a $`2^{r-p}`$ message lower bound for ties alone on all subsets with coefficients in $`\{-1,0\}`$. This last argument does not require a spare column and does not assert the full ternary test without one.

## Two real prices and selectable completions

A discontinuous real code could store any finite message in one scalar. To price a more specific alternative, let the residual be

```math
g_\omega(\theta)=
\max_{a\in A_\omega}\theta\cdot a-
\max_{b'\in B_\omega}\theta\cdot b',
\qquad \theta\in\mathbb R^2 .
```

Each of the two fixed nonempty planar lists has at most $L$ entries per label. The choice of $`\theta`$ is completely unrestricted. The same two prices apply to all labels and both lists. They need not have a common choice of maximizing entry. Shared or repeated entries are allowed. Write $`s=r-p`$. Then

```math
3^s\le 1+8rL(4s+2).
```

Indeed subtract from a difference vector the unique column-space vector agreeing with it on $U$, and restrict to the other rows. This fixed linear operation kills every change in the prices of $f$. For tests zero on $U$ it leaves all required nonpivot entries unchanged.

By positive homogeneity it suffices to consider the unit circle and the origin. For each of at most $4r$ labels in the squares, each planar support changes linear formula only at the outward edge normals of its polygon, at most $L$ directions. A segment has two such directions and a point needs none. Split the circle there, adding one cut if empty. There are at most $8rL$ cuts for $`r\ge1`$. In each open arc all $s$ residual differences after the linear operation are homogeneous linear forms. Forms vanishing identically introduce no changes. At most $2s$ points can be zeros of the rest, so including the zeros themselves there are at most $`4s+1`$ sign patterns on the arc. Count the cut points separately and add one for the origin. Every one of the $`3^s`$ ternary patterns must occur. This counts the residual patterns after eliminating pivot prices even if the original rule changes discontinuously.

The exponential rate is attained up to polynomial factors for $`p=b`$. Use the $b$ actual readings and index the other trit words by $`j=0,\ldots,3^s-1`$. On each label let $`u_j`$ be the sum of the remaining $s$ probe terms, in $`[-s,0]`$. Set $`K=s+1`$. Take $`A_\omega`$ to consist of $`(j,u_j-Kj^2)`$ and $`B_\omega=\{(0,0)\}`$. At price $`(2Ki,1)`$ subtract the common constant $`Ki^2`$. The entry indexed by $j$ now scores

```math
u_j-K(i-j)^2.
```

Thus $i$ wins strictly, giving the exact label score with the other terms in the free affine part. This is a counterexample to dropping continuity without charging the menu. It uses $`3^s`$ alternatives per label, $`O(s+\log(s+2))`$ bits per number and explicit evaluation of $s$ terms per entry. It neither computes a maximizing configuration nor describes a cheap polytope. A single measurement can be reused across many entries. A short description of a convex set can have exponentially many vertices, so $L$ cannot be substituted for its inequality count.

## Adverse controls and scope

The [perfect matching blocks](width.md#controls-on-the-inference) give the same independent squares and losing-corner probes with $`x,y,w`$ just diagonal edge indicators. The bounds do not use the transition from two to three. They also hold when adding any objective-dependent common scalar, including the best score of a common added segment or polytope per label. A common support added to both residual support functions cancels before counting their pieces. Product and XOR readings are linearly interchangeable by [the signed score maps](faces.md#objectives-and-ties). A basis change of the old list, or of the whole fixed affine part, keeps its space of differences. Making a previously missing product free would change the question.

The label requirement is essential. Every ternary probe has support value zero. An arbitrary representation asked for just that value has no reason to encode even one trit. For a family where auxiliary choices can read the entire original objective, the effective number of messages could already exceed this bound.

Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host
python3 -B "$d/discrete.py"
```

The [finite replay](discrete.py) compares differences on every retained original and normalized XOR coordinate at order 22 for four third products, 54 products with a spare exit and all 72 products under the binary convention. It also tests a non-coordinate pair of pivot columns and replays all 81 words on 256 local labels in the two-price table. The general message and polygon counts are mathematical proofs.
