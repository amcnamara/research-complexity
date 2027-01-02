# A paid cut test for approximate partitions

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · constructive candidate on the [full signed grid](../../../../MODEL.md#the-registered-test). Combined with [localization](core.md) at `af67ce978026db4f22066e64e26e905524e7b441` this gives the requested **polynomial** price for constant cell cap $q$ and logarithmic residual rank $h$, and **quasipolynomial** price for polylogarithmic $q+h$. Neither the partition nor any weight, residual mask or count distribution is supplied. The price bound is on one ordinary linear lift.

## A common test

Write $`p=q+h`$, $`Q=\max(q,2)`$, $k=3r$, $`d=\binom k2`$, $`W=dJ`$, $`N=2dW`$. Each **view** is a nominal partition into at most $Q$ named cells, allowing empty parts, and a core $C$ of size polynomial in $p$. A given input may generate many views. A view covers a law if it is invariant under permutations within the cells of some actual assignment to the same names differing at most at $4p$ sites, all in $C$. The actual assignment can depend on the law. Accept every genuine mixture of covered laws, even with a different view per summand. Reject all forbidden names. No condition is needed on the generated views for a negative instance.

For [the exchange problem](span.md) take **all** the descriptions in the localization proof. Include a view for each nominal partition and one for each binary template with its two cells of ones and zeros. The pure law on a mask is invariant on its own two cells. Thus one correct description suffices for all its positive atoms and the background. Keep even unsuccessful guesses as harmless default views if needed. The tests share only unconditioned moments of the cut word. No positivity assumption on a proposed decomposition is built into soundness.

After rejecting negative entries and accepting zero, divide by mass $`\mu=\sum_e Y_e/\binom r2`$. Let $F$ be the resulting normalized loss polynomial on Boolean cut bits $`x_1,\ldots,x_k`$, using $`g(J)=(J-1)(J-2)/2`$ at a mask hit count $J$. A negative loss is at most $-\delta$, where

```math
        \delta=\frac1{4r(r-1)d\,2^W}.
```

Indeed $`r(r-1)\mu F`$ is integer. In the remainder all expectations over masks use normalized laws.

## The display of moments

Set $`s=32+8p`$, $`m=\lceil4\sqrt s\rceil`$ and $T=m+2$. In each view split every nominal cell into its exterior and core portions. Use one slice per possible vector of cut counts on all these portions, at most $`V=(k+1)^{2Q}`$ slices. For a portion $G$ let $`z_G=\sum_{i\in G}x_i`$ and let $`t_G\in \{0,\ldots,|G|\}`$ be the specified count.

Use reduced Boolean polynomials, with characters $`\chi_I=\prod_{i\in I}(1-2x_i)`$. In each slice take a real linear functional $L$ on characters having at most $2T$ core labels and at most two exterior labels. Impose

* The matrix $`[L(\chi_I\chi_J)]_{I,J}`$ is positive semidefinite, indexed by sets with at most $T$ core labels and at most one exterior label.
* For every portion impose

```math
                 |L((z_G-t_G)\chi_I)|\le b                         \qquad (1)
```

for all sets with at most $2T-1$ core labels and at most one exterior label. Here $b$ is a common nonnegative allowance. In each view require the sum of its slice functionals on the constant to be one. Equate these sums across views also on every singleton and pair. Write $\bar L$ for this common reading on quadratics. Require

```math
        \bar L(F)\le-\delta+b,\qquad 0\le b\le 2b_0,
                         \qquad b_0=4(k+1)^2.                     \qquad (2)
```

A violating cut realizes this display at $b=0$. In every view give its actual count slice the evaluation on this **same word**, and all other slices zero. This observation is valid for any generated views. To price the opposite direction, the next steps prove for a covered mixture that every feasible display satisfies $`\bar L(F)\ge -A b`$ for an explicit $A$. No decomposition is provided to the lift.

## What changes inside a slice

Fix a true covered component and a view covering it. For each cell, the exterior is unchanged. In the nominal core portion of size $n$ suppose $e$ sites leave the cell and $f$ join. Let $D$ be the departing sites, $I$ the incoming sites and $t$ the nominal core cut count in this slice. The sum of all $e$ is the sum of all $f$ and is at most $4p$.

Build the following **synthetic cut** solely to prove the estimate. In the exterior of the cell, select any fixed sites of the prescribed number. Use the actual core bits on incoming sites. On the $n-e$ common core sites use these rules.

1. For $`e\le t\le n-e`$, place $t-e$ fixed ones, the $e$ complementary bits $`1-x_i`$ for $`i\in D`$, then zeros. These fit. Their count is $`t-z_D`$.
2. For $`t\lt e`$ keep the original bits on the common sites.
3. Otherwise $`t\gt n-e`$. Again keep the original bits there.

All synthetic bits are Boolean functions of core bits alone, possibly repeated or complemented. The difference of an original and a synthetic **true cell count** is the exterior count error from (1), plus the nominal core count error in case 1. This last statement follows by subtracting $`z_D`$ from both core counts before adding the same incoming bits.

The component's loss averaged over its law is a quadratic in the true cell counts $`Z_i`$. It has constant one, singleton terms $`-\alpha_i Z_i`$, within-cell terms $`\beta_{ii} Z_i(Z_i-1)/2`$ and cross terms $`\beta_{ij}Z_iZ_j`$. The coefficients $\alpha,\beta$ are probabilities, taking zero for unused entries. This uses just transposition invariance of the pair data. Substitute the synthetic counts. Under $L$ the change is bounded by

```math
                            16(k+1)^3 b .                          \qquad (3)
```

Indeed each count difference uses at most two errors in (1). Each product difference uses the two count differences multiplied by the opposite original or synthetic count, each of character coefficient sum of absolute values at most $k$. For the within-cell term use the sum of the two counts minus one. There are at most $k$ singleton and $k^2$ pair terms. All multipliers are linear so (1) applies even to exterior bits. The comparison is for the averaged loss. The individual mask need not have the same hit count on the two cuts.

## A short interval for every individual hit

Now fix one mask of the component. Write $J$ for its hit on the synthetic cut. Each cell contributes an integer interval. The selected exterior constants have width zero and the selected incoming bits have width at most $f$. The common sites contribute as follows.

* In case 1 use the number of selected fixed ones as lower endpoint, adding at most $e$ to allow for the complementary bits.
* In case 2 take the interval $[0,t]$. For the upper bound use $t$ minus the sum over the entire nominal core portion, plus its bits outside the selected common sites.
* In case 3 let $u$ count the selected common sites. Use $`[\max(0,u-(n-t)),u]`$. For the nonzero lower bound the surplus is the sum over the nominal core portion minus $t$, plus the unselected complementary bits of that portion.

Thus for the summed endpoints $a,c$ we have $`0\le a\le c`$ and $`c-a\le\sum(e+f)\le8p`$. Both $J-a$ and $c-J$ are sums of nonnegative constants, bits or complementary bits, and at most $k$ signed count errors of (1). This is a polynomial identity. There is no assertion that a functional is supported on genuine words.

For $`a\ge2`$ use $`2g(J)=(J-2)^2+J-2`$. It gives $`L(g(J))\ge-kb/2`$ by the moment matrix and the lower endpoint identity. Otherwise $c\le s$. Apply the [cap identity](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape-plane/hit.md#interval-and-boolean-squares) at `d96e29b52e1a715b8189caa67121f0ccb9baf156`, checked in [the sprint review](../cc-check/review.md#coverage-of-one-retained-constraint) at `e4b3ae94b0f89f13b2e8c4f963af39cd30411940`. In the notation here it supplies

```math
       g(J)=J\sum_i A_i(J)^2+(s-J)\sum_i D_i(J)^2
                                +3\binom J3 P(J)^2,                 \qquad (4)
```

of base degrees at most $m,m,m-1$ respectively. The sum of the first two terms is the nonnegative interval polynomial of that proof. Triple products in the last term use **distinct positions**, even if the synthetic bits there are functions of a common variable. The identity survives substitution. Products of Boolean functions are idempotent. Thus the first and last terms have nonnegative reading by the core block of degree $T$. For $s-J$ use $s-c$ and the upper endpoint identity. All but the signed count errors are again nonnegative after multiplication by the squares.

Use $`\|f\|_1`$ for the sum of absolute character coefficients. Reduction is submultiplicative in this norm. For the vector $D$ of cap bases the following integer bound suffices,

```math
             \sum_i\|D_i(J)\|_1^2
                 \le D_*=\left((m+1)(s+1)(k+m)^m\right)^2.          \qquad (5)
```

In fact $`m\lt s`$. At each integer $j$ from zero to $m$ all three terms in (4) are nonnegative, so $`\|D(j)\|_2\le s+1`$. Interpolate at these $m+1$ integers. Each Lagrange polynomial at $J$ has coefficient norm at most $`(k+m)^m`$ since $`\|J\|_1\le k`$ and all denominators have magnitude at least one. Apply the triangle inequality in the Euclidean norm over base indices. Thus (1), used through degree $2m$, gives

```math
                           L(g(J))\ge-k(D_*+1)b .
```

Average this last inequality over the true component, apply (3), and sum over the slices of **its own view**. The resulting estimate is on the common quadratic reading. Now average over all components of the normalized law. This gives

```math
            \bar L(F)\ge-Ab,\qquad
                 A=V\big(16(k+1)^3+k(D_*+1)\big).                   \qquad (6)
```

Neither the number of views nor the number of masks multiplies the tolerance. The inequalities remain valid with arbitrary real weights, including arbitrarily small positive weights.

## Paying for the test on the stated grid

Use the established bit bound already applied in [the checked price calculation](../cc-check/review.md#precision-and-paid-size), namely Grötschel, Lovász and Schrijver as stated by [de Klerk and Vallentin, v2 of 16 July 2015, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/1507.03549v2#page=2), [journal version](https://doi.org/10.1137/15M103114X). For a rational affine slice of positive semidefinite matrices with a given rational feasible center and inner and outer radii relative to its equations, the theorem gives a rational feasible point within additive objective tolerance in time polynomial in dimensions, bit lengths, log radius ratio and log inverse tolerance. This is the only external pricing input here. The following checks pertain to this specific moment display.

Use the block diagonal matrix of all slice matrices, the two scalar slacks per inequality pair in (1), the scalar slacks in (2) and the scalar $b$. Impose the displayed rational affine equations, zero off-block entries, and the repeated-entry equations for character products. Every required character occurs as a matrix entry by splitting its indices into two permitted sets. The objective is the scalar $b$.

* Give every slice in a view with $v$ slices the uniform word functional divided by $v$, even on slices naming counts inconsistent with that functional. Each character block is then identity divided by $v$. All views have the same unconditional readings. Set $`b=b_0`$. The absolute count errors are at most $k$, and $`|F|\le 1+r+\binom r2`$ on words since the nonnegative normalized singleton and pair sums are $r$ and $`\binom r2`$. Thus every scalar slack is at least one. An inner Frobenius radius $`1/(2V)`$ works about this point relative to the equations.
* Every slice weight is between zero and one. By two-by-two minors each character entry has magnitude at most that weight. Every other entry is bounded in magnitude by $`4b_0`$ by (1)–(2) and the same coefficient sums. An outer radius $`10 b_0 n_0`$ suffices for total matrix order $`n_0`$.
* Take $`\epsilon=\delta/(4(A+1))`$. Read a feasible point within $\epsilon$ of the minimum $b$. Accept if its value exceeds $`2\epsilon`$. A forbidden word gives minimum zero. For a covered input (2) and (6) force $`b\ge4\epsilon`$ for every feasible point. Both implications have strict room. In particular no correctness relies on a small numerical error at a tie. The trigonometric coefficients behind (4) are absent from the display.

For $`c=|C|`$ the order of a slice block is at most

```math
                  (k+1)\sum_{j\le T}\binom cj .
```

The scalar count rows per slice number at most $`4Q(k+1)\sum_{j\le2T}\binom cj`$. All indices and equations, even in dense form, have description length polynomial in the summed orders, $k,W$ and $p$. In particular $`\log(D_*+1)=O(\sqrt p\log(k+p+2))`$, and the loss coefficients and tolerance have polynomial bit length. Slots and arithmetic on all branches can be padded to the proved bounds. There are at most $V$ slices per view. At $`c=p^{O(1)}`$ the binomial sums cost $`\exp(O(\sqrt p\log(p+2)))`$. Thus with [the generated list](core.md#fixing-the-nominal-assignments), all deterministic bit costs including the single bounded-slice reading above, exact signed decoding, and generation are polynomial in

```math
                         k,\ W,\ (k+1)^q,\ 2^{qp}.                 \qquad (7)
```

Use the ceiling $`m=\lceil\sqrt{16s}\rceil`$ by integer comparison. Use the [registered width computation](../cc-marginal-quadratic/fold.md#one-copy-of-the-supplied-lift) at `86d26dff56527abc07bdb09de8d8ebb6236d8a82`. When a guess fails, supply a fixed valid partition and empty core in its place. There is always at least one view. Unroll the bounded bit computation on the signed names with $G$ AND gates, free NOT and copies. For each AND use $`0\le z\le x`$, $`z\le y`$, $`z\ge x+y-1`$, and require the accepting bit by equation. Therefore the **physical linear price is at most $`2N+4G`$**, with $G$ polynomial in (7) by the ordinary polynomial overhead for bounded bit computations. The generator, including hardwired constants, has the same type of bound for given caps. The matrix display is used only via its established bit price. No matrix inequality is counted as a single physical row.

This gives one separator branch on all names including cancellations, allowing zero and excluding every negative entry. On nonnegative forbidden inputs the actual cut remains a witness in every view, preserving arbitrarily small strict losses. On covered genuine mixtures all ties are allowed and all loss readings are those of the original pairs, with the common winner unchanged. The free gap is unconstrained. There is no assumption on a chosen positive shift. This is a sufficient construction with partial completeness.

## Checks and attribution

[Counts.lean](Counts.lean) checks the interior count, the two endpoint comparisons, the elementary width and product identities, the high-hit identity and the final allowance contradiction. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. [counts.py](counts.py) checks 174,251 interval bounds through eight labels and 14,848 averaged orbit comparisons on nine labels, including 1,272 words that change. It replays the inherited parity, endpoint, near-width strict neighbor and four-bit controls. The general moment comparison, cap application and physical price are hand arguments. No numerical matrix solution is used as evidence.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-exchange
python3 -B "$D/counts.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Counts.lean")
```

The cap identity, vector interpolation estimate and bounded-slice pricing are inherited as cited above. Conditioning on exterior and core counts separately, the synthetic cut using the moved sites and sharing quadratic readings across views are the additional steps. They allow the cost inside the degree exponent to depend on the small core, despite potentially large cells. This is an author candidate. Independent review and priority remain open.
