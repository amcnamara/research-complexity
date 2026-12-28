# What can change in an intact supplier?

Take one proposed matching prefix and a list of actual YES words covering the indices, one per index. There is a common clean projection (1) for almost every choice of $e$, by [the location count](restriction.md#a-common-clean-location). A trace means the vector of a wire's values on the three specified arrays of $`H_e`$ only. Put

```math
 p_e=S-s_e=t+3+\Delta_e=O_\mu(n^\kappa).
```

## Test on a single circuit

A supplier of size at most $S$ has the following constraints even without the typical-seed assumption.

1. At most $`p_e`$ gates have constant trace or the same trace as a primary or earlier gate. Traverse a topological order, replace all such wires by constants, projected inputs or earlier representatives, then prune. The circuit still meets every constraint of $`H_e`$. Replacing a wire this way preserves all later traces since the same three arrays were used simultaneously. This counts the union, independently of the choice of order.
2. At most $`2p_e`$ pins are fed by constant-trace sources, counting even primary inputs. Each receiving gate has constant trace or the trace of its remaining argument, so it is included in the first count. No path disjointness is needed. The output has nonconstant trace by (2) of [the restriction](restriction.md).
3. The total direct uses of **all** the $h$ middle bits of $Z$, together with $`z,y,X,D_1,D_2`$, is $`O_\mu(n^\kappa)`$, even though some of those bits are left free in any one projection. Indeed choose $e$ uniformly at its prescribed weight, retaining only clean choices for the same fixed list. Each middle bit is fixed with conditional probability at least $`15/16-o(1)`$ by the location count. The others are always fixed. Average the second bound and use the uniform estimate for $`p_e`$. This counts occurrences in the original supplier, prior to specialization.

One may also discard **any** circuit block whose removal cannot affect these answers. More precisely, if bypassing some gates and pruning then leaves a circuit for the constraints using $d'$ of the old gates and at most $b'$ new gates, then $`S-d'\le p_e+b'`$. This follows immediately by the minimum size definition. It covers extensive sharing, but one has to count the number of *different* bypassed gates.

### Applying the test at the first level

Let $M$ regular field frames of a proposed common negative differ from their defaults. Put $`\lambda=1-1/J`$. The sum over the $K$ reference words of the numbers of these frames they must reproduce in full is at least $`\lambda K M`$, by the [individual exposure rule](../tape2-prefix-donors/levels.md#nested-tests). Hence some reference literally supplies at least $`\lambda M`$ of them. If each reference uses a distinct private enable gate for each of its required frames, zero on the protected arrays, then

```math
 \lambda M\le p_e .
 \qquad (10)
```

Even reusing enables cannot give more than $`2p_e`$ individual pins directly fed by such gates. The same statement with rows replacing frames holds by picking a changed frame in each of the specified rows. Take **one** proposed modification with $`\Theta(K)`$ changed field rows in the [earlier construction](../tape2-prefix-donors/roots.md#one-class-hidden-per-column), and now keep all adjustment rows intact. Choose the clean batch outside those rows. The equality indicators for all changed $Z$ values are zero throughout the projection. Even **one** covering system using the previous separate row decoder is impossible, including at $J=2$. The additional unshared scalar lookup used there would also be too large whenever its removal saves $`\omega(n^\kappa)`$ gates net. If there are only a few changed rows this particular test can be silent. A computed address with no distinct enable wire per row also escapes (10).

## Enumeration accounting for shared wires

Reduce a supplier of size at most $S$ as above, also discarding constant inputs by propagation. Keep a representative primary for each distinct nonconstant primary trace. These conventions can be fixed from (1). The surviving rooted directed acyclic graph $P$ has distinct live gate traces, none constant or equal to a primary trace. Label its input vertices by the projected variables, its gates by their operations. We may leave pins unordered at the commutative gates. The graph meets $`H_e`$ and has size $g$ satisfying

```math
 s_e\le g\le S,\qquad
 g\le c+1-v_e-f\quad\text{on the good seeds of (3)} .
 \qquad (11)
```

Indeed a gate receiving even one propagated constant pin has constant trace or the trace of a predecessor. Every gate in the count (3) disappears. In particular using just $`c+1-v_e`$ as the upper limit is valid on those seeds.

Fix an isomorphism class of $P$ preserving operations and input labels. How many full supplier words can reduce to it? A description with $`p=S-g`$ available extra gates suffices.

* Name the vertices of one fixed representative once and for all. Specify up to $p$ additional gates, with operation and incoming sources from any old gates, new gates, original primaries and constants. These data take $`O((p+1)\log(S+n+2))`$ bits. Allow arbitrary interleaving with the old graph, rejecting cycles.
* At every surviving pin, either keep its surviving gate predecessor or specify an extra gate, primary input or constant. The same rule applies to the output designation. There are at most $n+p+3$ options per pin. An old primary can use the explicit primary option. At commutative gates take the order on the representative and match the old pins to that order. There is no charge for permuting names of old gates.
* To justify the list of options, restrict the original full circuit once more. If the old full predecessor and the receiving gate both survived, that edge persists. Every changed edge must therefore have had a discarded predecessor or an original input. In particular arbitrary aliases can be reinstated separately at **each** use. Discarded gates that supplied only other discarded gates are included in the first item.

Consequently all functions per such $P$ number at most

```math
 2^{O((p+1)\log(S+n+2))}(n+p+3)^{2g+1}
 \ \le\ 2^{O_\mu(S\log n)}=2^{o(B)} .
 \qquad (12)
```

One can refine the exponent $2g+1$ to the sum of the largest $n+p+2$ fan-outs in $P$, counting projected input vertices and the output designation as uses. Allow $`O((p+n+1)\log(S+n+2))`$ extra bits for naming these sources. Indeed a new gate can stand for only one surviving trace. The original primaries can affect only pins at the projected primary representatives. Constants cannot directly replace a live pin of nonconstant trace. The union of these source classes suffices. Without a fan-out hypothesis this argument does not bound the count of edited pins by $O(p)$.

## A bound on a library of designs

Fix the source, including the mask and the experiment. For each $e$ and each column allow any library of at most $H$ reduced graphs meeting (11) on the protected arrays. Keep every permitted expansion on that column with the prescribed suffix and intact adjustments, within the edit radius. In particular one can take the full library for arbitrary recodings. Let $`C_*`$ count distinct prefixes covered on all columns using these libraries for some common clean $e$. Then

```math
 \log C_* \le h+\frac J{J-1}\big(\log H+O_\mu(S\log n)\big)
 \qquad (13)
```

for a nonempty set. At fixed $e$, the number of possible projections of the prefix on a column is at most $`H\,2^{O_\mu(S\log n)}`$ by (12). Use the [indicator proof](../tape2-prefix-donors/cover.md#counting-with-the-full-yes-catalogue) of the fractional cover inequality. A potential erroneous frame value contributes an indicator on the fixed columns that would reveal it. Every such coordinate belongs to at least $K-r$ column sets, and every fully exposed bit belongs to all $K$. Expanding the entropy of a uniform supported prefix in the same coordinate order within each column set gives at least $K-r$ copies of the full entropy in sum, by conditioning on all preceding coordinates. Union over at most $`2^h`$ choices of $e$.

Thus **one** design on the compact table, or even $`2^{o(B)}`$ designs per column and projection, permits only $`2^{o(B)}`$ common prefixes. To recover a count of $`2^{a' B}`$ at any fixed $`a'\gt0`$ requires at least $`2^{(\lambda a'-o(1))B}`$ distinct compact designs somewhere. They need not be different functions on the protected arrays. This excludes reproducing the earlier exponential supply by rewiring any small library, even allowing all the gate savings in (11), arbitrary fan-out and separate choices per column. It does **not** bound the total number of near-minimum designs for this particular partial table, or exclude one negative obtained from a few of them.
