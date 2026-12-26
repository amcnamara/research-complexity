# Which corrections can be reused again?

The [construction](proof.md) gives a quasipolynomial upper bound on arbitrary tournaments. Degree is already optimal. Two restrictions on **the form of the proof** explain the six-label cost and the leading asymptotic exponent. The coefficient lower bounds below have narrower hypotheses than the upper bound.

## Degree and sign controls

**Degree.** For $`n\ge3`$, even allowing arbitrary refinements of both kinds of violations and signed real coefficients, the maximum number of distinct edge literals in a surviving column must be at least $n$. Otherwise every star column is bare. Its coefficient is one by testing a transitive order with that winner. Fix a vertex $v$ and all comparisons off $v$. Take the alternating sum over the $`n-1`$ incident edge bits, with sign positive when all point out and flipped on each reversal. The constant has sum zero and the $v$ star has sum one. Every other star misses an incident bit and so has sum zero. Every triangle contains an edge off $v$, hence a triangle column within the proposed degree cap also misses an incident bit. This contradicts equality. The degree convention here charges the whole column, including its axiom.

**Normalization at optimal degree.** At degree at most $n$, every star term has at most one extra literal. Factor the star at $v$ out of the entire group. Its multiplier is affine in comparisons off $v$ and equals one on every transitive order there, by putting $v$ first. For any pair, two orders interchanging just that adjacent pair show that its affine coefficient is zero. Hence the multiplier is identically one. Replacing the group by the bare star preserves the function and signs in the nonnegative case and never increases mass, since the original group pays at least one at a transitive point. This works equally for signed coefficients. Thus all results below with fixed stars apply after this normalization at degree $n$. At degree $`n+1`$, affine rigidity no longer follows. On at least three remaining labels, the sum of the three local stars on a fixed triple is a nonnegative quadratic multiplier equal to one on transitive orders and zero on a cycle.

**Signs.** Now require all bare stars at coefficient one and no other star terms. If the triangle coefficients are nonnegative reals, each consistent positive triangle column must force an incoming edge at every vertex. Otherwise complete the unused edges to give the uncovered vertex a global win, where the stars already sum to one. Thus every positive triangle column has at least $n$ edges and mean at most $`2^{-n}`$ under independent fair comparisons. The required triangle sum has mean $`1-n2^{1-n}`$. It follows that the triangle mass is at least $`2^n-2n`$. Appendix C attains equality. This proves an exponential gap between nonnegative and signed costs with the same fixed stars. In particular the nonnegative optimum at degree $n$ is $`2^n-n`$ even allowing every refinement up to that degree. Higher-degree star refinements would require another argument.

## Two extreme assignments

Keep the full stars with coefficient one and write the rest as a signed sum of refined triangles for $F(V)$. Let $`\tau_m`$ be the infimum of the mass of any such triangle expansion on $m$ labels, in a fixed coefficient domain, real or integer. In particular $`\tau_2=0`$. The elementary bound $`\tau_m\ge 2\binom m3`$ follows by placing each oriented triangle ahead of a transitive remainder. Only that triangle occurs and $`F=1`$, so these tests require disjoint units of mass.

Fix a partition into $B,R$ of sizes $a,b$ at least two. For $i$ in $B$, put $B$ in transitive order with $i$ first and the rest in a fixed order. Keep the tournament on $R$ free. Subtract the second substitution from the first to define $`\Delta_i`$.

1. Every vertex in $R$ beats every vertex in $B$.
2. Only the comparisons of $i$ against $R$ change, so now $i$ beats all of $R$.

Then $`\Delta_i F(V)=F(R)`$. Under either substitution any directed triangle has to lie inside $R$. For a single triangle column $W$, delete all edges except those internal to $R$ to obtain $`W|_R`$. The outside literals in each substitution contribute a constant zero or one. Therefore

```math
\Delta_i W=\epsilon_i(W) W|_R,\qquad \epsilon_i(W)\in\{-1,0,1\}.
```

Whenever the sign is nonzero the residual is still a triangle column. No degree increase occurs. This operation does not require a restricted family of allowed refinements.

## A sharp six-label obstruction for local stars

Allow arbitrary signed corrections in the following form, where each function on the right is an arbitrary sum of triangle columns on the indicated set.

```math
F(V) = U(B)+Z(R) + \sum_{i\in B} B_i H_i(R+i)
                  + \sum_{j\in R} R_j K_j(B+j). \qquad (4)
```

Both unguarded terms are optional. Degree is unrestricted. The groups in (4) have disjoint column sets even after dropping axiom tags. For example, every column in the $H$ group contains the star of $i$ on $B$ and has a triangle with at least two vertices in $R$. All vertices in $B$ other than $i$ are leaves, so no triangle there uses two vertices of $B$. The reverse holds in the $K$ group. Bare groups lack internal edges on one side, and the two local roots are recoverable within their respective groups.

Putting $`B\setminus\{i\}`$ last in transitive order makes $B$ and each $`B+j`$ transitive and leaves $`R+i`$ arbitrary. This forces $`H_i=F(R+i)-Z(R)`$, and symmetrically $`K_j=F(B+j)-U(B)`$. Substitution and (2) of the construction give

```math
U(B) F(R)+ Z(R) F(B)= F(B) F(R).
```

If both blocks can lack winners, this forces $`U=cF(B)`$ and $`Z=(1-c)F(R)`$ for a single constant $c$. Indeed, fix a winnerless $R$ and vary $B$, then fix a winnerless $B$ and vary $R$. For integer coefficients $c$ is integral by evaluation.

In (4) only the $i$ term of the $H$ group can survive $`\Delta_i`$. Thus it costs at least $`\tau_b`$ on columns whose triangles lie in $R$. Separately it costs at least $`b(b-1)`$ on mixed triangles. For each oriented cycle consisting of $i$ and two vertices of $R$, place that cycle first and the other vertices in transitive order below it. Only this cycle occurs, so the point must be covered by that $`H_i`$ group alone. The analogous disjoint charges hold for every $`K_j`$. In particular the triangle mass is at least

```math
a\tau_b + b\tau_a + ab(a+b-2) + \lVert U\rVert_1+\lVert Z\rVert_1,
```

where the norms charge the actual merged lists.

* With three labels per block, $`\tau_3=2`$ and the bare groups cost at least $`2(|c|+|1-c|)\ge2`$. Thus the complete proof costs at least $`6+12+36+2=56`$, attained by (2)–(3) of the construction. This applies even to real signs.
* With two and four labels the elementary bound $`\tau_4\ge8`$ gives at least $`6+16+32=54`$. A sharper comparison uses the five-label optimum reported in [Potechin–Zhang, Theorem 4](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). Taking their $`27`$ as an external input gives $`\tau_5\ge22`$, since a cheaper expansion plus five stars would beat it. For $`a=2`$ one $`H_i`$ together with $Z$ already represents $`F(R+i)`$, so replace its $`8+12`$ and the bare $Z$ charge by $`22`$. This gives $`56`$ as well. The elementary $`54`$ needs no such input.

Therefore neither split reaches the reported real $`52`$ with (4). Allowing singleton blocks would defeat the statement by permitting the full problem in one child. The test also leaves open other uses of global star refinements and other forms of dependence on both blocks.

## Repeated restrictions and the leading exponent

Fix a nested sequence of sets starting with $V$. While the current size $m$ is at least six, discard a block of size $`a_h=\lceil m/2\rceil`$ at step $h$ and keep the remaining $`\lfloor m/2\rfloor`$ labels. Fix the auxiliary transitive orders in advance. Let $s$ be the final size, between three and five. Each column of the original expansion has a residual edge set at each level, obtained simply by deletion. Let $`q_h(W)`$ be the number of pivot choices at this step with nonzero sign on that residual. If no triangle remains, take all subsequent counts to be zero.

For **every** expansion, with coefficients $`c_W`$, one has

```math
\sum_W |c_W|\prod_h q_h(W) \ \ge\ \tau_s \prod_h a_h. \qquad (5)
```

For each sequence of pivot choices the composed differences give a representation of $F$ on the final set. Its mass after merging is at least $`\tau_s`$. Sum these estimates before merging. Each original term survives exactly the product of its counts because all nonzero branches have the same residual up to sign. This also works for partially completed chains.

In particular, if at some such fixed chain every live term admits at most a constant $C$ choices per step, the required mass is at least $`\tau_s\prod_h(a_h/C)`$. The number of steps is $`\log_2 n+O(1)`$, with $`\log_2 a_h=\log_2 n-h-1+O(1)`$ starting at zero. This gives the same leading exponent $`\frac12(\log_2 n)^2`$ as the upper bound, with an additive $`O(\log n)`$ in the exponent. More generally a proof of mass $M$ needs some column with $`\prod_h(q_h(W)/a_h)\ge\tau_s/M`$ on **each** fixed chain. The column may depend on the chain.

**Why the construction belongs.** Follow its successive bare $R$ children. In every call with a prescribed vertex each term has an edge **into** it. This strengthens the incidence statement in the proof. The base in (1) gives an incoming edge at every vertex. At a recursive call the bare copy inherits one, and the guard or mixed triangle enters $r$. In $`R_j F(B+j)`$ the star enters $r$ unless $`j=r`$, in which case the child prescribed at $j$ supplies it. Consequently the positive guarded copy on $`S+i`$ dies in both substitutions. The guard fails in the first and an edge into $i$ from $S$ fails in the second. Only the negative guarded copy for the chosen pivot projects nontrivially. It recovers exactly the child expansion on $R$ with signs restored. Thus along the chain every surviving term has only one choice at each step.

**Why the condition is substantive.** Take an oriented triangle in the final set and put an outward edge from one of its vertices to every other label outside the triangle. This legal term of degree $n$ survives every pivot sequence. It holds on the outside literals in the first substitution and fails in the second. Its counts equal all the block sizes. The challenge for further savings is to use terms of this kind without paying for compensating errors on mixed triangles. High counts alone give no construction.

Run `python3 -B projection.py` alongside [verify.py](verify.py). The [test](projection.py) checks both the projected signed lists and the all-choices counterexample through sixteen labels. At sixteen, each term of the construction reaches at most one of $`32`$ pivot sequences and the unrestricted example reaches all $`32`$. The bounds here are hand proofs. They do not rely on any unreported LP or any general lower bound for signed tournament proofs.
