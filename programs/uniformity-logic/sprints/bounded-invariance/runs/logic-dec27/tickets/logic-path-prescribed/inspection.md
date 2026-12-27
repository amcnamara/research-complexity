# One algorithm on the pair of inputs

Use the positive-size graph predicate [defined here](blocks.md). The following two statements are equivalent.

* **Prescribed graph inspection.** One deterministic algorithm takes $`\theta,1^n`$ and decides $`A_\theta(n)`$ in time polynomial in $`n+1`$ for each fixed $\theta$.
* **Unary machine inspection.** One deterministic algorithm takes a clocked nondeterministic unary polynomial-time machine $M$ and $`1^k`$ and decides acceptance on that input in time $`2^{O_M(k+1)}`$.

Both reject zero. Each machine description includes a polynomial limiting the **source** computation, for example $`C(k+1)^e`$ in a fixed effective syntax with integers $`C\ge1,e\ge0`$. An explicitly clocked simulation can also handle other supplied polynomial bounds. No running time exponent or constant for either **inspector** is given. The algorithm on each side is uniform over all its descriptions.

## From the machine inspector to the graph inspector

Given $\theta$, construct [the certificate machine](blocks.md) $`M_\theta`$ and the rank cutoff $`k_0`$ before reading the size. Write their complete descriptions, including the polynomial clock. On $`1^n`$ count in binary to obtain $k$, the bit length. Below $`k_0`$, test that **exact** size by direct graph enumeration. The entire finite exception interval is bounded computably from $\theta$, so even the full cost of this branch is bounded per description.

Otherwise write $`1^k`$ and give it to the machine inspector with $`M_\theta`$. Its answer at the first size of this block is correct for $n$ because the block is constant. Since $`2^k\le 2n`$, a bound $`2^{c_{M_\theta}(k+1)}`$ is at most $`(4n)^{c_{M_\theta}}`$. This is polynomial in the unary size for every fixed description. Counting the input, all arithmetic, machine preparation, copying and writing are included. No call to a nondeterministic machine is treated as a unit-cost operation.

## From the graph inspector to the machine inspector

Given $M$, compile [the unary table sentence](row.md) $`\theta_M`$ and compute $`k_M`$ before reading $`1^k`$. Charge the entire construction and expanded tree writing to the fixed description. If $`k\lt k_M`$, decide the acceptance question by enumerating branches of $M$ on $`1^k`$ to its declared deadline. There are only finitely many such inputs at fixed $M$, and their costs are effective. Otherwise write $`1^n`$ for

```math
 n=2^{k-1},\qquad m=k-3,\qquad n=2^{m+2}.
```

The unary work is $`O((k+1)2^{k-1})`$ even with a full counter scan per output mark. The inspector is polynomial in $`n+1`$ at this fixed sentence. Thus the total is $`2^{O_M(k+1)}`$, including all costs above. The answer is that of $M$ on $`1^k`$. This is a **single prescribed-size query**. There is no rounding of the input length or correction by a search for the first successful size.

## Precise scope

This comparison concerns the existence of a single deterministic procedure on machine descriptions and unary inputs. A separately chosen fast procedure for each unary language does not supply such a procedure by definition. For instance, embedding the machine index in a length that is only a constant multiple of $k$ per fixed index need not put all the different source clocks within one common polynomial in the encoded length. Padding to $`k^{e_M}`$ to fit the simulation can instead change the allowed deterministic time to $`2^{O_M(k^{e_M})}`$. The proof above needs neither maneuver.

The prescribed graph algorithm would yield the inclusive algorithm by testing all sizes from one through the bound. The [earlier inclusive result](../logic-path-logdegree/clocks.md) at `d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac` uses **blank** machines and asks for acceptance by a deadline. A positive larger deadline there can trigger a search up to a fixed first acceptance. Consecutive unary inputs here are different computations. The parity example gives both arbitrarily late successes and arbitrarily late failures despite an early success. An inclusive answer at every sufficiently large bound is then just yes. That particular inference back to exact sizes fails. No separation of the ordinary algorithm existence assertions is claimed.
