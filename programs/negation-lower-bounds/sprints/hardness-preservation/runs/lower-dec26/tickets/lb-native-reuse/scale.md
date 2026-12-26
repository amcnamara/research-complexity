# A long list anywhere gives one in an arbitrarily narrow central interval

This is an equivalence for the **unrestricted** [componentwise native model](product.md). It uses all sufficiently large orders, $`N=\binom V2`$, $`K_N=\lfloor N/\log_2 N\rfloor`$. Each assertion has its own fixed price degree $`A\gt0`$ and error exponent $`J\ge1`$. These are existence assertions about constants. The cutoffs at a given length are $`\lfloor N^A\rfloor`$ and $`N^{-J}`$.

1. All lists of $`K_N`$ forward pairs have $`D_{K_N}\ge\gamma K_N\log_2 N`$ for some fixed $`\gamma\gt0`$.
2. Some fixed $`\lambda\gt0`$ excludes all lists of $`K_N`$ pairs whose **every** law lies at weights from $`\lfloor N/2\rfloor`$ to $`\lfloor N/2\rfloor+\lfloor\lambda N\rfloor`$.
3. No list of $`K_N`$ pairs exists, with arbitrary weights.
4. For some fixed $`C\gt0`$, every list has length at most $`C N/\log_2 N`$ in forward pairs.

**All four are equivalent.** In particular a reduction aimed at refuting 1 need only achieve any fixed positive fraction of the requested length at arbitrarily high price and accuracy exponents. It can initially spend the entire edge budget in endpoint gain. The constants in this equivalence do not preserve a prescribed price exponent.

Statement 3 implies 1, which implies 2 by choosing $`\lambda\lt\gamma/2`$. Statement 3 also implies 4 by taking a prefix. The self-embedding below proves the remaining implications without assuming that the links are ordered almost surely.

## Fitting many independent copies of the smaller native predicate

Write $`m=\binom v2`$, $`k=\lceil v/2\rceil`$, with $`v\ge3`$. At a larger order $`V`$ use $`k'=\lceil V/2\rceil`$. A panel has $`P=k+m`$ independent parts and $`r=kv+3m\le5m`$ vertices.

* In each of $k$ choice parts take $v$ possible names. Join choices in different parts precisely when the chosen names are strictly increasing in part order.
* For each unordered pair $`\{a,b\}`$ of names put a part with three options. One forbids $a$, one forbids $b$, and one demands that edge. A forbidding option sees all choices except the forbidden name. A demanding option sees all choices. Join every two vertices in different edge parts.

Use $`A_0=\lfloor V/16\rfloor`$ nonadjacent selectors and $`T=\lfloor V/(16r)\rfloor`$ panels with no cross-panel edges. A selector sees every vertex in each panel except that its edge to each demanding option reads **one distinct input bit**. These $m$ bits on a selector-panel pair are the smaller native graph. Add $`b_0=k'-P-1`$ fillers joined to one another and to every selector and panel vertex. The $`l=V-b_0-A_0-Tr`$ remaining vertices have no edges to this main block. For $`V\ge160m`$ all counts fit, $`b_0\ge0`$ and $`l\lt k'`$. Indeed $`A_0+Tr\le V/8`$ and $`A_0+Tr\ge V/16`$, whereas $`P+1\le 2m+1`$.

A clique reaching threshold needs every filler, one selector and a full transversal in **one** panel, since these are separate upper bounds summing to $`k'`$. The $k$ names must be distinct. The edge part for two chosen names has to demand their edge. All other parts can forbid an absent name. This proves on the simultaneous full cube that the large answer is the OR of the small answers. Any edges within the separate $l$ vertices may be pinned arbitrarily.

This implements the [linear verifier observation](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/result.md#what-the-selector-uses) directly for the native predicate. In particular the edge parts are indexed by **names**, so an input is read only once per slot.

Counting the two floors by half their arguments gives
```math
A_0T\ge\frac{V^2}{1024r}\ge\frac{N}{2560m}. \qquad (23)
```
All selector edges except the $m$ inputs per slot are pins. If $c$ is the number of internal edges in one panel then the number of high pins before adjusting the separate block is
```math
C_0=\binom{b_0}2+b_0(A_0+Tr)+Tc+A_0T(r-m).
```
In the last term the number of **high** selector edges per slot must be counted as well as the $m$ varying edges. This term can be a positive fraction of $N$. For $`m=o(V)`$ we have $`b_0/V\to1/2`$, $`(A_0+Tr)/V\to1/8`$, $`l/V\to3/8`$ and $`Tc=o(N)`$. Thus
```math
3/8-o(1)\le C_0/N\le 3/8+1/128+o(1),\qquad
\binom l2/N=9/64+o(1).
```
Here $`A_0Tr\le V^2/256`$. Since $`3/8+9/64\gt1/2`$, pin exactly $`\lfloor N/2\rfloor-C_0`$ edges high on the separate block. The baseline is now exact. If $q$ slots are used, there are $`qm`$ distinct data edges, $`\lfloor N/2\rfloor`$ high pins and the remaining $`N-\lfloor N/2\rfloor-qm`$ zero pins, including unused inputs. There is no additional changing control.

## Passing the same marginals through every use

Take any small list of length $H$ in forward pairs. Use it in each slot in turn. During a slot the past slots hold independent samples of the final small **no** law and future slots are zero. Each old position in the current slot has the unchanged small law prescribed there. At an internal forward comparison refine the common index by the entire random past. The past and future answer no, so the large graph computes matching on the whole active flag cube of that original component. Its test pulls back by substitution with the same absolute gate price. Each internal intervening comparison satisfies the same bound by freezing and averaging the past. The last no of one slot is precisely the marginal retained in the past at the next slot. Draw the next first yes on previously zero data positions, keeping the old past. This intervening link is ordered and has zero positive gap.

This is the [disjoint prefix construction of Sheshadri, v2, Theorem 17, p. 30](https://arxiv.org/pdf/2608.07611v2#page=30), applied to **entire already overlapping lists**. It uses no replacement of a specified interior law. Regardless of all internal changes, even the full support of the concatenation is in the interval from $`\lfloor N/2\rfloor`$ to $`\lfloor N/2\rfloor+qm`$. Prefixes ending at any no law have this same guarantee.

## Changing scale once

Suppose for a fixed $`a\gt0`$ that lists of length $`H\ge a m/\log_2 m`$ exist at arbitrarily large small orders for any specified fixed exponents. Choose an integer $`p\ge3`$, $`V=v^p`$, so $`N=\Theta_p(m^p)`$, $`m=o(V)`$ and $`\log N/\log m\to p`$. To get $`\lceil c N/\log_2 N\rceil`$ pairs with any fixed $`c\ge1`$, use
```math
q=\left\lceil\frac{\lceil c N/\log_2 N\rceil}{H}\right\rceil,\qquad
\frac{qm}{N}\le \frac{c}{ap}+o(1). \qquad (24)
```
Choose $p$ first, large enough that $`c/(ap)\lt\min(1/2560,\lambda)`$. Then (23) suffices, and the whole list fits the central interval of 2. For any proposed $`A,J`$ on the large graph it suffices to ask for $`pA+1,pJ+1`$ on the small graph, since the constants depending on $p$ are absorbed eventually. Use as many full slots and one last prefix as needed. No error grows with $q$.

If 3 fails, the assumption for (24) holds with $`a=1/2`$. Taking $`c=1`$ contradicts 2. Taking $`c\gt C`$ contradicts 4. This proves all implications. The same proof shows that in 3 any **fixed positive multiple** of the length can be used, with either rounding convention. The implications concern uniform exponents at all sufficiently large triangular lengths. They do not assume a common sequence of counterexamples at all price degrees.

The argument deliberately distinguishes repetition within one small list from storage of independent lists. It saves a factor by the ratio of logarithms at two polynomially related orders. A list length $`m^{1-\alpha}`$ for one fixed $`\alpha\gt0`$ cannot pay for (24) using a fixed power. Thus the [earlier short-list construction](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#growing-lengths) alone does not close the gap.
