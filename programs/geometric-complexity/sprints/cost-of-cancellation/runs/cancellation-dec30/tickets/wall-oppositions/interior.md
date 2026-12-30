# An interior price with many independent negative directions

**Further author consequence of [the sphere construction](antipodes.md), with its same matrix input (1).** At some price strictly inside the open edge wall the negative optimizing face, projected onto the equal-endpoint price space $W$, has dimension $`k=\Omega(D)`$. Thus one can choose the opposing pair **arbitrarily close to this same interior price**. A quantitative variant gives at least $k$ equal largest normalized opposing margins on one pair. The normalization can be chosen before the pair.

## From separation to an interior face

Write $`P=\mathrm{proj}_W Q`$. The constructed prices $`w(x)`$, $`x\in S^d`$, lie in a compact subset of the relatively open wall $U$ in $W$. Here $`d=\Omega(D)`$ and $`F_P(w(x))`$ and $`F_P(w(-x))`$ are disjoint. A common projected point would lift to a common maximizer. This step needs no comparisons.

For $`\lambda\gt0`$ let $`v_\lambda(x)`$ maximize

```math
 w(x)\cdot v-\tfrac{\lambda}{2}\|v\|_2^2,\qquad v\in P.
```

The choice is unique by strict concavity and continuous by compactness and uniqueness. For all sufficiently small $`\lambda`$ the two choices at antipodes are always distinct. Otherwise take a sequence $`\lambda\downarrow0`$ with collisions and use compactness of the sphere and $P$. The limiting common point maximizes both linear objectives, by passing to the limit against each competitor. By the first-order inequality along segments,

```math
 v_\lambda(x)\in F_P\big(w(x)-\lambda v_\lambda(x)\big).
```

The price on the right stays in $U$ uniformly for small $`\lambda`$. Thus the image is in the union of the finitely many projected faces exposed **in** $U$, including faces at nongeneric prices.

If all those faces have dimension at most $k$, the difference of any two of their points lies in one of finitely many linear spaces of dimension at most $`2k+1`$. For each ordered pair of faces take both direction spaces and one displacement between origins. If $`2k+1\le d`$, choose a linear map to $`\mathbb R^d`$ injective on each space. Each requirement excludes the vanishing of a nonzero minor polynomial, and finitely many can be met at once. Composing with $`v_\lambda`$ contradicts [Borsuk–Ulam](https://www.cs.princeton.edu/courses/archive/spring05/cos598B/lec13.pdf#page=1). Consequently there is such a face of dimension $`k\ge\lceil d/2\rceil`$.

Choose one exposing $`w_c\in U`$ for this face $F$. A small perturbation in $W$ exposes just the maximizers on $F$ of the perturbation direction, uniformly over unit directions by finiteness of the outside vertices. In particular **all** vertices of $F$ are visible, and every direction in the span $E$ of $`F-F`$ is available. For small $`s\gt0`$ use the prices $`w_c\pm s x`$ with $x$ a unit vector of $E$. Both lie in $U$. The sum of their support values minus twice the center value is at least $`s\omega`$ where

```math
 \omega=\min_{x\in E,\ \|x\|_2=1}\big(h_F(x)+h_F(-x)\big)\gt0 .
```

Indeed a zero width would put a unit vector of $E$ perpendicular to $E$. This proves separation on every sufficiently small sphere, now of dimension $`k-1`$. The same price $`w_c`$ works for every radius.

## Equalizing large margins

Return to the physical negative ancestors. For any positive weights $`l_i`$ fixed in advance use the continuous odd vector

```math
 z_i(x)=l_i\,\phi\big(a_i(w_c+s x),a_i(w_c-s x)\big),
```

where $`a_i`$ is the actual signed comparison and $`\phi`$ is the strict-opposition signal in [the transfer](antipodes.md#from-the-sphere-to-physical-comparisons). The magnitude is zero except at strict oppositions, where it is the weighted smaller absolute comparison. This vector never vanishes. If necessary pad with zeros to at least $k$ entries.

Let $`\tau(x)`$ be the absolute value at position $k$ in decreasing order. It is continuous and even. Replace each entry by

```math
 [z_i-\tau]_+-[-z_i-\tau]_+ .
```

The result is continuous, odd and supported on at most $`k-1`$ labels. Compose with the same independent-column map to $`\mathbb R^{k-1}`$ and apply Borsuk–Ulam. At the resulting zero the thresholded vector itself vanishes, so at least $k$ entries attain the **positive maximum magnitude** of the original vector. The same argument with $`k=d+1`$ on the first sphere gives $`d+1`$ tied largest margins there.

For one useful choice of weights, fix a binary substitution $m$ in the split negative expression. A local loss is the true winning value minus the true value of the slot chosen at that maximum, using actual inputs. By backward substitution its contribution to the output gap has a nonnegative coefficient $`c_i(m)`$, computed with the chosen slots and the linear dependencies. Shared consumers add their coefficients into one coefficient for the label. Use $`l_i=1+\max_m c_i(m)`$. This is a scale for a signal, with one counted position per **physical** label.

For the two prices choose a common substitution following a weak winner at both whenever possible. At each opposition satisfy the larger absolute comparison, breaking equalities arbitrarily. Its linear output minorant has total gap at the two prices at least $`s\omega`$ by the midpoint inequality. The exact propagation just described therefore gives

```math
 \sum_i |z_i(x)|\ge
 \sum_i c_i(m)\,|\phi(a_i(w_c+s x),a_i(w_c-s x))|\ge s\omega .
```

At the equalized pair, deleting **any** $`\lfloor k/2\rfloor`$ labels leaves mass at least $`s\omega/2`$, since the total is at least $k$ times the maximum. No bound on coefficient sizes or on $`\omega`$ independent of the representation is claimed. In the original exact graph a common small directional step scales these margins by that step. For bounded error the exact equalities concern the homogeneous limit.

## Slack tolerance on the first sphere

One can alternatively reserve a fixed margin directly in (3)–(4) of the [numerical proof](antipodes.md#the-cost-of-one-sign-pattern). Require at most $`B/4`$ unsaturated positions in each good slot and choose $`\delta\le\beta/8`$. Collect rows where the prechosen $`q_*`$ has deficit at most $`\epsilon B/4`$. Write that deficit divided by $`\epsilon`$ as $e$. The initial translated slack gains $e$, and the constant in (4) becomes $`B/2-\sum_j a_j-e\ge0`$. The pattern count and rank contradiction are unchanged. Thus the menu can ensure that $`q_*`$ loses by more than $`\epsilon B/4`$ everywhere on the first sphere. Its total deficit at antipodes is the midpoint support gap and exceeds $`\epsilon B/2`$. The same weights therefore leave more than $`\epsilon B/4`$ total mass after deleting $`\lfloor(d+1)/2\rfloor`$ labels at the equalized pair on that sphere. This argument is independent of the interior-face localization and may select a different pair.

[Exact replay](sphere.py) checked 3,900 polynomial arrays, 86,016 translated slacks with fractional coordinates and varying deficits, the strict signal on 81 signed pairs, and 78,120 threshold cases. Run `python3 -B sphere.py` here. The geometric, topological, propagation and asymptotic claims in this note are hand arguments.
