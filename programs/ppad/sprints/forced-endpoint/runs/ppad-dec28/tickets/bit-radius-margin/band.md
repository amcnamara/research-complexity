# A row per short witness

Here is the reverse map into the [signed box problem](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/result.md#problem) with polynomial side and a supplied triangle. It uses [the paired representation for two unlisted ports](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md#an-exact-classification) as a starting point. That representation fits one or two active words in one potentially very large box. Here there is no cap on their number beyond the word space. The side is 36. The word length determines the coverage radius. All logarithms are binary.

## Two descriptions of one bit

Take a labelled graph of width $`a\ge1`$. Acyclic two-input Boolean circuits describe the two proposals and one label per vertex. Use the [mutual-edge convention](../../../../../../CONTROL.md) with a valid zero source. Exactly the nonzero vertices having one incidence count as answers. Let $E$ count them. Sinks outnumber other sources by one, so $E$ is positive and odd. Every answer has label $b$. The common first bit at locality 12 is a special case, with $`O(a)`$ gates after expanding its bounded truth tables.

The additional circuit on $`m\ge0`$ bits prints an active flag and a tag. Its active set $U$ has size $`L\ge1`$. Every active tag must equal $b$. Nobody supplies a member of $U$. There is no need for a map from active words to graph answers. On mixed or inconsistent inputs no correctness is required. Let $f$ be the combined gate count of all circuits before the construction.

## Global graph and blank rows

Use $`h\ge2`$ tag bits, with $`h\ge m`$. Set

```math
 M=2^m,\qquad J=2^h-1,\qquad V=2^{a+h},\qquad
 S=36,\qquad t=2V+2,\qquad W=36t,\qquad R=M .
```

Use [the copied placement](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#replication-with-a-single-external-source) **before** adding its public pair. To recall its hypotheses and accounting, tags $`0,\ldots,J-1`$ use the graph, swapping proposals at odd tags. Loop the unused tag. Join the vertex with old address zero at each odd tag to the zero of the next even tag by overriding the two missing incidences. The overrides are reciprocal and destroy no mutual edge. This leaves the single distinguished source at tag zero. Every other old endpoint is copied $J$ times and carries its old label. Its orientation can change.

Each nonzero graph vertex $v$ has two possible track columns in the half specified by its label XOR its new source status. They are $`2v`$ and $`2v+1`$, with $`t+2`$ added on the right. A nonzero sink has one incoming track ending at the bottom and a nonzero source one outgoing track beginning there. Transit tracks join. The source at zero uses the fixed bottom inlet. An edge out of $v$ uses horizontal row $`v+1`$, with vertical tracks to the bottom. The [tile argument](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#graph-and-placement) gives one full face per other endpoint and zero extra faces on wires, crossings, turns and the inlet. These conclusions include detached components. The largest routing row is at most $V$, so the full width of rows $`V+1,\ldots,2V+1`$ is blank. Vertex labels on the common boundary with this region are $2$.

Thus there are $`JE`$ faces so far, all in charged bottom boxes, all voting $b$ by literal half XOR negative sign. Write $`d_*`$ for the right sum before adding the rows. Then $`2d_*-1=(2b-1)JE`$. The original graph provides total charge one. The witness circuit alone would give charge zero.

## Insertions and exact distance

Number box rows from zero at the bottom. In right box $`(t,V+1)`$ use local coordinates $`(16,16),(17,17)`$ to mark vertices $`0,1`$ respectively. The cell with the first vertex as its southwest corner has counterclockwise words $`021,012`$ on its two triangles. They vote zero and one. They are the entire component on their shared diagonal and give no charge. Supply the lower triangle. Its address and both labels on the diagonal depend only on public sizes. Neither this answer nor its mate has to give the correct vote on both sides.

For each $`0\le i\lt M`$ reserve row $`r_i=V+2+i`$. It exists since $`M\le V`$. If the word $i$ is active with tag $z$, put $`z,1-z`$ at

```math
 (W,36r_i+17),\qquad (W,36r_i+18).
```

Otherwise leave that row blank. Unspecified labels remain $2$. Each such vertical edge creates one left face with word $`(2,z,1-z)`$ and one right face with word $`(z,2,1-z)`$. The right contribution is $`2z-1`$, the left its negative. They both vote $z$. Every full face needs an edge with endpoints $`0,1`$ in some order. The new markings are separated from one another and from the routing region, so no other faces occur. Each active row charges exactly the two seam-adjacent boxes with signs consistent with their respective halves.

The only neutral occupied box is the public one. On the right, every active row has a charged box in its very column. All earlier charges are in row zero, at distance at least $`V+1`$. Thus the **exact** distance to a same-half charge is

```math
 1+\min U\le M=R.
```

A single active word in the last slot uses the full radius. The reduction computes no minimum. With $U$ empty coverage would fail. Inactive words contribute no votes at all.

## Signed and unsigned counts

Call the final right sum $d$, and write $T$ for the total number of full triangles. The inserted signs and the two public votes give

```math
 \begin{aligned}
 d&=d_*+(2b-1)L,\qquad &2d-1&=(2b-1)(JE+2L),\\[0pt]
 T&=JE+2L+2,& V_b&=JE+2L+1,\qquad V_{1-b}=1,\\[0pt]
 \mu&=\frac{JE+2L}{JE+2L+2},&
 1-\mu&\le\frac{2}{2^h+3}.
 \end{aligned}
```

In particular $`[d\gt0]=b`$. Even $`J=3`$ gives at least $`5/7`$. To enforce any fixed $`0\lt\gamma\lt1`$ take $h$ above a suitable constant. For an inverse-polynomial threshold with denominator eventually at least two, the same choice works with fixed padding for exceptional sizes. The two members of the public component **exclude** exact unanimity.

## Radius and printed cost

Use $`h\ge 2^{\lceil\sqrt m\rceil}`$. This is an integer computation using a ceiling square root. Since $`\log t\ge h`$,

```math
 R=2^m\le 2^{(\log\log t)^2},\qquad R\le V\lt t-1.
```

This prints a legal integer without evaluating a floor of an irrational quantity.

For a queried vertex compute row, column and offsets by division by 36. The new row index is tested by subtraction of $`V+2`$ and a range test against $M$. Its low $m$ bits feed a single copy of the witness circuit, with the empty word allowed when $`m=0`$. Test the two seam offsets and the fixed diagonal by equality to constants. These tests take $`O(a+h+m+1)`$ gates. On all earlier rows use the [original circuit](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#length-and-radius-together). It recovers the potential owners of a column and a row by removing offsets and checking the two proposal compositions and the label a constant number of times. The tag and reversal tests, arithmetic on column numbers, division by the constant tile side, and table selection all cost $`O(a+h)`$ extra gates. At shared vertices the two prescriptions agree. Use the usual exterior override.

More precisely write $`\ell`$ for binary length with $`\ell(0)=1`$. Give every gate a four-bit truth table and two earlier-wire indices, with two constant wires. For $g$ gates, coordinate input count $`i=\ell(2W)+\ell(W)`$, and $`w=\lceil\log(i+g+2)\rceil`$, the total length including the triangle address is

```math
 \begin{aligned}
 H&=2(\ell(36)+\ell(t)+\ell(R))+3,\\[0pt]
 N&=H+i+g+2+g(4+2w)+2w+(i+1),\\[0pt]
 g&=O(f+a+h+m),\qquad N=O((f+a+h+m)\log(f+a+h+m+2)).
 \end{aligned}
```

The geometry uses a unary length, zero and binary digits for each integer. Circuit input and gate counts use unary with terminators. In particular $`\ell(R)=m+1`$, $`\ell(t)=a+h+2`$, and every coordinate bit is charged even if unused. A uniform writer generates this gate list in time polynomial in the input and these field widths.

Take $h$ to be the maximum of $2$, $`a+f+m+2`$, $`2^{\lceil\sqrt m\rceil}`$ and any needed fixed constant. If the two descriptions have combined length $n$ and $`m\le\lceil\log(n+2)\rceil^2`$, then $`h=O(n+1)`$ and $`N=O((n+1)\log(n+2))`$. For $`m=O(\log^2(n+2))`$ with an arbitrary fixed coefficient, the output is still polynomial, with a coefficient-dependent exponent. With the stated choice of $h$, $`N=O(h\log(h+2))`$ and $`N^\alpha=o(h)`$ for each fixed rational $`0\lt\alpha\lt1`$. Hence $`\mu\ge1-2^{-N^\alpha}`$ also holds, increasing the constant minimum if necessary.

**The cost when there is no short witness.** If the extra circuit merely checks every $a$-bit vertex for being an endpoint other than zero and returns its label, then $`m=a`$. For a locality-12 graph $`f=O(a)`$, so this version uses $`O(2^{\sqrt a}(1+\sqrt a))`$ printed bits. The choice $`R=2^a`$ forces $`\log t\ge2^{\sqrt a}`$ by the cap. This is a quantitative comparison. It is not a polynomial reduction at unrestricted graph width.

## Verification

[Band.lean](Band.lean) proves that the rows fit, the distance estimate from the support, the effect of active signs, the population identities and a rational margin test. Its five `#print axioms` reports use at most `propext`, `Classical.choice` and `Quot.sound`. The input hypotheses include the incidence and count formulas of the base layout. The placement and cost bounds are hand proofs.

[band.py](band.py) uses the [pinned copy audit](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/copies.py) and its pinned tile code. It inspects all physical faces of the possible two-box row patterns. The left seam port starts at perimeter index 53 and its reversed right traversal at 126. The replay verifies the old layout on all four-vertex partial injections with valid source, both common bits and tag widths two and three. In the free rows it tests all nonempty active masks for $`m=0,1,2`$ and four masks for $`m=4`$. It checks the actual support, charges, exact nearest distance and total votes. These 3,588 combinations have 49,668 full faces, including two spare faces per instance. There are 624 instances using all of $R$ and 156 reaching the top box row. The 156 underlying layouts have 13,364 crossing tiles. The finite tests use the radius inequality directly, allowing smaller tag widths than the sufficient general formula. They give no independent review credit.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-radius-margin
python3 -B "$ticket/band.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Band.lean"
)
```
