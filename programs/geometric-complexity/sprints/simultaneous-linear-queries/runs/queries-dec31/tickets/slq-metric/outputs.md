# Spreading the obstruction across the outputs

**RIGIDITY · strengthening in a different direction.** In [the forced example](forced.md) at `0ac6a9ee8f2cf7b9e7cd1bcb660bb35f6622e1e2`, removing the special output suffices. Here **every** fixed half-dimensional output test space still sees the obstruction. Even after choosing its basis one may erase a small constant fraction of the coordinates adaptively. The construction has a different escape through the input rows. The two examples have different quantifiers on policies.

Start with the same arbitrary input scheme of side $v$ and write $`u=8v`$. For sufficiently large $v$ there is a full scheme of size at most $`u^3`$ and worst common list length

```math
                       128t(v)+O(u\log u).                           \qquad (13)
```

In this dictionary take **any** shortest ordinary lists chosen using the ordinary raw inputs only and **any** shortest auxiliary lists, even depending on all inputs. These give globally shortest lists. There is a fixed event of constant density, independent of these choices. Use the conditional grid law there. Given the whole policy choose any fixed full-row-rank $`w\times u`$ real matrix $R$, $`u/2\le w\le u`$. In the price test use functions

```math
 f_h(a)=D_a R B_a^\top h,
```

where $`D_a`$ is any diagonal zero-one matrix deleting at most $`\beta w`$ coordinates in expectation for a sufficiently small absolute $`\beta\gt0`$. Here $`B_a`$ is the actual decoder from [covariance.md](covariance.md). In particular, $R$ may have orthonormal rows and $`R^\top D_a R`$ is then a legitimate retained projector. For every finite set of directions whose frame has a floor of $`1/2`$ off at most $`c u^3`$ modes on the function space, we have

```math
                \mathcal C=\Omega(u^2).                              \qquad (14)
```

Both constants are independent of the conditioning of $R$. If all outputs use the same available carry solution on the event there is the stronger price $`\Omega(u^3\log\log u/\log u)`$. Such choices exist on shortest lists. These are lower bounds for a **proposed proof cost**, not for access.

## Construction and forcing

Set $`d=1024`$, $`n=3\lfloor u^2/(100d)\rfloor`$ and $`m=dn/3`$. Use the [same partitions](ingredients.md#a-sparse-incidence-matrix-with-two-distance-properties), the same moduli $`q,P`$ for this $n$ and the two tags of [the construction](forced.md#ordinary-columns-and-the-special-column). Change the allocation as follows.

* Use the *same* special input rows across all $u$ outputs. These are $A$, all $`a_g`$, $`Y_1,Y_2`$ and all carry positions. The only completion here is $A$. Use separate copies of all the base readings of the special construction for each output. Omit the masks and bin sums entirely.
* For every carry place take $`k=\lceil C\log u\rceil`$ independent raw positions, with coefficients $`-1,0,1`$. Thus the total number of special input rows is $`O(\log u)`$. Use the same $k$ rows per place in every output, with different rows for different places.
* Use the ordinary tiling of [the first example](forced.md#ordinary-columns-and-the-special-column) with all special rows set to zero in the input and projected out of the stored matrices. Keep all outputs. This uses only the other raw inputs. The ordinary readings and the auxiliary stores on individual outputs are in complementary coordinate spaces. The two sets of inputs are independent before conditioning.

To check the carry change, in the [integral proof](ingredients.md#constant-many-carry-positions) take $`B=2`$. Now $`F(\theta)=\cos^2(\pi\theta)`$. The same pairing proof outside $`\|\theta\|\le 1/(8K)`$ puts at least a quarter of the phases at distance at least $`1/64`$, giving $`f\le1-\sin^2(\pi/64)/4`$. Consequently the expected outside integral of the product is at most $`(1-\sin^2(\pi/64)/4)^k=o(1/(kK))`$ for a sufficiently large fixed $C$. The central contribution is at least $`c'/(kK)`$ as before. Markov and a union bound over the constant number of places give simultaneous success with probability tending to one.

Use the good event of [the first example](forced.md#base-readings-and-carries), requiring positivity only of the special raw inputs. The conditional law still has independent ordinary inputs. Before any coordinate erasure each $`0\le y\lt n`$ has mass at least $`1/(12n)`$, and at least three quarters of every $`\mathcal A_y`$ survives. Equation (9) attains exactly one reading per main and carry family and one for $A$, the minimum by the nonzero anchors. The two tag equations therefore force (10) in each output for every shortest policy on this event. Use the fallback on other queries if needed. Storage is at most $`u^3/4+u(m+O(\log u))\le u^3`$. The access bound follows. As the stores split, their minima add and on any shortest list the coefficient vectors are unique. This explains both the existence of the specified policies and why switching ordinary minimizers as a function of the special inputs is a separate issue.

## Projection and deletion test

Work in the vector function space $`\mathcal B`$ of the displayed $`f_h`$, with the conditional law. Let $`\mathcal O`$ be its subspace generated by ordinary labels. It consists of vectors of functions of the ordinary inputs, followed by the erasures. In particular every vector before erasure is independent of the special inputs. Let $`\mathcal P`$ be the image of the main labels. By full row rank of $R$ and the separate copies, it consists of arbitrary functions $`\phi c_j`$ in each channel $j$, followed by erasures. There are also $`r=O(u\log u)`$ auxiliary vector functions for $A$ and the carries. Thus each function is the sum of an ordinary term, a main term and a combination of the $r$ auxiliaries. Fix coefficients linearly for this representation.

Take the small $`\delta`$ from the robustness argument in [ingredients.md](ingredients.md). Call a channel bad if on more than $`\delta n`$ rows $y$ its survival on the good event is less than half of the original probability within $`\mathcal A_y`$. Each such row costs at least $`1/(24n)`$ in erased probability on the conditional law. There are at most $`24\beta w/\delta`$ bad channels, at most $`w/16`$ on choosing $`\beta`$ small. For every other channel ignore those exceptional rows and let $`Y_j`$ be its remaining row set.

**Dimension modulo ordinary functions.** In each nonbad channel at least $`m-d\delta n`$ main labels touch $`Y_j`$. Their functions are independent even modulo *all* ordinary functions followed by erasure. Indeed on any retained row with some nonzero coefficient the probability of equality to any such function before restriction is at most $`1/K`$ by varying one of the $`a_g`$. This uses the same assertion conditional on every value of the ordinary variables. The equality cannot hold on the surviving half. Different channels can be tested separately. Consequently

```math
 \dim(\mathcal B/\mathcal O)\ge (15w/16)(m-d\delta n).               \qquad (15)
```

**Cheap directions.** Apply the maximum-volume elimination of [the first example](forced.md#arbitrary-mixed-directions) to the $r$ auxiliary coefficients, simultaneously in all channels. Use probability cutoff $`\tau/(r+1)`$, with $`\tau`$ there or a smaller constant. The resulting differences $f$ have support probability at most $`\tau`$, norm at most $`r+1`$ and are of the form

```math
            f_j=(D_a)_{jj}(\phi c_j+g_j)
```

where the erased vector of ordinary terms $`g_j`$ belongs to $`\mathcal O`$. On $`Y_j`$ the proof of (12) in the first example still applies to the nonbad channels. To verify this explicitly, condition on all ordinary variables before bounding the probability of zero on a row with nonzero coefficients. Before restricting to the good event and keeping this channel the bound is $`1/K`$ on $`\mathcal A_y`$. Even after averaging and erasing this row contributes at least $`1/(24n)`$ nonzero mass in the conditional law. Thus only $`24d\tau n`$ relevant columns can occur per channel. Likewise the small interval estimate on $A$ holds for **every shift** including $`g_j`$. It gives

```math
             \|f_j\|\ge c' K\|H_{Y_j}c_j\|/\sqrt n .
```

Subtract the whole ordinary vector. For each nonbad channel, on $`Y_j`$ decompose the remaining coefficients into kernel and orthogonal parts on their active support as in (12). The kernel is supported in a fixed set of size at most $`4\delta n`$. Apart from those columns and the rowwise leading $A$ terms, the norm left is at most $`C'\varepsilon\sqrt n C(u)\|f_j\|`$. The estimate uses the norm **before** subtracting the ordinary vector. Allow the entire main span on the omitted rows, of dimension at most $`d\delta n`$, by counting incident labels. In bad channels allow the entire main span of dimension at most $m$. The exceptional subspaces here include the actual erasure indicators.

Thus in addition to $`\mathcal O`$ we need a fixed space of dimension at most

```math
          r+wm/16+w(n+4\delta n+d\delta n).
```

The $r$ term covers the selected basis functions used for elimination. The sum-of-squares norm across channels shows that each original cheap unit function is within $`(r+1)C'\varepsilon\sqrt n C(u)`$ of the combined space. Choose the odd denominator as before to make this at most $`K^{-u}`$, uniformly in $R$ and the erasures. By (15) the orthogonal complement inside $`\mathcal B`$ still has dimension $`\Omega(u^3)`$. The final trace argument of the first example gives price at least order $`u^3\psi(\tau/(r+1))`$. Since $`r=O(u\log u)`$, this proves (14).

If the carry choices are synchronized, in the argument just given each channel has the **same** $`O(\log u)`$ scalar auxiliary functions before erasure. Take any original cheap unit vector function, with cutoff $`\tau/(r_0+1)`$ and $`r_0=O(\log u)`$ the scalar auxiliary count. In each channel separately subtract the linear combination of at most $`r_0`$ selected cheap functions in that channel. The difference there equals an erased ordinary term plus an erased main term. Keep the ordinary component of the original vector in the ordinary subspace. To do so include in the exceptional space, per channel, both the selected scalar functions and **their individual ordinary components**. Each difference can then have its entire ordinary component removed by these additional directions together with the original vector in $`\mathcal O`$. The preceding norm estimate in each channel applies to the difference, of norm at most $`r_0+1`$. The dimension cost in place of $r$ is $`2wr_0`$, and the extra $`\sqrt w`$ in the error is absorbed in the initial choice of denominator. This proves the stronger price.

## Where it stops

One can choose identical special lists for all outputs on the good event. The synchronized claim concerns these genuine shortest decoders, without assuming orthogonality of the test matrix. The general estimate allows unrelated minimizing choices for the carries. It covers adaptive erasure in a fixed basis. A subspace chosen separately at each query need not arise by erasing coordinates in one fixed basis. Neither assertion assumes a bound on pair probabilities.

All extra modes in this construction come from $`O(\log u)`$ raw input rows. After projecting off their target space, of dimension $`O(u\log u)`$, one can discard their readings in the projected problem. Under the conditional law the special functions before erasure depend only on the special variables for synchronized policies chosen on those variables alone. In particular they have zero correlation with centered ordinary inputs. Also the fixed fallback permits a cheap replacement at the same asymptotic exponent. The example therefore strengthens the failure of the rank test, while leaving the target-weighted test and general reselection open.
