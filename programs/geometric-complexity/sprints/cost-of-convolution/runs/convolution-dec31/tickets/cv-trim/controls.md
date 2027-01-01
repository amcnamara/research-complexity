# Independence on the full table can disappear on the retained points

## An exact three-dimensional check

Use the fixed pair $`C=Q=[0,1]^3`$, $`R=[0,2]^3`$. The negative cube uses six bounds. The positive display uses the eight simplex masses on the eight doubled binary words, with their sum one. All equations are free. The six facet prices are $`\pm e_i`$. Take each old negative point and each target facet center equal to the corresponding center $`c_f`$ of the unit cube facet. Use $`\alpha=7`$, $`v=(1,1,1)`$ and $`L=1`$ in [the interval test](trim.md#self-columns). Its total cost is $`16+10=26`$ rows. In [the test preserving all positive rows](labels.md#ambient-facets-without-adding-any-positive-index) use $`r_f=2c_f`$ and $`r_*=(1,1,1)`$, with uniform masses at the latter. The total is $`14+8=22`$ rows.

The old contact preimages in [controls.py](controls.py) are product masses. For each old output coordinate $`p_i`$ use bit probability $`p_i/2`$. The script checks all eight mass entries, the visible equations, the translated sums, the negative winners, and the support equalities including the crosses. In the interval test the preimage uses $`s=\sigma_f(1-\delta_f(x))`$. For the unchanged inequalities it uses the stated mixture with the interior anchor. Only integer counts on fixed patterns are used.

For the interval test consider just $`f=+e_1`$ and $`g=+e_2`$. Their original common support is exactly the masses at $000$ and $001$ and the upper interval bound. At the full six-point table these three rows are independent. On the target pair $000,100$ compare the negative point of $f$ with those of $`-e_3,+e_3,g`$ in turn. In the row order just given, each comparison vector has its first two entries of the respective forms $`(*,0)`$, $`(0,*)`$, $`(0,0)`$. With the common scale $`U=(32\cdot28)^3`$ the diagonal entries are

```math
                         -23883776,\quad -21073920,\quad 719323136 .
```

The determinant is nonzero. The first two directions use points belonging to tests **where the corresponding row is inactive**. Keeping only the points of $f,g$ leaves both masses zero throughout. The interval bound alone has rank one there. Every subset of those two masses has rank zero there.

For each version the script checks 48 translated columns, 288 support equalities and all 63 nonempty subfamilies. It checks every pair of retained columns against every pair of target vertices on all jointly active rows. With the interval, every inherited component is zero on that subtable. Without the interval, all surviving components of the mixed arrays agree. It separately checks the two-element subset labels on six bits and all 32,768 lists of those labels against the rectangle of all columns avoiding singleton intersections. These are small exact checks of specific steps.

## The published odd-component comparison

Take the statement of [Black, Hertrich, Kober and Loho, v1, Theorem 1.1 and Sections 1.1.1–1.1.2](https://arxiv.org/pdf/2610.15909v1#page=2) as an external premise. For even $`n\ge4`$ their binary hull of spanning subgraphs of the complete graph having an odd-order component has ordinary extension complexity $`2^{\Omega(n)}`$ or larger and virtual cost $`O(n^8)`$. Equations can be eliminated and the virtual cost counts both extensions. The target is full-dimensional since it includes zero and all single edges. Only the upper premise is necessary for a polynomial example of (2).

On any supplied polynomial pair for that body, apply (1)–(7) of [the negative test](trim.md) to all its facets. A single generic interval direction transverse to all of them exists. Both lifts remain polynomial. The negative points are private and the transformed positive table is common to all tests. Every jointly active set has rank at most one after trimming to its own tests. Any two distinct facets with the same sign on the interval give exactly one on the common interval bound.

Now compare [the published sharing argument](../cv-active-control/sharing.md#counting-the-repeated-rows) at `63a83804ccd813dabfb29498994e489a650bf1eb` and [its fixed table](../cv-active-control/active.md#what-is-fixed) at `8b70ea4cda69f1b79e84f0185694ddfb193c6cb4`. Its author conclusion conditional on its inputs gives a common block of $`\Omega(n/\log n)`$ positive indices on exponentially many distinct facets, independent on the full mixed span. This includes the particular paid pair and table above. The additional properties concerning private profiles, negative losses and independent negative rows use the same full table.

There is no conflict. In the interval test each contribution with a nonzero profile on its own column must include its active interval bound. Every inherited row used in that contribution has zero slack throughout that column. Consequently **any** common block drawn from the marked positive supports has trimmed rank at most one, even for the private family in that comparison. A proper subset of a minimal dependence on the larger space can become dependent on the smaller space. Retaining the more frequent sign keeps at least half the facets and gives an interval row with rank one there.

For this comparison the ordinary lower bound enters [their localized inequality](../cv-active-control/active.md#the-localized-inequality) through [Fiorini, Kaibel, Pashkovich and Theis, v2, Theorem 2.6](https://arxiv.org/pdf/1111.0444v2#page=7) for a nonempty polytope with more than one point. The simultaneous strengthening cites [Caro and Henning, v1, Theorem 5](https://arxiv.org/pdf/1010.2467v1#page=5) on directed domination. Neither the factorization theorem nor the domination estimate is required for the upper bound (2) or the single-row conclusion (9). This comparison does not independently certify the other ticket.

The odd-component result supplies a nonvacuous example on that family. It is not evidence of a polynomial pair for the correlation family.
