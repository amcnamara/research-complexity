# How many labels can use one residual space?

**INTERSECT · joint charge.** Use [the local theorem](local.md) at `73442bdda74d19e8b278e93b913483e988f17bb7`. In particular $`K_j`$ includes the nonlinear residuals of **both** orientations, in the original $b$ slack coordinates. Every test uses the same preimages and one mixed decoder common to all labels.

Suppose $`p=m`$, $`d=m^2`$, $`b\le C_0pm^{3/2}`$ for fixed $`C_0\ge1`$, and fix $`0\lt\epsilon\lt1`$. For sufficiently large $m$ there is a family $J$ of at least $`(1-\epsilon)p`$ labels and a constant $`c_0\gt0`$ depending only on $`C_0,\epsilon`$ such that **simultaneously for every nonempty** $`A\subseteq J`$,

```math
              \dim\sum_{j\in A} K_j\ \ge\space
                c_0\max\{m^2,\ |A|m^{3/2}\}.                           \qquad (9)
```

Thus a common auxiliary space of dimension $`O(m^2)`$ can contain the residuals of at most $`O(\sqrt m)`$ labels of this family. Even allowing each such label a small constant times $`m^2`$ dimensions outside the common space gives this limit. There is also a partition into $`O(\sqrt m)`$ classes **within** each of which quadratic contributions can be taken in direct sum. These are bounds on actual dimension after overlap.

The relevant directions can all be detected in one list of coordinates at one test. They require slots seeing order $`\sqrt m`$ labels each at projection densities of order $`1/\sqrt m`$ in both banks. Below, the lower multiplicity counts all labels in the original experiment. The dimension charge only uses the upper multiplicity.

## One common choice of coordinates

Take $`C=4C_0/\epsilon`$ in the local theorem, with its constants $`c,\tau,B`$. Put $`s_i=\sum_{j=1}^p h_{ij}`$ before imposing availability. In a uniform test slot $i$ is available with probability

```math
                   \prod_j(1-h_{ij})\le e^{-s_i}.
```

For a constant $`M\ge1`$ let $`\delta=M e^{-M}`$. Some test satisfies both

```math
     \sum_{i\in I} s_i\le 2b,\qquad
     \sum_{i\in I:s_i\gt M} s_i\le 2\delta b .                         \qquad (10)
```

Indeed the mean of the first sum plus $`1/\delta`$ times the second is at most $`b/e+b`$. Use this one test throughout. It is fine to delete any available coordinates with decoder vector zero before the local argument. Write $I$ for the retained list, with (10) still valid.

At most $`\epsilon p/2`$ labels fail (3). For **every** label define $`P_j`$ by the two thresholds in the local theorem with this same $I$. Write $`n_i=\#\{j:i\in P_j\}`$. Membership implies $`h_{ij}\ge\tau/\sqrt m`$. Choose $M$ sufficiently large and $`\sigma\gt0`$ sufficiently small that

```math
      C_0(2\delta/\tau+\sigma)\le c\epsilon/4 .
```

Keep the coordinates $`U=\{i\in I:s_i\le M,\ n_i\ge\sigma\sqrt m\}`$. By (10) and direct counting,

```math
       \sum_j |P_j\setminus U|\le
       (2\delta/\tau+\sigma)b\sqrt m\le c\epsilon pd/4 .               \qquad (11)
```

Delete labels losing more than $`cd/2`$ coordinates, as well as the labels failing (3). This leaves the asserted $J$. For $`j\in J`$ set $`S_j=P_j\cap U`$. Then

```math
     \dim\big(\pi_I K_j\cap\mathbb R^{S_j}\big)\ge cd/2,\qquad
     \sigma\sqrt m\le n_i\le M\sqrt m/\tau\quad(i\in U).                \qquad (12)
```

Indeed setting the lost coordinates to zero costs at most one dimension per coordinate in (4). The upper incidence bound uses $`s_i\le M`$. In particular the shortened spaces in (12) still vanish on every coordinate of $`I\setminus S_j`$. Merely projecting the spaces onto their separate $`S_j`$ could create false independence.

## Counting a pivot once, including in joint intersections

Order the physical coordinates with $I$ first and use this one order throughout. Write $`r=\lceil cd/2\rceil`$, $`\Delta=M\sqrt m/\tau`$. For each $`j\in J`$, take $r$ independent vectors in the space in (12), in echelon form with distinct first nonzero positions $`B_j\subseteq S_j`$. Lift the vectors back to $`K_j`$ individually and let $`E_j`$ be their span. Their leading positions stay unchanged since $I$ comes first. For any nonempty $`A\subseteq J`$,

```math
 \dim\sum_{j\in A}K_j
   \ge\dim\sum_{j\in A}E_j
   \ge\left|\bigcup_{j\in A} B_j\right|
   \ge\max\{r,r|A|/\Delta\}.                                           \qquad (13)
```

To prove the middle bound, choose one vector per distinct leading position from any of its owners. The first surviving position in a nontrivial combination cannot cancel. This argument works in every order of offering the labels. The last bound is a count using (12). This proves (9).

There is a more detailed constraint if sharing is uneven. Put $`n_i(A)=\#\{j\in A:i\in B_j\}`$. Then

```math
 \dim\sum_{j\in A} K_j \ \ge\space
  \frac{r^2|A|^2}{\sum_i n_i(A)^2}
  =\frac{r^2|A|^2}{r|A|+2\sum_{j\lt k\ \mathrm{in}\ A}|B_j\cap B_k|}.    \qquad (14)
```

Apply Cauchy–Schwarz on the pivot union. In particular for a positive fraction of all labels the mean pivot multiplicity there must be of order $`\sqrt m`$, since the union has size at most $b$. The intersections in (14) are **index** intersections. The subspaces themselves may have zero pairwise intersection.

### Charging classes in either exposure order

There is a partition of $J$ into at most $`\lceil2\Delta\rceil`$ classes such that in each class one can reserve at least $`r/2`$ independent directions per label, jointly independent throughout the class. Give edge $`jk`$ weight $`|B_j\cap B_k|`$. At any label the weighted degree is at most $`r(\Delta-1)`$. Color with $`\lceil2\Delta\rceil`$ colors to minimize the weight of monochromatic edges. Moving one label to a best color cannot help, so its same-color weight is at most its degree divided by the number of colors. Hence at least half its pivots are unique to that label in its color. Reserve their vectors. This proves the assertion without assigning the same dimension twice within a class. One cannot add the charges of different classes.

More precisely, in one class **every ordering** of the $`E_j`$ has increments at least $`r/2`$ if one keeps just the reserved subspaces. Directions so charged in a later label need not be new modulo the full earlier $`K_j`$. The stronger statement about the full spaces that follows directly from (13) is the total for every subset, irrespective of order.

For any subspace $H$ of dimension $f$, let $A$ be labels in $J$ with $`\dim((K_j+H)/H)\le r/4`$. If one class contains $g$ such labels, the sum of their full spaces has dimension at least $`gr/2`$ by the reserved vectors and at most $`f+gr/4`$ by the quotient bound. Therefore

```math
                         |A|\le 4\lceil2\Delta\rceil f/r .              \qquad (15)
```

This bound applies even to an auxiliary space chosen after all labels and tests. In particular if $`f=o(pm^{3/2})`$, it cannot accommodate a fixed positive fraction of the labels up to this error. Together with (13) this prices a shared space and a collection of small individual additions separately.

## Reuse that is required at this width

Process the labels in any order, always comparing to the sum of all preceding $`K_j`$. The increments telescope to at most $b$. At most $`4b/r=O(\sqrt m)`$ of them can exceed $`r/4`$. At each other label at least $`3r/4`$ dimensions of $`E_j`$ already belong to the preceding **sum**. One can also select at most $`4b/r`$ labels greedily, adding the entire $`K_j`$ whenever it contributes more than $`r/4`$ new dimensions. Every remaining label then overlaps that single selected sum in the stated amount. This improves the size of the [earlier covering list](../mf-relations/fibers.md) by a logarithmic factor.

The opposing requirements are consistent at the level of these dimension bounds. Large joint overlap is necessary, and (15) limits how many labels one space can serve. Inequality (9) reaches the parent order $`pm^{3/2}`$ at balance. It gives no diverging improvement in total lift size by itself.
