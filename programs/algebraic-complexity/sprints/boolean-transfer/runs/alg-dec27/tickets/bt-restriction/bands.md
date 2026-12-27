# Band spans, degree and sparse correctness

The [common restriction](README.md) uses positive input variables only at data sites. For the main construction physical and logical rows and columns are indexed from zero. The site carrying the variables of logical table $`(i,j)`$ is

```math
 c(i,j)=(3i+1,3j+1).
```

This is the same map for all nine outputs and all masks. North is decreasing row, east increasing column. There are no tile rotations, axis exchanges or reversals. Product order can be unrelated to geometry.

## Pulling a band back

Use the span convention of [bt-bands, model (1)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md#model). A physical horizontal band of span $B$ uses at most $`B+1`$ consecutive rows. Its live variables for rows $`a,\ldots,a+B`$ belong to logical rows in

```math
 \left[\left\lceil(a-1)/3\right\rceil,\space
       \left\lfloor(a+B-1)/3\right\rfloor\right]\cap[0,m-1].
```

Thus the logical span is at most $`\lfloor B/3\rfloor`$. A band missing every center yields just a constant. The identical bound holds for a vertical band with columns in place of rows. A model requiring a positive span parameter may use $`\max(1,\lfloor B/3\rfloor)`$. No neighboring tile is added for relay checks, because every relay and leaf entry is a hardwired constant.

In the [longer-side variant](README.md#trading-some-alphabet-for-a-longer-side) each axis uses $`c_i=3\lfloor i/2\rfloor+2(i\bmod 2)`$. Adjacent increments alternate between two and one. A gap of $t$ logical positions costs at least $`\lfloor3t/2\rfloor`$ physical increments, so span $B$ pulls back to at most $`\lfloor(2B+1)/3\rfloor`$. For the [same-side control](README.md#no-side-loss-for-a-small-alphabet) the span stays at most $B$.

In particular, suppose on the necessary physical inputs an output function has the form

```math
 P(Y)=\bigoplus_\nu \lambda_\nu\!\left(\prod_j f_{\nu j}(Y)\right),
 \qquad R=\sum_\nu [F_\nu:\mathbb F_2],
```

with factors supported on horizontal or vertical bands, values in the indicated finite extensions and binary linear output maps. Composing each factor with the coordinate restriction keeps its orientation. It uses the same fields, linear maps, products and summands, with no increase in $R$. This applies separately to every output already having the representation. It does not assert that combining the outputs by an arbitrary decoder preserves the representation.

For a circuit of output degree $D$ after cancellations, substitution into the polynomial gives degree $`D'\le D`$. With $`d=m^2`$ the new excess satisfies

```math
 D'-d\le D-m^2=(D-n^2)+(n^2-m^2).
```

The degree of the actual restricted state sum is exactly $d$. A bound $`D=O(n^2)`$ gives $`D'=O(d)`$ for a general representative. A near-unit coefficient of $`n^2`$ in an upper bound need not produce a near-unit coefficient of $d$. For the smaller diagonal projection in [the cost note](costs.md), one must instead subtract the area of that smaller square.

## Which tables can be heavy?

Put a cap $k$ on enabled tuples **per logical table**, allowing blanks. For the main restriction the physical weights are as follows.

| Site in the physical square | Number of enabled tuples |
| --- | --- |
| Data center | Exactly the weight of its logical table, hence at most $k$ |
| Relay facing another tile | $`qL`$ fixed ones, one per encoded spoke symbol |
| Relay on a missing port | $L$ fixed ones for the zero external symbol |
| Private leaf | At most $`H=\lceil16\ln(n)/p^2\rceil=n^{o(1)}`$ fixed ones |
| Unused padding | One fixed row |

The relay counts describe the choice that admits every legal spoke code. Removing codes never selected by a data site is safe. Even after this pruning every internal relay needs **at least** $q$ enabled rows in this construction for $`k\ge1`$. Each logical edge label occurs on a singleton-witness input with one enabled row per site. At the joining wire the different labels require distinct rows at the relay. The private leaf need not have a distinct row for every spoke code. The uniform bound on it uses only the first $H$ leaf labels in the trial estimate.

The longer-side variant uses at most $`q'L'\le n`$ fixed ones per relay and one row at unused sites. Each relay again needs at least $`q'`$ rows to pass the different labels. The same-side small-alphabet control has no auxiliary tables and preserves each table weight.

## Two distinct requirements on the mask domain

1. **Correctness for parity.** To conclude correctness on logical weight at most $k$, it suffices that the physical computation agree with the sampled observation on the image of those masks. No full physical cube premise is needed. A uniform physical cap $`K\ge\max(k,qL,H,1)`$ suffices in the main layout. In particular $`K=\max(k,n)`$ suffices eventually. Correctness only under a common small physical cap $`K\lt q`$ does not cover this image, even for logical cap one. For the full logical cube take $`k=q^4`$ when there are interior sites. Formal polynomial equality is a separate sufficient premise on every input.
2. **Representation away from the promise.** To apply a statement requiring the band expression to represent the restricted circuit on the entire logical cube, the physical expression must agree with that circuit at least on the image of the entire logical cube. This can hold even when its guaranteed correctness for parity is only on sparse inputs. Equality of the expression and the circuit just on sparse physical masks is insufficient for that application.

[GRID's interpolation note](https://github.com/amcnamara/research-complexity/blob/08c513c8656851de0c866691e45f2b7e2cb7fb7f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/interpolation.md) uses small weights and complements in (5)–(9), including dense settings. Its asymptotic comparison uses $`\log_2 Q\ge s^3`$ for $s$ seams. In the main layout $`\log q=\Theta(\log m)`$, so this hypothesis fails, for example, with polynomially many seams growing as a positive power of $m$. We transfer the geometry and cost parameters only. No sparse lower bound for polynomial alphabets is assumed.
