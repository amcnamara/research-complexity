# A quadratic test for the second moment

Write $`T_r(f)`$ for the number of calls made by a deterministic program with uniform traversal rank $r$ on a fixed Boolean digraph table $f$ at size $u$. Repeated calls count. The choice to stop and every address can depend on earlier replies. Assume

```math
\mathbb E_r T_r(f)^2\le q^2\qquad\text{for every }f,\qquad
2\le q=O(\log u).
```

Let $`p_f`$ be the path acceptance fraction and $`\Phi_f=1-2p_f`$. Let $`\Delta_f`$ be the chance that a uniform labelled graph and its uniform relabelling have unequal bits. Conditional on the graph orbit, these are independent uniform orbit members. Put $`N=2^{u^2}`$ for digraphs allowing loops. Write $`\mu_O`$ for the average of $`(-1)^{f(G)}`$ on orbit $O$. The two ranks are independent **on the same table**. Thus

```math
S_f=\sum_O \frac{|O|}{N}\mu_O^2=1-2\Delta_f,\qquad
D_f=2p_f(1-p_f)=\frac{1-\Phi_f^2}{2}.
```

Exact zero and relative error at most $\epsilon$ imply $`|\Phi_f^2-S_f|\le\epsilon(1-S_f)`$ for every table, so $`||\Phi_f|-\sqrt{S_f}|\le\sqrt\epsilon`$. We prove $`\epsilon=\Omega(q^{-4/3})`$.

## Charge one order first

Choose a power of two $t$. Replace the output sign by **zero** on ranks costing more than $t$ calls. This is an auxiliary statistic. Let $`\Psi_f`$ be its rank average. On each fixed table

```math
|\Phi_f-\Psi_f|\le\Pr_r[T_r(f)\gt t]\le q^2/t^2 .\qquad (1)
```

Long ranks can be completely different on two inputs. We never require a common set of short ranks. A tail estimate after drawing the pair and squaring the bias could lose a square root at this step.

Start with the [comparison table](../logic-path-adaptive/coupling.md#a-fixed-efficiently-evaluable-input) at `b5f12be903c6d2586144eb46bf44a5dc012ab2ef`. It is one on $`G\lt\sigma G`$ in binary order, where $\sigma$ swaps disjoint consecutive vertex pairs. The nonfixed pairs cancel on each orbit. There are $`\lfloor u^2/2\rfloor`$ transposed pairs of matrix positions, so $`S_0\le b=2^{-\lfloor u^2/2\rfloor}`$ by bounding each squared fixed fraction by that fraction.

Independently switch some orbits to constant zero. Before choosing switches, take each rank's set of possible queried orbits through the first $t$ calls. Include every branch. At most $`B=2^t`$ query nodes are possible per rank. Set $`\alpha=\sqrt{u!/N}`$. Freeze at the original input every orbit in these sets with rank frequency $`w_O\gt\alpha`$. At most $`B/\alpha`$ orbits are frozen, of combined mass at most $`B\alpha`$. Switch the rest independently with probability $x$. Write $`\mathbb E_x`$ for this law and $`P(x)=\mathbb E_x\Psi_f`$.

* The switched gains of $S$ are nonnegative, sum to at most one and are individually at most $`\alpha^2`$. Hence $`|\mathbb E_x S_f-x|\le b+B\alpha`$ and $`\mathop{\mathrm{Var}}\nolimits_x S_f\le\alpha^2`$.
* The variance of $`\Psi_f`$ over tables is the average covariance of truncated signs for two independent ranks. Disjoint unfrozen supports give zero covariance, and any covariance is at most one in magnitude. The overlap probability is bounded by $`\sum_{w_O\le\alpha}w_O^2\le B\alpha`$.

Using (1), the triangle inequality and $`\mathbb E_x|\sqrt{S_f}-\sqrt x|\le\sqrt{\mathbb E_x|S_f-x|}`$ gives

```math
\left||P(x)|-\sqrt x\right|\le
\sqrt\epsilon+q^2/t^2+\sqrt{B\alpha}+\sqrt{b+B\alpha+\alpha} .\qquad (2)
```

This adapts [the earlier support argument](../logic-path-adaptive/tails.md#keeping-the-sign-under-control). Here the desired depth is so small that it is safe to count every possible node.

## Use the moment at a different bias for each length

For each rank reveal a switch at its first unfrozen orbit visit, even if the reply there is unaffected. Each leaf with $`n\le t`$ calls and $a$ distinct ones and $`b'`$ distinct zeros revealed contributes its sign times

```math
L(x)=x^a(1-x)^{b'},\qquad a+b'\le n,
```

weighted by the rank frequency. This counts an adaptive path exactly. Repeated addresses and later visits to a revealed orbit fix no new switch. Longer paths contribute zero.

Let $A$ be the Taylor polynomial of $P$ at zero through degree two. Group positive lengths into $`m/2\lt n\le m`$ for dyadic $`1\le m\le t`$. The zero-call group is constant. Put $`y=1/(2m)`$. For $`0\le x\le1/(2t)`$, the tail of the expansion of $L$ after the quadratic term has absolute value at most

```math
(x/y)^3 y^a(1+y)^{b'}\le 4(2mx)^3 L(y).
```

Indeed each omitted monomial has degree at least three. The numerator factor $`(1+y)^{b'}`$ is at most $`e^{1/2}`$ and $`(1-y)^{b'}\ge 1-my=1/2`$. The sum of the *unsigned* leaf probabilities in the group at $y$, averaged over ranks, is at most $`4q^2/m^2`$. This follows by averaging the fixed-table moment inequality under the switch law at **that** $y$. The group may be much rarer at $x$. Hence

```math
|P(x)-A(x)|\le 128 q^2 x^3\sum_m m
 \le 256 q^2 x^3 t\le 32 q^2/t^2 .\qquad (3)
```

Using a linear approximation here would remove the factor $m$ in the sum and incur a logarithm. Merely substituting Markov's inequality into [the previous individual tail bound](../logic-path-adaptive/tails.md#individual-tails-over-all-tables) also incurs a logarithmic loss.

## Four nodes suffice for all sign choices

Take $`z=1/(32t)`$. Write $e$ for the maximum of $`||A(x)|-\sqrt x|`$ at $`x=0,z,4z,16z`$. Quadratic cancellation gives

```math
64A(z)=45A(0)+20A(4z)-A(16z).
```

Thus $`64(\sqrt z-e)\le 45e+20(2\sqrt z+e)+4\sqrt z+e`$, so $`e\ge 2\sqrt z/13\ge1/(40\sqrt t)`$. Combining with (2) and (3) proves

```math
\sqrt\epsilon+33q^2/t^2+\sqrt{B\alpha}+\sqrt{b+B\alpha+\alpha}
 \ \ge\ \frac{1}{40\sqrt t} .\qquad (4)
```

Take the least $`t=2\cdot4^j`$ at least $`1024q^{4/3}`$. Then $`33q^2/t^2\le (33/32768)/\sqrt t`$. Also $`t=O((\log u)^{4/3})`$ and $`u!\le u^u`$, so the last two terms on the left are $`o(1/\sqrt t)`$. This gives the asserted lower bound. The proof needs no maximum call cap beyond termination and permits arbitrary use of earlier replies.

In fact for any fixed $`1\le p\le2`$ with $`\mathbb E T^p\le q^p`$ on each table, the same bands cost at most $`4(2mx)^3(2q/m)^p`$ each. The geometric sum is $`O((q/t)^p)`$, as is the truncation loss. Taking $t$ dyadic of order $`q^{2p/(2p-1)}`$ with a sufficiently large constant gives $`\epsilon=\Omega(q^{-2p/(2p-1)})`$. This includes the mean exponent. The [earlier one-table mean bound](../logic-path-adaptive/coupling.md) works under a weaker hypothesis at that endpoint. It charges only the fixed comparison table.

## Prior methods and checks

[Holtz, Nazarov and Peres, v3, Theorem 8 and Section 3](https://arxiv.org/pdf/0808.1936v3#page=7), [journal version](https://doi.org/10.1007/s00365-010-9108-5), use dyadic positive Bernstein increments and a derivative bound to infer smoothness from exact coin simulation. That is a close precedent for grouping leaves. Here there is a finite approximation error, only the square of the output mean is prescribed, and the compiler can repeatedly visit chosen orbits. The direct tail comparison at $y$ supplies the local polynomial estimate after freezing. No regularity theorem or priority assertion is needed.

Run `python3 -B endpoint.py`. The [exact test](endpoint.py) uses the six two-point orbits at size two, a popular first query, repeated probes and 63 rank classes with a 37-call branch. It computes the largest second moment over 64 switch settings, $`428/9`$, and compares direct enumeration with leaf weights after freezing, including the variance and unsigned remainder charges at all four nodes for $`t=2,4,8,16,32`$. It also checks the eight possible nonzero-node sign choices. This is an adversarial test of the proof steps, with no accuracy promise on the toy program.

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-moments/Endpoint.lean
```

Pinned Lean 4.19.0 checks `truncate` on a list of output bits and lengths, `cancel` and `obstruction` in [Endpoint.lean](Endpoint.lean). All use `propext` and `Quot.sound`. These are integer calculations after clearing denominators. The choice $`t=2\cdot4^j`$ makes $`\sqrt z=1/(8\cdot 2^j)`$ rational. The polynomial has rational coefficients because there are finitely many equally weighted ranks. The leaf probability, concentration and asymptotic arguments are hand proofs.
