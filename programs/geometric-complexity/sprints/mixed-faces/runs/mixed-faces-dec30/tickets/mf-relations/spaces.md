# Both sides of the numerical factorization need large null spaces

**Arbitrary supports at the scale of the parent rank tests.** Use [the relation model](relations.md) at `c291f0ada24169b6576a95f2fcfc0abb88b35727` and [the fiber argument](fibers.md) at `312c26196cfc328a4e949d5b01f1c120347a36c2`. Fix $`p=m`$, $`d=m^2`$ and $`C\ge1`$. Suppose the section passes (2) with $`b\le Cpm^{3/2}`$. Choose any one witnessing decoder per test, common to all labels, padded by zero on every unavailable slot. In $`\mathbb R^b`$ let

* $L$ be the span of the slack columns at all one-selector atoms,
* $D$ be the span of the decoder rows over all tests.

Here $D$ denotes a subspace, local to this note. Both spaces have dimension $`\Omega_C(pm^{3/2})`$, yet their ordinary scalar pairing has rank **exactly** $`d+2pm`$. In particular each contains a space of dimension $`\Omega_C(pm^{3/2})`$ annihilating all of the other. Quantitatively,

```math
 \begin{aligned}
     pT &\le (\dim L)\ln\big(eb/\dim L\big),\\[0pt]
     \dim D &\ge d+\frac{3\lceil p/2\rceil d}
                              {64\lceil8192 C^3\sqrt m\rceil},\\[0pt]
     b &\ge \dim D+\dim L-d-2pm,                                     \qquad (20)
 \end{aligned}
```

where $`T\gt m^{3/2}/5`$ is the [parent's sampling price](../mf-intersect/sampling.md) for $`m\ge128`$. The two rank requirements apply to all real choices of the numbers. Charging every inequality independently by its possible supports misses the large mutually annihilating subspaces.

## A basis among surviving rows

For a given test choose a basis of its available slack rows restricted to the one-selector atoms. All readings on these columns are still recovered by adjusting the decoder. Put $`s_i=\sum_j h_{ij}`$, summing the two-sided mean projection densities at all labels. The [parent sampling bound (5)](../mf-intersect/sampling.md) applied to just these basis rows gives a sum of $`s_i`$ over the basis at least $`pT`$. It uses the same columns and both projected fiber sets, with all the other decoder vectors zero.

Under a uniform test let $`r_i`$ be the probability of including slot $i$ in this basis. The probability of availability bounds $`r_i\le e^{-s_i}`$, and $`R=\sum_i r_i\le\dim L`$. Concavity, taking zero summands by continuity, gives

```math
 pT\le\sum_i r_i s_i\le\sum_i -r_i\ln r_i
            \le R\ln(b/R)\le(\dim L)\ln(eb/\dim L).
```

The final upper envelope is increasing up to $b$. In particular $`\dim L=o(pm^{3/2})`$ is impossible at this width since $`u\ln(eC/u)\to0`$ as $`u\to0`$ from above.

## Sampling whole fibers prices decoder rank

Fix a test and a label with available sum $`\sum_i h_i\le C m^{3/2}`$. Write $`v_i`$ for the decoder vectors and $`S_x`$ for the available slots positive somewhere when the left word is $x$ at this label. We claim

```math
  \mathbb E_x\dim\mathrm{span}\{v_i:i\in S_x\}
        \ge \frac{3d}{64k},\qquad k=\lceil8192 C^3\sqrt m\rceil.        \qquad (21)
```

This holds with the sides exchanged as well. In particular even the **rank** of the directions on one of these fibers must be of order at least $`m^{3/2}`$, though the required reading along it is only affine in $m$ variables.

For any fixed common space $H$ of dimension at most $`d/16`$, the sum of the probabilities of positive available slots with $`v_i\notin H`$ is at least $`\gamma m`$ for $`\gamma=1/(1024C^2)`$. Indeed apply the proof of [the pointwise rank bound (6)](relations.md) using **all** available vectors to choose a basis modulo this $H$. That proof uses only the upper bound on its dimension and the sum of $`h_i`$. Each basis vector lies outside $H$, so the count of positive locations is at least the sum of the basis sizes. There is no restriction here on how the common space is obtained.

Sample $k$ independent uniform left words and let $H$ be the span of all their fiber vectors together. The expected sum of the probabilities just described, using fresh word pairs for incidence, is at most

```math
    \sum_i\alpha_i\beta_i(1-\alpha_i)^k
         \le \frac{\sum_i\beta_i}k
         \le \frac{2C m^{3/2}}k \le\gamma m/4.
```

A slot outside the span must have missed every sampled fiber. Use $`kx(1-x)^k\le1`$ on the unit interval. Thus the sample span exceeds dimension $`d/16`$ with probability at least $`3/4`$. Its dimension is at most the sum of the individual fiber ranks. Taking expectations proves (21).

Begin with an empty prefix of test choices. For each prefix consider the span of the rows of the chosen decoders for **all** completions. At each of the first $`\lceil p/2\rceil`$ steps there is one completion and one remaining label with the cost bound for (21), by the [prefix averaging argument](fibers.md). Choose a left word achieving at least (21) there. Restrict the current span to the coordinates of that label's $`S_x`$ from this completion. Its image has dimension at least $`3d/(64k)`$ by the rank of the decoder submatrix. Every completion after prescribing this left word has zero rows on those coordinates. The span dimension therefore drops by at least that amount. The last span has dimension at least $d$ because (3) on a single label spans every mixed entry. This proves the second line of (20).

## What can be seen in the pairing

By (2), evaluating all decoder rows on all columns gives just the functions in (3). At the test fixing all left words to zero these give the $d$ products common to all labels. Vary a single prescribed left bit to isolate any label's right singles by subtraction. Do the converse with a fixed right word for the left singles. All these functions are independent by evaluating the separate multilinear monomials at each label. There are no other terms in (3). This gives the pairing rank and the last line of (20) by rank-nullity. The proof uses compatibility across labels and a single section across all tests.

For actual full-face lifts choose decoders from the two perturbations as in [the parent](../mf-intersect/sampling.md). One can now replace $L$ by the span of **all feasible slack columns**, including fractional points. The dimension lower bound still holds by inclusion. The pairing has the same rank because the perturbation decoders read the exact affine output functions everywhere. Those functions are linear combinations of the $d$ mixed entries and $`2pm`$ selector-bank entries. The one-selector atoms already certify independence.

Thus at this width both the dimension of the slack image and the dimension of its linear dependencies must be large, even after changing descriptions. This condition and the [winning-face excess](fibers.md) leave open the existence of a design satisfying both at once. Neither one raises the unrestricted sampling order.
