# A strict difference in the number of witnesses for the two tests

**Supervisor comparison · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** The [binary control](2027-01-01-facet-control.md) at `b553a9daac12d1090a396a9ca1b3ddfb9af8e685` left a gap between two lower estimates. One can choose its tested facets so that **an upper bound on the control is strictly below the lower estimate on the target**. The comparison concerns the specified tests, with both lifts paid. It does not compare the two unrestricted minima.

For an edge, a family of target facet normals through it and an exact identity $`R=P+Q`$, let $`N`$ be the minimum number of points of $`Q`$ meeting all the corresponding maximizing faces of $`Q`$. Equivalently each listed direction must attain its support at some point on the list. No one point has to serve two different directions. In dimension $`d`$ the following bounds hold with binary logs.

* For the control, keep the same binary body and use the facet alphabets selected below. For every fixed polynomial budget $`d^p`$, the [three rank conclusions](2027-01-01-facet-control.md#comparison) and $`\log_2 N=\Omega_p(d/\log d)`$ still hold on the retained product at each edge. These lower statements apply to **every** redesign within budget.
* In the supplied polynomial-cost control presentation, the **entire** product at that same edge has $`\log_2 N=O_p(d\log\log d/\log d)`$. This bound even holds for a single list serving the union of these products over all edges with the consistent choice of facets below. The presentation is fixed before the edge.
* For the moment hull, the [joint product](2027-01-01-common-facet.md) requires $`\log_2 N=\Omega_p(d/\log\log d)`$ at one edge. Use the midpoint of the edge for $`z`$. A face containing that point contains the edge. The comparison of rates is strict because $`(\log\log d)^2/\log d`$ tends to zero. As in the cited argument this bound uses the ordinary stable-set input and the author's geometry. The [local membership review](../tickets/cv-check-local/review.md) does not verify this combined argument.

## A smaller source of hard rows

Keep the [external price premise on the odd-component body](https://arxiv.org/pdf/2610.15909v1#page=2). For even $`r\ge4`$ in each odd-component block $`O_r`$, restrict the candidate rows **before** the selection argument to perfect matchings $`M`$. The unnormalized slack is

```math
                 r/2-1-\sum_{e\in M}x_e .
```

An odd component precludes containing a perfect matching. The inequality is tight on the edge set $`M`$ with any one edge omitted. One may also add any single nonmatching edge. At least one endpoint of the missing edge stays isolated. Thus in an affine equation on all these tight words each nonmatching coefficient is zero by subtraction. Comparing the choices of omitted edge makes every matching coefficient equal. The constant is then determined. These are true facets missing zero, so divide by $`r/2-1`$ for the unit normalization.

Use the columns keeping every edge except those crossing a cut $`\delta(U)`$ with $`|U|`$ odd. Both resulting cliques have odd size. On these columns the unnormalized slack is

```math
                  |M\cap\delta(U)|-1 .
```

This is the transpose of the matrix in [Rothvoß v4, Theorem 1 and p. 6](https://arxiv.org/pdf/1311.2369v4#page=6). Its nonnegative rank is exponential in $`r`$ by the perfect matching lower bound. Indeed in the ordinary description only polynomially many degree and nonnegativity rows are omitted, which can cost at most that many additional factors. Transposition and positive scaling preserve nonnegative rank. This uses a classical lower bound, with the relation of odd cuts and the control already present in [Black et al., Section 2](https://arxiv.org/pdf/2610.15909v1#page=4).

Consequently the [alphabet selection](2027-01-01-facet-control.md#choosing-hard-facet-alphabets) still works using just these facets. Decrease the absolute exponent constant if necessary and select the fixed scale $`j`$ accordingly. All tests on the large block and all small blocks retain the same rank and point-count lower bounds. The selected alphabet has at most $`r^{r/2}`$ members since each matching can be specified by successively naming the partner of the smallest unpaired vertex.

## Why the list can ignore every order choice

Use exactly the cost audit in [the control](2027-01-01-facet-control.md#cost-under-the-external-premises). The negative image is the sum of the linearly embedded negative images of the odd-component blocks. The ordinary prefix and extra simplex descriptions have point negatives, which may be taken to be zero. The join tags are translations assigned to the positive side. The private coordinates of the three copies are disjoint.

Fix one tested copy. On the other copies the facet slack is identically zero, hence the price vanishes on their private direction spaces. One arbitrary fixed point per negative block there suffices. On the tested copy the normal restricts on each odd-component block to its own selected outward normal up to positive scale. This follows from the unit normalization at zero, then the extension of the affine slack by zero to the other join parts. The order $`\pi`$ changes none of these restrictions. In each block fix one maximizing point per chosen matching. The sum of the indicated points wins for **every** order using this tuple because support deficits add and vanish. No restriction on real coefficients, signs or ties was imposed on the original identity.

At the large block $`r_*=\Theta(\sqrt d)`$ there are at most $`r_*^{r_*/2}`$ choices. At the selected scale $`r_j=\Theta_p(\log d)`$ only $`k_j=\Theta_p(d/\log^2 d)`$ blocks vary. Every other block uses a single fixed facet across all edges. Choose the same alphabets and fixed facets in each copy. Take the union of the three lists, one per possible tested copy. This suffices since every edge misses at least one copy. Thus

```math
 \log_2 N\le\log_2 3+\tfrac12 r_*\log_2 r_*
                    +\tfrac12 k_jr_j\log_2 r_j
      = O_p(d\log\log d/\log d).
```

This is an existence bound on a restricted control. It gives no bound on other facet families, on the total number of faces of the negative body or on an unknown optimum for the moment hull. In particular a higher witness requirement does not yet force more than the known order of physical rows.

[Exact checks](matching_facet.py) use the integer columns and the rational rank check from [the earlier fixture](facet_control.py). On four, six and eight graph vertices they check all 123 indicated facet spans and 13,944 odd-cut slack entries. Replay with `python3 -B matching_facet.py` from this directory. The general proof is by hand with external results as specified. Independent verification and priority are open.
