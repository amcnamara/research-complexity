# Counting the first failed margin

This checks the implication from [the two conditional tail bounds](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md) to the common reliable set in [the score argument](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md). It works directly with the failed inequalities. There is no need to construct a core or choose endpoints of walks.

## A finite lemma

Let $`\mu,\nu`$ be the two original marginal laws. Write $`p(u,v)`$ for the original joint weight on good edges and zero elsewhere. Thus the row deficits are nonnegative and sum to at most $b$. Fix $N$ possibly overlapping events $`A_i`$ on the row side. Each event has its own collection of tests. Each test $y$ has **two** coordinates, row scores $`F_{i,y,k}(u)`$ for $`0\le k\le K`$ and intervening column scores $`G_{i,y,k}(v)`$ for $`0\le k\lt K`$. Here $y$ may range well beyond the column support. Strong at level $k$ means that both coordinates are at least $`m_k`$ or both are at most $`-m_k`$, where $`m_{k+1}=m_k-2\delta`$.

Assume strength at zero for every row in its events and all their tests. Suppose for every event, test, step and **individual coordinate**, suppressing those indices,

```math
\begin{aligned}
\sum_{v:\lvert F_{k+1}(u)-G_k(v)\rvert\gt\delta}p(u,v)&\le\mu(u)/8,\\[0pt]
\sum_{w:\lvert G_k(v)-F_k(w)\rvert\gt\delta}p(w,v)&\le\eta(v).
\end{aligned}
\qquad (1)
```

All sums in (1) include the full opposite support. There is a single set $D$ on which all required strengths hold, simultaneously over tests and depths, with

```math
\mu(D^c)\le\frac43\left(b+2N\sum_v\eta(v)\right).
\qquad (2)
```

**Proof.** Put in $S$ every row that ever fails. For each such $u$ choose its earliest failure depth $`j(u)+1`$, one event $`i(u)`$ and one failing test there. In this row count only edges with both changes in the first line of (1) at most $`\delta`$ for this witness and step $`j(u)`$. By the two row bounds, the total counted weight is at least $`3\mu(S)/4-b`$.

Group the counted edges by column $v$ and assigned event $i$. In a nonempty group take the row $u$ minimizing $`j(u)`$. For **every** contributing row $w$ in that group, $`w\in A_i`$ and $`j(w)\ge j(u)`$. At depth $`j(u)`$ the row $w$ must therefore still be strong for the test chosen by $u$. If both changes in the second line of (1) were small at $w$ for this test, the intervening scores at $v$ would transfer the common sign and lose at most $`2\delta`$ in margin on the way to $u$. This contradicts the failure. The group has weight at most $`2\eta(v)`$, using only the two column bounds for the **one** minimizing witness. Summing and taking $`D=S^c`$ proves (2).

The use of a minimum here matters. Charging each depth, each observer or each active test separately would lose the claimed uniformity. A row can belong to many events but contributes only under its chosen witness.

## Applying the lemma

Use the stopped law before sending the designated block. To translate from the [parent notation](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md#different-precisions-in-the-two-directions), take $`N=n^2`$ events indexed by ordered pairs of true tiles, including the diagonal. Tests are all observers activating the pair, including observers of probability zero. Apply the two prediction vectors to the even and odd forecasts to form $F$ and $G$ above. Their norms are two, so take

```math
\delta=2\tau,\quad m_k=\frac13-4k\tau,\quad
\eta(v)=\frac{10^{-10}}{n^2}\nu(v),\quad
b=10^{-24},\quad \tau=10^{-14},\quad K=10^{10}.
```

The first line of (1) uses the **odd** tail given the row, the second the **even** tail given the column. Strength at zero follows because both representative questions are legal and use the same exact second bit. The loss bound is below $`3\cdot10^{-10}`$ and $`m_K\gt13/40`$. This gives the required pairwise agreement at each depth. The sign may still vary across depths. This lemma does not replace the sign test for the actual observer.

[FirstFailure.lean](FirstFailure.lean) proves `aggregate` by minimizing over contributing rows, `transfer` by the two scalar inequalities, `loss` by the two tail estimates and `uniform` by picking the first failed depth and its event and test. In `uniform` the collection of observers need only be nonempty. It has no cardinality bound. The formal statement uses general nonnegative column budgets and the exact recurrence for the margins. Producing the hypotheses from the forecasts and substituting the parameters are hand steps.

## Why exchanging the precisions fails

Here is a control **only for the inference from the tails**. Let $`M=2^{100}`$, with one column in the joint law. Rows are uniform pairs $`(i,s)`$ with $`i\in\{0,1\}^{100}`$ and $`s\in\{-1,1\}`$. The question is required to be $i$, one tile per index. Take the target $s$ and a singleton observer. On a uniform public string $r$ of length 100 write $`\rho_i(r)=(-1)^{i\cdot r}`$. Send $`s\rho_i(r)`$ in the first code and multiply by $`\rho_i(r)`$ to answer. The exact second code sends $s$ directly. Both separate codes are exact.

Use the label indicators in the real space of square-integrable four-vectors on tapes, padding with two unused labels. All forecasts from the first column mean onwards equal $`(1/2,1/2,0,0)`$. The centered initial vectors are $`s\rho_i(e_1-e_2)/2`$. For one sign they are orthogonal with squared norm $1/2$. For every unit direction Bessel's inequality gives first column tail at most

```math
\frac{1}{2M\tau^2}\lt\frac18.
```

The odd tails are zero. Thus the **exchanged** bounds hold with every edge good. Yet every row's true score goes from its exact sign to zero at the first even return. On its own tile the prediction vector divided by two sees deviation $1/2$ on both rows of that tile, already mass $`1/M\gt10^{-10}/M^2`$. The correct fine column bound excludes the example. This test makes no small-gain assumption about an extension and gives no obstruction to the chain itself.
