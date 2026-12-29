# How much can one hide while preserving all tied labels?

**Sharp bound for the common host.** Expose $r$ additional port products, including the case of one third port per bit. Keep the old scores free. Suppose a representation can use $b$ arbitrary fixed scalar readings and send $c$ additional real numbers continuously from the objective into an arbitrary function of a configuration. It needs $`b+c\ge r`$ to return precisely all maximizing labels. With $`d=b+c\lt r`$, keeping every true winner forces a false tie wrong on at least $`r-d`$ new XOR tests at once. For new product coefficients in $`[-1,1]`$ the sharp worst-case uniform error in **scores on individual configurations** is $`(r-d)/4`$.

This is a restriction on preserving labels. A scalar support value has no such requirement. The same constants occur on a perfect matching control. Thus even a sharp result here cannot distinguish the third interaction by itself.

## Model and stronger statement

Use the [mixed configuration dictionary](faces.md). A label $`\omega`$ specifies the bits, row matching and exits. The vector $`v(\omega)`$ consists of **all** old retained readings. For the specified comparison take $`D_2`$ and restore $r$ of the deleted third ports. More generally, among all reciprocal products on the unprojected mixed face, designate $r$ cross products in distinct matching rows. The bit indices may repeat. All remaining coordinates may be old, including every auxiliary prefix product. Assume at least two bit rows. For target $i$ denote its bit and own-exit flag by $`x_i,y_i`$, its product by $`w_i`$ and its signed XOR reading by

```math
\sigma_i=1-2(x_i\oplus y_i)=1-2x_i-2y_i+4w_i .
```

An affine constant is always free. Fix positive budgets $`A_i`$. Consider every real probe $`F_a(\omega)=\sum_i a_i\sigma_i(\omega)`$ with $`|a_i|\le A_i`$. For each objective allow a simulated label score

```math
G_a(\omega)=\ell_a\big(v(\omega),f(\omega)\big)
                 + g_\omega\big(B(a)\big).
```

* The $b$ entries of $f$ are arbitrary real functions fixed before the score, with no efficiency or linearity requirement. The affine function $`\ell_a`$ can depend arbitrarily, even discontinuously, on the entire objective.
* $B$ maps the box continuously into $`\mathbb R^c`$. The functions $`g_\omega`$ are arbitrary and fixed. This permits label-dependent maximization over any set of completions, differences of supports and sharing across labels, provided that after the displayed affine part all objective dependence comes through $B$. The case $`c=0`$ even allows a fixed offset for each label.
* No randomness or approximation in the labels is assumed. Each label has one effective scalar score. The tie test asks for equality of the sets of maximizing labels, allowing many optimizing witnesses above a label. If every original cover must tie one can alternatively choose any one representative per assignment for the fixed readings. If only some cover per label need attain the score, its selection must fit the stated model.

Let $`T_d`$ be the sum of the $`r-d`$ smallest $`A_i`$ for $`0\le d\lt r`$, and zero for $`d\ge r`$. The two precise bounds are as follows.

1. The minimum over representations of $`\sup_{a,\omega}|G_a(\omega)-F_a(\omega)|`$ is $`T_d`$.
2. Suppose every maximizer of $`F_a`$ also maximizes $`G_a`$, for every probe. The smallest possible worst loss $`\max_\omega F_a(\omega)-F_a(\omega')`$ over probes and all simulated winners $`\omega'`$ is $`2T_d`$. For $`d\lt r`$ some probe has at least $`r-d`$ coefficients at full magnitude and admits a simulated winner wrong on **every** nonzero coefficient. In fact it admits all the opposite labels constructed below.

The loss in item 2 is for the pure probes. Item 1 continues to hold with arbitrary additional old linear scores. They can be reproduced exactly and may be set to zero in the lower bound.

## Equal averages on the actual row configurations

For each sign vector $`s\in\{-1,1\}^r`$ give a finite probability law $`P_s`$ on labels with $`\sigma=s`$. Its expectation of $v$ will be independent of $s$. Probabilities here describe convex combinations, with no sampling in the representation.

Use no row pairs. Give each undesignated row a fixed exit. At a designated row, take the own exit if $`y_i=1`$ and a fixed other exit otherwise. Set $`y_i=x_i`$ for sign $`+1`$, and $`y_i=1-x_i`$ for sign $`-1`$.

* For the specified $`D_2`$ to $`D_3`$ comparison take the two equally weighted assignments setting all bits to the same zero or the same one. All varying choices are in rows with no old displayed cross product. Each varying exit has mean one half. The [row table](faces.md#forward-dictionary-and-coordinate-selectors) therefore gives constant means on **every** old reading.
* To keep even the other cross products at every designated row, choose one special bit and a second bit. Set the special bit to a fair bit and all the others to a second independent fair bit. Use the special exit as alternative unless it is the own exit, in which case use the second. These are four equally weighted assignments. The alternative bit is independent of the designated flag. Its product with the alternative exit indicator has mean one quarter. All other cross products at that row except the target vanish. All bit-bit products have fixed means. All other old entries again follow from the row table.

All signs occur. Thus the largest and smallest true probe scores are $`\|a\|_1`$ and $`-\|a\|_1`$. The two- or four-label average matters because even nonlinear processing of the old prices cannot change the difference of two averages of an affine function of $v$.

## One antipodal argument for both resources

Let $`d\lt r`$. Use the $d$-skeleton of $`[-1,1]^r`$, consisting of points $t$ with at least $`r-d`$ coordinates of absolute value one. Use two different functions of the same point,

```math
u_i=\max(-1,\min(1,2t_i)),\qquad
a_i(t)=A_i(2t_i-u_i).
```

Every nonzero price has $`u_i`$ equal to its sign. Every saturated $`t_i`$ gives full price magnitude $`A_i`$. Using $`t_i`$ for both mean and price could put losing labels in the intended winning mixture at an interior coordinate.

Take a common uniform threshold in $`[0,1]`$ and choose $`s_i=+1`$ below $`(1+u_i)/2`$, and $`-1`$ otherwise. Mix the corresponding $`P_s`$ to form $`p_t`$. The weight of each sign is a nonnegative interval length given by minima and maxima of finitely many continuous endpoints, with empty intervals assigned zero. Thus the law varies continuously. It uses at most $`d+1`$ signs and at most $`4(d+1)`$ labels. Every positive-mass label wins for $`a(t)`$ and loses maximally for $`-a(t)`$. The corresponding facts hold in reverse for $`p_{-t}`$.

Form the map with $d$ real entries

```math
M(t)=\left(\mathbb E_{p_t} f,\ B(a(t))\right).
```

For $`d\ge1`$ apply [Oleszkiewicz, 1996, Lemma 2, p. 190](https://matwbn.icm.edu.pl/ksiazki/fm/fm151/fm15128.pdf#page=2) to $`M(t)-M(-t)`$. This established cube version of Borsuk–Ulam gives a zero for any continuous odd map from this skeleton to $`\mathbb R^d`$. For $`d=0`$ take any vertex. At the resulting point, write $`p=p_t`$, $`q=p_{-t}`$, $`a=a(t)`$ and $`V=\|a\|_1\ge T_d`$. The two laws agree on the means of $`v,f`$, and $`B(a)=B(-a)`$. Consequently

```math
\mathbb E_p G_a-\mathbb E_q G_a
=\mathbb E_p G_{-a}-\mathbb E_q G_{-a}.
```

The affine parts cancel separately. The remaining label function is the same for the two queries. There is no continuity assumption on the decoder and no requirement that the two affine parts agree.

With pointwise error at most $`\epsilon`$, the left side is at least $`2V-2\epsilon`$ and the right at most $`-2V+2\epsilon`$. Hence $`\epsilon\ge V`$. For the tie test the left side is nonnegative and the right nonpositive. Both vanish. A probability average can equal the maximum only if every positive-mass label attains it. In particular all labels of $q$ tie for $`G_a`$ even though each scores $`-V`$ on $`F_a`$. This proves both lower bounds.

For both upper bounds keep the $d$ largest budgets (or all $r$ if fewer). Use up to $b$ fixed signs and transmit up to $c$ remaining retained prices, decoding by the corresponding signed sum. Omit all other terms. This costs at most $`T_d`$ pointwise. Because every sign vector occurs, every true winner remains optimal and the worst extra loss is at most $`2T_d`$. The upper bound describes the label scores only.

## Exact units, discrete directions and cost

For product coefficients bounded by $`C_i`$ take $`A_i=C_i/4`$ and permit old affine terms. In reverse, replace each omitted product by $`(x_i+y_i)/2-1/4`$. Its absolute error on every configuration is $`1/4`$. For normalized XOR coefficients bounded by $`C_i`$ use $`A_i=C_i/2`$ and replace each omitted XOR by $`1/2`$. These give the matching upper bounds in the two coefficient conventions. If singletons need to compensate across repeated bit indices, their weights can grow by the sum of the corresponding budgets. The probes with unit $`A_i`$ have product coefficients of magnitude at most four, old coefficients of magnitude at most $2r$ in reduced coordinates, plus an optional constant. For disjoint bit indices the old bound is two. The [transposed maps](faces.md#objectives-and-ties) price their host versions. Query and output lists remain polynomial in their stated bit lengths.

* With $`c=0`$ one may restrict to probes with coefficients in $`\{0,\pm A_i\}`$. Keep only the saturated coordinates of the collision with their full prices and signs. Both laws are still supported on opposite optima and the code is unchanged. Unit budgets therefore give small integer tests even against arbitrary real fixed observations.
* If $B$ is continuous piecewise affine on finitely many rational polyhedral pieces with rational formulas, with rational budgets, an integer tie test also works when the code is positively homogeneous along rays. In the proof the threshold probabilities are piecewise affine with rational breakpoints. If the fixed $f$ are rational, the simultaneous collision equations on a pair of pieces are rational linear equations with rational polyhedral restrictions, including the skeleton face. Choose a rational solution and scale the price vector by a common positive denominator. The same laws still win and lose, and the two codes still coincide. A vertex of the bounded feasible piece has polynomial bit length in the explicit linear data by clearing denominators and the determinant bound. For size accounting the data include the active code pieces and observations on the at most $`4(d+1)`$ labels per side. This is an existence statement. For arbitrary real continuous codes an isolated irrational collision alone would not prove the integer version.

## Controls on the inference

**Matching.** Use a face of the perfect matching endpoint with $r$ disjoint copies of $`K_{3,3}`$, deleting edge $`(1,2)`$ in each block. Enforce this by forbidding every unlisted edge. It uses $6r$ rows with optional forced disjoint padding pairs, so the prescribed mixed host also fits $`r\le\lfloor n/6\rfloor`$ blocks. The four permutations in one block have diagonal triples $`(0,0,0),(1,0,0),(0,1,0),(1,1,1)`$. Observe the first two indicators and then expose the third. They are exactly $`x,y,xy`$. Taking independent blocks supplies the same two-label averages and all the lower and upper bounds. This control projects away other matching indicators. Keeping all of them would already reveal the third diagonal. On the mixed family itself the argument works equally for revealing the second product after the first.

**Common addition.** Attaching a common polytope $Q$ to every label vector replaces it by its translate of $Q$. The best translated score changes by $`h_Q`$ of the common direction, independent of label. Such a scalar is already free. Equivalently $`P+Q=R`$ may be replaced by $`P+(Q+S)=R+S`$ at no change in support difference, even for an arbitrary added polytope $S$. A rational cheap $S$ uses one extra copy of its lift and an addition map per side. None of this says every presentation of $R$ honors the label model. An invertible affine change of the observed coordinates merely changes the affine pricing rule. The XOR conversion keeps the counted missing slots and changes their weight scale as above.

**Scope.** Equality of all support values permits forgetting the winning labels. Even the constant-in-label decoder $`G_a=\|a\|_1`$ gets the probe optimum right at zero cost in the counted parameters. A common pair need not expose a system with fewer than $r$ channels, or decompose into an old affine price and a residual using only those channels. The theorem does not charge arbitrary lifts, graph size, computation time, or a discontinuous real encoding.

## Replay and formal boundary

[The exact tests](test_width.py) compare all old coordinate means under both encodings for four new signs, including every other cross product and repeated bit targets. The test with two nonlinear readings has identical means $`(5/2,0)`$ over the opposite mixtures but product sum means one and zero. A second test uses one fixed reading and one continuous price at $`t=(1,-1,1/4,-3/4)`$. The ramp gives $`(1,-1,0,-1/2)`$. It also checks 1416 points of the two-skeleton, the common square addition, the four-block matching control and a discrete price table.

[Ties.lean](Ties.lean) verifies the finite-law affine cancellation, forced opposite ties, half-gap lower bound, common-code comparison for reversed queries, product replacement error and the sign and size conditions for the ramp. All eight printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The dictionary, construction and continuity of the mixtures, antipodal lemma, rational scaling, matching and resulting theorem are mathematical arguments outside Lean.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host
python3 -B "$d/test_width.py"
(
  cd lean
  export LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$`HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../`$d/Ties.lean"
)
```

The replay uses Lean `4.19.0` at `6caaee842e94` and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The antipodal principle and the use of continuous parameters for approximation are prior methods. The combination here uses two different maps of the same skeleton point to treat arbitrary fixed observations and continuous prices jointly while keeping entire opposite sets of labels optimal. Priority remains open.
