# Sharp ordinary loss at table width

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author result.** Write $`m=rk`$, $`d=m^2`$, $`k\ge2`$. Let $`M=M_k`$ be the one-selector face of the fixed guarded body. At a uniform pair of words common to every label, take the equal mixture over labels of their chosen preimages. Write $Z$ for the **mean number of inequalities with strictly positive slack** at that mixture. These inequalities disappear on taking directions at the point. Use $`t=\mathrm{xc}(T_0)`$ for the optimum of the resulting projected cone as in [Cones, Section 1](cones.md#1-the-same-ordinary-subproblem-for-both-minima) at `821d6d25cf082cae16f37b7feefabec583a4c968`.

For **any** $b$-inequality extension of $M$, including the active restriction of an arbitrary guarded lift, and **any** choice of atom preimages, for every integer $`h\ge2`$,

```math
 pd\le h(h-1) Z+h\,4^{-h} b,\qquad Z\le b-t.                           \qquad (1)
```

In particular, with $`B=pr^2 4^k`$ the table width, we get

```math
 Z\ge pr^2+\frac{B-b}{(k-1)4^k},\qquad
 \mathrm{xc}(K_k)-t\ge\mathrm{xc}(M)-t\ge pr^2.                          \qquad (2)
```

Use $`h=k`$ and $`\mathrm{xc}(M)\le B`$ for the last conclusion. A minimum guarded lift at $`p=m`$ therefore loses at least $`pr^2-O(d/((k-1)4^k))`$ on average by its size bound $`B+O(d)`$. The explicit active table lift attains $`Z=pr^2`$ at $`b=B`$ since one pattern entry per table is positive. Neither the ordinary body nor cone optimum is assumed to equal its explicit count.

## 1. Counting with the fraction of anchors

Use both parities of the [visible mask inequalities](../mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. For each position $`(a,b')`$, parity $e$ and mask $`\nu`$, the reading on atom $`(j,x,y)`$ is the indicator of $`(x_a,y_{b'})=(\nu_j,\nu_j\oplus e)`$. Each is tight somewhere, so choose nonnegative certificates on the entire lift restricted to the active face. Use total mass normalized by dividing by the number $`2^p`$ of masks and $`4^m`$ of word pairs. Total demand is $`pd/2`$.

For one contributing inequality use $u,v$ for the numbers of left and right positions in its certificate rows and $l$ for the number of labels with positive atom support. Write $z$ for the fraction of common word pairs hitting at least one of those supports. The contribution is at most

```math
 uv\frac l{2^l}\min\{z,2^{-u-v}\}
 \le \frac12\left(h(h-1)z+h4^{-h}\right).                              \qquad (3)
```

Indeed only one parity per position is possible at any supported atom, and all $l$ mask bits there are fixed. At each represented label $`u+v`$ values are forced, and its support is contained in the union measured by $z$. Each contribution is bounded by one. Unused inequalities also obey the rightmost bound.

For the last inequality use $`2l\le2^l`$. If $`u+v\le2h-1`$, then $`uv\le h(h-1)`$ by integrality. Otherwise put $`u+v=2h+j`$. We have

```math
 uv\le h^2+hj+\lfloor j^2/4\rfloor
 \le h^2+hj+\binom{j}{2}
 \le h(h-1)+h2^j .
```

The middle estimate holds also at $`j=0,1`$. The last is strict at $`j\ge2`$ since $`h\ge2`$ and $`2^j\ge1+j+\binom{j}{2}`$. Bound the first term times the minimum by $`h(h-1)z`$, and the second by $`h2^j 2^{-2h-j}`$. Summing (3) gives (1) since the $z$ values sum to $Z$. The cone inequality is the earlier projection argument.

The same proof for only the diagonal parity gives $`pd/2\le h(h-1)Z+h4^{-h}n`$ when a list of $n$ rows suffices for that parity. In particular a list of $`O(pd)`$ forces $`Z=\Omega(pd)`$ by choosing a sufficiently large fixed $h$. [The near-minimal list result](masks.md) at `d260543454b116f929afda70eeb3f32659321733` gives a positive payment conclusion under a stronger size condition.

## 2. Rigidity at the sharp count

Suppose $`b\le B`$ and $`Z\le pr^2`$. Then necessarily $`b=B`$ and $`Z=pr^2`$. For this section the following hold.

1. Up to positive scaling every inequality on the chosen atoms is the indicator of a subcube at a single label, fixing exactly $k$ bits in each bank.
2. At least one of the two sets of positions is a full block of the original partition.
3. Actual affine payments on this section require $`\gamma\ge2^k/(4k)`$. No lower bound on box size is needed.

**Support and values.** All rows must attain equality in (3) with $`h=k`$. In particular $`l=1`$ or $2$, $`u+v=2k`$ or $`2k+1`$, and $`z=2^{-u-v}`$ because both terms in the last estimate have positive coefficients. Since $`Z/B=4^{-k}`$, every row has $`u=v=k`$. At each represented label the support is the entire forced subcube. For two labels the subcubes must coincide by the union bound at equality. The certificate uses the inequality on all $`k^2`$ positions with their forced parity and **every** compatible mask. Every positive product of multiplier and slack equals one since the capacity is attained. Hence each slack is constant on its positive atom support and the rectangles partition the ones.

To rule out two labels, fix one supported atom, one of the positions and its forced parity. Choose the mask with the necessary bit at its label and the opposite bit at every other label. Any rectangle covering this one has just one represented label, since its represented labels would otherwise force identical bits. Such a rectangle covers the one for every choice of the other bits. This precludes a two-label rectangle at the original atom and position. This argument also covers $`p=1`$, when there is only one label from the outset.

**Testing the partition against fractional tables.** Fix one inequality with label $j$, sets of $k$ positions $U,V$ and assigned words $`\xi,\eta`$ there. Suppose each set meets at least two original blocks. Fix $`a\in U,b'\in V`$. Choose $`c\in U`$ in a different left block from $a$, and $`d'\in V`$ in a different right block from $`b'`$.

Construct a feasible fractional point at label $j$. Inside each block keep all unselected bits zero. Its selected bits have their assigned values flipped together by a fair bit. In each opposite table take identical flips, except between the blocks of $`c,d'`$ where they are opposite. This has consistent full marginals at every block. At each selected pair exactly one parity is possible. Along the row of $a$ and column of $b'$ this is the assigned parity. At $`(c,d')`$ it is reversed.

Use the target mask row at $`(a,b')`$ with its assigned ordered values at $j$. Its value here is $`1/2`$. Take a single lift of this fractional point. Some inequality contributes positively, hence **every** row in its certificate rectangle must be positive here.

* If its label is not $j$, each of its $`k^2`$ positions uses masks with both choices at $j$. Both cells of that parity have to be positive. Thus all its positions must be selected bits since unselected bits are deterministic. By cardinality its position sets are $U,V$. But no assignment of binary values gives the four parities at $`(a,b'),(a,d'),(c,b'),(c,d')`$. Their exclusive or is one.
* If its label is $j$, its assigned bits at $`(a,b')`$ agree with the target. Every shared left position is forced by parity against $`b'`$, and every shared right position by parity against $a$. Thus the two subcubes intersect on atoms. Both rectangles include the target mask row, so the partition forces the contributing inequality to be our original one. Yet that inequality uses a row at $`(c,d')`$ with the forbidden parity.

Both cases are impossible. This proves the second claim. The last step needs exact certificates on fractional points.

**Norm.** A nonzero subcube indicator here has norm $`2^{-k}`$ and mixed sign moment length $`k4^{-k}`$ since just $`k^2`$ components are nonzero. Taking the trace of the recovery identity as in [the earlier pattern calculation](../mf-payment/result.md#1-equal-dimensions-and-counts-different-minimum-norms) at `493207a877e8832fec031aecaccc0f85d7c8e2e9` proves the necessity claimed. This is a section statement. Without a cap on $Z$, width alone does not give the rigidity conclusion.

## 3. What this says about additive excess

For any true minimum the first comparison controls the loss by its ordinary width. In particular the cone deficit cannot be smaller than $`pr^2`$. This lower bound on the deficit does **not** give the upper bound on it needed for a positive additive payment result. The one-bit projected pooling example in [Cones, Section 4](cones.md#4-two-tests-of-a-proposed-reverse-inequality) shows that the difference between body and cone optima can exceed the number lost by a supplied extension. For growing $k$ the scale $`pr^2=pd/k^2`$ remains below the stable requirement of order $pd$.

## Checks

[Loss.lean](Loss.lean) verifies the binomial lower bound, the integer bounds below and above the threshold in (3), the loss at table width with the width scaled by $`4^{-k}`$, and parity cancellation around a cycle. Lean 4.19 gave no axioms for the cycle and only `propext`, `Classical.choice` and `Quot.sound` across the other statements. [loss.py](loss.py) checks 55,506 capacity cases with 33 equalities. In the two-block test, 128 of 1,728 private candidate configurations survive the fractional cell test. All 128 would collide with the original rectangle. The projection, counting hypotheses, equality analysis and general cycle argument remain hand proofs.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-excess
python3 -B "$d"/loss.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Loss.lean")
node graph/github_math.cjs "$d"/loss.md
```
