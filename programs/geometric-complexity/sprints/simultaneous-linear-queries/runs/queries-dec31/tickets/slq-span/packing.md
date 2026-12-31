# Independent endpoints of pairs selected together

**SPAN · necessary conditions at both remaining thresholds.** These apply to any successful dictionary with the stated mean cost, including dependent readings and arbitrary choices of decoder. The obstruction involves the directions of the actual readings, even on a single list. The [partial dimension estimate](partial.md) supplies almost the whole output dimension to this test.

## Global test for the smaller threshold

Use the uniform full grid. Omit zero readings, put $`J_a`$ equal to the common list, let $`s=\mathbb E|J_a|`$, $`p_i=\Pr[i\in J_a]`$, $`p_{ij}=\Pr[i,j\in J_a]`$ and $`H=\sum_i p_i\log(2e/p_i)`$. Write

```math
 d=u(u-1),\qquad\space
 \varepsilon=u^{-1/2}+(s/d)^{1/3}+\sqrt{H/d}+s\sqrt{\beta/(du)}
```

as in (20). Join distinct labels if $`p_{ij}\gt\beta p_i p_j`$, with $`\beta\ge0`$. Take any collection of edges with all their endpoint matrices jointly independent and all labels distinct, maximal under inclusion. If it has $m$ edges, then

```math
                  2m\ge (1-36\varepsilon)u^2.                   \qquad (25)
```

Indeed take $B$ equal to the span of those endpoints. Modulo $B$ every remaining edge has a zero end or two parallel ends. Otherwise it could have been added. On each list drop zeros and keep just one representative of each remaining line modulo $B$. The resulting sublist satisfies (19) and still answers every direction given $B$. Now apply (20) with $`k_a=u`$. In particular every vertex cover has rank at least $`(1-36\varepsilon)u^2`$ by simply removing the cover and taking its span for $B$.

Under the cubic cap $`H\le s\log(2e u^3/s)`$. Thus for $`s=o(u^{3/2})`$ the endpoint rank must be $`(1-o(1))u^2`$ even for any growing $`\beta=o(u^3/s^2)`$. This statement is about actual independence across the whole dictionary. Counting the number of active labels, or checking their rank on each query separately, would miss it.

## Trading lost rank for overlap on each list

Fix a space $B$ of matrices before the query. Take $`0\lt\varepsilon\lt1`$ and $`\xi=\varepsilon`$ in the proof of (20). Use any common map $T$ killing $B$ and the equal-row space, of rank at least $`d-\dim B-\xi d`$ and satisfying (21). Such a map exists. Write $`X_i=T D_i`$, let $`h_{ij}=\mathrm{tr}(P_iP_j)`$ be the squared cosine for these two images, with value zero at a zero image. For $`I\subseteq J_a`$ put

```math
 k_a^T(I)=\dim\{z:T(az^\top)\in\mathrm{span}\{X_i:i\in I\}\},\qquad\space
 Q(I)=\sum_{\substack{i,j\in I,\ i\ne j\\ p_{ij}\gt\beta p_i p_j}} h_{ij}.
```

The sum counts ordered pairs. Then

```math
 \rho_a=\max_{I\subseteq J_a}\big(k_a^T(I)-Q(I)\big),\qquad\space
 0\le\rho_a\le u,\qquad\space
 \frac{\mathbb E\rho_a}{u}\le\frac{\dim B}{u^2}+36\varepsilon .    \qquad (26)
```

To see this, choose a maximizing sublist for each query. The proof of (24) uses recovery only to obtain $`AP=A`$ in the compressed trace test. Membership **after** applying $T$ suffices for that equality. The only use of (19) is in bounding $`\mathbb E o`$ in (23). Low-ratio pairs still contribute at most $`\beta c s`$ since the chosen sublist lies within the original list. The other pairs contribute exactly $`\mathbb E Q(I)`$. The coefficient of $o$ in the pointwise [trace bound](Partial.lean) is one. Thus adding $`\mathbb E Q(I)/u`$ on the right of (24) suffices for $`k_a^T(I)`$ on the left. Subtract and optimize as there. The empty list gives the lower bound zero.

In particular, when $`\dim B=o(u^2)`$ and $`\varepsilon=o(1)`$, all but a vanishing fraction of queries have **every** sublist paying at least its recovered rank minus $`o(u)`$ in these overlaps. This follows by Markov applied once to the maximum. With $`\beta=0`$ this works for any $`s=o(u^2/\log u)`$. The larger threshold permits all co-selected pairs in the sum. At $`s=o(u^{3/2})`$ the growing ratio threshold from (25) works too.

## Local tests that include the decoder

Fix any exact coefficient vectors $`v_i(a)`$ satisfying

```math
           az^\top=\sum_{i\in J_a} D_i\langle v_i(a),z\rangle\space
           \quad\text{for every } z .
```

On each list retain just edges of the global graph satisfying

```math
             \lambda u/\max(1,|J_a|)^2 \lt h_{ij}\lt 1              \qquad (27)
```

for any $`\lambda\ge0`$. Orient edges as desired in making the following two selections, always using disjoint endpoints. Maximality tests both orientations.

* Require the **first** endpoints' images $`X_i`$ jointly independent and the **second** endpoints' coefficient vectors $`v_j(a)`$ jointly independent. Every maximal selection of $m$ pairs satisfies $`2m\ge(1-\lambda)u-\rho_a`$.
* Require **both** endpoints' images jointly independent, retaining independence of the second endpoints' coefficients. Every maximal selection satisfies $`3m\ge(1-\lambda)u-\rho_a`$.

For the first choice let $C$ span the selected first images. For the second choice let it span all selected images. In both cases let $F$ span the selected second coefficients. Discard labels with $`X_i\in C`$ or $`v_i(a)\in F`$. All selected labels have been discarded. Among the rest, keep a single representative for each line modulo $C$. No edge satisfying (27) remains, since its ends could be appended in either orientation. No two surviving images are parallel even before quotienting. The resulting $I$ has $`Q(I)\le\lambda u`$.

For $`z\in F^\perp`$, the decoding identity puts $`T(az^\top)`$ in $`C+\mathrm{span}\{X_i:i\in I\}`$. Projecting this map modulo the latter span has rank at most $`\dim C`$ on that domain. Hence $`k_a^T(I)\ge u-\dim F-\dim C`$. Substitution in (26) proves the two bounds. The same $`\rho_a`$ works for every decoder, including decoders chosen after the balancing map.

Take $`\lambda=o(1)`$ positive and the small-space regime above. For almost every query there are at least $`(1/2-o(1))u`$ pairs in the first test and $`(1/3-o(1))u`$ in the second. Alternatively a fixed positive $`\lambda\lt 1`$ enforces a fixed fraction of the displayed angular scale. These implications strengthen the [matching comparison in RIGIDITY](https://github.com/amcnamara/research-complexity/blob/bc6bd222944c6dd6aea8e0ddb52e36ccf52a8717/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-rigidity/rank.md) in the vanishing-cost regime by retaining both sets of directions. The distribution, frequency cutoff and asymptotic hypotheses here are as specified above.

## Test against the obstruction

The forced colors in [the enlarged example](relative.md) give overlap at least $`12n`$ under the hypotheses of (17). Yet the prescribed special decoder recovers only $`o(u)`$ special columns. Its coefficient vectors are confined to that many directions, so pairs internal to that decoder cannot by themselves supply the local selections. For a direct test take $B$ to be the entire special column space, of dimension $`O(n)=o(u^2)`$. Drop all special readings **before** forming $T$ and the probabilities. The ordinary lists alone decode modulo $B$, which suffices throughout the local tests since $T$ kills $B$. Thus even the ordinary part has to pass them if the input scheme beats the indicated threshold. The known subquadratic upper estimate does not give either little-oh hypothesis here.

The missing step is a way to defeat these selections for at least one common quotient or one redesign of a putative faster scheme. No such fact follows merely from the existence of the selections.

[Packing.lean](Packing.lean) verifies the residual rank bound given the restricted domain, surviving span and exceptional space. Its axiom report lists only `propext`, `Classical.choice` and `Quot.sound`. The remaining arguments use the formal scope of (20) and hand proofs of the optimization and greedy selection steps. Reproduce from the checkout root.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Packing.lean")
node graph/github_math.cjs "$d/packing.md"
```
