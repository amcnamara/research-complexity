# Opening every residual of the recursive payment

**Author extension.** Use the [recursive encoder](../hamming-width/rank.md#paying-for-all-the-masks-at-once) and [numerical products (21)–(22)](../hamming-width/sharp.md#account-for-every-product-of-the-encoder) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d`. The following assertions now allow **every** signed reading on **every** product, subject only to its numerical support in [(1)](fibers.md). Both samples, arbitrary resampling in this encoder, arbitrary pooling and arbitrary replacements of the odd maps are covered. Take $`N=m^2`$, $D=3m(3m+1)/2$ and $`L=\Theta(\log m)`$.

* For any full solution, both [the occupancy and the variation conclusions of (22)–(24)](supports.md) at `6ae91686a1221730f8b46d28746d3b407768ed4a` hold on the **original** sampled and parity fibers, with $b=2L+1$ including the raw balances. In particular at every endpoint, on each side separately, $`\Omega(NL)`$ raw positions have to become nonzero relative to the four partial repairs compared there.
* At one column, suppose each active raw input reading is affine on the original signature fiber after fixing at most $t$ other cells to agree with that column. The list can depend on the reading and the column. Put no such conditions on gate products. Then for $`t\ge1`$

```math
                  r=\Omega\left(N\min\left\{m,\frac{L^2}{t\ln^2 L}\right\}\right).
                                                                       \qquad (30)
```

In particular [the conditional separation (25)](restriction.md) survives. At counting width with bounded $t$, at least $`\Omega(NL/\ln L)`$ active raw positions must lack such a certificate at **each** column. For that width and the original raw multiplicities, at least $`\Omega(NL/(d\ln L))`$ active raw directions per endpoint must have degree above $d$ as in (5), for $`1\le d\le cL/\ln L`$ with a sufficiently small fixed $`c\gt0`$. Even a quotient measuring the joint dimension across the **released** groups will suffice below. The transposed assertions hold at each row. The costs of the two sides are never added.

All these assertions tolerate $o(N)$ extra arbitrary positions. In (30) even extra **raw** copies in arbitrary quantities are allowed at their actual contribution to $r$, with the same certificate requirement. The unconditional charge on new signed uses can be met within the original **number** of numerical products. No width lower bound above counting follows for unrestricted readings here.

## Which circuit is meant

Use the literal construction with a separate binary addition tree per bucket and one for total parity, of **any shapes**, allowing repeated leaves as in the bucket rule. Bucket outputs can be used many times. At length $`n_j=n_0/2^j`$, where $`N\le n_0\lt2N`$, send each input into eight bucket occurrences at the next length, and recurse once. In the return direction, one output mixes at most $T$ occurrences from this level's inputs and the next level's outputs with $T$ fixed independently of $m$. The special last-layer samples (8)–(10) in [the simultaneous controls](joint.md) have this property. Implement each such sum directly. Use the same gate for all repetitions of a sampled output. Prune unused gates and make the zero and equal-input substitutions specified in the payment. A surviving gate still reads the original two linear forms, including after substituting wires with the same values.

This permits the standard tree implementations of those payments. Equivalence of output **functions** does not license replacing their internal gates when analyzing a particular payment. Other XOR networks computing precisely the same samples could give different available products. Compare [Spielman, IEEE 1996, Lemma 3](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=3) and [Theorem 19](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=7) for the classical linear size of recursive encoding. Here we need a bound on which internal gate **input states** can differ simultaneously under a restriction. We use the specific bucket and mixing rules proved in the linked repository construction.

A gate can supply no signed term unless at least one of its input bits changes between the endpoints. This follows from the four truth-table products in (22) of the numerical payment. When counting potential exceptional directions on a whole restriction, allow all four products even if only one state could be used on any one pair. The raw balances are assigned to their own raw groups. The two parity groups and all sampled cuts are silent whenever the signature is fixed.

## Cut the summation trees, and bound the return sums separately

Only $o(N)$ gates of the return sums are needed. At each fixed level $j$ there are at most $`wT^j`$ output occurrences demanded before pruning, tracing back the $`w=\lceil128(N/L)\ln(2\mathrm eL)\rceil`$ sampled masks. Each requires at most $T$ additions there. For all levels starting with $J$ the entire unpruned circuit at those levels uses $`O(N/2^J)`$ gates, with constants independent of $J$. First bound the first $J$ levels for fixed $J$ and then let $J$ grow. The simplifications do not introduce gates outside the original paths. In particular arbitrarily high reuse of recursive outputs on the return still gives only $o(N)$ residual products there.

Put $`K_0=\lfloor L/\sqrt{\ln L}\rfloor`$. In the bucket trees on all levels and the separate parity tree use the following decomposition before simplification. Visit vertices from leaves to root. Whenever a remaining rooted subtree has at least $`K_0`$ vertices, separate it as one component and freeze the value at its root. A child already separated is omitted from this count. Every such component has between $`K_0`$ and $`2K_0-1`$ original vertices, because both remaining child subtrees are smaller than $`K_0`$. The leftover root component, if any, is smaller. Also freeze each bucket output with more than $`K_0`$ input occurrences. A zero bucket already has fixed value. A single occurrence can be represented by a leaf.

All frozen values are binary linear forms. They add at most $`O(N/K_0)=o((N/L)\ln L)`$ equations, since the total tree size and total number of bucket occurrences over all levels are $O(N)$. Use a prime to denote the enlarged signature, of rank $`a'\le256(N/L)\ln L`$ eventually. Fix the values at an endpoint. This operation **restricts the test pairs**. It neither adds products to the payment nor imposes any further constraints on the signed data.

An input change can affect gate states inside a tree only in a component containing a changed leaf occurrence. Indeed the edges from separated children have fixed values, and induction inside each remaining component gives the assertion. A gate at a separated root is counted inside that component, even though its output cannot change. A bucket output can still change only if some input occurrence changed. At level $j$ there are thus at most $`8^{j+1}|E|`$ changed occurrences for a raw change $E$, with $`|E|`$ its weight. Total parity has at most $`|E|`$. For any $`|E|\le 2\lceil1024N/L\rceil`$ preserving the enlarged signature, these components cover $`O_J(K_0N/L)=o(N)`$ gates on the first $J$ levels and parity. Bound the rest by the geometric tail as above. Consequently

```math
 \sup_{\substack{|E|\le 2\lceil1024N/L\rceil\\[0pt] E\ \text{fixes enlarged signature}}}
     \#\{\text{gates with a changed input state}\}=o(N).              \qquad (31)
```

This bound is uniform over the starting tuple. One uncut parity chain shows why a restriction helps. A change at its first and last leaves can keep total parity fixed and change an input to every gate.

## Use short differences inside the original fiber

Apply [the packing proof for (22)](supports.md#a-short-difference-in-any-dense-set-of-cells) with the enlarged signature, removing pivots for that signature. It finds a high binary rank $E$ within any given positive density set, of precisely the allowed weight in (31). The error matrices on this pair have rank $o(N)$, by (31), the four slots per gate and the permitted extra positions. Only the single chosen pair is needed for the first conclusion. For variation, take the allegedly cheap cells defined by (23) on the **original** fiber. Choose $E$ as just described. Use the pivots to extend the matching translation $u$ within the enlarged kernel. Every starting tuple, even after arbitrary translations within the original fiber, has the same residual bound for this $E$. Thus average over the original fiber and the original kernel fixing the local bit, exactly as in (24). No control of a conditional average on a rare subfiber is needed. Both contradictions and constants remain valid.

In particular the raw groups must supply the new signed uses even if the gate products, including the parity tree, are used freely to try to avoid them. The raw balance has just one position in each orientation at a cell. Allowing that one additional position has no effect on the asserted order for the two lists.

## Find many cells together without paying for all components

In [(27)](restriction.md) the released set can be larger by a factor of order $`\ln L`$ than the weight in (31). Moreover we must bound the union of the possible residual directions over **all** changes there. For this purpose there is a constant $`\gamma\gt0`$ and a deterministic set $U$ with the following properties.

1. All but $o(m)$ rows each have at least $`\gamma m`$ cells in $U$. This holds for columns too.
2. On any enlarged fiber, for every pair differing only on $U$, at most $N/8$ exceptional positions in **one common list** are needed to accommodate all the gate residuals and the $o(N)$ arbitrary additions.

Choose $J$ fixed so that the gate products on levels $`j\ge J`$ are at most $N/32$. Allow another $N/32$ for the return sums on the earlier levels and the arbitrary additions, possible for sufficiently large $m$. Include the components for the first $J$ levels of bucket trees and for total parity in the following experiment.

For a raw cell $i$ record the components containing its leaf occurrences, also following any bucket it enters to its occurrences at the next level unless its output is frozen. Stop after the specified levels. Call this set $`D_i`$. Including a bucket conservatively even if a frozen subtree would prevent transmission is harmless, provided propagation stops at frozen bucket outputs. Induction on levels shows that all potentially changed gates in these trees occur in the union of the $`D_i`$ for the changed raw cells. This remains valid when on the actual restriction a single change by itself is impossible.

* We have $`|D_i|\le F=1+\sum_{j=0}^{J-1}8^{j+1}`$, independently of $m$.
* Each component occurs in at most $`2K_0^{J+1}`$ of these sets. It has at most $`2K_0`$ leaf occurrences. Tracing an occurrence back one level either stops at a frozen output or encounters at most $`K_0`$ inputs. This is why the heavy bucket outputs were frozen. Total parity needs no such backward tracing.

Independently mark each component with a small constant probability $`\lambda\gt0`$. Choose it so that the expected number of truth-table products in marked components is at most $N/64$, using the uniform linear size bound. With probability at least $3/4$ this count is at most $N/16$. Put $i$ in $U$ if all components in $`D_i`$ are marked. The probability is at least $`\lambda^F=2\gamma`$. Two such indicators are independent for disjoint sets. The variance of the count on a given row is therefore at most

```math
                        m(1+2F K_0^{J+1})=o(m^2).
```

The same holds for a column. By the second moment bound, the expected total number of deficient rows and columns is $o(m)$. A choice with at most twice this expectation and the gate budget exists by Markov's inequality. The three allowances sum to $N/8$. Fix such a choice. The small constant $`\gamma`$ need not be effective at moderate sizes.

## Release inside the selected cells

Fix a column tuple $B$. Release $k$ cells uniformly without replacement in $U$ in each nondeficient matrix row, independently across rows. Release none in deficient rows. Let $p=k/m$, $`1\le k\le\gamma m`$. The inclusion probability is at most $`p/\gamma`$, and for a pair of distinct cells it is at most $`(p/\gamma)^2`$. Keep the enlarged signature fixed. For $`d\ge1`$ let $`\rho_d(S)`$ be the minimum dimension of the output space to kill so that **each** raw group becomes polynomial of degree at most $d$ on the resulting slice $`C'_S`$. On the original fiber let $`h_i`$ measure this dimension for group $i$ individually. Thus $`\rho_d(S)\le\sum_{i\in S}h_i`$ by restriction.

The proof of (27) now gives

```math
             \frac r{\gamma m}+\frac N8+\mathbb E\rho_d(S)
                 \ \ge\ N-o(N)-\frac{(2d+1)a'}p .                  \qquad (32)
```

Indeed the fixed columns of the common exceptional list and the output space for $`\rho_d(S)`$ can all be projected out. The [virtual changes preceding (4)](fibers.md#pooling-the-lists-with-no-residual-readings) work on the remaining functions of degree at most $d$. Among $k(m-o(m))$ released cells, all but at most $(2d+1)a'$ can then use only their own raw group at a single change. Before projection each target has rank $m$. Each row occurs at most $k$ times, so the projection costs at most $`k(N/8+\rho_d(S))`$ in the sum of those ranks. The other cost is at most the sum of the available raw widths over the released cells, with expectation at most $`pr/\gamma`$. Divide by $k$.

Take $`k=\max(1,\lceil4(2d+1)a'/m\rceil)`$. This fits for $`1\le d\le cL/\ln L`$ with $c$ small enough. Then $`p=O(d\ln L/L)`$, the right side of (32) is at least $3N/4-o(N)$, and $`\mathbb E\rho_d(S)\le(p/\gamma)\sum_i h_i`$. At counting width this proves the asserted separate lower bounds on high-degree raw directions.

For (30) take $d=1$. Even if $Q$ active raw positions are uncertified, the other positions together specify at most $tr$ ordered partners as in (26). On a released slice that omits all partners of a given position the reading is still affine, since the extra signature only further restricts that slice. Thus

```math
         \mathbb E\rho_1(S)\le(p/\gamma)Q+(p/\gamma)^2 tr .
```

This proves (30) for $Q=0$ and the exception bound for counting width. The same analysis using releases in columns handles the opposite side. Randomness was used solely to prove the existence of deterministic restrictions and compare their ranks. All statements concern one set of signed coefficients chosen before any restrictions.
