# Transferring the small joint space to an arbitrary supply of the same support

**Author theorem for the tractable control.** Let $`H=h_K`$ for [the full primary face](private.md#the-face-in-all-coordinates) of one fixed matching. Keep the [base orders with matched moves](routing.md). Given **any** signed graph for $H$ with $G$ physical maxima, the same whole global support as before admits a graph with

```math
3G+O(D\log D)                                                               \qquad (1)
```

maxima and one simultaneous choice of compatible open executions giving joint correction rank $`O(D\log D)`$ on all arrays. At each word a strict comparison selects the new value. No structural condition on sharing, signs, cuts or private graphs is imposed on the supplied computation. The size is within a constant factor of the optimum for this support by [the joint count](../all-continuations/joint.md#2-joint-rank-on-the-secondary-prices) at `74b00d2e09151ff17d210fca5b82b5fa0239bcb2`. Indeed its right side is at most $`3^{|T|}`$, forcing counting cost, and a derivative of any graph for the global support gives a graph for $H$.

The bound in (1) includes a separate charge for every call. With only two calls one can also get the upper bound using a removable persistent tie. The third supplies a strict test. This comparison concerns choices through the specified second exposures. It does not bound the rank across **all** open executions of the new graph.

## 1. Flattening the linked words

Fix a length array. Join every before word to its through word and join all four words of each dummy comparison. Identify repeated vertices. In each connected component the selector $i$ and every prefix bit are constant. Let $J$ be the set of targets whose bits vary within this component. For each such target $j$ an edge changed that bit, so on its side the included prefix labels are exactly the first $`\lambda_{ij}`$ in selector order. This also holds for the dummy. The component may involve both sides at the common word of the free branches.

We will compute a price change $d$ for which

```math
H(y)\le V(y)=H(\bar y)+\sum_e[d_e]_+,\qquad \bar y=y-d.                    \qquad (2)
```

This inequality holds for **every** $d$ by the unit box of $K$. The aim is to make the input $`\bar y`$ to one copy identical across the component on selected open executions. Then the copy contributes no backward differences to the comparisons. The construction uses the centered chart of [the global guard](private.md#the-face-in-all-coordinates). The coordinate index $e$ in (2) runs over all ambient coordinates.

Use $`x_{kj}=[y_{kj}]_+`$ for mixed edges and the shared [readings](routing.md) $`R_{ij}`$. Define

```math
\xi=\tfrac18\min_i |y_i|,\qquad f_j=\xi-|y_j|,\qquad a_{ij}=y_j+y_{ij}+R_{ij},\qquad c_{ij}=[\min(f_j,y_i)]_+ .
```

Here $i$ ranges over selectors, $j$ over targets. On every nonmixed payload pair, including **all cross-side pairs**, set $`d_e=y_e`$. On target singles set

```math
d_j=\sum_i\max(-c_{ij},\min(c_{ij},a_{ij})).
```

Use zero elsewhere. The intended open conditions are one positive selector price and $`J=\{j:f_j\gt0\}`$. For this selector $i$ and $`j\in J`$ the clipping will be inactive. Then

```math
\bar y_j=-y_{ij}-R_{ij}.                                                    \qquad (3)
```

The zeroing of cross-side prices removes any dependence on how a varying target on the opposite side was chosen. The original prices and their derivatives still enter the box term.

## 2. Testing the prefix sums simultaneously

The following test will ensure that $`R_{ij}`$ is the sum of mixed prices from $j$ to **exactly the included prefixes**. It costs $`O(D\log D)`$ for all selectors together. Choose a nonnegative scale

```math
t=\min\left(\xi/16,\ \min_{kj}x_{kj}/16,\ \min_{u\ \mathrm{payload}}|y_u|/4,\ \min_j|f_j|/4\right)
```

and require $`t\gt0`$. Take bits on selectors and payload singles according to $`y_u\gt0`$. On each side count the included prefixes, obtaining $n$ in units of $t$ as $`nt=\sum_k\min(t,[y_k]_+)`$. Verify on the selected order that these are an initial segment when the side contains an active target, meaning $`f_j\gt0`$. A moved matched prefix must then be included. Adjacent implications suffice and can be tested once per selector and side.

Fix one target with base prefix sums $`P_l`$. In addition to its middle-half reading from [the interval calculation](routing.md#physical-sharing), use two lists indexed by $`1\le k\le p`$,

```math
[P_{k-1}+t,P_{k-1}+2t],\qquad [P_k-2t,P_k-t].
```

Let $E(T),L(T)$ be the corresponding lengths covered to the left of $T$, without doubling. Each family has disjoint interiors. At $`T=P_l`$ both readings are $lt$. For a move from position $m$ use, for either function $F$,

```math
F_i(T)=t+F(\min(T,P_m)-x_m)+F(\max(T,P_m))-mt.
```

As in [the move calculation](routing.md#a-continuous-query), this is $`t+F(T-x_m)`$ through $`P_m`$ and $`F(T)`$ thereafter. With no move use $F$ itself. The additional cost is two more simultaneous interval computations per target, plus a constant number of comparisons per query. At any required length both readings are $nt$ at the exact query. Require at $`T=-y_{ij}`$

```math
L_i(T)\gt nt-t/2,\qquad E_i(T)\lt nt+t/2.                                 \qquad (4)
```

For no move, if $`n\ge1`$, the late test forces $`T\gt P_n-2t`$, so the first $n$ middle halves are covered. If $`n\lt p`$, the early test forces $`T\lt P_n+2t`$, so none of the later middle halves are covered. The unused bounds at zero and $p$ are unnecessary. Thus $`R_{ij}=P_n`$. For a move and $`T\le P_m`$ the same argument applies with $n-1$ at $`T-x_m`$, since $`n\ge1`$. The late test rules out $`n\gt m`$. For $`T\ge P_m`$ the early test rules out $`n\lt m`$ and the base argument applies at $T$. Together these give $`R_{ij}=P^i_n`$ in the selected order, as required.

## 3. A strict certificate with one more call

For the selected selector and bit pattern let $v$ denote their binary word with all products. Use the following additional strict tests.

* Require exactly one positive selector price, and require $v$ to be a true primary winner. This uses the three explicit alternatives in [the definition of the face](private.md#the-face-in-all-coordinates).
* For each nonmixed payload pair require $`y_e\gt0`$ if both bits are included and $`y_e\lt0`$ otherwise. At each active target for the selected selector require $`-c_{ij}\lt a_{ij}\lt c_{ij}`$ and require $`a_{ij}`$ to have the same strict sign as $`y_j`$. Then $`d\cdot v=\sum_e[d_e]_+`$.

A frozen label is any selector or payload label outside $J$. Let $`M(g)`$ count disagreement with $v$ on these singles, using $`1-g_u`$ for included and $`g_u`$ for excluded bits. Use a third copy to test

```math
\max_{g\in K}\left(\bar y\cdot g+tM(g)\right)\lt H(\bar y)+t/2 .             \qquad (5)
```

This is an affine shift of the input and output of a support call. To form $`tM`$ continuously use $`\min(t,[y_u]_+)`$ as the coefficient of $`1-g_u`$ and $`\min(t,[-y_u]_+)`$ as that of $`g_u`$. At targets cap both by $`[-f_u]_+`$ as well. Under the scale test these are exactly the desired coefficients.

Every vertex of $K$ has half-integral singles. See the [vertex criterion](../incident-pairs/gates.md#1-sign-coordinates-and-vertex-certificates) at `f31a422817bb69cd07500c71efc079ea02c1b908`. Directly, a vertex of this finite union's hull must be a branch vertex. A free McCormick pair is at an endpoint of its allowed interval there. If a single has value $`0\lt s\lt1/2`$ or $`1-s`$, move all occurrences of $s$ and $`1-s`$ by opposite small amounts. All equalities among tied endpoint formulas persist, and following those endpoints gives a two-sided segment through the alleged vertex. This proves the needed assertion, including with a forced single.

By (5) any vertex maximizing at $`\bar y`$ must agree with every frozen bit, since any disagreement costs at least $`1/2`$ in $M$. In particular its selector is $i$ and every prefix bit is fixed. At such a point every mixed product is the target single times the prefix bit, by the McCormick inequalities. Every selector product is also fixed or equal to its payload single. All other payload pairs have zero centered price in $`\bar y`$. By (3) and (4) the remaining coefficient of each active target single is

```math
-y_{ij}-R_{ij}+y_{ij}+\sum_{k\ \mathrm{included}} y_{kj}=0 .
```

Consequently that vertex scores exactly $`\bar y\cdot v`$. This proves $`H(y)=V(y)`$ under the tests, even if not every combination of active targets is feasible.

Realize the conjunction of strict tests as a nonnegative margin $`\rho`$ by using minima for conjunctions, maxima for alternatives and the positive part at the end. The inequalities are all between continuous piecewise linear signals. For instance use a disjunction of the negative selector price, the negative target flag and the required positive margins for an implication at $i,j$. Verify initial segments once per selector and side, and check the binary alternatives once per selector. These operations take $`O(D)`$ gates outside the interval computations and support calls. Implement

```math
\min\left(V(y),H(y)+\rho(y)\right).
```

This equals $H$ for all $y$ by (2) and the certificate. When $`\rho\gt0`$ it takes the first argument strictly. Omitting the entire certificate and using $`\rho=0`$ saves the tilted call but then choosing $V$ needs a persistent tie.

## 4. Open executions and rank

At a given secondary price, for each desired word of one component perturb singles with the signs of the word, positive for included bits. Use magnitudes $`64\epsilon`$ for selectors, $`16\epsilon`$ for frozen payload labels and $`2\epsilon`$ for active targets. Perturb nonmixed payload pairs with magnitude $`\epsilon`$ and sign according to the product. Leave the other coordinates unchanged. Here $`\epsilon`$ is sufficiently small and positive. The perturbed word is the unique maximizer since the secondary price already exposes it and the single perturbations force all bits by the box.

Now $`\xi=8\epsilon`$, the flags have exactly the desired signs, (4) holds at the exact lengths, and $`a_{ij}=y_j`$ at the selected selector. Hence all sign and clipping tests are strict. The shifted price $`\bar y`$ is just the secondary price plus the frozen single perturbations. In (5) the added term only reduces the penalties for missing those bits, by less than their magnitudes. The left side equals $`H(\bar y)`$ and the test passes strictly. This leaves an open neighborhood for every word.

The neighborhoods admit **one common execution of the shifted copy per component**. Indeed on these neighborhoods (3) overwrites each active singleton independently of its own price, the nonmixed pair prices are erased, and the other inputs are unchanged. The remaining inputs start identically and may be perturbed together. Their image in the shifted copy can be lower dimensional. Choose a generic common refinement in the remaining inputs, resolving persistent ties on that image identically. The regions pull back to open sets in the full centered chart, because the erased inputs may vary freely within the strict neighborhoods. Resolve the other computations by a final refinement there. This gives genuine open choices through each prescribed second exposure, including at coincident branch words. All constructions are homogeneous so the global guard continues to lose at sufficiently small steps from the primary.

On each tested difference the shifted copy has identical choices with incoming weight one, and the other two copies receive zero. Every passed coefficient difference and both slot differences within these copies are zero, including on the dummy combinations. The entire joint list of backward differences is therefore supported on the $`O(D\log D)`$ remaining gates. One fixed section can add at most $D$ dimensions. For these choices [the split](split.md#3-consequences) with zero residual also gives a matching lower bound on any constant fraction. Other compatible choices might use the supplied graph. For them the general lower bound is the [joint count](../all-continuations/joint.md#2-joint-rank-on-the-secondary-prices), which forces the same order if the **total** size is counting order. Nothing in (1) supplies such a total size.

## Checks

[Shift.lean](Shift.lean) checks both interval margins, the tilted exclusion, the overwritten price, flatness of the active term and equality with strict selection. All six use only `propext`, `Classical.choice` and `Quot.sound`. [shift.py](shift.py) uses [routing.py](routing.py) and [private.py](private.py). It tests 28,431 interval cases with 3,645 acceptances, and 41 components with 99 word exposures and three joins between sides on full three-label branches including fractional triangles. It compares the actual, shifted and tilted values, and requires the shifted price to be identical throughout a component. The asymptotic construction, circuit pullback and common rank proof are by hand.
