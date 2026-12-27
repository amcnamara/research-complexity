# The binary shared projection fails on some four-regular expanders

**LOSS · gadget · candidate handback.** No, the proposed OR and AND projections do not exist on every host. At the requested scale $`r=2^k\asymp v/(\log_2 v)^2`$ there are simple four-regular expanders on which **at least one** of the $r$ independent expanding blocks has order

```math
O(\log_2 v\,\log_2\log_2 v).
\qquad (16)
```

The proposed minimum was of order $`(\log_2 v)^2`$. The conclusion includes arbitrary overlaps, constant and repeated wires and even the [nonlinear separate maps with fixed bounded lists](witness.md). Every edge of **every block being compared** has two addresses, just like the host. The proof of (16) uses the general minor theorem. There is a separate obstruction to importing a linear zero-NOT bound which needs no minor theorem and works for **every** growing $r$ with $v/r$ growing.

## Scope and comparison

Fix the [locally sparse sequence](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/hosts.md#one-family-with-three-simultaneous-properties) at degree four, for all sufficiently large orders $v$. These hosts have a common positive expansion lower bound, logarithmic girth, $`B(H)=O(v/\log_2 v)`$ and induced edge excess at most $`Cs/\log_2(2v/s)`$ on any $s$ vertices. Fix any public odd-total charge per host once. The negative results are simultaneous in the maps, source charges and budgets. This is a test of the **universal** assertion. The [central family and its single charge](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) stay exactly as chosen. Its simultaneous lower bound retains its original hypotheses.

Use the [full vertex-port closures](../../../../CONTROL.md#the-promise-matters). Each host has $P=16v$ ports, with $2v$ independent address bits and $4v$ independent table bits on the private sides. Accept every word containing a coherent address row and reject every word contained in one table column. Separation is exact, with arbitrary behavior in the gap. Count each physical binary AND, binary OR and unary NOT once, including all producers and input negations. Inputs, constants, wires, depth and fan-out are free.

The source graphs are connected and simple, of degree at most a fixed $D$, order $`n_i`$ and port count between $`n_i`$ and $`2^D n_i`$. For (16) require a common edge expansion lower bound $`\eta\gt0`$. Write $`n_*=\min_i n_i`$, $m=v/r$, $`L=\log_2(2r)`$ and $`l=\log_2(2m)`$ for $`1\le r\le v`$. Let $`M_i`$ be one plus minimum monotone size on block $i$. All constants can depend on degree, expansion where used, and the fixed list bound. All comparisons below are on the same host for each $v$.

| Quantity at $`m\asymp(\log_2 v)^2`$ | OR | AND |
|---|---|---|
| Maximum possible $`n_*`$ on the sparse sequence, expanding blocks | $`O(\log_2 v\,\log_2\log_2 v)`$ | $`O(\log_2 v\,\log_2\log_2 v)`$ |
| Upper bound on $`\min_i\log_2 M_i`$ there, expanding blocks | $`O(\log_2 v)`$ | $`O(\log_2 v\,\log_2\log_2 v)`$ |
| Attainable $`n_*`$ on **every** fixed-expansion four-regular host | $`\Omega(\log_2 v)`$ | $`\Omega(\log_2 v)`$ |
| Attainable $`\min_i\log_2 M_i`$ on every such host under the checked fixed-family premises | $`\Omega(\log_2 v)`$ | $`\Omega(\log_2 v)`$ |

Thus at this scale the OR comparison by minimum source hardness has sharp worst-host order under the checked premises. For AND a factor of order $`\log_2\log_2 v`$ remains between the estimates.

## Why the order bound holds

In OR one common negative witness has to work against every separate positive block. In AND one common positive row must work against each separate negative. An actual monotone projection gives precisely the necessary pair of private maps by looking at the extreme positive and negative inputs. Each directed difference reads a source port in the tested block. Its vertex is a valid source defect. For the more general maps the list at a host vertex must contain an actual defect from that block for **each** host defect, on every pair. A list of at most $`\lambda`$ candidates can be resolved in $`\lambda(D+1)`$ bits. See [the witness and cost argument](witness.md#why-the-hypotheses-include-projections).

The [splitting lemma](split.md) projects the direct sum of private function spaces, processing all the other side's tests of each block. It charges at most $3B(H)$ extra bits across blocks beyond the initial interference. After the projection the tests can be lifted back to the original inputs. Each block needs its own discarded edge set and two short messages. The edge sets are disjoint **as a conclusion**. A correction involving several later blocks is paid once.

In [the application](witness.md), the full OR problem uses arbitrary tables. For AND use allowed tables with effective singleton demand at a lightly listed vertex. This gives the full one-bit product game on that block. Idle defects can move when the other inputs change. Their total interference costs at most $`\Delta\lambda v/n_*`$ additional bits by (5)–(7), where $`\Delta=4`$ here. On a remaining component both parties can send parities and locate a defect after transmitting the factors on the edges off a tree. This is a deterministic tree on the **source inputs**.

Apply (6), using (13) in [the averaging argument](full.md#residual-graph-and-or) at $R=r$. Some index simultaneously has $O(m)$ listed host vertices, $O(m)$ discarded edges and communication surcharge $`O(m/L+m/n_*)`$. For that block, the full OR depth or the restricted AND depth is at most $`O(l+m/L+m/n_*)`$. By [the tree rank bound](rank.md), each such depth on an expanding block of sufficiently large order is at least a constant times $`n_i/\log_2 n_i`$. Hence, absorbing bounded orders,

```math
\frac{n_*}{\log_2(2n_*)}
 = O\left(l+\frac{m}{L}+\frac{m}{n_*}\right).
\qquad (17)
```

Indeed $`n/\log_2 n`$ increases eventually. By (5), $`n_*\le\lambda m`$. Comparing the first two terms with the last term in (17) gives

```math
n_* = O\left(l^2+\frac{ml}{L}+\sqrt{ml}\right).
\qquad (18)
```

This proves (16) and more generally gives $`n_*=o(m)`$ whenever $`m\to\infty`$ and $`\log_2(2m)=o(L)`$. Bounds on the minimum also bound any fixed positive quantile up to constants at the requested scale. Keep just that fraction of blocks and put the others at zero for OR or one for AND. For private maps alone, fix omitted common-side inputs arbitrarily. The retained count need not be a power of two in (5)–(18).

In (9)–(11) a fixed larger alphabet is used **inside a block** to prove a tree lower bound of order $`n_i/\log_2 n_i`$. The maps under test do not have to serve those larger letters. This step uses [Chuzhoy and Nimavat, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) and a direct rank calculation. The earlier [large-alphabet path obstruction](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/transport.md#the-small-forest-contradiction) cannot be applied at two addresses. Here whole blocks replace those paths. No enumeration of shared edges is charged to a putative projection. Unlike the [older overlap bound](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/residual.md#a-matching-ceiling-for-this-extraction), both the discarded graph and the communication cost are derived from arbitrary private maps.

## If the linear zero-NOT premise is granted

Even with no expansion assumption on the blocks, [the full-game bounds](full.md) give

```math
\min_i\log_2 M_i
\le
\begin{cases}
 O(l+\sqrt m+m/L) & \text{for OR},\\[0pt]
 O(l+m/\sqrt L) & \text{for AND}.
\end{cases} \qquad (19)
```

In AND the proof of (19) tests **all** Bob columns. After each common-row restriction the earlier tests are recovered, and XOR translates restore any missing rows. The product game alone could not give (19). For the AND entry in the table use the smaller bound from (16), since sending a complete row and an answer takes $`O_D(n_i)`$ bits. In OR (19) already gives the indicated order.

Whenever both $r$ and $m$ grow, (19) is $o(m)$. If linear two-address zero-NOT hardness holds on the permitted source expanders, blocks all of order $`\Omega(m)`$ would contradict (19). This conditional exclusion includes arbitrarily slow unbounded growth of $r$. Even without that premise the projections cannot make the **minimum** full log hardness of the blocks linear in $m$.

For an actual projection, substituting it into a separator paid at $s$ gates costs no new gates. The [disjoint OR comparison](https://github.com/amcnamara/research-complexity/blob/60de8f6c624eb7fd450db1a1a07b83c8b1d8a19e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#the-reverse-region-and-the-restriction) or [partial AND comparison](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md) at $`r=2^k`$ extracts one block's monotone separator at cost at most $s$. With fewer than $k$ NOTs discard excess blocks using the respective neutral word. Thus the generic guarantee from this extraction is $`s+1\ge\min_i M_i`$. A proof locating a more expensive successful block could use extra information. No such extraction from a circuit is asserted for arbitrary separate maps.

Conversely [the common construction](fit.md) fits either projection at total bounded-degree order $`O(v/\log_2 v)`$ with a sufficiently small constant. It uses the same embedded graph and source wire positions for the two choices. Taking copies of the already checked family **as sources** gives the last row of the table under the [three checked inputs](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) and the minor theorem. The existence of the projections alone needs no circuit lower premise.

**Decision.** This rules out the universal projection strategy. It gives no upper bound on $`C_k`$ for any host. The target $`\log_2(2C_k+1)=\Omega(\log_2 v+v/2^k)`$ on every expander remains open. A distinct next test is an adaptive sequence of single-block substitutions whose later rows or columns depend on the earlier successful restrictions. The first thing to check is whether such a sequence still supplies the common changes in (7). Without them the joint splitting argument need not apply. For independent review, first challenge the lift through mixed repairs in (3) and the idle-column restriction in AND.

[Verification, prior comparisons and replay](checks.md) distinguish formal checks, finite tests and external premises.
