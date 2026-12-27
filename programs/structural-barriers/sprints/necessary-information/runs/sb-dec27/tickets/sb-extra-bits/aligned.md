# The aligned case and the exponent of the simple ternary estimate

Use the [unrestricted binary model and components](lift.md) and $k=K$, $\alpha=h/k$, $\beta=\alpha/2^{1/t}$. Suppose $\beta\ge6$. Set

```math
d=\lfloor\log_{3/2}(\beta/6)\rfloor,\qquad
n=2^d,\qquad \nu=\log_{3/2}3 .
```

If $n$ divides $k$, the optimized costs satisfy

```math
Q-K\le \left\lceil\frac{2k}{t}+\frac{2k}{\beta n}\right\rceil
=O\left(1+\frac{k}{t}+\frac{k}{\alpha^\nu}\right).
```

Thus on these widths $t\ge k$ and $\alpha\ge k^{1/\nu}$ already suffice for a constant gap. The alignment is used to avoid losing capacity to integer rounding on the positive depths.

**Proof.** As in the [numerator expansion](lift.md#choosing-depths-for-every-alphabet-size), take $R=\lfloor n\beta\rfloor/n$. Select at most one of each depth from $d$ down to one by successive parity, then pay the integer remainder with depth zero. Here the total possible contribution of positive depths is

```math
3((3/2)^d-1)\le\beta/2-3.
```

It follows that the expansion succeeds with at least $\beta/2$ components of depth zero even if $n\gt\beta$. The label count is at most $2R^t\le M$.

At a selected positive depth $j$ give each tag $k/2^j$ distinct copies. The component then has $k(3/2)^j$ indices and exactly $k$ indices per side. To decode, assign the three possible symbols within one ternary place the three nonzero binary columns of height two. Tensor across the places and take a direct sum across the copy numbers. Each side uses a basis in every factor, hence a basis of height $k$ over all copies. Extra report bits can be ignored here.

With $k$ symbols per depth-zero component the total would be $kR$. The deficit is

```math
h-kR=k(\alpha-\beta)+k(\beta-R)\le k\beta/t+k/n .
```

Enlarge each depth-zero component by the displayed ceiling in the claim, use identity columns there and delete all surplus symbols. One matrix still suffices, since the index determines its component. Finally $n\gt(\beta/6)^{\nu-1}/2$ and $\beta\ge\alpha/2$.

**How sharp is this accounting?** Use $t=k^2$ and the [control](stability.md#an-unrestricted-control-and-a-growing-penalty-for-the-estimate) with $\alpha=\ell+1/3$ and the specified $p$. Take $\ell\ge12$ and $k$ a sufficiently large multiple of three and of the largest power of two at most $(\alpha/6)^{\nu-1}$. This gives the needed alignment even after replacing $\alpha$ by $\beta$. For instance let $\ell$ grow and take the smallest such multiple above $\ell^4$. Then $k/\alpha^\nu$ diverges. Among constructions priced by the product estimate with one side per color, the excess width is bounded above and below by constant multiples of $k/\alpha^\nu$. The lower bound even waives the factor two on the supplier side. The cyclic design at the same budget has $K=Q=k$. This identifies which estimate needs replacing.
