# Grouped contact payments under changes of presentation

**Supervisor candidate · faces.** How much affine variation can be hidden by grouping physical inequalities before measuring a contact? There is a difference between a partition fixed for all prices and one chosen at each measurement. With a fixed partition, a selected block of $s$ rows adds at most $s$ bits to a certificate naming the block. With changing partitions, the same block can name $s$ arbitrary rows. Both effects have corresponding upper estimates **on genuine pairs**. These are structural tests of one proposed inference. They assume no cheap initial pair.

## Measurements and claims

Use the setting of [exact variation](exact-variation.md) on one prescribed list for sufficiently large $n$. Take $`d=n-2\lfloor\log_2 n\rfloor-1`$. Write $`W_0`$ for either $`W(n)`$ or $`V(U_n)`$, imposing the corresponding requirement throughout. A pair of supplied cost $B$ has $b$ positive rows and $a$ negative rows, with $`B=a+b`$. Count physical inequalities, allowing arbitrary real coefficients, affine outputs, free equations and unbounded fibers. The first positive face projects to $`H=K+J`$, for the pyramid $`K=\mathrm{conv}(\{0\}\cup\{b_X\})`$, $`b_X=(1,c_d(X))`$, and projected negative face $J$. The [projection](../tickets/uw-cones/cones.md) uses eligible perturbations only.

Use nonempty row sets $A$ and the prices $`z_A`$ with height coefficient $-1$, singles one on $A$ and pairs $-2$ inside $A$, zero elsewhere. Thus $`-z_A\cdot b_X=(1-|A\cap X|)^2`$. Fix one optimal dual per price with support $`I_A`$. Here $`S_i^+`$ and $`S_i^-`$ denote the upper and lower endpoint slacks of row $i$. For each disjoint probe $`(A,X)`$ with nonempty $X$, use the [contact choices](contact-variation.md#what-survives-deletions). Delete fewer than $`T=2^{\lfloor d/8\rfloor}`$ sets $C$ with $`|C\cap X|=1`$. For each survivor take a crossing in $`H^{z_C}`$ in direction $`b_X`$, with any two lifts over a subsegment of rise $`\Delta\gt0`$. Allow fresh choices per probe. The vector

```math
 v_i=\lambda_i(A)(S_i^+-S_i^-)/\Delta
```

of weighted slack differences sums to one, is supported on $`I_A`$ and vanishes on $`I_C`$. Indeed both ends maximize at the contact price. The disjoint measurement need not expose them.

For positive integers $`s,h,L`$ allow up to $L$ classes of surviving contacts per probe. Within a class partition physical rows into blocks of size at most $s$. Sum within blocks and use either the resulting signed vectors or their coordinatewise positive parts. In each class require approximation in one affine space of dimension at most $`h-1`$. Each absolute coordinate error must be bounded by the corresponding entry of a shared nonnegative envelope for this class, of sum strictly less than $`1/2`$. An empty class passes. Count a probe as passing if such choices exist. Require at least $`3^d/10`$ passing probes.

Let $`M_{\rm loc}`$ be the minimum total cost with the partition allowed to depend on the probe and class. For $`M_{\rm fix}`$ require a single global partition. Optimize over pairs and presentations subject to the stated requirement on $`W_0`$. With $`c=\log_2(3/2)-1/8`$ both readings satisfy

```math
 \begin{aligned}
 shL\log_2(M_{\rm loc}+1)&\ge cd-\log_2 50,\\[0pt]
 hL\big(\log_2(M_{\rm fix}+1)+s\big)&\ge cd-\log_2 50.              \qquad (1)
 \end{aligned}
```

In the other direction, let $`w=\lceil d/(hL)\rceil`$, $`q=\max(0,w-s+1)`$, $`p=\lceil d/(shL)\rceil`$. Then

```math
 \begin{aligned}
 M_{\rm loc}&\le 2W_0+O(d^2+d2^p),\\[0pt]
 M_{\rm fix}&\le 2W_0+O(d^2+d 2^q).                              \qquad (2)
 \end{aligned}
```

These upper bounds need no deletions or errors. Even in the local case one partition per measurement works across all columns and classes. For arbitrary inputs replace $`2W_0`$ by $`B+a`$. The constants are uniform in all three parameters.

## Which rows must be identified?

Use the [prior Helly argument](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-095327-winner-variation.md#local-approximation-implies-a-small-certificate) separately in each nonempty class. Both readouts have coordinate sum at least one. The hull of approximants has sum at least $`1-\eta`$ for envelope sum $`\eta\lt1/2`$. Intersect this hull separately with each coordinate slab of absolute value at most the corresponding error bound. Their total intersection is empty. Finite Helly in dimension at most $`h-1`$ gives at most $h$ blocks with empty intersection. Every actual vector in this class is nonzero on a selected block, since a zero on all of them places its approximant in their intersection.

For each selected block $D$ retain $`D\cap I_A`$. The union $E$ over classes is a subset of $`I_A`$ of size at most $`shL`$. Every surviving contact has $`E\not\subseteq I_C`$. Otherwise its raw entries vanish on the selected blocks of its class, which both readouts preserve. The local case therefore allows at most $`(b+1)^{shL}`$ certificates by padding ordered indices with zero.

In the fixed case a certificate can instead name up to $`hL`$ blocks and the active subset within each. A block has at most $`2^s`$ subsets. Its identity is known from one index because the partition is fixed. Padding gives at most $`((b+1)2^s)^{hL}`$ certificates. This count would be unjustified if the partition varied freely. Recording only the block identity would also be unjustified since a contact could be zero on a different subset.

For each decoded $E$, consider all rows containing $E$ in their dual support. A passing probe with this certificate has fewer than $T$ singleton hits in this family. Sample these rows with probability $`1/(2T)`$ independently and keep columns avoiding every sampled hit. Each such disjoint probe is included with probability at least $`1/(4T)`$ by a union bound conditional on sampling its own row. The [Kaibel–Weltge rectangle estimate](https://arxiv.org/pdf/1307.3543v6#page=3) bounds the number of disjoint pairs in each realization by $`2^d`$. This is the [earlier thinning step](contact-variation.md#what-survives-deletions). With $G$ certificates the passing fraction is at most $`(1+4TG)(2/3)^d`$, including the empty row for free. Since $`1+4TG\le5TG`$, (1) follows.

## Paying for the two upper estimates

Use the [genuine-pair substitution](exact-variation.md#proof-on-the-true-sum). For the moving horizontal box $Z$ and auxiliary body $F$ of [block contacts (C)–(D)](block-contacts.md#the-lift-and-the-shared-coordinates), $`K+Z\subseteq F`$ with equal support at every measurement. Attach the redundant description $`F+J`$ to $`H+Z`$ by equating outputs on the projected face. Add the same section of $Z$ to both original bodies and use [the face allowance (4)](exact-variation.md#paying-in-the-original-coordinates) to leave all other outputs unchanged after that addition. This preserves both inclusions at every eligible price, and the full sum when given. Use the auxiliary dual, and on a unit subsegment of each contact edge hold the lift of the $J$ component fixed. All charged changes except the pivot contribution vanish. This is an existence statement for the selected lifts and duals.

For local partitions, take label blocks of length at most $p$ in the preceding substitution. At each $A$ exactly one pivot slot per label block has active pattern $`A\cap D`$. Group these active rows in batches of at most $s$, leaving the others single. Since $`\lceil d/p\rceil\le shL`$, the possible coordinate units lie on at most $`hL`$ grouped coordinates. Partition those coordinates into $L$ classes of at most $h$ each. The units in one class have affine dimension at most $`h-1`$. The preceding row count gives (2).

For a fixed partition divide the labels into at most $`hL`$ bundles of width at most $w$. In each bundle take a core $D$ of up to $q$ labels, using all labels if fewer, and a tail $E$ of at most $`s-1`$ labels. For every $`S\subseteq D`$ make one permanent group consisting of the lower bounds of the following nonnegative slots. Each entry lists its dual weight followed by its value at a top witness with pivot vector $u$.

```math
 \begin{aligned}
 &[A\cap D=S] &&\sum_{i\in D\setminus S}u_i,\\[0pt]
 &[A\cap D=S](1-A_j) &&u_j \qquad(j\in E).
 \end{aligned}
```

At the bottom all these entries are zero. Leave the corresponding upper bounds and all other rows single. At each $A$ exactly one pattern is selected in the bundle. The sum of products over its groups is exactly $`\sum_{i\in D\cup E}(1-A_i)u_i`$. This replaces only the second term of (D), with the same nonnegativity, upper bounds and endpoint witnesses. Thus the auxiliary body retains the containment and support needed above. The number of slots is at most $`2^q`$ times the sum of one plus the tail length over bundles, at most $`2d2^q`$. This gives (2) even for $`s\gt d`$.

On a disjoint probe the pivot is a single label outside $A$. Its group contributes one, and every other group contributes zero. For fixed $A$ there is just one possible paying group per bundle. Partitioning those units as before gives the global claim. The partition of physical rows is unchanged across every price, column, contact and class.

## Consequence and limits

Using $`M\ge W_0`$, the local estimate gives

```math
 \log_2(M_{\rm loc}+d)=\Theta\big(\log_2(W_0+d)+d/(shL)\big).
```

For fixed partitions, if $`s=o(d/(hL))`$, the second estimate instead gives $`\Theta(\log_2(W_0+d)+d/(hL))`$ for the log cost including $d$. For example, with $`h=L=1`$ and $`s=\lceil d/\log_2 d\rceil`$, the local overhead is polynomial, while a fixed partition requires exponential total cost. **This is a separation of requirements conditional on the starting cost being small.** If the unrestricted cost is already exponential the two minima can both be exponential. The bounds leave a constant-factor gap in the transition for $s$ comparable to $`d/(hL)`$. No unrestricted lower bound follows. The [one-price payment test](../tickets/uw-cones-boundary/payments.md) asks for a hull over all crossings of one direction on a supplied presentation. This test asks for low affine dimension across contacts after redesign and a common choice of price duals.

The pivot identity is prior [ud-entropy (13)](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md). The approximation argument and thinning are credited above. The fixed partition encoding and matching pattern groups are supervisor deductions. Priority and independent review open. The [exact replay](grouped_variation.py) covers 552,312 local contacts, 121,026 signed or clipped cases, 525,348 thinning checks, 25,326 subset encodings, 57,648 fixed group identities and 22,842 fixed partition probes. [Seven Lean declarations](GroupedVariation.lean) verify the union size, nonzero readout, coverage across classes, envelope and budget arithmetic, pattern selection and subset count, with standard axioms only. Geometry, the application of Helly, sampling, external bounds and asymptotics are hand arguments.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/grouped_variation.py"
python3 -B "$d/exact_variation.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/GroupedVariation.lean"
)
```
