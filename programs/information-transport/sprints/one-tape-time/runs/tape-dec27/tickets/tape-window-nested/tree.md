# Changing the preparation budget

A control for [the nested schedule](route.md) reaches $`N\,\mathrm{poly}(s)\,r`$ time with **increased** common preparation

```math
O\left(s+\frac{s\log_2 r}{\log_2(2s)}\right).
```

The machine is still fixed, binary, unit speed and deterministic. This comparison uses an output digit that can depend on the entire trial prefix. It helps locate the remaining question about exact linear dependence under the original $O(s)$ budget.

## A binary tree of trials

Retain the prefix modulus and the $W$-bit batch pair $x$ with $`W\ge64`$ and $`r\le 2^W`$. Set

```math
L=\lceil\log_2(r W^6)\rceil\le2W,\quad P=2^L,\quad
m_*=\lceil W/\log_2 W\rceil .
```

Put a binary vector of length $W$ at each nonroot node in the complete binary tree of depth $L$. A trial is a leaf. Read the successive inner products modulo two of $x$ with the vectors on its path from depth one, most significant bit first, to form an address in $`[0,P)`$.

For any two distinct $W$-bit strings let $Z$ count leaves where their addresses agree. The goal is $`Z\lt W^6`$ for every pair simultaneously. Then even $r$ different references cannot cover all $P$ trials.

## First use independent fair bits

At each node equality of the two bits is one fair event, independent across nodes. Starting with a matching root, retain a child only if its parent is retained and its own bits match. The number of retained children of a retained node has generating function $`F(z)=((1+z)/2)^2`$. By independence the generating function for $Z$ is $F$ iterated $L$ times.

Since $`F(1+u)=1+u+u^2/4`$, starting at $`u_0=1/L`$ gives $`u_i\le1/(L-i/4)`$ for $`0\le i\le L`$. Indeed $`1/a+1/(4a^2)\le1/(a-1/4)`$ for $`a\gt1/4`$. Thus $`\mathbb E(1+1/L)^Z\le 2`$. Using $`\ln(1+1/L)\ge 1/(2L)`$ and the term of order $`m_*`$ in the exponential series gives

```math
\mathbb E Z^{m_*}\le 2(2L)^{m_*}m_*!
\le 2(4W^2)^{m_*}.
```

## Store a seed for all nodes

Use the [powering construction of Alon, Goldreich, Håstad and Peralta, §5, Construction 3 and Proposition 3](https://www.wisdom.weizmann.ac.il/~oded/PSX/aghp.pdf#page=10). Take

```math
d=\lceil\log_2(2PW)\rceil + Lm_* .
```

Index the vector entries consecutively from zero by level, node and coordinate. There are fewer than $`2PW`$. Use one fixed binary polynomial basis of $`\mathbb F_{2^d}`$. With independent uniform field elements $a,b'$ set bit $i$ to the binary inner product of $`a^i`$ and $b'$, taking the zeroth power to be one. For every nonempty parity, the sum of the corresponding powers is a nonzero formal polynomial of degree below $`2PW`$. Outside its roots the inner product with $b'$ is fair. Thus every such parity has absolute sign expectation at most $`2PW/2^d\le P^{-m_*}`$.

Expand $`Z^{m_*}`$ as a sum indexed by ordered tuples of leaves, allowing repetition. Each term asks for a set of homogeneous linear equations on the vector bits to hold. Its indicator is an average of parity signs, by multiplying the factors $`(1+(-1)^\ell)/2`$ for the equations $`\ell=0`$. The zero parities are unchanged. Thus the expectation of any term increases by at most $`P^{-m_*}`$, and that of the entire moment by at most one. For the seeded tree the probability of any failure is bounded by

```math
2^{2W}\cdot 3(4/W^4)^{m_*}\lt1 .
```

This uses Markov's inequality and a union bound, with $`4/W^4\le W^{-3}`$ and $`m_*\ge W/\log_2 W`$. Fix one successful seed. All use of probability ends here.

## Pay for evaluation and movement

Include a defining irreducible polynomial of degree $d$, the two field elements and the lengths in the common preparation. This costs $`O(W+d)`$ bits and avoids any need to find a field representation during execution. Compare the authors' [addendum on finding the representation](https://www.wisdom.weizmann.ac.il/~oded/PSX/aghp-add.pdf#page=1).

A moving interval of $`O(W+d)`$ cells carries the prepared data and a constant number of registers. The index of an entry is the node number after the root in breadth-first order times $W$, plus its coordinate, with the first child numbered zero. It has $`O(L+\log W)`$ bits. Compute powers by squaring and multiplying with fixed loop lengths, using the supplied polynomial for reduction. A field multiplication can sweep once per multiplier bit to shift and reduce, accumulating the selected binary sums, with extra full sweeps to fetch bits. All $LW$ entries of a path take polynomial time in $s$ since $`d=O(s^2)`$. A position flag on each loop track suffices. No array of nodes is stored.

For adjacent leaves changing $i$ trailing digits, the output shares the earlier prefix, so the same movement rule with radix two pays $`(2+L)P`$ shift iterations. Use the same marker and list of scans, and pay for every shift of the larger interval. Extent is $`O(P+W+d)`$. The same argument works with the displacement reduced to $R$ and $`P/R`$ slots at cost $`N\,\mathrm{poly}(s)(r+r^2/R)`$ for dyadic $`1\le R\le P`$. The proof of closure is unchanged. The extra $`Lm_*`$ term in the field degree is where this calculation spends more bits than the original ticket permits in general.
