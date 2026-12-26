# When the selected observations share their circuits

The two branches of [the mean bound (5)](rounding.md) are attained up to polynomial factors in block length **for the extraction rule in [the obstruction](extraction.md)**. This statement includes gates to compute the selected observations, even if implemented together from scratch. The rule must realize their actual functions on every raw word of the fresh block and then decode. It may share gates between all these tasks. The lower bound does not apply if the circuit need only realize the final answer.

The many-small-draw example of [equation (1)](extraction.md#result-and-exact-access-restriction) has $`t=2^{2k}`$ columns, $`m=\Theta(k^3)`$, mean cost $`O(m)`$ and $`\epsilon=\Theta(k/2^k)`$. It already costs $`\Omega(k/\epsilon^2)`$ indices for the permitted degree-$`k`$ decoding. We give a second example in which a small atom mass and a large individual price matter simultaneously.

## Extra raw inputs

Keep $`k,r,t,\mu,\delta`$ from the obstruction. Fix any real $`\beta\gt0`$, set $`\ell=\lceil\beta k\rceil`$ and $`B=2^\ell`$. Add dual rails for one mode bit $c$ and $`\ell`$ data bits $y$, meaning a zero indicator and a one indicator for each. Require exactly one high wire per pair for validity, as before. The new raw length $m'$ is still $`\Theta_\beta(k^3)`$. The target on valid words is $`c\lor[b=1]`$. Extend it using the same validity rule as in the obstruction, with all new pairs included. Take exact guard $`[c=0]\land[b=-1]`$, computed positively using the rails. On a valid word the two frozen answers are one and zero, irrespective of mode. At both a mode-zero winner and every mode-one word the guard is low. The source and the unconditionally positive redesign cost $`O(m')`$.

Choose $t$ tables $`R_i:\{0,1\}^\ell\to\{0,1\}`$ as below. Probe $i$ on valid inputs returns the earlier prediction at $`c=0`$ and $`R_i(y)`$ at $`c=1`$. Use the same validity rule off the code. A table costs $`O(B)`$ binary positive gates using the two rails to route at each node of the complete binary tree. Every probe costs $`O(m'+B)`$. At least two thirds of the tables return one on any fixed $y$, so for all large $k$ this uniform law still succeeds with probability at least $`1/2+\delta`$.

Now use the uniform probe law only with probability $`1/B`$ and each constant with probability $`(1-1/B)/2`$. This gives pointwise success at least $`1/2+\delta/B`$ at **mean** cost $`O(m')`$. Apply the [same three-block construction](extraction.md#transfer-to-the-one-not-law-on-three-blocks) with this positive law. The result has at most one NOT per draw,

```math
u=O(m'),\qquad
\epsilon=\frac{2\delta/B}{27+24\delta/B}
       =\Theta\left(\frac{k}{rB}\right),\qquad
t\le t_{\rm law}\le 3t+10. \qquad (8)
```

The guarantee is within an absolute factor of the actual excess by averaging over the original mode-zero first-block winners with the other blocks all zero, as in the obstruction. The support lower bound follows by taking the second main row, first block in mode one and both other blocks all zero. On those settings it returns $`R_i(y)`$, and we choose all tables distinct.

## A simultaneous gate charge

On the fresh block fix mode zero and valid extra data to constants. Make the same substitution of the negative label indicator by zero in the decoder's **decision** as in the earlier argument. Each restricted observation becomes constant or an original prediction. For (1) count only the distinct indices that still furnish predictions, discarding constant taps. If a tap comes from a constant choice of the diluted law it also becomes constant. The parity shares on the original block are unchanged. Consequently at least

```math
K\gt 2^{-20}k/\mu^2=2^{-28}t/k
```

distinct indices remain. For each such index keep an actual observation furnishing that prediction. At mode one the **unmodified** observation returns $`R_i(y)`$, since the negative indicator is genuinely zero, the frozen inputs keep the same values and the dependence on that probe is the identity. The other two blocks were independently fixed to constants for each tap and stay fixed. Thus the same DAG computing the selected observations, on a common restriction of its raw input, realizes at least $K$ distinct tables simultaneously. This argument does not require the decoder to use those observations at mode one.

Here is the choice of tables. Sample all $tB$ entries independently with probability $`3/4`$ of one. The probability of any column having fewer than two thirds ones is at most $`B\exp(-t/72)`$ by Hoeffding. The probability of duplicate tables is at most $`t^2(5/8)^B`$.

For any $K$ prescribed indices in a fixed order, any given ordered collection of candidate outputs agrees with those tables on all inputs with probability at most $`(3/4)^{KB}`$. Grant both signs of the $`\ell`$ inputs, constants, shared gates and even arbitrary fan-in-two Boolean operations. Ordered $K$-output DAGs with at most $G$ gates have at most

```math
(G+1)\big(16(2\ell+G+2)^2\big)^G(2\ell+G+2)^K
```

descriptions by topological order. Take $`G=\lfloor c_0 KB/\log_2(tB)\rfloor`$ for a sufficiently small absolute $`c_0\gt0`$. Including the choice of indices at cost at most $`t^K`$, the base-two logarithm of the count is at most $`O(c_0 KB)+O(K\log_2(tB))`$ with absolute constants. Since $`\log(tB)=o(B)`$ at fixed $`\beta`$, the probability of any such realization is exponentially small in $KB$. Summing over $`1\le K\le t`$ gives $`o(1)`$. Fix one collection with all three properties. All remaining original rails may be fixed compatibly at mode one, so the DAG count applies with just the $`\ell`$ variable pairs.

Even the fully shared cost of these observations is therefore at least

```math
\Omega\left(\frac{tB}{k\log(tB)}\right)
=\Omega_\beta\left(\frac{\sqrt{t_{\rm law}}}{\epsilon k}\right).
```

This matches the smaller support-dependent bound in (5) up to powers of $m'$. It holds with an exponential range of individual costs. In particular it rules out a uniform improvement of the power $`1/2`$ of support in that bound **for this extraction rule**. For example, choosing $`\beta=1`$ also places the support within a polynomial in $m'$ times $`1/\epsilon`$. The top threshold in (7) of the rounding argument has degree one and uses exactly the permitted positive cuts. In both examples the scale there has logarithm $`O_\beta(k)`$, so sorting already gives the stated upper price within the rule, without falling back to a truth table for the target.

**Control.** Computing the label parity and mode positively from the original rails is a valid unrestricted redesign. It pays no price for tables that need never be produced. Thus the large charge survives shared implementation of the selected functions and disappears when the selection itself is dropped.
