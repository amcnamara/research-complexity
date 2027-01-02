# Odd cycles on the exact grid

**REFLECT · slack · author derivation.** A literal substitution in the [registered strings](../../../../MODEL.md#the-registered-test) gives a family on which one can test arbitrary real products. A parity of block conjunctions goes to genuine mixtures at odd parity and strictly forbidden readings at even parity. Both membership proofs are explicit. Even though many of its columns have tiny relative violation, the family by itself admits an exact signed payment with zero remainder.

## A signed relation certifying genuine rows

Use $r$ filler labels, one pin $p$ and at most $`2r-1`$ variable labels. All fit in $`3r`$. For any set $T$ of at most three nonfillers put $`P_T`$ equal to $`r(r-1)`$ times the mean clique indicator obtained by adding $`r-|T|`$ uniform distinct fillers. Concatenation in subscripts denotes union. Write $`C=P_\varnothing`$. For an edge with both, one, or neither endpoint in the nonfiller pool, respectively, these entries are

```math
 r(r-1)[i,j\in T],\qquad
 (r-1)(r-|T|)[i\in T],\qquad (r-|T|)(r-|T|-1).
```

In the middle expression $i$ is the nonfiller. Hence $`P_T=C+\sum_{i\in T}l_i+\sum_{ij\subseteq T}b_{ij}`$ is vector-valued quadratic on the indicators. In particular

```math
 b_{ij}=P_{pij}-P_{pi}-P_{pj}+P_p.
```

A simple graph on the variables will have an ordered list of possible edges, independently present or absent for this argument. Give each present edge $`ij`$ the bundle

```math
 B_{ij}=P_{ij}+P_{pij}+P_{pi}+P_{pj}+P_p+
       2\sum_{a\ne i,j}P_{ija},
```

where $a$ ranges over variables. Use one integer $`s_e\ge1`$ per edge. Decode the array

```math
 Y=3P_p-C+\sum_{e\ \mathrm{present}}s_e B_e. \qquad (1)
```

It is nonnegative and nonzero even before adding bundles. On filler pairs this follows from $`3(r-1)(r-2)\ge r(r-1)`$ at $`r\ge3`$.

**Two colors give a violation.** Choose the pin and one color class for $S$ and no fillers. Every positive mask in (1) meets $S$ once or twice. The removed mask has zero hits. The unnormalized cut loss is therefore $`-r(r-1)`$ by $`g(j)=(j-1)(j-2)/2`$. This sign survives every choice of positive scales. Restoring $C$ gives a genuine tie on the very same test.

**An odd cycle gives a clique decomposition.** Fix a starting vertex $a$ on a simple odd cycle and put $`W_a=C`$, $`W_i=C+2l_i+2l_a+4b_{ia}`$ elsewhere. Direct expansion gives

```math
 \frac{W_i+W_j}{2}=
 \begin{cases}
 P_{ij}+b_{ij} & a\in\{i,j\},\\[0pt]
 2P_{ija}-P_{ij}-b_{ij} & a\notin\{i,j\}.
 \end{cases} \qquad (2)
```

Sum (2) along that cycle with alternating signs starting positive. Interior values cancel and the two ends give $C$. In each term, after expanding $`b_{ij}`$, **either sign** uses coefficients at most the corresponding multiplicities in $`B_{ij}`$. Subtract this representation of $C$ in (1). Each used edge appears once, so all remaining mask coefficients are nonnegative. This proves membership in $K$ with an actual decomposition. No inference about intermediate arrays in the free gap is needed.

## One literal per bit

Number $M$ possible edges from zero. Put $`w=\lceil\log_2(8r^3+1)\rceil`$ and $`s_e=2^{(2e+1)w}(1+2^w)`$. Put $C$ in the negative field and all positive summands in the positive field. Each bundle has at most $`4r`$ masks counting multiplicities, and each entry is at most $`4r^3`$. There is no carry between blocks. The low block holds $`3P_p`$ and each other pair of adjacent blocks contains two identical copies of an edge contribution. Thus a constant or a literal controlling one edge supplies each individual bit. A nonzero bit of the bundle reads that literal back, including in the presence of cancellation in the decoded integer. For the family below $`M\le3r`$ and

```math
 (2M+1)w \le (6r+1)6r\le d^2\le dJ,\qquad d=\binom{3r}{2}.
```

The last bound follows already from the definition of $`U,J`$ in the model. Pad with zeros. Printing the strings and all block locations uses polynomial work and bits in $n$, since the length $N$ itself is polynomial. There is no randomness in the printed entries. The means above are exact integers. The two copies will also keep the reflected location affine in the literal variables for consecutive fields.

## The restriction

Take $`m\ge3`$ segments around a ring and $`h\ge2`$ bits $`z_{ij}`$ per segment. Write $t$ for the smallest odd integer at least $h$. Each segment has the following paths with common terminals and otherwise disjoint internal vertices.

* A path of length $t$ has its first $h$ edges controlled successively by the segment bits. Any final extra edge is constant one.
* For each bit add one two-edge path controlled first by its complement and then by constant one.

There are $`m(t+h)`$ vertices and $`M=m(t+2h)`$ potential edges. Require $`m(t+h)\le2r-1`$. A complete odd path is present precisely on all ones, otherwise one or more complete even paths are present. Unfinished paths do not connect the terminals. Taking one complete path per segment gives a simple cycle containing the first ring vertex $a$. Its parity is

```math
 G(z)=\bigoplus_{i=1}^m\prod_{j=1}^h z_{ij}.
```

If this is even, color the ring terminals consistently starting at $a$ with sign $`+1`$, then extend along each complete path. Any pieces broken by missing edges have at most one terminal per piece and can be colored separately. If it is odd, the cycle gives (2). Thus the entire cube maps to exactly the two promised sides, every bit of $z$ is visible, and each physical input bit is constant or a literal.

## A common unrestricted payment on these same strings

On each odd row choose the long path when complete and otherwise the short path for the first zero, always starting the cycle at $a$. On each even column choose the coloring $c$ just described. For edge $`e=ij`$ let $`u_e`$ be its alternating sign in the row cycle, zero off it. Let $`v_e=(c_i+c_j)/2`$ on the column. This is zero for every present column edge. Choose one distinct bit displaying each edge that can switch. Its directed $1$ to $0$ rectangle supports $`u_e v_e`$. Constant edges contribute zero. For all row and column choices simultaneously,

```math
 \sum_e u_e v_e=c_a=1 .
```

This is the alternating walk identity again. It gives at most $M$ signed ranks and $`E=0`$. It is recursive in segment order, since the next starting sign changes exactly on a long complete segment. The signs and colors use polynomial work per string. A lower argument that forbids all such payments on this restriction has lost a hypothesis.

The same products apply at [both scales](../../../../MODEL.md#pay-for-one-common-decrease). On a paid rectangle the old term is $`AB`$, with $`A=B=1`$ for Hamming and $`A,B\ge2`$ the two tail factors for the reflected squared distance. Put $`c=1`$ or $2$ respectively. Extend both factors by zero off their sides. At every common $`0\lt\epsilon\le c^2`$ replace the term by

```math
 \frac{(A+c u_e)(B-\epsilon v_e/c)}2+
 \frac{(A-c u_e)(B+\epsilon v_e/c)}2
 =AB-\epsilon u_e v_e .
```

Both products are nonnegative. Keep every other term. This costs at most $`2N+M`$ nonnegative products for the shifted table, with $`O(N)`$-bit tail factors before inserting the shift. A rational shift adds its own bit cost. This is an upper bound on the restriction alone. On the full grid there need be neither a common starting vertex nor any such choice of colors or cycles.

## Checks and antecedents

The padded quadratic and opposite-pair idea uses [TUPLE, sections 1–2](https://github.com/amcnamara/research-complexity/blob/62949a1255ed33e6d2fb64d7ab9d9cf2edfa3f74/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple-budget/rounds.md). There the aim is preserving a cube after affine comparisons. Here (2) gives signed **coefficients** that fit under positive masks, enabling the negative term in (1). The alternating payment is the elementary incidence-space witness for odd cycles. The common decrease and reflection use [the sprint model](https://github.com/amcnamara/research-complexity/blob/60b6b17981fd40c7e2126f7d24a3fea628649d0e/programs/geometric-complexity/sprints/clique-cut-separator/MODEL.md). No priority or independent verdict claimed.

[Cycle.lean](Cycle.lean) verifies the pinned coefficient, both scalar identities (2), the alternating sum for every odd closed walk given its values, and the two-product identity. The five printed declarations use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 at trust zero. Packing, coefficient domination, signs and factor assembly are by hand. [cycles.py](cycles.py) checks the packed integer arrays and coefficient subtractions for 63 anchors on odd cycles of lengths three through fifteen, the full $`m=3`$ examples at $`h=2,3`$ including 54,880 payments, and 144 splits including shift $`2^{-257}`$. It uses the occupied blocks without allocating zero padding. The sprint controls separately passed all 87,380 short reflected pairs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect
python3 -B "$d/cycles.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cycle.lean")
```
