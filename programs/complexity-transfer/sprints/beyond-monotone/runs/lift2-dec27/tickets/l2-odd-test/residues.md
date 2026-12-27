# Recovering both signs outside a few blocks

**SUPPORT · circuit · stronger constructive result.** In [the paired experiment](exposure.md#experiment) one can run **arbitrary signed computations** on the complement of each of $g$ erased blocks, at a cost controlled by the number of block weight residues, even though no NOTs are allowed. The same physical gates supply signs to many different computations. This gives an exact $`P^{1+o(1)}`$ monotone separator on the [long-relation example](rigidity.md#one-matrix-for-both-results), improving the price and the error of the [one-list calculation](masks.md#one-list-of-checks). There is a precise limitation to the use of robust prediction alone, given in [the coupling test](coupling.md).

## A law-dependent criterion without linearity assumptions

Fix a partition of the $q$ variable positions into $b\ge g$ nonempty blocks. For each set $J$ of $g$ blocks take a signed Boolean circuit $`Q_J`$ on the bits **outside** $J$. Let $S$ be the sum of their binary and unary gate counts. More generally take the size of their joint implementation if, on the required outputs, evaluation at exact outside signs is unaffected by any spurious inside signs. For example one may share subcircuits whose syntactic inputs are outside every applicable erasure. No machine is given the true identity of an erased block.

Consider the following margin, with probabilities over positives $X$ and $`Q_J`$ implicitly reading just its allowed positions,

```math
 \Gamma=\Pr[\text{every }Q_J(X)=1]
  -\Pr[\text{some }Q_J(\bar X)=1] . \qquad (1)
```

There is **one binary monotone circuit** with $`\Delta_\mu\ge\Gamma`$ of size at most

```math
 O\left((g+1)^b
 \left(b(q+bg)\lg^3(2q+2bg)+S+\binom{b}{g}\right)\right) . \qquad (2)
```

The underlying fact is pointwise. Every input of size $H$ accepted by all predictions is accepted. Every input of size $`H+g`$ rejected by all predictions is rejected. One can use an arbitrary cover of the $g$-sets of blocks by larger erasures, with one predictor per cover member and the corresponding replacement of the binomial term.

For $`b=O(g)`$, $`g=\lceil\lg\lg P\rceil`$, all overheads beyond the linear term or the signed price are $`P^{o(1)}`$. Thus $`S\le P^{\beta+o(1)}`$ and $`\Gamma=\Omega(P^{-\eta})`$ suffice at the assigned exponent when $`\max(1,\beta)+2\eta\lt6`$. As usual this yields a host conclusion via [the price calculation](transfer.md#weak-test-through-to-zero-final-error) only if the tests are available for every law and matrix. For example it suffices that for each $J$ the sum of the two conditional error probabilities on $X$ and $`\bar X`$ is at most $`1/(2\binom{b}{g})`$, by a union bound. A predictor here can depend arbitrarily on the law, order, matrix, and labelled complement of $J$.

## Why residues identify clean blocks

Write $`c_i(x)`$ for the enabled count in block $i$. Let $`d=g+1`$. Enumerate all $b$-tuples $r$ of residues modulo $d$ with their sum congruent to $H$. Put

```math
 L_i(a)=a-((a-r_i)\bmod d),\qquad
 R_r(x)=\left[\sum_i L_i(c_i(x))\ge H\right],
```

using residues between zero and $g$, even if $`L_i(a)`$ is negative. This rounds **down** to a level congruent to $`r_i`$. It is nondecreasing. For position $j$ use its actual bit as the positive sign and

```math
 N_{r,j}(x)=R_r(x\text{ with position }j\text{ cleared})
```

as the negative sign.

* If the weight is $H$, the only passing $r$ is the true count profile modulo $d$. Rounding loses nothing. Clearing any enabled bit crosses a step of size $d$. Thus all negative signs are exact.
* At weight $`H+g`$, any passing $r$ must have rounded sum **exactly** $H$, since the rounded sum is congruent to $H$ and $`H+d`$ is out of reach. The nonnegative losses $`c_i-L_i(c_i)`$ sum to $g$. At most $g$ blocks have positive loss. On every zero-loss block the same clearing argument gives all exact signs. The remaining signs can be ignored by the predictor erasing a superset of those blocks.

For each profile, supply these two signs to the predictors. Simulate both signs of each binary gate by a gate and its De Morgan dual, at most twice the signed cost. A NOT interchanges two already computed wires. On a subcircuit with exact input signs the result is exact. AND all answers with $`R_r`$, then OR over profiles. The first case gives acceptance whenever all predictions accept. In the second case, for **each** passing profile at least one prediction runs on exact signs and rejects if all predictions reject on that word. This proves (1). The circuit is monotone as built, and has no dependence on the true profile except through charged gates.

## All deletion thresholds by shared sorting

Here are details to justify the price (2), including recovery of all input signs. Use the [binary sorting network and comparator count](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#exact-equivalence-and-one-sided-weak-testing) of cost $`O(z\lg^2(2z))`$ on $z$ bits in either order. Padding positions and any repeated threshold wires are constants or wires. Sort every block to supply all count thresholds. Since $`L_i(c_i)+g`$ is nonnegative and nondecreasing, all its unary indicators up to block size plus $g$ are copies of those thresholds or constants. Sort the combined list and compare with $`H+bg`$. For each block $i$ also sort all other blocks' unary indicators, at total cost $`O(b(q+bg)\lg^2(2q+2bg))`$ per profile.

For block $i$ of length $l$, these last wires give every entry of the nondecreasing list

```math
 h_j=\left[L_i(j)+\sum_{v\ne i}L_v(c_v)\ge H\right],
 \qquad 0\le j\le l .
```

Use the indicated offsets for the unary lists and constants beyond their range. Pass this array down a balanced binary tree of the block positions. At a node of length $l'$ the entry $j$ means the test value when its local weight is $j$, with all outside counts actual. At a child whose sibling has length $a$ and actual weight $u$ the required list is $`h_{j+u}`$, for $`0\le j\le l'-a`$ using the parent's list. **Sort** the parent list together with those $a$ raw sibling bits into nondecreasing order. Read entries $`a+j`$ with indices starting at zero. If the parent list starts with $z$ zeros the combined list starts with $`z+a-u`$ zeros, proving the claimed shift. At a leaf read entry zero. This is the required deletion test, regardless of that leaf's current value. Each level costs $`O(l\lg^2(2l))`$ for the block. This also works for one-position blocks. Summing levels, blocks, profile copies, sign simulations and final ANDs and ORs proves (2). There is no separate full sort for every omitted position.

## Consequences for the high-distance example

Use $`a(X),\tau`$ as in [masks.md](masks.md). Suppose $`a(X)\in b_0+V`$ on the law and no subset of at most $`g\lceil q/b\rceil`$ variable columns sums to a member of $`\tau+V`$. Take a balanced partition. For each erasure $J$, the span of all its columns plus $V$ omits $`\tau`$. A fixed binary linear functional annihilating that space and taking value one at $`\tau`$ therefore exists. Its evaluation at the total is determined by the unerased inputs alone. By comparing with the value at $`b_0`$ it classifies every required word correctly. A two-sign XOR chain costs at most six binary gates per added input. This gives $`S=O(q\binom{b}{g})`$ with no search in the circuit. The original mask test allowed a different set of hypotheses, with no required relation-length bound.

In particular suppose the shortest nonempty relation in the full matrix has length greater than $`D=\lfloor(H+d)/32\rfloor`$. Use $`b=512g`$ at all sufficiently large orders. Every law with $`X=Z_X`$ qualifies. More generally allow all unused positions $`X\setminus Z_X`$ to belong to a fixed set $W$ with $`|W|\le q/256`$. Put $`b_0=t`$ and $`V=\mathrm{span}(A_i:i\in W)`$. A representation as above would give a relation with all designated columns, since $`\tau=t+\sum F`$, of size at most

```math
 g\lceil q/(512g)\rceil+q/256+d+1\le D
```

eventually, impossible. Consequently an **exact joint test on this subpromise costs $`P^{1+o(1)}`$ gates**, with no additional rank condition on the sampled half-sets. In particular the same diffuse law that requires exponentially many entries in [the partial-sum model](rigidity.md#partial-sums-with-any-physical-reuse) has such a test.

For $`X=Z_X`$ restrict the inputs further by setting every unexposed bit to zero. This retains rejection on all paired negatives and acceptance on every covered positive. By [the exposure bound](exposure.md#exposure-upper-bound-for-all-laws), $`\lceil(q+1)/(\xi\lg P)\rceil`$ samples with a suitable realization give advantage at least $`P^{-\xi}`$ at the same price for any fixed $`\xi\gt0`$. At $`0\lt\xi\lt5/2`$ this stays strictly inside the requested price. It reaches the worst-case exposure **order** on this class without enumerating complete expressions.

The remaining question is whether useful joint tests exist even on laws for which clean-block prediction fails. In a passing profile, the circuit still has all original positive bits of every block with a nonzero rounding loss. Using those bits is strictly more general than relying on (1).
