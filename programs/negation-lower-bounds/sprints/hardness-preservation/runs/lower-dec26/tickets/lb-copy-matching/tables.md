# Checking the two matching tables

Here CF denotes the [MatchingExponential files](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential) at the December 25 pin. MM denotes [the December matching manuscript](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf). We use CF's graph parameters, including its version of the closed hole. We require the **preliminary** entropy and averaging inequalities, not just the final Boolean lower bound.

## Frames, cells and the available estimates

Let $n$ be the number of nodes of the base expander counting both sides, with constant color count $D$, and let $`k=\lfloor n/(40D)\rfloor`$. See [BlowUp, lines 42–104](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L42-L104) and [Conditions](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Conditions.lean). A word assigns a color to every node. There are two independent frames, the layouts $`\kappa`$ and the masked positions $`\rho`$. Each is a product across the nodes. The [input definitions](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Inputs.lean) and [cell definitions](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Encoding.lean#L53-L72) give the following data.

* On the positive side, for fixed $`\kappa`$, an input is a perfect matching indexed by a table $`\xi`$. A fresh $`\rho`$ determines the cell for each word $a$. At each node the positive table consists of independent uniform permutations. A position and its required permutation are prescribed by the cell. The reference law draws a uniform position and uniform entry, and conditions the table accordingly.
* On the negative side, for fixed $`\rho`$, an input is a graph indexed by a table $x$ with a closed cut of surplus one. A fresh $`\kappa`$ determines the cell for each word $b$. The reference cell at one coordinate is $`\{\bot\}`$ with probability $`1/4`$, a uniform singleton $`\{w\}`$ with probability $`1/4`$, and $`\{\bot,w\}`$ with probability $`1/2`$ for uniform $w$ in the local pair alphabet. Given the coordinate cell choose a uniform member. These draws are independent under the reference law. In the actual framed cells the active position is prescribed a particular pair and the other external positions are prescribed $`\bot`$. The remaining entries use the layout. The negative graph ignores the closed hole's table.

In each case the conditional law is uniform on the cell. The reference input and cell marginals are $`\nu,\mu`$ of the [ordered estimate](prefix.md). The graph input depends on the fixed frame and input table only. That independence from the fresh frame is essential.

We use the following external inputs from the cited CF proof, corresponding to MM Lemmas 3.5–3.6 and 4.6–4.7. Let $`J_H,J_P`$ be the positive table lengths at holes and pigeons, and $L$ the negative length per node. Set $`K_-=(4(DJ_P)^2)^{J_P}`$. Here $B$ is a constant labelling the two tolerances.

| Side | $K$ | $B$ | $`\alpha`$ | $`\beta`$ | $`\zeta`$ |
|---|---|---|---|---|---|
| Positive | $1$ | $4$ | $0$ | $`1/2`$ | $`n\log_e 2`$ |
| Negative | $`K_-`$ | $`600`$ | $`1/2`$ | $`1/2-1/300`$ | $0$ |

1. For every word the cell index has density at most $`K^n`$ relative to $`\mu`$. See [the two density checks](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Conditions.lean#L83-L188). On the positive side the masked entry is uniform even given the positions. On the negative side the density bound allows all the external prescriptions at a node.
2. The halfway hypotheses preceding (4) hold with the displayed constants. Use [the reveal-half kernel](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Removal/Decoys.lean#L167-L194), [the set-or-value kernel](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Removal/AllowedValues.lean#L115-L160) and [product composition](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Removal/Halfway.lean#L70-L88). The additive loss is once per positive **table**, and zero for each negative entry.
3. At each node, write $`\tau_i`$ for the random conditional table law addressed by symbol $i$ from alphabet $I$. With other frame entries on which it depends held fixed, and $`\nu_u`$ the reference table marginal there, the [one-node estimates](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Lifting/LongTables.lean) give

```math
\mathbb E(\tau_i f)^2\le K\nu_u(f^2),\qquad
\mathbb E(\tau_i f-\tau_j f)^2\le K\delta_u\nu_u(f^2).
\qquad (8)
```

Here $`\delta_u=4/J_H`$ or $`4/J_P`$ on the positive side and $`16/L`$ on the negative side. The effective alphabet sizes are $D$ at a positive hole, $`D J_H^D`$ at a positive pigeon and $D$ at a negative node. For the enlarged pigeon alphabet the extra data are the neighboring active positions, indexed by color. In particular one must not use just $D$ symbols in its length condition.

## Keeping the mass factor

We derive (6) explicitly. Put $`T=(8DK)^{(B+1)40D}`$. The original lengths give $`|I|^3\delta_u\le T^{-2}`$ at **each** node. Expand a nonnegative function of the tables by averaging one variable at a time. At a node take the minimum over $i$ of the conditional average as the free term, and the excess over this minimum as the coefficient for fixing the node to $i$. These are nonnegative. The squared minimum is bounded by the square for any given symbol, and the squared excess by the sum over the comparison symbols $j$ of squared differences. Hence by (8) the squared norm gains a factor at most $K$ or $`K|I|\delta_u`$ respectively.

On the positive side process pigeons first with enlarged symbols, then holes. A pigeon's fixed-symbol law uses just its own randomness. The hole laws may depend on those earlier positions. On the negative side fix $`\rho`$ throughout and every node uses only its own layout. Thus at each averaging step we can condition on earlier randomness and on the as yet unaveraged input variables. The function being averaged has not used the current fresh randomness. Iterating gives, for a specified term indexed by a partial assignment $`\sigma`$,

```math
\|f_\sigma\|_2\le K^{n/2}\sqrt{\nu(f^2)}
     \prod_{u\in\mathrm{dom}(\sigma)} \sqrt{|I_u|\delta_u}.
```

This is the mass factor in [MM (3.1)](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf). In [CF's induction](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Lifting/Averaging.lean#L197-L224) keep the initial second moment instead of bounding it by one. The expansion is exact by minimum plus excess. After fixing the frame, renaming the index of each color at each node gives the required cell averages. Terms can disappear or have their symbols renamed without increasing the total mass. In particular the extra pigeon data are now fixed and impose no conditions on other **word** coordinates.

Sum norms over terms of width greater than $k$. On a given domain each fixed node costs a factor at most $`|I_u|\sqrt{|I_u|\delta_u}\le T^{-1}`$ after summing symbols. There are at most $`2^n`$ domains. This gives (6) for indicators with

```math
\Delta=(2\sqrt K)^n T^{-(k+1)}
   \le (2\sqrt K)^n(8DK)^{-(B+1)n}. \qquad (9)
```

## Uniform probability budget

For either side choose $`M=(4DK)^n`$ and $`\theta=(8DK)^{-Bn}`$ in [the ordered lemma](prefix.md#all-prefixes-at-once). The first term of (7) is at most $`4\cdot8^{-n}`$. Indeed the bases after the factor $`2^{1+s}`$ are

```math
D\cdot 2\cdot 4D\cdot(8D)^{-2}=1/8,\qquad
DK(4DK)^{1/2}(8DK)^{-2}\le1/32
```

respectively. By (9) the second term is at most $`b^2/(4D\sqrt K)^{2n}`$. The number $b$ of dyadic levels is $`O(n)`$ because all local alphabets and table lengths are fixed constants. Thus both errors summed over at most $`2^n`$ gates tend to zero.

The mass removed over that many gates is at most $`2^n/M=(2DK)^{-n}`$. Under $`\mu`$ a cell missing all final survivors has probability at most this mass by averaging over a uniform member. For a fresh frame the chance of even one such cell over all words is therefore at most $`2^{-n}`$. Neither this estimate nor the per-gate union bound assumes independence among gates.
