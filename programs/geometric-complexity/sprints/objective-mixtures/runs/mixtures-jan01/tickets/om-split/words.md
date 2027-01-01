# Charging only changes of the target word

**SPLIT · [marked cuts](cuts.md) at `79c4132cc10d976fa0da8ae0cf31d9fb11b946eb`.** The positive product survives throwing away every factor that only pays a negative offset. It even survives dropping any collection of active terms whose **sum** does not vary with the target at the first mixture's winners. This removes the untouched block in the [interval comparison](intervals.md) at `ecc6ead3f80c6b1e79a12d635f2053db8c27e0da`. But one can pay the anchor rows' entire target losses on **all words** with a common $`O(D)`$-size dictionary for an open set of weights on suitable padded tests. Even genuine word payments with high width can recur on exponentially many pairs. The remaining mixtures are essential to the open problem.

## A product after deletion

Keep the hypotheses and anchor geometry of [the cut test](cuts.md#anchors-and-a-common-set-of-tests-between-each-pair). One may either pad by the prescribed initial segment or take each main and side mask to mean a distribution with **uniform** padding to size $r$ from the $r$ fillers. In the second version take generic weights on the list of these distributions. The selected words still have zero fillers. Every designated mask has the same padding size. The affine pairings restricted to them are still quadratic by averaging. Thus all steps of (4) apply, including the side-simplex argument for disjoint negative winners under its cap on $b$.

On the positive table write $`X_g,Z_g`$ for the winning words and winning negative vertices at $g$. Use the space

```math
 L_g^x=\mathop{\mathrm{span}}\nolimits\{f(x,z)-f(x',z):
                   x,x'\in X_g,\ z\in Z_g\}.                           \qquad (10)
```

At $h$ take any representing multiplier $`c_h`$. Start with its support. Retain any subset $E$ of that support satisfying

```math
        \sum_{i\in E}c_h(i)v_i=c_h^\top v\qquad(v\in L_g^x),           \qquad (11)
```

removing every index constant on (10). Equivalently, require each retained coordinate to be nonzero on some vector of (10). A minimal such subset exists by finiteness. Every retained factor actively changes on some two $g$-winning columns with the **same** negative vertex. It is positive on at least one of those two columns, so these marks are a subset of $`E_{gh}`$ in (4), still disjoint from the reverse marks.

**Claim.** For $`|E|\le D^2`$, every such choice at generic anchors obeys

```math
                         |E|\, w(L_g^x)\ge cD^2                        \qquad (12)
```

for an absolute positive $c$. No cap on $b$ is needed here once using the prescribed anchor masks. Disjoint negative winners are not necessary for (12). The larger-mark case already costs more than counting order.

**Proof.** Choose $h$ generically also for every coordinate shortening of (10). There are only finitely many options, since there are finitely many subsets of words, negative vertices and factors. As in [the earlier argument](cuts.md#why-an-unmarked-direction-is-free-of-readings), if the entire subspace in (10) supported off $E$ has zero reading at $h$, it has zero readings on all designated masks of $h$. Equation (11) gives the antecedent. In fact any signed representation on $E$ of this reading suffices for the dimension estimate, though actual payments require the support condition.

Apply the positive proof of (4) using (10) instead of $`L_{I_g}`$. To spell out the change, the projection to $E$ determines all readings on (6). Prescribe the reading spaces from projected parts of size at most $`\lfloor R^2/8\rfloor`$ on a tree of $E$. Select the tight tests, trace words and further mixture $u$ as in [the rank step](cuts.md#rank-on-a-further-face). Shorten (10) to the coordinates in $`I_u`$ before projecting. The readings on all one-part moves still vanish at the selected endpoints, since the lifts of those moves are supported in $`I_u`$ and in (10). The differences of selected trace columns with one fixed negative winner at $u$ belong to this shortening. Indeed that vertex is in $`Z_g`$ and their words are in $`X_g`$. The singles and pairs therefore give rank $`\Omega(D)`$ across the parts. The tree bound follows exactly as before, since projection after shortening only decreases charges on a fixed tree. No assumption that cut rank decreases on an arbitrary subspace of the full lift is made.

A related test can be applied even to only the **actual** word differences of the selected traces, projected onto $E$. Fix any $`z\in Z_g`$, possibly losing at $u$. Use the span of the differences against the empty trace at this $z$. Every difference has zero reading on every tight test by cancellation of the offset. Every one-part projected move lifts to a combination of these differences, so selection and the same rank estimate apply. This last version gives a high charge on one test-dependent subspace for each partition. It need not give the charge on a larger space without the shortening argument. It uses just the word losses, so the projected test itself also applies with a dictionary representing **only the anchor rows**, provided it linearly reads the designated differences. We verify the latter property below.

## A single dictionary on neighborhoods of the anchors

Here use the uniformly padded version. Each test first picks one marker $p$ (possibly the side pin) and an optional set $S$ of other nonfiller labels as in the anchor layout. Require $`\ell=|S|\le r/2-1`$, automatic in that layout for large $r$, and

```math
                    \mathbb E[\ell^2\mid p]\le 1                      \qquad (13)
```

at every marker of positive probability. This includes a relatively open set in each simplex of weights on the padded tests. Give the empty optional set most of the mass conditional on each marker, and every other optional set strictly positive mass. These sets of weights are full dimensional in their respective simplexes. They need not include the neighborhoods chosen to force disjointness by the side test for an arbitrary $Q$. With the interval body (7), **all** these anchors have disjoint negative winning faces because the padding is invisible and the two halves at each prescribed node are still tested. This persists on adding (7) to any $Q$.

**Claim.** All distributions satisfying (13), on all anchors together, admit $`O(D)`$ nonnegative factors for the unshifted word losses. Column functions are fixed for the whole family. No new factors are charged per marker choice, codeword, mixture or tie beyond the following count.

It suffices to treat the word mode with loss $`g_{\rm loss}`$. Switch off these columns in other modes and use single and pair inclusion probabilities as in [the direct check](orders.md#prices-losses-and-transfers). Let $q$ be the number of filler bits set on the word, $w$ the number hit by the padding, $x$ its bit at marker $p$ and $`j=\sum_{i\in S}x_i`$. All formulas below are conditioned on the marker and multiplied by its probability when combined. The conditioning is on the row. The factor columns depend only on the word.

**At $`q=0,1`$.** The padding hits at most once, so

```math
 g_{\rm loss}(w+x+j)=(1-w)(1-x)(1-j)+wxj+\binom j2 .
```

Use $`1-j=1-\ell+\sum_{i\in S}(1-x_i)`$. The only potentially negative coefficient after averaging is that of $`1-x`$. At zero filler bits it is $`1-\mathbb E\ell\ge0`$. At one filler bit the conditional chance of missing it is $`(1+\ell)/r`$, so the coefficient is $`(1-\mathbb E\ell^2)/r\ge0`$. The other columns use $`(1-x)(1-x_i)`$, $`x x_i`$ and pair products of optional bits. Each of the two cases has its own indicator in the column. Aggregate identical optional pairs across all markers. These are $`O(D)`$ columns.

**At $`q\ge2`$.** Put $`J=x+j`$ and $`\theta=(r-1-\ell)/r\ge1/2`$. Conditional on the mask before padding, $`\mathbb E w=q\theta`$. Thus

```math
 \mathbb E_{\rm pad}\,g_{\rm loss}(w+J)=
     \mathbb E_{\rm pad}\,g_{\rm loss}(w)
       +\big((q-2)\theta+2\theta-1\big)J+\binom J2 .
```

The first term depends only on $q$ and the pre-padding size, so $r$ indicators suffice after averaging. The second uses the nonfiller singles and those same singles times $`q-2`$. The last uses nonfiller pair products once each. Restrict all these columns to this case. Every coefficient is nonnegative. This proves the claim including arbitrary filler patterns and all losing words.

On the full simplex of uniformly padded main and side tests at $h$ there is an open set of weights satisfying (13) strictly and activating exactly the same terms of this formula. For example use strictly positive probabilities everywhere and strict (13). Positivity of the other coefficients is then determined by the test list alone. The span of these active column functions therefore reads all designated word differences, including those outside (13), by linearity of the word losses in the weights. This verifies the projected test discussed after (12), without any other table rows.

## High width inside the actual target payments

Here is an explicit stress test for (12). The split below is optional and reversible. It makes high width visible **even on a common block of paid target indices**. It exploits no negative offset.

In the zero-filler case split the factor $`1-x_{p_i}`$ of each main marker into $`2m`$ columns. Write $`M=\{i:x_{p_i}=1\}`$. Assign distinct integer nodes $`z_{ij}\in[m^2]`$ to ordered pairs of indices, and put $`d=\lfloor m^2/64\rfloor`$. Use the unused word bits to distinguish $d$ states and one blank state. There are enough unused bits even just within $`3r`$, since only $`7m+r`$ labels have been reserved. If $`|M|=m/2`$ and state $`e\in[d]`$ is indicated, put

```math
             U_{ij}=
      \frac{z_{ij}^{e-1}\prod_{l\in M,\,k\in[m]}(z_{ij}-z_{lk})}
           {2(m^2)^{m^2/2+d}} .
```

Otherwise use zero. Then $`|U_{ij}|\lt1`$ and it vanishes if the marker is on. Use the two columns $`1-x_{p_i}\pm U_{ij}`$ at each $j$, with the same mode and zero-filler gates as before. Give each $`1/(2m)`$ times the previous coefficient. The total stays exact with $`O(D)`$ columns.

At anchor $g$, on a winning word on which this block is enabled, every $`p_i`$ for $`i\in H_g`$ must be on by the tests with empty optional set. Thus nonzero $U$ requires $`M=H_g`$. At $h$, every marker in $`H_h\setminus H_g`$ has strictly positive split coefficients by strict (13). Every one of its $`2m`$ terms must survive (11) for this multiplier. Indeed take a blank word in the designated mode with only $`P_g`$ and the side pin on among the mask labels. Switch just this missing marker on, keeping the blank state. Both words win at $g$. All optional and filler bits vanish. In the formula for $h$ every changing term decreases, and each of the indicated terms decreases strictly. A collection with zero total change cannot contain one of them. This also works in the presence of additive offsets at fixed $z$.

Project (10) to the indicated split columns for all $`i\in H_h\setminus H_g`$. Write $`v=m|H_h\setminus H_g|\ge m^2/8`$. The projected space has dimension at most $`d+m`$ by the marker terms and the $d$ evaluation vectors. It contains the signed duplications of those $d$ vectors by varying only the state against the blank at $`M=H_g`$. Any $d$ distinct nodes give independent evaluations by the nonzero root factors and Vandermonde independence.

Every ternary tree on these $`2v`$ columns has an edge leaving at least $`2v/3`$ leaves on each side. Move toward any component containing more than half the leaves until none remains, then take the largest incident component. Each side sees at least $`v/3\ge d`$ distinct nodes, hence projection rank at least $d$. Its cut charge, the sum of the two projection ranks minus the space dimension, is at least $`d-m=\Omega(D)`$. Pruning from the original tree gives this lower bound on the original word differences too. This is an actual common linear-size block serving all these pairs. It can be merged back if one redesigns the dictionary. The unrestricted statement is (12), not the necessity of this particular split.

## What is and is not paid

For a full physical input table with budgets $a,b$ at $Q$, add the interval body (7) as in [the full-column comparison](intervals.md#keeping-the-entire-positive-table). Keep the resulting positive columns for use at all **other** mixtures. Append the common dictionary above and slacks from a negative lift of $Q$. At the low-second-moment anchors use just this dictionary, the latter negative slacks and the interval slacks. The offset terms have no effect on (10) or the marker switch. This costs $`a+O(D)`$ on the negative side and at most $`b+a+O(D)`$ on the positive side. With no supplied cheap table one may take $Q$ a point and use one target column indicator per word in the original table, an exponential cost. The total is then exponential. All added columns are fixed at all mixtures, including boundaries. A different coefficient rule on the same columns at other rows is permitted. The width claim of the preceding section concerns just the paid target block.

In fact **the interval body alone fails the full test exponentially**. Select subsets of the $m$ labels $`l_i^0`$, padded by inert fillers. They price no interval coordinates, so every negative vertex wins on every such row. Keeping that vertex and words supported on the same labels gives the common-column test, $`b\ge(3/2)^m`$. This also shows why the new anchor dictionary cannot be silently extended to every mixture.

The stronger challenge is to price the change from anchor multipliers to the further tests on the same words. The projected local rank, actual nonzero payments and even a large width of their joint space do not by themselves prevent reuse. No claim is made about all signed objectives.

## Checks

[Filler.lean](Filler.lean) checks the two loss identities, nonnegative linear coefficients for many hits, the missing-filler calculation and the split sum with nonnegativity. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](filler.py) import the adjacent [rank routine](intervals.py). They give 1,656 padded comparisons including equality in (13), 360 marker flips and 2,160 independent signed restrictions. The asymptotic geometry, accounting and selection arguments are by hand. This is author evidence with priority open.

```sh
T=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-split
python3 -B "$T/filler.py"
node graph/github_math.cjs "$T/words.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Filler.lean"
)
```
