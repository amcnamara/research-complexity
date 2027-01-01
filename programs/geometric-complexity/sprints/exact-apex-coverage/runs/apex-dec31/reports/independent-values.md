# All comparison values can be independent at linear overhead

**Limit of the [boundary pair criterion](boundary-pairs.md).** Given *any* exact cover on $`k\ge3`$ positions with $g$ physical maxima and $s$ physical gates, another exact cover has $`2g+4`$ physical maxima and $`O(s+1)`$ physical gates. Its maximum values are independent modulo raw linear forms **even on the simple wall of the empty label alone**. All this refers to actual values, without either height reading. Consequently a large fraction of dependent values cannot be required of all small presentations if small covers exist. The construction says nothing about the number of such values in a true comparison minimum.

Use the [exact model](../../../SPRINT.md) with raw signed real prices and zero. Count all binary additions and maxima once with arbitrary reuse, including discarded gates. A simple wall has one zero gap $`a-p(x)\cdot y`$ and all other gaps positive, with singleton and distinct pair indicators $`p(x)`$. Require a physical nonpoint maximum face at each such price away from proper within-wire equality cuts. There is no output.

## Two copies

Choose two different raw pair coordinates $u,v$. Put

```math
       T_+=[u]_+,\quad T_- = T_+-u,\quad V=[v]_+,\quad
       X_\pm=\min(T_\pm,V).
```

Here $`[z]_+=\max(z,0)`$. These use four comparisons including both minima. Use signed wire pairs as in [the wall table](wall-rank.md), reversing signs by swapping slots. Each signed comparison uses just one physical maximum. Its first slot equals the signed output plus an earlier linear combination, so independence of signed columns is equivalent to that of physical maximum columns by a triangular change with nonzero diagonal. A negated comparison for a minimum has diagonal entry minus one.

Number the old physical gates, additions included, from one through $s$ in topological order. Set $`Q=2^{2s+2}`$. In each of two copies keep every sum. At a maximum in position $i$ with the copied inputs $L,R$, use

```math
                  \max(L+2^{8i}Q X_\pm,\ R+2^{9i}T_\pm).                \qquad (1)
```

All multiples for a copy use just $`2s+2`$ initial doublings and at most seventeen more per position, on signed pairs. Each sum, shift and cross comparison then costs a constant number of physical gates. The same copied wire feeds every use. No multiplication of two price-dependent quantities is used.

At $`u\lt0`$ the plus copy has no shifts on a neighborhood. At $`u\gt0`$ this holds for the minus copy. Thus on every open generic patch the first old bend survives in at least one copy, or an earlier physical bend has already supplied it. The hyperplane $`u=0`$ contains no simple wall, since the gap normal always has height one. The closed locus of positive exposed height width, a finite union of simultaneous vertex attainments, also covers limiting prices. Arbitrarily small margins, shared last suppliers and irrelevant breaks are allowed. The argument needs exact coverage in the supplied graph.

## Independent changes on one wall

Take height zero, singletons all $`-3`$ and all pairs other than $u,v$ zero. For $`|u|,|v|\lt 2`$ this gives an open part of the empty wall in this plane. Indeed the sum of positive pair prices is less than four, and a label using a pair has singleton contribution at most $`-6`$. The four initial columns are independent modulo raw forms. Across $`v=u\gt0`$ and $`v=-u\gt0`$ only the respective minima change slope locally. After their coefficients vanish, varying across each coordinate axis eliminates the other two coefficients.

Order the plus copy before the minus copy. To test each copy take $`u=1`$ or $`u=-1`$ respectively. Put $`z=Qv`$ and at a maximum in position $p$ use the interval

```math
                        \tfrac34\,2^p\le z\le\tfrac54\,2^p .           \qquad (2)
```

Then $`0\lt v\lt2^{-s}`$. All four initial signals are affine there. The opposite copy equals the original graph. Its values are affine throughout this interval because the difference of any two original branch forms is $`a+bv`$ with integral $a,b$ and $`|b|\le2^s`$. The coefficient bound follows by doubling at sums from raw nonnegative coordinate slopes. Such a difference cannot have an isolated root in the indicated range. This is needed for the second copy even if the first has many extraneous breaks elsewhere.

For the active copy $`T=1`$ and $`QX=z`$. With $`W=2^p`$, each copied signed value at position $i$ through $p$ has magnitude at most $`3W\,256^i`$. Raw magnitudes are at most $`3W`$. Divide a gate by $`W\,256^i`$. Each earlier input has magnitude at most $`3/256`$, and the two shifts at a maximum become $`z/W`$ and $`2^i/W`$, both at most two. This proves the bound at either operation.

For $`i\lt p`$ the left shift exceeds the right by at least $`1/4`$ in these units. All prior choices in this copy are therefore strict and fixed. At $p$ the gap is negative at the lower endpoint and positive at the upper one. Both arms are affine there, so this column has a genuine bend where every earlier column is affine. This proves independence one column at a time, over the reals and hence over the rationals. Even relations on a dense sample would extend to these tests by continuity.

## Scope and verification

Compared with [boundary pairs](boundary-pairs.md) at `cf27f53e7bed6f344096f1d4555bdf756d100ce0` and the [two-sided shear](../tickets/ac-subtract-span/shear.md) at `4c39ead3a19d7b08f3add3036c3397481c70ede2`. The shear tests loss in a convex readout. Here every comparison, including the extra four, has its own independent change on one wall. The two copies use the old graph on complementary half spaces. No assertion of pruning irredundancy, survival after projection, low loss for exact subtraction or novelty follows. In particular linear overhead can destroy a hypothesis useful on a minimum. Neither this example nor a precise approximation resolves $L(k)$.

[Lean](IndependentValues.lean) checks the normalized magnitude induction step, strict signs and the midpoint contradiction for a putative dependence at two prices equidistant from the crossing. Three Lean 4.19 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Realization, coverage, independence and physical cost are written supervisor proofs pending independent review.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/IndependentValues.lean")
```
