# How overlap trades against the number of layers

Use the [same total function, proofs and notation](splice.md). Keep $d$ fixed while varying the interval $`[a,a+H]`$ for $`0\le H\le N-a`$. Let $`0\le k\le 2d`$. Ask for a balanced proof cut of overlap at most $k$ for each hole and filled input, and count the distinct gates used for those cuts. Set

```math
t=(k-d)_+,\qquad e=\max\{0,\min(d-t,H-k)\},\qquad (x)_+=\max(x,0).
```

Then the minimum count $s$ satisfies

```math
2^{-8d}q^e\le s\le q^e. \qquad (3)
```

For $`k\le d`$ the exact count is $`q^e`$. The upper bound uses $`q^e N^{O(1)}`$ binary monotone gates **in total** to handle the entire band. Thus a fixed polynomial suffices precisely when $`e=O(1)`$, with this overlap requirement on this family. In particular with no overlap the price is $`q^{\min(d,H)}`$ distinguished gates. Each layer taken separately is easy. When $`H\ge 3d`$ the same estimates need only the hole inputs in the lower bound, as in (1).

## Lower bound

The case $`H\lt k`$ only asks for at least one gate. Otherwise use the filled inputs and vary just the first $`m=e+t\le d`$ message symbols. Keep the others fixed. Apply the same record and splice as in (2). The union of public bits now costs at most $m$ extra, since all of $Y$ is already set. The number of extra label bits is at most $`\min(k,d)`$ by (2) before its last relaxation. The sum is at most $`e+k\le H`$. All rejection tests still apply, so

```math
s\ge \frac{q^{e+t}}{\displaystyle\sum_{i=0}^t{8d\choose i}q^i}.
```

This proves (3), including the sharper lower bound for $`t=0`$.

## Full-cube upper bound when the interval is wide

Take $P$ to contain $4d$ labels. The other side $Q$ contains all remaining labels and a chosen $k$ from $P$. Write $`K=P\cap Q`$. Both sides can use all public bits. Require every local block nonempty on its own side. Handle public overflow or more than $d$ multiple blocks separately. These two tests can also be split across disjoint halves by counting multiples locally and taking the OR over pairs of sufficient thresholds.

For the main test, enumerate $`d-t`$ field values on additional fixed evaluation points outside both the $r$ label points and the $d$ message points. For each tuple use one AND of two local monotone tests, as in the [interpolation construction](splice.md#a-signed-formula-with-this-cut). Each side must have an eligible message matching its own blocks with the specified additional values. Take the OR over tuples. If at most $d$ blocks are multiple then each side has at least $d$ singletons, so the tests are exact. The two messages agree on at least $t$ common singleton positions as well as the $`d-t`$ additional points. Interpolation forces one common message. Conversely a global witness supplies the tuple. This works on the full cube. It gives (3) when $`e=d-t`$, with fixed $P,Q$.

When $`k=2d`$ there is a single product in the main test. The source formula can thus be rewritten to a small monotone formula, even with this particular balanced cut, by duplicating $2d$ label checks. This is an explicit bypass of the lower bound for small overlap.

## Narrow intervals

For $`e\lt d-t`$, exploit the actual weight on the band. Keep the bypass tests and the nonempty requirements. OR together the following choices in parallel, using monotone ANDs and ORs throughout.

1. Choose sets $P,Q$ of the sizes above covering the labels, with $k$ shared positions. We will be able to choose the shared positions among singletons on any positive needing the main test.
2. Fix an order of field elements. For each row $i$ choose a proposed size $`s_i\in\{1,2\}`$ of its $W$ list and rank $`1\le j_i\le s_i`$. On each side require the local message symbol at row $i$ to appear in that row of $W$, with at least $`j_i-1`$ marked entries before it and at least $`s_i-j_i`$ after it. These monotone tests are included with eligibility in the local interpolation calculation.
3. Choose three nonnegative integer thresholds $`B,U,V`$ on the numbers of ones in $Y$ together with padding, in blocks $`P\setminus K`$, and in blocks $`Q\setminus K`$, respectively. Use all choices with $`B+U+V+k+\sum_i s_i=a`$. Require the public threshold and test each private threshold only on its own side.
4. Enumerate $e$ extra evaluations as before. For each choice take the AND of the two local tests including the corresponding thresholds and extra evaluations.

For soundness suppose neither bypass applies. All blocks must be nonempty. Let $u,v$ be the messages produced by the two sides. If they differ in a message symbol then the corresponding $W$ row must have strictly more than $`s_i`$ entries. At exactly the proposed size the rank specifies one element. If their evaluations differ at a shared label then that block must be multiple. Each such disagreement costs at least one extra input bit in a disjoint group above the minima of step 3. Their combined number is at most $H$ since the input weight is at most $`a+H`$. The polynomials agree at $e$ extra points and at least $`d+k-H`$ of the message and shared points. As $`e\ge H-k`$ in this case, this gives at least $d$ agreements and forces $`u=v`$.

For completeness suppose an eligible message fits and both bypasses fail. Choose the $k$ shared positions from at least $7d$ singletons, give the true row sizes and ranks, and take the witness's extra evaluations. The actual three counts sum to at least $`a-k-\sum_i s_i`$. This last quantity is nonnegative for large $N$. Lower some of the counts to get the required threshold sum. All tests pass.

There are at most $`2^{O(d)}(N+1)^3`$ choices before the extra evaluations. Local thresholds have polynomial monotone DAGs, for example by updating all prefix thresholds using the last bit. Every AND of the two sides uses one balanced left child on any hole or filled input it accepts. On these inputs the local nonempty checks use all the assigned labels. They can all take the same sets, sizes one and ranks one, and the same three thresholds

```math
B=a-r-d,\qquad U=4d-k,\qquad V=4d.
```

In particular the padding decrease on filling the holes compensates exactly for the increase in $Y$. Only the $`q^e`$ evaluation tuples need distinct chosen left gates. Other choices are still charged in the total size bound. This proves the upper estimate without assuming that the two sides can exchange a message during evaluation.

For any other single layer in the band, replace $a$ in step 3 by that layer's weight and take $`H=k=0`$. The construction again uses disjoint label halves and polynomial size. All choices are implemented simultaneously by a deterministic circuit within one layer or interval. There is no distribution over wirings.

The estimates also hold with $d$ chosen independently in $`1\le d\le (\log_2 N)/8`$ for sufficiently large $N$. Here $`2^{8d}\le N`$, the size estimate for the signed formula remains below $`N^5`$, and $`q=\Theta(N/d)`$. In particular polynomial factors in (3) cannot absorb an unbounded exponent $e$.
