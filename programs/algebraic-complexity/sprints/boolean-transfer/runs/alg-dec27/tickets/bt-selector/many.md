# How much does a failed common cut cost?

The [three-branch proof](three.md) charges every direction once. This note quantifies what remains of the argument when there are more addresses. It also gives a direct separation between the two tests used in this ticket.

## More addresses

Fix $`p\ge3`$ distinct selector settings and prescribe odd branches on projected data as in (5). Impose no conditions elsewhere. Let

```math
 D=\dim\sum_i R_i,\qquad R=\sum_i\dim R_i,\qquad
 T=\min\left(\left\lfloor D/2\right\rfloor,\left\lfloor R/5\right\rfloor\right).
```

For every realization with $g$ binary ANDs, free affine operations and reuse,

```math
 g+1\ \ge\ D-\left\lfloor\frac{(p-3)T}{p}\right\rfloor .
 \qquad (9)
```

One may also use any subfamily. For disjoint data, $R=D$, so $`g+1\ge\lceil (4p+3)D/(5p)\rceil`$. This includes $`\lceil 19D/20\rceil`$ at four addresses. It gives $D$ at three, without any disjointness condition. The argument below allows the data retained for the final degree test to differ between branches.

## Keep a bit where the plane is present

In (7) allow each branch its own stored data $`z_i`$ of length $`h_i`$, initially empty. Keep the common residual space $V$, initially all data. Start at $`W_i=R_i`$. There is no need to remove the common intersection now. A processed wire still has one residual slope on $V$ and in each branch an offset computed by an affine combination of the stored bits and previously kept gates on those bits. The number of kept gates is the same in every branch. As before, the projected truth table in branch $i$ must be odd on the stored bits together with independent measurements for $`W_i`$.

Keep residual rank-zero gates on the stored bits. The rank-one cut and every successful rank-two cut in [the previous proof](three.md#eliminate-or-keep-one-gate) work verbatim with $`z_i`$ in place of $z$. The projection argument (8) is internal to a branch, and both gate replacements still have identical residual slopes across branches.

Suppose that at a rank-two gate with residual port plane $U$ no nonzero combination admits a common constant. Write $`r_i=\dim(W_i\cap U)`$ and say a branch participates if $`r_i\gt0`$.

* At least three branches participate. With only two, conflicting preferences on all directions would require both to contain the whole plane. Two linear preferences must agree somewhere nonzero.
* Each of the three directions must occur at least twice. Thus with $l$ lines and $j$ full planes among these intersections we have $`l+3j\ge6`$ and $`l+j\ge3`$. In particular $`\sum_i r_i=l+2j\ge5`$.

Restrict the common residual space to $V'$, the joint kernel of the two slopes. Discard the current gate and give each participating branch **one new stored input bit**. The old data in each branch are recovered as $`v=v'+e_1 u_1+e_2 u_2`$, where $`v'\in V'`$. Here $`u_1,u_2`$ are the two chosen slope values on $v$, and $`e_1,e_2`$ lift their unit vectors. The ordered basis of $U$ may vary by branch. Every older wire retains its common slope on $V'$ once the two values are specified by affine combinations of stored wires and bits. The following choices suffice.

1. If $`r_i=2`$, use the two port slopes as basis. Fix the **first port**, including its offset, at its preferred value, and take the slope value of the second as the new bit. Thus $`u_1`$ is the preferred constant plus the old first offset. This keeps oddness by the preferred-side calculation.
2. If $`r_i=1`$, take the second basis direction along the intersection line. Choose the first outside that line. Set the corresponding first **port combination** to zero, accounting for its offset, and take the second slope value as the new bit. This first cut preserves the entire projected image.
3. If $`r_i=0`$, set both port values to zero. This is possible without affecting the projected image since the two slopes are independent modulo $`W_i`$. No stored bit is needed.

Every nonzero combination of the two ports is a single port or their sum. Therefore in all cases their product is affine in the stored wires and bits after these choices. This is why giving a bit to a branch requires no additional gate. The branch-specific substitutions are used in the lower-bound proof only.

To see explicitly that no multiplicities have entered, fix the old stored bits. The old measurements restricted to $V'$ have rank $`\dim W_i-r_i`$. For rank two the new bit distinguishes the two second-slope values on the retained side, and for rank one it distinguishes the two values of the intersection form. In either case it is read back from the old measurements. For each such value, the remaining independent measurements on $V'$ parametrize the residual affine image bijectively. At rank zero they already parametrize the whole image. This proves the invariant for the new product of stored and projected coordinates.

## Accounting

Let $a$ gates be discarded, $t$ of them by the two-direction rule. Let $q=g-a$ be kept and $`d=\dim\sum_i W_i`$ the final residual rank. An ordinary cut loses at most one joint dimension. Every failed plane lies in the joint row space, so its removal loses exactly two. The individual residual ranks decrease on that step by $`\sum_i r_i\ge5`$ in total. Thus

```math
 D\le a+t+d,\qquad 2t\le D,\qquad 5t\le R,\qquad
 \sum_i h_i\ge3t .
```

At the end the common residual slope $u$ of the output lies in every $`W_i`$. Every $`W_i`$ must equal the span of $u$. Indeed any further independent coordinate would double the accepted count. Thus each individual residual rank equals $d$, either zero or one. The output in branch $i$ has odd weight on $`h_i+d`$ coordinates and is computed there with at most $q$ ANDs. Hence $`h_i+d\le q+1`$ by the elementary degree bound. Summing over addresses gives

```math
 pD+3t\le p(a+t+d)+\sum_i h_i\le p(g+1+t).
```

Now $`t\le T`$ proves (9), using integrality. No branch is presumed to retain a bit at every failed plane. This last distinction is where an exact $D-1$ lower bound for four addresses remains unresolved here.

## Why three addresses add information

For three disjoint length $k$ products $A,B,C$, consider the completion

```math
 F=A+s(A+B)+t(A+C),\qquad k\ge2 .
```

The cost is exactly $3k-1$ by (5). The universal two-evaluation test (2) gives exactly $2k$ as a lower bound here. Indeed the two parallel evaluations have the same degree $k+1$ part, possibly zero. Their difference has degree at most $k$. Multiplying one evaluation by itself plus this difference gives degree at most $2k+1$ by idempotence. This also covers arbitrary affine input maps applied before the test, affine output additions and products of two linear combinations of translates, by expansion. Equality of the tested degree holds when flipping $s$, since the degree $2k+1$ term is $`t(AB+AC+BC)`$. The gap $k-1$ grows linearly. This example is a linear-time Boolean predicate and the cost comparison survives arbitrary redesign. The conclusion for three addresses uses more of the branch structure than (2) alone.

## Checks

[The script](many.py) tests all 2,048 subsets of the eleven possible types from the plane calculation. Exactly 1,090 block every common cut. They meet both minimum counts above, jointly sharply. Duplicates of a type affect neither existence nor failure of a cut. The script also checks the new storage substitution in 960 seeded examples for each intersection rank, with 1,013 nonlinear offsets altogether. It explicitly recovers the old measurements from the new ones, checks that the projected labels are in bijection, tests parity and verifies the wire slopes. The three-block comparison was checked on all inputs through $k=5$.

[Count.lean](Count.lean) checks the rank-five inference and the summation over addresses. `SelectorCount.rank_five` reports `propext` and `Quot.sound`. `SelectorCount.weighted` additionally reports `Classical.choice` under the [same settings](pair.md#checks). The substitutions and the deductions from the circuit are hand arguments.
