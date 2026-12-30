# Sharp choices on the same multipliers

Use [the fractional experiment (8)](entropy.md). Test a balanced ordinary block $t=p=q=s$ inside a larger instance of $n$ labels. Put it first at its selectors, keeping crossings paid to the later block. Use half payments within the remaining block and at all untested selectors. Choose strictly fractional guard payments wherever permitted, by fixed rules. At $\star$ give each ordinary right endpoint the same small wrong payment $e\gt0$ on each incident ordinary edge, fixed as in (8). The labels and payments below are functions of the observed prices. Indeed the ordinary left totals distinguish membership in $A_i$ for large $s$ at fixed contrast, since guard contributions are bounded and a nonmember gets the entire ordinary row of weights. To distinguish $\star$ from the empty subset give $x$ half of $`X_{xz}`$ at subset choices and the small wrong payment at $\star$. At subset choices $x$ gets all the incident weights from $`R\cup\{y\}`$. At $\star$ it gets at most that sum from those labels. Thus subtracting that sum and comparing with $`X_{xz}/4`$ suffices. This is the selector test in [the refinement control](../continuous-walls/refinement.md). For each fixed size take all wrong payments small enough.

Use features for the actual two payments of every guard edge at each tested selector. This costs $O(s^2)$. Use the original matrix entries once for all other prescribed or half payments beyond the ordinary block. Their coefficients depend only on the cut. These common parts have no changing dictionary rows. Use a separate set of features on the rest of the price family, for example [the tree scheme](trees.md), and a separate label there. The families are disjoint by using the experimental rule first. This gives (3) on **all** comparisons and prices. The information calculations below concern the specified experimental distribution. All the features for both choices can be installed together in **one** physical representation at additional cost $O(D)$ by (4), choosing the multipliers once across all prices.

## No weight information

Label the experimental prices by $A$. For each ordinary pair store $`X_{aj}`$, $`X_{aj}-e`$ and the constant $e$ once. At each subset selector send the first to the end specified by membership in $A_i$. At each star selector send the second to the left and the third to the right. For each cut take exactly the corresponding crossing payments. Thus $H=\mathcal H(\Gamma\mid A)=0$. All coefficients are binary, so supports including all cuts and weak orders have total log count $O(s^3)$ across the rows. The label varies among at most $(1+2^s)^s$ possibilities. Coincident constant features may be combined into a single feature whose dictionary depends only on $A$. This costs at most $O(s^2)$ in the log count for that row.

## No support information

On a finite product of weight lists label instead by the ordinary matrix $X$. Let $S,T$ denote the ordinary left and right portions of an arbitrary cut. Write $`X(a,J)=\sum_{j\in J}X_{aj}`$. Here is a nonnegative dictionary. The features in the first three lines occur once per tested selector $i$ and ordinary label $a$, and the last once per selector. A row is zero in the dictionary for cuts at other selectors.

| Feature value | Coefficient for the ordinary payments |
|---|---|
| $`\mathbf1\{A_i=\star\text{ or }a\notin A_i\}`$ | $`\mathbf1\{a\in S\}(X(a,R\setminus T)-e\,\lvert R\setminus T\rvert)`$ |
| $`\mathbf1\{A_i\ne\star,\ a\notin A_i\}`$ | $`\mathbf1\{a\in S\}e\,\lvert R\setminus T\rvert`$ |
| $`\mathbf1\{A_i\ne\star,\ a\in A_i\}`$ | $`\mathbf1\{a\notin S\}X(a,T)`$ |
| $`\mathbf1\{A_i=\star\}`$ | $e(p-\lvert S\rvert)\lvert T\rvert$ |

At subset choices the first two rows restore the whole left payment for a nonmember. The third supplies the right payment for a member. At star choices only the first and last rows act, with the latter supplying all the right payments together. Strict positivity of $`X_{aj}-e`$ makes even the support on **all cuts** independent of the label. For the tested family $`T=R\setminus\{j\}`$, after taking the maximum over $j$, the first three rows give a positive scalar times a fixed bit on $(i,S)$, and the fourth has fixed values. Thus even the **weak order** of the maxima within each row is exactly constant including ties and the zero reference. This last assertion concerns maxima on the tested queries. Magnitudes for different right omissions can have changing order before taking the maximum.

This choice has $R_0=r$, and $H=s^2\ln L$ at $L$ levels. It uses a finite label set even in an ambient continuous problem by using the tree dictionary off the finite experiment. It does not assign a separate label to each matrix in a continuum. The other choice works without change on continuous weights.

## A sharp budget law

Fix contrast and $2\le d\lt3$. Consider total feature budgets of order $s^d$ up to logarithmic factors. Require
```math
             R_0\le s^d\log^{O(1)}s,\qquad
             L=\lceil s^{(3-d)/2}\rceil .
```
The same restriction on the sum with weak orders of the maxima is stronger. For every representation in this budget, (9) rearranges to
```math
       e^{-2H/s^2}\le O(L^{-2})+e^{-s/18}
                         +s^{d-3}\log^{O(1)}s .
```
Hence
```math
      H\ge s^2\left(\frac{3-d}{2}\ln s-O(\ln\ln s)\right).            \qquad (13)
```
This is almost **all** the conditional weight entropy. The second choice matches the leading term at $O(s^2)$ features on the experiment, including weak orders. For the ambient problem the upper bound additionally pays for its other prices and the starting positive representation, as above. Equation (13) also gives the stated lower bound on the log of the number of possible numerical dictionaries when the best simultaneous support information is small.

Conversely, for $H=0$ the first choice meets the lower bound in (9) up to three logarithmic factors in $R_0$ at this grid size and on the continuous test, provided the physical budget is $O(s^3)$. Thus the two individual minima can vanish on the very same augmented representation, while their **simultaneous** optimum is restricted. In particular no universal lower bound on the minimum variation of the support arrays alone, or of the tested weak orders alone, follows from the fractional grid test. A common group dictionary is less restrictive than evaluating the actual fixed columns at the same translations over the group.
