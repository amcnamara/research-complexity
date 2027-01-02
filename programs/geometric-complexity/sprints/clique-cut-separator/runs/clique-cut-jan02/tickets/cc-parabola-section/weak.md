# Substitutions without any minimum positive weight

The [hidden group comparison](groups.md) uses a scale for the edge tests. Here we allow weak equalities and arbitrary relative scales. There is a different restriction, a family of inequalities on the quadratic coefficients themselves. Even the union over all choices of a first split misses a full direct test.

## Price statement

Use the [local table](transfer.md#the-local-price) with $m$ signs and the extra word $`\ast`$. Add the reference sign $`X_0=1`$ to write a general quadratic as
```math
                   P=c+\sum_{0\le i\lt j\le m} a_{ij}X_iX_j .
```
A prescribed split keeps a set $R$ including zero and drops the other labels $D$. For a dropped label $i$ let $`A_i,B_i`$ be the two largest magnitudes $`|a_{ij}|`$ toward $`j\in R`$, in descending order with multiplicity. Use symmetric indexing and a zero runner-up if necessary. Impose just
```math
                         2A_i\ge\sum_{k\ne i}|a_{ik}|                  \qquad (1)
```
for each dropped label. In words, **one** of its retained neighbors carries at least half the incident magnitude, including interactions with other dropped labels in the total. The neighbor, orientation and magnitude can depend entirely on the mixture.

For each $i$ substitute $`X_i=\sigma_i X_{j_i}`$ where $`j_i`$ attains $`A_i`$ and $`\sigma_i=-\mathrm{sgn}(a_{i j_i})`$, arbitrary sign at zero. Take a prescribed sequence of such splits on the successive readings, imposing (1) at each step, and keeping $`m=m_0\gt m_1\gt\cdots\gt m_L=h\ge3`$ ordinary labels. Let $F$ be **all** mixtures in $`\mathcal K_m`$ passing the tests, with $`\mathcal K=\mathcal T`$ for signed triples or $`\mathcal K=\mathcal C`$ for all lengths. Then
```math
 L(\mathcal K_h)\le L(F)\le L(\mathcal K_h)
               +O\left(\sum_{r=0}^{L-1} m_r^{11/4}\log^2(2m_r)\right).   \qquad (2)
```
The additional cost is $`O(m^{11/4}\log^2(2m))`$ for geometrically decreasing sizes. All these rows can also use one witness on the real section for an extra $`O(m^2)`$ by [transfer (2)](transfer.md#the-local-price). In particular the joint price there is subcubic by a power for triples with $`h\le m^{1-\epsilon}`$ at fixed $`\epsilon\gt0`$, or for all lengths with $`h\le 2\log_2 m`$, under geometric decrease. The residual upper bounds are $`4\binom h3`$ and $`2^h`$ respectively.

For example, assign every dropped label to any retained nonreference label with either sign. Use nonnegative multiples of $`1-\sigma_i X_iX_{j_i}`$ and arbitrary further signed mixtures whose absolute incident perturbations at $i$ sum to at most its assigned multiple. These pass (1) by the triangle inequality. Such an anchor term is twice the sum of two signed monochromatic triple indicators with opposite choices on a spare third label. That third label may vary freely, giving exactly the same readings. In particular the weights can be arbitrarily small, different labels may have repeated destinations, and the perturbations may include every triple or every literal length simultaneously. The example describes one split. The theorem uses the inequalities directly, including the boundary and all cancellations, without requiring that description.

## Why the word test survives

Let $U$ be the substituted polynomial. On a fixed word change one dropped sign at a time to its prescribed value, keeping the retained signs fixed. The chosen edge then contributes $`-A_i`$. The other incident terms there sum to some $`u\le A_i`$ by (1), regardless of which signs have already changed. If this sign changes, the loss goes from $`v+A_i-u`$ to $`v-A_i+u`$ with $v$ collecting the other terms. It can only decrease. Hence for **every** real polynomial obeying (1), nonnegativity of $U$ implies nonnegativity of $P$. The word $`\ast`$ is unchanged. For genuine mixtures substitution preserves $`\mathcal C`$ by [the literal expansion](../cc-parabola-overlap/section.md#the-cone-of-readings). With pure signed triples there are no reference terms. A nonzero pivot therefore never selects the reference, and a zero row can ignore it. The [signed triple identity](groups.md#paying-for-the-comparisons) shows preservation of $`\mathcal T`$.

## Realizing the substituted coefficients

The apparent discontinuity is the choice between two tied labels. We give a homogeneous continuous comparison construction, yielding the **same** $U$ under every permitted tie choice. Absolute values, the top two magnitudes and (1) take $`O(m^2)`$ scalar positive parts and guards. For the top two, update the maximum and the greater of the old runner-up and the smaller of the new entry and old maximum. Write
```math
                d_i=A_i-B_i,\qquad e_i=(B_i-d_i)_+ .
```
Use the [coefficient transport lemma](transport.md) with $`n=m+1`$. In the following calculations all vectors and destination arrays can be padded to that size.

**One dropped endpoint.** The pivot contributes $`-A_i`$ to the constant. Use capacities $`u_{ik}=(|a_{ik}|-B_i)_+`$ on $`k\in R`$. At most one is positive, with total $`d_i`$. The two parts $`(a_{ik}-B_i)_+`$ and $`(-a_{ik}-B_i)_+`$ supply the signs. First form the vector
```math
             V_{ik}=[a_{ik}]_{d_i}
                -(a_{ik}-B_i)_+ +(-a_{ik}-B_i)_+,
         \qquad [z]_d=\min(z_+,d)-\min((-z)_+,d).
```
At the pivot this is zero. Elsewhere it is the clipped incident coefficient. Multiply by $`\sigma_i`$ using the two parts of the capacities in reverse sign order, as in the transport lemma. Send each vector to its marked destination $`j_i`$. A vanishing $`d_i`$ contributes nothing in this step.

**Correcting the two largest positions.** Besides the pivot and a runner-up, the total remaining incident magnitude is at most $`d_i`$ by (1). The only possible missing amount is therefore $`e_i`$ on the runner-up. If $`e_i\gt0`$ precisely two entries of
```math
                       v_{ik}=\min(e_i,(|a_{ik}|-d_i)_+)
```
are nonzero, both $`e_i`$, at the pivot and runner-up. If $`e_i=0`$ all are zero. Split this vector into its first mark and second mark by taking successive differences of the prefix sums capped at $`e_i`$ for the first, and subtracting for the second. Use the first mark as destination capacity. At the second position put the coefficient with magnitude $`e_i`$ and sign **minus the product** of the two entry signs. This is a continuous calculation. Split the first mark by clipping the two signs of its coefficient, and clip the coefficient at the second mark to obtain the signed entry to send. Use sign multiplication by the first mark as before. The resulting correction is on the unordered pair of marked labels in either order. This works even at $`A_i=B_i\gt0`$, where all other incident entries vanish and the two choices give identical polynomials.

**Two dropped endpoints.** Take the strictly upper triangular array on $D$, zero elsewhere. For $`i,k\in D`$ distinct, $`|a_{ik}|\le d_i,d_k`$. Send the first index by the capacities $`u_{ij}`$ and multiply by $`\sigma_i`$. In the resulting array any entry with second index $k$ has magnitude at most $`n d_k`$. Send the second index by capacities $`n u_{kj}`$ and multiply by $`\sigma_k`$. This uses the same bound even when destinations coincide. Fold all diagonal terms into the constant, add opposite orders and keep the original retained coefficients.

This is a constant number of applications of the transport lemma per split plus $`O(m^2)`$ comparisons. The substitutions are therefore composable at the sum of the costs, with the guard lists concatenated. They meet both hypotheses of [transfer (4)](transfer.md#composing-one-residual-witness-with-comparisons). This proves the upper bound including all strict losses. The reverse bound follows already by extending every residual polynomial by unused labels. All guards pass with vanishing dropped rows. Restrict words to any fixed extension and take the adjoint image of the serving body, using a vertex preimage for every residual vertex as in the section proof.

## Adverse test on the exposed face

One cannot remove the hypothesis by choosing the first split more carefully. In fact even the complement of the union of all possible first steps contains a test of full smaller price.

In the [two-control face](transfer.md#a-full-direct-test-inside-the-same-section) write $`q=s+2\ge4`$ for the number of positive literals in every generator, $`m=3s+2`$. For a mixture let $`p_i`$ be the total weight containing label $i$. From direct expansion of $g$ the reference edge at $i$ has magnitude $`(q-3)p_i/4`$ and all its other edges together have magnitude $`(q-1)p_i/4`$, individually at most $`p_i/4`$. Thus with $`p_i\gt0`$ the largest possible edge is the reference magnitude and **twice this maximum falls short by $`p_i/2`$**. Complementing or permuting variables preserves these magnitudes. Even the reference sign cannot dominate if it is allowed to change roles, since $q$ times total mixture mass is the sum of the incidences and $`q\ge4`$.

Use only positive weights on every mask. No label can be dropped. Yet these rows have exactly $`B(12s)`$ price. Indeed for a fixed body and column list the attainable rows form the cone generated by finitely many nonnegative vectors, hence a closed cone. The desired entries are continuous functions of the readings, including the support. Approximating each boundary mixture by positive mixtures gives **the same witness** on the closed face, so [transfer (3)](transfer.md#a-full-direct-test-inside-the-same-section) applies. These rows also lie outside [the hidden-group radius](groups.md#statement). Their sum of absolute singleton coefficients divided by their constant is $`2q(q-3)/(q^2-5q+8)`$, at least two, whereas the anchors there have zero singleton coefficients and (2) of that comparison forces this ratio below one.

For triples alone, take all ordinary positive triples with strictly positive weights on every triple of $`m\ge4`$ labels. At a label every triple through it contributes two equally weighted incident edges and for every proposed partner some triple through the label avoids it. Hence (1) always fails. By closedness this strict family has the full price for nonnegative combinations of the ordinary positive triples. Moreover on $`2k`$ labels that price is at least $`L(\mathcal T_k)`$ for $`k\ge3`$. To see this, take the ordinary uniform matching anchor from [groups](groups.md), one pair per sign variable, with all $`\tau_i=1`$. Add a small positive multiple of each desired residual mixture, choosing physical representatives according to the signs of its literals. The **lift of the mixture to physical readings need not be linear in its polynomial coefficients**. For this last restriction use the following linear correction instead.

On each triple of different pairs, a signed monochromatic indicator has constant $`1/4`$ and three pair coefficients of magnitude $`1/4`$ in the independent signs. In the physical lift we can realize these readings modulo the span of tight triples. Indeed in the quotient by their span write $`e_{ij}`$ for the physical pair monomial and $`e_0`$ for the constant. With $`a,\bar a`$ mates we have
```math
               e_{ak}+e_{\bar a k}=-e_0-e_{a\bar a}
                 \quad(k\notin\{a,\bar a\}).
```
Sum over both choices of $k$ in another pair and exchange the pairs. This shows that all mate entries are the same class $b$. After shifting every cross entry by $`(e_0+b)/2`$, switching either mate reverses its sign in the quotient. Thus the class of any physical triple on three different pairs, multiplied by four, is
```math
                   e_0-3(e_0+b)/2
                   +\sum_{i\lt j\ \mathrm{in\ triple}}
                         \sigma_i\sigma_j\big(e_{ij}+(e_0+b)/2\big),
```
where $`i,j`$ now stand for the fixed positive representatives. The class depends linearly on the residual constant and pair coefficients. Take the displayed representatives as a fixed linear map $I$ by extending linearly on those coefficients. Restriction to opposite words gives back the residual polynomial since $b$ there reads $`-1`$.

For each of the finitely many residual triple generators, $I$ therefore differs from its physical positive triple by a signed combination of tight triples. The anchor has positive weight on every such tight triple. A common small multiple of $I$ added to it stays in the ordinary positive triple cone for every convex mixture of the generators. Taking the face at the anchor and the adjoint image under $`I^*`$ as in [the reverse comparison](groups.md#reverse-test-and-the-two-controls) gives the asserted price bound, including strict deficits. This argument uses the opposite-copy span calculation of [walls, section 2](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md#2-opposite-copies-and-a-necessary-matrix-equality) at `a0cf4324ddd0f9e74149bddf253087e84081bb5b`. The contact restriction uses the **whole face**, with no common-winner requirement after the perturbation.

## Verification

[Weak.lean](Weak.lean) proves the local word inequality with equality condition, the two clipped magnitudes including the tied case, and the remainder estimate. All three reports in Lean 4.19 at trust zero list only `propext`, `Classical.choice` and `Quot.sound`. [weak.py](weak.py) checks 2,830 retained rows including all integral four-entry rows with magnitudes up to four and allowed integral remaining totals. It includes 99 nonzero ties and 676 positive corrections, comparing every pivot choice. Eleven substitutions, including composition and simultaneous interactions, use the [transport check](transport.py) and give 568 word comparisons with exact substituted coefficients.

[diffuse.py](diffuse.py) checks the gap on 50 label incidences at four control sizes. For five opposite pairs it checks 80 signed physical lifts, the actual signed tight corrections and 2,560 restricted word identities. The correction uses the difference of the two sums over mates in the proof, divided by two, to replace a mate entry by $b$. A single switch then costs at most three in absolute tight weights, one tight test plus this replacement. At most six switches per triple give a bound of eighteen in units of four times the triple indicators. This even gives an explicit step of $`1/18`$ for nonnegative masses when the anchor sums those units with weight one per tight triple. Taking the maximizing face may still require a smaller step depending on the body. These finite checks do not test the minimum over bodies or the cone arguments.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-section
python3 -B "$d/weak.py"
python3 -B "$d/diffuse.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Weak.lean")
```
