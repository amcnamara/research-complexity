# A small packed score need not mean a small deletion

**Adverse test for [the register rule](register.md), revision `1df88cf1ad6586c1c9a003e1f04c0fd7ede0c265`.** At every length $`n\ge2`$, write $`D=D_n`$. There are equivalent presentations of *any* starting graph and of *any* starting pair of lifts in which the **maximum** score $S$ of that rule is $`O(n)`$, simultaneously for every retained set and register. Even if the initial presentation was minimum, the extra cost is a vanishing relative fraction by the [reviewed counting bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `81a9c69df9ff40ecefe28213ffb707354b12f65e`. This defeats a lower bound on the score for **every** asymptotically minimum presentation. The change costs far more than a record can necessarily afford.

## Circuits

With $`t=D-2`$, first represent prices $`w_1,w_2`$ by four signed hinges $`[\pm w_i]_+`$ and let $`u=[w_1]_+`$, $`v=[w_2]_+`$. For $`1\le j\le t`$ compute two separate gates $`z_j,z'_j`$ both equal to $`[u-jv]_+`$. Use the $`t\times t`$ matrix $`H_{ij}=1/(i+j-1)`$. Every square minor is nonzero. A vanishing combination of $s$ columns at $s$ distinct rows gives a rational function with numerator degree at most $`s-1`$ vanishing at those rows. The numerator must vanish identically, and evaluation at the distinct poles after clearing denominators kills each coefficient.

For $`1\le i\le t`$ form

```math
       y_i=w_{i+2}+\sum_{j=1}^{t}H_{ij}(z_j-z'_j),
       \qquad [y_i]_+,\quad [-y_i]_+ .
```

Reconstruct each price by subtracting the negative hinge from the positive one. Feed only those readings to the entire old circuit, replacing every raw bypass as well. This is a global signed identity at cost $`4+4t=4D-4`$ additional gates. Fix the slot convention of [equation (5)](register.md) with each printed hinge already in positive-part form.

In this normalization the columns of $B$ each have support two, in the four first or the $`2t`$ last price hinges. Thus $`c_J(r_J)\le 2r_J`$ for every group. Take $`r_J`$ independent columns of $`P_JB`$, and use the projections of the corresponding coordinate units, one zero slot per gate. Units outside $J$ disappear.

Now let $J$ avoid the first four gates and touch at most $t$ of the $`4t`$ positions of the duplicate and shifted gates. Let $R$ index the shifted pairs touched and $Z$ the duplicate pairs touched. Then $`|R|+|Z|\le t`$. For every $`j\notin Z`$, both columns of the outside gate $`z_j`$ disappear in the quotient, hence so does their difference $`Ae_{z_j}`$. Before quotienting, this difference is exactly the combination with coefficients $`H_{ij}`$ of the signed coordinate pairs for the shifted prices. It has no component in the old circuit since every occurrence there goes through the price hinges. After ignoring units outside $J$, only rows in $R$ contribute. The matrix $`H_{R,Z^c}`$ has full row rank, so all these signed pairs vanish in the quotient. Therefore $`P_JB=0`$, regardless of how many old gates are in $J$.

The weights of groups touching a first gate sum to at most four. The weights of groups touching more than $t$ special positions sum to at most $`4t/(t+1)`$. These cover every positive score. Consequently

```math
        S\ \le\ 2p\left(4+\frac{4t}{t+1}\right)\ \lt\ 16p .                  \qquad (10)
```

This is a defect of the numerical test. In the same graph, put every register coefficient equal to one in the square price and take the perturbation zero. All singles and pairs have nonzero price, since the linear discrepancy has no constant and every bit coefficient is nonzero. All $`2D`$ price hinges are strict simultaneously. Hence order $D$ actual deletions are available even where (10) holds. They do not pay for inserting this presentation. Removing the whole addition returns exactly the old cost.

## Lifts

For the same $D$ choose $`2D`$ different positive numbers $s$ and prices $`v_s=(1,s,\ldots,s^{D-1})`$. Any $D$ span by polynomial interpolation. On each lift adjoin the $`2D`$ valid inequalities given by its projected supports at these prices. This costs at most $`4D`$ rows and changes neither the images nor the feasible sets. The sum of the two row normals at $s$, in the direct sum of the affine direction duals, is $`Lv_s`$. This is true also for zero normals.

If $J$ touches at most $D$ new positions, at least $D$ pairs are wholly outside and $`P_JL=0`$. Otherwise the weights of such groups sum to at most $`4D/(D+1)`$. Again $`c_J(r_J)\le2r_J`$ by taking independent projected pairs. Thus $`S\lt 8p`$. All extra inequalities can be dropped together. No converse to the circuit simulation is used.

## What an iteration may retain

A full reset can destroy favorable group labels and ranks. These examples do not show it can destroy the **best attainable net saving**. Adding the circuit display from scratch and using only (7) loses $`4D-4`$ before gaining at most $`16p`$ in certified credit. Adding both families of rows costs $`4D`$ before gaining at most $`8p`$. On a minimum or a budget with smaller headroom these are not free adversarial moves. Conversely, if the display is supplied, stripping the whole addition first is an admissible improvement.

The [strict-source control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) and [pruning test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) at `81a9c69df9ff40ecefe28213ffb707354b12f65e` distinguish output sensitivity from joint substitution. Here even activation is insufficient to predict the *lower estimate* (7). It allows cancellations through outside gates without requiring their coefficients or signs to be the ones that actually occur. A restriction test using the precise subspace of (6), or the realizable coefficients, can therefore be stronger. Neither adverse test implies a bound on $G$ or $V$ beyond counting.

## Finite stress tests

Run `python3 -B checks.py` in this directory. The first computation checks the two-column identity on a six-gap signed table at all 400 two-label register choices with $`n=10`$. The table tests the linear algebra independently of any target scalar. It compares the rank and minimum-column bounds for all 64 groups by exact elimination, including both possible slots. Ten groups have strictly greater cost than their rank. All triples at weight $`1/10`$ give total expected lower credit $`571/200`$. The perturbations use the coefficients of $`1,\epsilon,\epsilon^2`$ in lexicographic order, sufficient to separate every nonzero affine form on a two-dimensional perturbation patch. The second part checks 2,517 small intersections with the special positions at $`D=6`$, 729 price reconstructions and 924 interpolation bases. These checks are finite. The constructions and the universal quantifiers in (10) are hand proofs.
