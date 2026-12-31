# Directional instability in an exact graph, and the cost of producing it

**RECURSE · signed · author counterexample for a supplied decoder.** Actual strict signs, full support on all real prices and size within a vanishing fraction of minimum do not ensure stable target directions for **every** fixed decoder. This example also admits a single different decoder that works on every sign, and a large paid deletion. It does not refute the existence of a good decoder on a minimum.

Use the [register prices and true slots](split.md) at `19741de0d49ea1d7375ca4373f6fc2e91da8583c`. Set $`u=\lfloor m/3\rfloor`$ and $`D=u^2`$ so two banks and the register fit for large $m$. Flatten mixed prices $W$ to $`\mathbb R^D`$ with the Frobenius inner product. Given a decoder, form the list of its images of the actual strict slots on one open patch. For an orthogonal projection $P$ of rank at least $`D/2`$ and a partition of this list into groups of at most $g$ positions, let $T$ be the sum of orthogonal projectors onto the group spans after applying $P$. Let $`P_a`$ project onto $`E_a=\{az^\top:z\in\mathbb R^u\}`$. Use the parent's [directional mass](../ir-recurse/mass.md) at `be8ae202d2767d403717fbb980b57bfb49e5ab01`,

```math
               \mu_\tau=\mathrm{tr}\big(P_a\Pi_{(0,\tau)}(T)\big) ,             \qquad (11)
```

where $`\Pi`$ denotes spectral projection and multiplicities are included.

**Claim.** Take any integer $`1\le g=o(\log u)`$ and any threshold $`0\lt\tau=\tau(u)\le1`$. For all sufficiently large $m$, modify any exact homogeneous graph at cost $`O(gD)`$ extra physical binary maxima. There is one decoder fixed before seeing the sign such that for **every** $P$ as above, on at least nine tenths of signs, **every** actual open patch and **every** allowed grouping have $`\mu_\tau\ge u/4`$. This also works if only the strict slots with nonzero response rows are listed. Another fixed decoder gives $`\mu_\tau=0`$ at $`P=\mathrm{Id}`$ for every sign and patch with singleton groups.

## The whole graph

Let $`K=2^p`$ be the smallest power of two at least $`8192g`$. Index the $K$ branches by sign prefixes $`b\in\{-1,1\}^p`$. For the lowest register bit $`U_0`$ form the controls and the clamped mixed readings

```math
 \begin{aligned}
       t_b&=\max(0,\min_{1\le i\le p} b_i w_{x_i U_0}),\\[0pt]
       C_{b,j}&=[W_j+t_b]_+-[W_j-t_b]_+-t_b,\qquad 1\le j\le D,\\[0pt]
       R&=W-\sum_b C_b .
 \end{aligned}                                                                \qquad (12)
```

Each minimum uses $`p-1`$ binary maxima by negation, so the controls cost $`Kp`$. Use separate gates even if some subexpressions agree. For an invertible $`D\times D`$ matrix $`V_b`$ in each branch, take $`v_b=V_b^{-1}C_b`$. Reconstruct

```math
        \widehat W=\sum_b V_b\big([v_b]_+-[-v_b]_+\big)
                              +[R]_+-[-R]_+ .                                  \qquad (13)
```

In the given graph replace **every** reading of $W$ by $`\widehat W`$, including the output's raw bypasses. Leave the other prices as supplied. This is an identity for every real input, with no hypothesis on signs. The original scalar and every original gap are preserved everywhere. The graph is acyclic in the displayed order. The control and clamp gates precede the relay pairs, which precede every old gate.

With no pruning the excess over a minimum, when starting from one, is exactly

```math
                        C=Kp+4KD+2D .                                          \qquad (14)
```

Here $`2KD`$ gates form the clamps, $`2KD`$ relay the branches and $`2D`$ relay the residual. By the [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `be8ae202d2767d403717fbb980b57bfb49e5ab01`, $`C=o(G(m))`$. The excess can still be much larger than a record's permissible loss.

### Actual ternary signs

In (2), $`w_{x_i U_0}=2a_i`$ and $`W=az^\top`$. The matching prefix $b$ alone has $`t_b=2`$ and all others have zero control. The matching branch gives $`C_b=W`$, the others zero, and $`R=0`$. In the matching clamps the first gap is positive and the second negative. In all other clamps the two gaps have the same nonzero sign on every open patch because $`W_j`$ is a signed coordinate of $z$. Both maxima are charged. On the matching relay, we choose $`V_b`$ so each row of $`V_b^{-1}`$ is nonzero on every $`E_a`$. Thus the two hinges in each matching pair have opposite strict signs on every open patch. All other relay pairs are tied and have zero response. These signs are forced by the stated prices. No tie is resolved formally.

### Two genuine decoders

In normalization (1), define $F$ on the coordinate units of the gap space. On the units of the **positive-part** relays $`[v_{b,j}]_+`$ use the respective columns of $`V_b`$, and on those of $`[R_j]_+`$ use the standard basis. Use zero on all other units. Here positive-part names the specified circuit gate, including when its gap is negative. Its weighted sum of **gaps** is identically $`\sum_b C_b+R=W`$ even if the values of all earlier hinges are treated as indeterminates. Thus $`FB`$ is the mixed price reading and $`FA=0`$. Both possible columns of each physical position decode to the same vector. In particular neither the controls nor the old graph can help this decoder. The entire nonzero strict list on (2) is exactly the $D$ columns of the matching $`V_b`$, once each. Their response rows are nonzero.

For the other decoder, pick one branch once and for all. Assign half the $j$-th standard unit to each of its two clamp gates at coordinate $j$, zero elsewhere. The two gap readings average to $`W_j`$ as a formal identity, again giving the correct raw reading and zero on $A$. Both clamp gates are strict and have nonzero response for every sign and every patch. The singleton sum at identity is $`2\,\mathrm{Id}`$, proving the second claim. Changing decoder does not change any strict set.

## One choice of the branch matrices works against every common projection

Let $`h=\lfloor D/64\rfloor`$, and for each branch take a $`D\times h`$ matrix $`N_b`$ and an $`h\times D`$ matrix $`L_b`$, with all entries jointly algebraically independent over the rationals. This finite choice is possible by avoiding the countable algebraic closure at every step. For a common $`\epsilon\gt0`$ let

```math
                          V_b=N_b L_b+\epsilon\,\mathrm{Id}.                    \qquad (15)
```

For all sufficiently small positive $`\epsilon`$ these are invertible, by the leading term of the determinant. Each row of each inverse is nonzero on each $`E_a`$ for such $`\epsilon`$. To check the numerator, take the nonzero rational vector $x$ given by $`a e_1^\top`$ flattened. For row $j$, specialize $`\epsilon=1`$. When $`x_j\ne0`$ set the product to zero. Otherwise specialize it to $`e_j e_k^\top`$ with $`x_k\ne0`$. This rank-one term squares to zero, so the inverse sends $x$ to a vector nonzero in row $j$. Thus the numerator is a nonzero polynomial, and algebraic independence leaves only finitely many exceptional perturbations. Also any at most $h$ columns of $`L_b`$ are independent by minors.

### One projection cannot remove many leading spaces

Fix a rank-at-least-half orthogonal projection $P$, chosen with full knowledge of the matrices. Put $`l_b=\dim\ker(PN_b)`$. Then

```math
                   \left(\sum_b l_b\right)(D/2-h)\le D^2 .                     \qquad (16)
```

Indeed, store $P$ in $`D^2`$ reals. For each $b$ choose a basis of its kernel in coefficient coordinates, meaning the kernel of $`PN_b`$, and omit from $`N_b`$ the $`l_b`$ columns at invertible pivots of that basis. Each basis vector costs $h$ coordinates and its image under $`N_b`$ costs at most $`D/2`$ coefficients on columns of $`\mathrm{Id}-P`$. The omitted columns follow by a nonsingular linear system. The number of stored real parameters must reach the number of algebraically independent entries of all the $`N_b`$, since field operations cannot raise transcendence degree. This proves (16) with discrete choices fixed.

In particular $`\sum l_b\le3D`$. Call a branch good if $`l_b\le h/(2g)`$. Fewer than $`6Dg/h`$ branches can be bad, hence fewer than a twentieth of them for large $D$ by the choice of $K$. For each good branch, $`g(l_b+1)\le h`$.

### Joint control of all possible groups

To allow the projection to change with the perturbation, take any sequence $`\epsilon_i\downarrow0`$ and any corresponding projections $`P_i`$. Pass to a subsequence converging to an allowed $P$. At every branch and for every set $J$ of at most $h$ column indices also take a simultaneous subsequential limit $`R_{b,J}`$ of the orthogonal projectors onto the spans of the corresponding columns of $`P_i V_b(\epsilon_i)`$. This is compactness of finitely many bounded closed sets at each fixed $u$. Inclusion of spans survives the limit by multiplication of projectors. Ranks stay bounded by $`|J|`$ by the trace. The limiting range contains the span of the leading columns of $`PN_b L_b`$ indexed by $J$, by taking limits of the vectors fixed by those projectors.

Fix a good branch for $P$. Set $`S_b=\mathrm{im}(PN_b)`$. The leading columns just described have dimension at least $`|J|-l_b`$, so

```math
                  \dim\big((\mathrm{im}(R_{b,J})+S_b)/S_b\big)\le l_b
                  \qquad (|J|\le h).                                          \qquad (17)
```

In fact the span of **all** the limiting ranges for groups of size at most $g$, modulo $`S_b`$, still has dimension at most $`l_b`$. If it had greater dimension, at most $`l_b+1`$ groups would already witness that by adding one direction at a time. Their union has size at most $`g(l_b+1)\le h`$. The limiting range of that union contains all the witness ranges, contradicting (17). [Limit.lean](Limit.lean) verifies the small-witness step in the quotient.

Let $`W_b`$ be $`S_b`$ plus all these limiting ranges. Then $`\dim W_b\le h+l_b\le D/32`$. The same space works for every grouping and for every completion of the sign prefix. This last uniformity matters when the grouping is chosen after seeing the sign.


### Target mass and quantifier order

For a fixed orthogonal projector $Q$ and a uniform sign, $`\mathrm{tr}(P_a Q)`$ has mean $`\mathrm{rank}(Q)/u`$ and variance at most $`2u`$. Indeed write it as $`a^\top C a/u`$ with $C$ the sum of the $u$ diagonal blocks of $Q$ indexed by matrix columns. We have $`0\preceq C\preceq u\,\mathrm{Id}`$, and only paired off-diagonal terms contribute to the variance, giving at most $`2\|C\|_F^2/u^2\le2u`$. By Chebyshev and a union bound, except for an $`O((K+1)/u)=o(1)`$ fraction of all signs,

```math
            \mathrm{tr}(P_aP)\ge3u/8,\qquad
            \mathrm{tr}(P_a P_{W_b})\le u/16
                            \quad\text{for every good }b,                      \qquad (18)
```

where $`P_{W_b}`$ is orthogonal projection onto $`W_b`$. The prefix is uniform among branches, so more than nine tenths of all signs satisfy (18) and have a good prefix, for large $u$. We have not conditioned the trace estimate on a prescribed prefix.

At any such sign, all partitions yield sums $`T_i`$ with $`\|(\mathrm{Id}-P_{W_b})T_i\|_{\mathrm{op}}\to0`$ along the subsequence. Zero columns have no effect and there are finitely many groupings of the $D$ nonzero columns. For $`H_i=\Pi_{[\tau,\infty)}(T_i)`$, inversion on that spectral subspace gives

```math
 \|(\mathrm{Id}-P_{W_b})H_i\|_{\mathrm{op}}
           \le\|(\mathrm{Id}-P_{W_b})T_i\|_{\mathrm{op}}/\tau\ \longrightarrow\ 0 .
```

Consequently $`\limsup_i\|P_a H_i\|_F\le\|P_aP_{W_b}\|_F`$, by the triangle inequality and $`\|P_a\|_F=\sqrt{u}`$. The range of $`T_i`$ is all of $`\mathrm{im}(P_i)`$ since $`V_b(\epsilon_i)`$ is invertible. Thus

```math
   \liminf_i \mu_\tau
    =\liminf_i\left(\mathrm{tr}(P_aP_i)-\|P_a H_i\|_F^2\right)
    \ge 3u/8-u/16\gt u/4 .                                                     \qquad (19)
```

If arbitrarily small positive perturbations admitted violating projections, use them as the initial sequence. The same more-than-nine-tenths set of signs works eventually for all partitions on the extracted subsequence, a contradiction. This proves existence of a **single** perturbation for the graph before the projection, sign and grouping. The only randomness in the proof counted signs. All gates, parameters and prices used for one deletion are deterministic.

## What actually gets deleted

At (2) write $s$ for the number of original strict comparisons and $`c_a`$ for the strict controls, $`K\le c_a\le Kp`$. On the supplied graph the one simultaneous derivative deletes exactly

```math
                          s+2KD+2D+c_a                                        \qquad (20)
```

strict gates before any other pruning. The $`2KD`$ clamp positions are paid even though the first decoder reads all of them as zero. On insertion starting from the unmodified graph, subtract (14). The net strict saving is only $`s-2KD+c_a-Kp`$. If one prunes the whole addition after the derivative, the global identity (13) implies its directional output is the identity as well. Reconnecting the retained prices directly at every old consumer gives exactly the original derivative, with net saving $s$. This last simplification is simultaneous and needs no extra comparison.

The construction can be applied after an earlier restriction, replacing $m$ with the current size. In the opposite direction, replacing this graph by a minimum or just removing the relays loses the demonstrated poor decoder. No sign, position or saving from the removed representation carries over. The construction supplies neither a minimum obstruction nor a way to keep (20) below the counting-scale record budget. Its narrow conclusion is that a fixed decoding can fail even on the actual lists of an exact asymptotically minimum graph. A proof may choose a better decoder or charge the many strict gates it omitted. This test uses the circuit operations of (1) and makes no assertion about $V$.

## Verification

[The exact check](relay_check.py) uses $`u=2`$, two branches and two-dimensional leading spaces to stress the gate identities and the case of projected groups. These sizes are illustrative. It checks 1,875 arbitrary mixed and control inputs, 16 rational register patches with 26 of 42 added gates strict, both reconstructions and a compression trace below $`2^{-16}`$ for every partition into singletons and pairs at identity. It does not test the large-size simultaneous projection theorem.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-feasible
python3 -B "$d/relay_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Limit.lean")
node graph/github_math.cjs "$d/relay.md"
```

The two axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The field count, limits, signs, trace and cost argument are hand proofs.
