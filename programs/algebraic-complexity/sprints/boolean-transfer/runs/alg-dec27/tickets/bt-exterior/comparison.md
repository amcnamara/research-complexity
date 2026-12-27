# A Boolean lower bound beyond the disjoint quadratic control

Let $`M(f)`$ count binary AND gates with free XOR, constants and reuse, minimizing over all implementations agreeing at every input. Any binary truth table equals an affine function plus at most one AND. Thus these are also lower bounds on the number of nonlinear binary gates with the usual full binary basis. Nothing here charges an unbounded fan-in product as one gate.

## A comparison by affine restrictions

A circuit of cost $g$ has the following property for every pair of input points. There are nested affine spaces starting at the full domain, containing both points, with at most one dimension lost at each of $g$ steps. On the space after step $i$ the Boolean degree is at most $g+1-i$. In particular the final restriction is affine.

Indeed choose a first remaining AND, with affine inputs $A,B$. If the points agree on one input, fix that input. Otherwise the points agree on $A+B$. Fix that sum, making the product zero or $A$ on bits. Either way one gate disappears. Apply the degree bound to the remaining circuit, padding with repeated spaces if necessary. This uses [Braulov and coauthors, Lemma 3.4](https://arxiv.org/pdf/2612.22834v1#page=6) at each step. The one-plane rule for a degree drop goes back to [Boyar and Peralta, Section 4, Lemma 7](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51208).

Call the least budget satisfying just these nested degree tests $G(f)$. It is a lower bound on $M(f)$. The same budget works for every affine input substitution and addition of an affine output. Pull the spaces back for the images of the given pair. A single equation stays at most one equation, Boolean degree cannot increase, and the budget always permits degree one. This test allows the spaces to depend on the pair, even along the chain. It does not enforce common circuit gates for different pairs.

## The proposed control

Take $`Q_m=\prod_{i=1}^m(a_i b_i+c_i d_i)`$ on independent four-bit blocks. Its degree is $2m$ and its full formal derivative dimension is $`6^m`$, by dimensions $1,4,1$ on one block and tensor products across blocks. The [earlier project calculation](https://github.com/amcnamara/research-complexity/blob/f5353d93951fae1d9d315486e8a8756229db4ab5/branches/character-support-compression.md#a-sharp-lower-bound-from-the-boolean-multiplication-operator) uses the same four-variable form for a different cost. Equation (19) of [the separate translation argument](translation.md) gives $`M(Q_m)\ge m\log_2 6-1`$.

An easier Boolean argument gives the exact value $3m-1$. Fix an input with value one. On the final affine space through that point, one further equation at most makes the output identically one. The dimension remaining is at least $4m-g-1$. In each block there are six ones and their sum as binary vectors is zero. No four of them form an affine plane, since their sum would be zero and then the other two would coincide. Thus the projection of the remaining space into each block has dimension at most one. Its full dimension is at most $m$. This forces $`g\ge3m-1`$, attained by the displayed computation. Alternatively, a decision tree for the circuit using at most $g+1$ affine queries partitions the ones into affine cells of size divisible by $`2^{4m-g-1}`$ when $`g\lt4m`$. The weight $`6^m`$ gives the same lower bound.

## Complemented products with selectors

Take $`m\ge2`$, partition the $m$ blocks into $b$ nonempty groups $J$ and give each group a selector $`s_J`$. Use all variables independently. Put

```math
 \begin{aligned}
 A_J&=\prod_{i\in J}(1+a_i b_i),&
 B_J&=\prod_{i\in J}(1+c_i d_i),\\[0pt]
 F&=\prod_J\big((1+s_J)A_J+s_J B_J\big),&
 N&=4m+b,\qquad d=2m+b .
 \end{aligned}
 \qquad (23)
```

The variable $`b_i`$ is one data bit, and $b$ is the number of selectors. Once the selectors have been read, acceptance means that no selected pair has both bits set. This is a deterministic linear-time predicate. The full cube includes both values of every selector.

The **actual Boolean comparison** is

```math
 \begin{aligned}
 d-1\le G(F)&\le d+1,\\[0pt]
 d+\lceil2m/3\rceil-1\le M(F)&\le4m-1 .
 \end{aligned}
 \qquad (24)
```

The lower bound on $M$ holds even for every Boolean function with the same degree $d$ layer, regardless of its other layers. The upper bound computes both products per group, uses $`A_J+s_J(A_J+B_J)`$ and multiplies the results. A group of size $t$ costs $4t-1$ gates before the final $b-1$ gates.

**The support argument.** The actual top layer of (23) is

```math
 \prod_J s_J\left(\prod_{i\in J}a_i b_i+\prod_{i\in J}c_i d_i\right).
 \qquad (25)
```

No monomials in this product coincide. Give $`(a_i,b_i,c_i,d_i)`$ weights $`(4i,4i+3,4i+1,4i+2)`$, with indices starting at zero. Give selectors mutually distinct larger weights. All supports in (25) have the same weight. Choosing all first products and all second products gives two minimum supports of size $d$ with union $d+2m$. Apply [the two-support inequality (18)](space.md#observable-supports). This proves the second line of (24). The argument works on the prescribed layer of the target and so covers a complete circuit redesign.

**Why complement the data products.** Without the ones inside $`A_J,B_J`$, (25) is unchanged. But take two accepting inputs, one with all selectors zero and one with all selectors one. A constant-one flat through both has trivial direction kernel on the selectors. In fact a vector in that kernel must preserve all first data bits at the first point and all second data bits at the second point. Hence dimension at most $b$ and $`G\ge4m-1`$ by the extra equation argument above. The complemented version removes this short proof.

## Verifying the upper bound on the nested degree tests

Degree gives $`G(F)\ge d-1`$. For an arbitrary pair of points we construct a chain with budget $d+1$. If all selectors agree, fix the $b$ selectors one at a time. The degree falls to at most $d-i$ after $i$ such fixes. Make each of the $m$ selected products affine by one equation on its input pair as in the gate argument. Each such step lowers the upper bound by one. Apply the same argument to multiply the remaining $m$ affine expressions using $m-1$ further equations. This suffices in $d-1$ steps. Repeat the final space twice.

If some selector differs, choose it or its complement as $T$, zero at the first point and one at the second. Tie each of the other $b-1$ selectors to the unique affine function of $T$ matching both points. After $i$ ties at most $b-i$ independent selectors remain and data degree is at most $2m$, giving degree at most $d-i$.

On the resulting space the function is selected by $T$ from two products of $m$ complemented pairs. Prepare $m$ equation slots on each side $`T=\epsilon`$. Whenever we pin a data coordinate on one side, require that coordinate to equal the affine function of $T$ matching its values at the two given points. Every such equation keeps both points, even if the same coordinate occurs on both sides.

* If the function is one at that point, pin a zero in each active pair, one per slot. After $r$ slots its data degree is at most $2(m-r)$.
* If the function is zero there, pin both ones of a single offending pair in the first two slots. After one slot its data degree is at most $2m-1$. After two it vanishes. Leave the other slots empty.

Interleave the two lists alternately. Extra pins can only lower each side's data degree. After $t$ slots overall each side has had at least $`\lfloor t/2\rfloor`$ slots. When reconstructing the function use one extra degree for $T$. Its degree is therefore at most

```math
 2(m-\lfloor t/2\rfloor)+2
 \le 2m+3-t=(d+1)+1-(b-1+t).
```

At the end each side is constant, so the result is affine in $T$. The $b-1+2m=d-1$ steps again permit two final repetitions. This proves the first line of (24) including all pairs.

## What the other measures detect

For a group of size $t$, (25) contributes one selector times a sum of two disjoint monomials of degree $2t$. All nonempty proper derivatives of either monomial give its distinct remaining proper submonomials, and the two extremes each have dimension one for the sum. The selector doubles the dimension. Thus

```math
 R(P_d)=r(F)=\prod_J(4^{|J|+1}-4)
 =2^d\prod_J\left(2-2^{1-2|J|}\right).
 \qquad (26)
```

Here $r$ is the binary translation dimension of the full Boolean function. To check its value on one group, all nonempty derivatives of $`A_J`$ span the entire space of degree below $2t$ on its $2t$ variables by the unique full monomial. Likewise for $`B_J`$. These two spaces have intersection the constants. Taking nonempty data derivatives with and without a selector difference gives their sum and its selector multiple. The original group polynomial and its selector derivative give two further independent vectors by their highest data terms. This gives $`2(2(4^t-1)-1)+2=4^{t+1}-4`$. For products on disjoint coordinates, the full translation space is the tensor product of the individual spaces. The formal mixed derivative spaces multiply for the same reason.

* **One selector per pair of pairs.** The derivative dimension $`12^m`$ gives $`M(F)\ge m\log_2 12-1`$ by [the translation bound (19)](translation.md). Even this exceeds the nested tests by a linear term. The earlier estimate [(3)](exterior.md) alone already implies $`M(F)>3m+m/12-1`$. Indeed if $`h\le m/12`$ and $`g\le37m/12-1`$, then $`\sum_{q\le h}\binom gq2^{h-q}\le36^h(1+1/36)^g\lt(3/2)^m`$, since $`2^{12}37^{37}\lt3^{12}36^{36}`$.
* **One shared selector.** Now $`r(F)=2^{d+1}-4`$. Thus even (19) permits $g=d$, and every order of the derivative matrix of (25) has rank at most $`2\binom dk`$ by the two monomials. The support argument still forces $`g\ge 2m+\lceil2m/3\rceil`$. The same translation estimate applied after an affine input substitution and XOR with an affine output cannot help beyond $g=d$, since the rank increases by at most two. This separates (18) from just those numerical tests.
* **Fixing inputs and linear dimension.** Querying all selectors and then the active pairs yields an ordinary binary decision tree of depth $d$, and the degree forces this much depth even for affine queries. Stopping before the last query leaves an affine answer. The weight is $`2^b12^m`$, so its divisibility by powers of two only forces $2m-1$ ANDs. The dimension bound of [Çalık, Sönmez Turan and Peralta, Theorem 2](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=928931#page=7) gives at most $`\lceil N/2\rceil\le d`$, including after affine changes, since the image of the primary inputs has dimension at most $N$.
* **Directional affine dispersers.** Consider even $`F(Ax+c)`$ plus an affine output on $l$ new bits. A kernel direction has constant derivative, so a qualifying substitution in [Braulov et al., Theorem 1.1](https://arxiv.org/pdf/2612.22834v1#page=6) must have $`l\le N`$. An image where the composed $F$ is constant also fails. Otherwise choose a zero and fix its offending selector and two data ones. The composed function is affine on a flat of dimension at least $l-3$. Their parameter must satisfy $`k\gt l-3`$, so the numerical conclusion $`3l/2-k`$ is at most $`N/2+2`$. The argument is in the spirit of [the earlier grid comparison](https://github.com/amcnamara/research-complexity/blob/ae687a857fea4f6822a2edc20779c72d952a36b5/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-decision/degree.md#a-stronger-multiplicative-comparison-fails).

These comparisons concern the stated tests. They do not exclude arguments exploiting the shared gate structure of many restrictions. The bound is linear, below the strongest known general-purpose examples for other functions, and does not separate complexity classes.

## Finite checks

Run `python3 -B flags.py` here. [The script](flags.py) constructs the circuit of (23), takes its truth table, checks top support counts and (26) and imposes each proposed affine equation on the full polynomial. It checks all 131,328 unordered pairs with repetitions for two blocks sharing one selector, and 1,000 seeded pairs for each of four further groupings on two and three blocks. The uncomplemented controls agree on top coefficients for one through three individual selectors. [space.py](space.py) separately tests the exterior rank formula and the change of basis.
