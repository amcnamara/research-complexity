# Adaptive tests on the hidden switches

Use the [routed law](installation.md) with fixed price exponent $`a\ge8`$. The result here concerns a Boolean **event**, even one computed from several different packet prefixes of the same draw. In the application it is only the event that the same pair still hits after more permissions arrive.

## Response condition

Fix $`0\lt\sigma\lt\beta\lt1`$ and an even constant $d$ so large that $`(\beta-\sigma)d/2\ge5a+40`$. Use $`w=\lfloor P^\beta\rfloor`$, $`m=\lfloor cP/(dw)\rfloor`$, $`n=mdw`$. Work under the experiment **before** conditioning on the sign. Fix everything except the $n$ fair factor bits $`x_{ijk}`$. In particular allow the two successful sequences, their indices, payloads, masks, packet order, prefix lengths and final offset as free parameters in a description of the event. None is an additional circuit input.

For each such fixing and event choose a permutation of the $d$ factors separately in every group. Use these names as columns throughout that description. Describe the event by an adaptive tree. At a node form a sum of at most $`P^a`$ terms, each a deterministic function of the factor bits. The tree observes one of the following answers.

* An arbitrary function of the sum in a finite abelian group of order $`R\ge2`$ costs $`\log_2 R`$. This includes a whole count or vector of counts using sufficiently large cyclic groups, signed sums, thresholded counts, modular tests, single bits and parity.
* A comparison of the sum of real terms to an arbitrary real threshold costs $`C_{a,d}\ell`$ for a sufficiently large fixed constant. The precision of the weights is unrestricted.

One term can read up to $`P^\sigma`$ individual factor bits adaptively, **and** inspect up to $`d/2`$ entire columns of its choice. A column contains $`mw`$ raw switches. These operations may alternate and depend on earlier answers inside that term. Different terms may use different columns and overlap arbitrarily. A real term using the extra whole-column option takes at most $`P^a`$ different values at that node. This includes arbitrary real weights on Boolean features. Without that option any range is allowed.

The menu of future sums, terms, weights and even the next type of query may depend on the previous answers. Paths need not use a common menu. Use arbitrary deterministic postprocessing of the answers. The cost here is a restriction on the description of the final response. It confers no gate discount. In particular a sum of terms that each follow a different route is a single query, even when their supports collectively use **all** columns.

## Estimate

There is a constant $`c_d\gt0`$ such that if the path budget is $`B\le c_dm`$ then for the event $H$,

```math
 \begin{aligned}
 |\mu H-\nu_R H|
 &\le 2\left(P^a B(P^\sigma/w)^{d/2}
       +2^B(1-2^{1-d})^{m/2^d}\right)\\[0pt]
 &\le P^{-3a-15}. \qquad (4)
 \end{aligned}
```

This is uniform in the response description. It also applies if we stop an arbitrary description at budget $B$ with default answer zero. Thus it controls affirmative executions completed by the budget even if other executions take far longer. More generally the loss for replacing an event by an approximation is at most the sum of the two disagreement probabilities. No randomness is needed by these tests. Independent private mixtures respect (4) by averaging.

**Choose surviving bits after the description.** Independently of the entire draw, save one uniformly random bit from each of the $`md`$ factors and reveal the rest. The saved bits are independent fair bits conditional on the restriction. Flipping them by known parities of the revealed bits makes them the factor parities $`z_{ij}`$. The sign $`(-1)^F`$ is a fixed sign times

```math
                f(z)=(-1)^{\sum_{i=1}^m\prod_{j=1}^d z_{ij}}.
```

After the restriction, simulate the tree, changing each term to return zero just before inspecting the $`d/2`$-th **distinct saved bit by individual reads**. Count only individual reads here, whether or not the bit was also seen in a whole column. A term can see saved bits from at most $`d-1`$ columns on each resulting path. In fact it can be written as a sum of $d$ functions, each missing its named column. Assign its output to the least column absent on the path, with zero on the other summands. To evaluate the summand missing column $j$, return zero as soon as a live bit in that column would be inspected. Otherwise the simulation determines the assigned column without the values in column $j$. Decisions to truncate use the positions alone. This also handles adaptive choice of the free columns.

For the error, fix the **original** complete input first. Its original execution is independent of the saved positions. For any executed term, a specified set of $`d/2`$ distinct individual reads all survive with probability at most $`w^{-d/2}`$. This probability is zero for two different bits of one factor. A union bound costs at most $`(P^\sigma/w)^{d/2}`$ per term. There are at most $`P^a B`$ terms on the original execution. Until a first truncation both computations coincide. This proves the first error term in (4) without counting unvisited nodes or alternative paths.

**Bound products with a missing column per factor.** For complex $`u_j`$ of modulus at most one, each independent of column $j$ in the functional sense,

```math
 \left|\mathbb E_z f(z)\prod_{j=1}^d u_j(z_{-j})\right|
       \le (1-2^{1-d})^{m/2^d}. \qquad (5)
```

For column one take the inner expectation over that column, pull out its missing factor, then apply Cauchy–Schwarz over the other columns, using the modulus bound. Expanding the square of the inner modulus doubles column one with conjugation on the second copy. Each remaining factor is still bounded by one and misses its original column. Repeat for each column, treating existing copies as part of the outer expectation. This bounds the $`2^d`$-th power by the average of the product of $f$ at the cube corners. In a row its binary exponent equals $`\prod_j(z^0_{ij}+z^1_{ij})`$ by distributivity. This is one with probability $`2^{-d}`$, independently across rows. This proves (5).

**Expand each query after truncation.** Express each outcome indicator as a linear combination of products of functions as in (5). The sum of absolute coefficient masses over all outcomes is at most two to the query cost.

For an abelian sum, first expand each exact target by character orthogonality with mass one. The character of a sum factors over the terms and their missing-column summands. Combine all factors missing the same column. Merging targets into observed answers costs at most $R$ in total.

For a real comparison, expand the missing-column summands into indicators of their values times real constants. With whole-column reads the range bound gives at most $`P^a+1`$ values per summand. Without these reads the restricted read tree branches only on new saved bits and has fewer than $`2^d`$ terminal values. Thus at most $`D=dP^a(P^a+1+2^d)`$ Boolean indicators suffice. On the possible Boolean patterns replace the comparison by an integer affine threshold with coefficients at most $`(D+2)^{O(D)}`$ in magnitude. Indeed, separate the finite positive and negative values by a strict gap and scale to margin one, treating constant answers separately. Split weights and bias into nonnegative parts. Minimize their sum and take a vertex of the compact optimum face. The independent tight equations there have entries and right hand sides of magnitude at most one. Cramer's rule and clearing the common determinant give the asserted bound.

Take a cyclic modulus $Q$ larger than twice the maximum absolute integer score plus two. The comparison is membership in an interval of residues. Its Fourier mass is $`O(1+\log Q)`$, by the geometric sum bound $`1/\min(k,Q-k)`$ for each nonconstant normalized coefficient. The same holds for its complement. Each phase again factors by missing column. As $`\log Q=O(D\log(D+2))`$, the sum of both masses is at most $`2^{C_{a,d}\ell}`$. This argument charges even extremely precise threshold comparisons and does not allow arbitrary readout of a real sum.

**Close the adaptive estimate.** At a node of cost $q$ and remaining allowance $b$ multiply each outcome expansion by its continuation expansion of mass at most $`2^{b-q}`$ and sum. Products merge column by column. Induction gives total mass at most $`2^B`$ for the truncated acceptance function. Apply (5), then average over all fixings and restrictions and add the original execution error. The two signs are equiprobable before exterior fixing, so $`\mu H-\nu_R H=2\mathbb E[(-1)^F H]`$. There is no need for them to remain equiprobable after fixing the offset and payloads. Taking $`0\lt c_d\lt-2^{-d}\log_2(1-2^{1-d})`$ proves (4) since $`m=\Theta(P^{1-\beta})`$.

The linear order in $m$ cannot grow for this description. One parity query per factor recovers all $`md`$ parities at that cost up to a constant, after which the exterior parameters give the answer. This observation concerns the estimate, independently of the [physical reachability implementation](installation.md#a-physical-escape-from-hiding-the-routes).

## Relationship to known estimates

The function and the cube argument are classical. See [Babai, Nisan and Szegedy, JCSS 45, pp. 204–232](https://doi.org/10.1016/0022-0000(92)90047-M) for the multiparty lower bound, and [Servedio and Tan, Section 4](https://arxiv.org/pdf/1803.04553#page=13) for the Razborov–Wigderson function, generalized inner product composed with parity, under restrictions. The [conference version](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2018.56) discusses the same mechanism on page 56:11. [Kumar, Theorem 21 and Remark 28](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.68/LIPIcs.ITCS.2025.68.pdf#page=13) studies much stronger correlation decay for related fixed circuit classes. Here we need polynomial error for a different description, with adaptive reweighting, overlapping whole columns and reads, and the two packet prefixes. The proof above supplies this directly. No claim of priority is needed.

## Extension to formulas selected after earlier answers

The [published PRODUCT argument](../l3-local-orders/cylinders.md) at `0022db2f6dd2118d215ad79b062e39f49abddaf0` also gives (5) and the exact real threshold expansion on missing-column indicators. Its [formula estimate](../l3-local-orders/formulas.md#a-size-bound-for-either-reply) gives a larger class here. We use its polynomial approximation step, with no coupling between inputs.

At any node also allow a single bit computed by an arbitrary De Morgan formula with $`f\ge1`$ leaf occurrences. Each leaf may be one of the real comparisons or a Boolean answer to an abelian query with $`R\le P^a`$ above. Charge this node $`C'_{a,d}\sqrt f\,\ell^2`$. With a sufficiently large fixed constant, the conclusion $`|\mu H-\nu_R H|\le P^{-3a-15}`$ still holds. In particular one can combine order $`m^2/\ell^4`$ comparisons in a single formula, with unrestricted imbalance. For small fixed $\beta$ this approaches quadratic size in the host order in the exponent. This counts repeated leaves. It makes no formula assumption about the actual compiled circuit outside the event.

Indeed $`f\le P^2`$ at this budget. In the original execution evaluate all leaves at a visited formula node, even if some could be skipped. The probability of term truncation now costs at most $`P^{a+2}B(P^\sigma/w)^{d/2}`$. After restriction and truncation, each leaf outcome has expansion mass $`P^{O_{a,d}(1)}`$ by the preceding proof. By the polynomial before (11) of the cited formula argument, the independent-leaf cube has a $`[0,1]`$-valued approximation to the formula with error $`P^{-4a-20}`$ and degree $`O_a(\sqrt f\,\ell)`$. Here one takes order $\ell$ repetitions in the majority amplification. Use its complement for the other probability. Expanding in parities of formal leaf variables, each coefficient has modulus at most one, and there are at most $`(f+1)^{O_a(\sqrt f\,\ell)}`$ terms. Each parity on $s$ leaves costs $`P^{O_{a,d}(s)}`$ in mass by substitution. This proves the charge including both outcomes.

Now combine approximate transitions up the adaptive tree as before. Pointwise this is acceptance under random branch decisions, each correct with the prescribed probability. Only the at most $B$ nodes of the true truncated path need agree, costing at most $`BP^{-4a-20}`$ more error. These two changes in the first line of (4) preserve the final estimate. In particular no union over the menu of future formulas occurs.
