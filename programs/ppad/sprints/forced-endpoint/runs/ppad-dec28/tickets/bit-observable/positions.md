# Many possible last vertices, one constant answer

At each fixed $`K\ge1`$ there are fixed successors on $m$ bits with $`\Omega_K(m^K)`$ possible last vertices on the source path as the predecessor varies. This matches the order of the [feature rank bound](slice.md#rank-bound-for-the-number-of-possible-failures). The answer on the whole family is the free constant zero. The construction concerns the positions of these vertices, with no claim that a separator must identify them.

Always take the two colour outputs to be zero. Every vertex incident with a mutual edge is blue, whether on or off the distinguished path. It remains to check the source and first failure times.

**Locality one.** Use the remaining $`L=m-1`$ bits as a register. Shift in a one at the first coordinate, shifting each old bit to the next position and dropping the last. At chosen time $`1\le t\le L`$, let predecessor output $i$ copy position $`i+1`$ for $`1\le i\lt t`$ and be zero otherwise. The vertex at step $j$ has $`\min(j,L)`$ leading ones. The zero predecessor condition holds, every edge through arrival at step $t$ succeeds, and the edge out of step $t$ fails at position $t$.

## A choice of periods for larger localities

Fix $`K\ge2`$. We need pairwise coprime periods $`p_0,\ldots,p_{K-1}`$ of comparable size such that for some fixed $`\delta_K\gt0`$ there is **no** integer $t$ satisfying

```math
2\le t\le \delta_K\prod_j p_j,\qquad
t\bmod p_j\in\{0,1\}\quad\text{for every }j. \qquad (1)
```

Here is an elementary interpolation argument. For each mixed binary pattern $e$ of length $K$ take the polynomial $`f_e`$ of degree below $K$ with $`f_e(-j)=e_j`$ for $`0\le j\lt K`$. It is nonconstant, and at zero it takes either zero or one. For all sufficiently small positive arguments its value is nonintegral, by continuity and isolation of the roots of $`f_e-f_e(0)`$. There are finitely many patterns. Fix a sufficiently large multiple $Q$ of $`K!`$ with every $`f_e(1/Q)`$ nonintegral.

Set $`D=Q^{K-1}(K-1)!`$, $`X=1+Dn`$ for growing integers $n$, and $`p_j=X+jQ`$. These are pairwise coprime. A common prime divisor would divide $`(j-i)Q`$, hence $Q$, while every period is one modulo $Q$. Write $`M=\prod_j p_j`$. By Lagrange interpolation $`g_e(z)=D f_e(z/Q)`$ has integer coefficients, since the denominators from the nodes divide $`(K-1)!`$.

If the residues in (1) form a mixed pattern $e$, then each $`p_j`$ divides $`Dt-g_e(X)`$ by evaluation at $`-jQ`$. The difference is nonzero because $`g_e(X)\equiv g_e(1)\pmod D`$ and $`g_e(1)/D`$ is nonintegral. Its magnitude is at least $M$. Yet $`|g_e(X)|=O_K(X^{K-1})=o(M)`$. Taking $`\delta_K=1/(2D)`$ rules this out for large $n$. Constant patterns force $t$ to be zero or one modulo $M$ and are excluded as well.

## Fixed rotations and a changing predecessor record

Besides the colour, use a tag $u$, a bit $d$ and two blocks of length $`p_j`$ per period, giving $`m=3+2\sum_j p_j`$. The tag successor is one, the successor of $d$ is zero. In each period $p$, use the two periodic binary functions

```math
a(t)=[t\bmod p\notin\{0,1\}],\qquad
b(t)=[t\bmod p=0].
```

For either function $f$, the intended block at time $t$ has bits $`x_r(t)=f(t-r)\oplus f(-r)`$, with indices modulo $p$. The block starts at zero. Its successor output at $r$ reads $`x_{r-1}`$ and adds the constant $`f(1-r)\oplus f(-r)`$ modulo two. Hence the formula holds along the entire successor orbit. These successors are independent of the chosen stopping time.

On the predecessor side use the inverse signed rotation on each block, gated by the input tag $u$. This costs locality two and restores all blocks on every proposed edge from the orbit. For the tag predecessor take the OR of the $K$ position-zero bits of the $a$ blocks. It is zero at the source and at time one. At later targets up to $`\delta_K M`$ it is one by (1).

Choose any integer $`2\le T\le\delta_K M`$. Only the predecessor record for $d$ changes. In each $b$ block read the bit at $`r=T\bmod p`$. Test equality to $`1\oplus b(-r)`$, and AND the $K$ tests in that one table. On the orbit this means the time equals $T$ modulo every period. It is false at zero, and up to and including time $T$ it first holds at $T$.

Thus $`P(s)=s`$ and the nontrivial successor of the source maps back to it. Every proposed edge through time $`T-1`$ succeeds and the edge to time $T$ fails only at the $d$ check. Different $T$ give distinct last vertices, as the $b$ blocks specify the time modulo $M$. There are $`\Omega_K(M)=\Omega_K(m^K)`$ choices. The sizes suffice along this sequence or with extra zero coordinates up to the next size. All record tables use at most $K$ names, with no requirement that different outputs use disjoint inputs.

## Checks

Run `python3 -B "$here/positions.py"` with the [replay path](comparison.md#replay). For two periods 3 and 5 the first simultaneous return to the indicated residues after time one is at six. The [test](positions.py) checks the source and the four possible stops from one to four. It tests all $`2^{19}`$ vertices in each graph for mutual tails, finding 65,536 blue tails and no red ones. All heads are blue by the successor colour. For three periods 73, 79 and 85 it checks the interpolation weights and finds the first simultaneous return at 6,716. The general interpolation and rotation arguments are by hand. This is a control for the use of path positions as a circuit lower bound, independent of the decision list converse.
