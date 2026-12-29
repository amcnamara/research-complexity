# Simultaneous degrees at linear cost

Use natural logarithms. The [common-exterior comparison](../hyperbolic-loops/transfer.md) used in the uniform construction admits a sharper exponent test. In **both** knot exteriors the preferred longitude $`\lambda`$ vanishes in integral first homology. Thus for every exterior representation into a group $G$, the element $`\rho(\lambda)`$ belongs to the commutator subgroup $[G,G]$. If this subgroup has exponent dividing $q$, then

```math
\rho(\mu\lambda^q)=\rho(\mu).
```

This applies without assuming the source is a homology sphere. It uses no restriction on the meridian image. We may keep every based action into every such target, simultaneously, via the same degree-one map.

## One denominator for all the symmetric groups

Write $`D_d=\mathrm{lcm}(1,\ldots,d)`$, and for $`d\ge5`$ put $`Q_d=\exp(A_d)`$, where $`\exp`$ here denotes group exponent. The commutator subgroup of $`S_j`$ is $`A_j`$ by sign and generation by 3-cycles, themselves commutators of transpositions. Regard $`A_j`$ for $`j\le d`$ as subgroups of $`A_d`$. Taking $`q=Q_d`$ suffices and gives $`q\ge Q_5=30\gt8`$. More explicitly, if $h$ is the largest power of two at most $d$ then

```math
Q_d=\begin{cases}
D_d/2& d=h\text{ or }h+1,\\[0pt]
D_d& d\ge h+2.
\end{cases}
```

Every odd prime power at most $d$ occurs as the order of one even permutation by using a cycle. An element whose order is divisible by $h$ needs a cycle of length a multiple of $h$, hence an $h$-cycle since $`2h\gt d`$. The cycle is odd as a permutation, so it needs at least two further letters to compensate. Two suffice using a disjoint transposition. At $d=h,h+1$, the power $h/2$ still occurs by the same construction with a shorter cycle. All element orders divide $`D_d`$ by the disjoint cycle decomposition. This proves the formula.

The criterion is exact for the test requiring the displayed equation for every commuting pair with the longitude in the derived subgroup. Take $`\mu`$ trivial and $`\lambda`$ arbitrary in $`A_d`$. Even if testing only equivalence to the identity of the two sides, this forces $`Q_d\mid q`$. One can alternatively use $`D_d`$ for the whole-target exponent promise. Requiring arbitrary commuting pairs with no condition on the longitude forces $`D_d\mid q`$ by single cycles.

### Stress test using the contracting knot

There is a genuine extra constraint in [the drilled exterior](transfer.md). The longitude becomes trivial after killing the meridian because the knot contracts in the ambient manifold. In any actual image the longitude therefore lies in the normal closure of the meridian. A pair with trivial meridian and nontrivial longitude would fail this constraint.

The necessity of $`Q_d\mid q`$ survives even if the peripheral test is restricted to commuting pairs in $`A_d`$ satisfying that normal-closure condition. If divisibility fails, choose $`g\in A_d`$ with $`g^q\ne1`$. Assign $`\lambda=g`$ and $`\mu=g^{-q}`$. Both are nonidentity and normally generate $`A_d`$ by [simplicity for degree at least five](https://math.berkeley.edu/~ogus/Math_250A/Notes/simplicityofalternating.pdf#page=1). Thus their normal closures even coincide in this ambient image group, which is perfect. The new slope evaluates to the identity while the old meridian does not. This is a test of the allowed pair constraints. It does not construct a representation of the actual exterior onto $`A_d`$.

## The exact cutoff and its scale

For a numerical slope budget $`R\ge30`$ define

```math
b(R)=\max\{d\ge5:Q_d\le R\}.
```

[degree.py](degree.py) computes $b(R)$ and $`Q_{b(R)}`$ by updating the least common multiple and checking the top power of two. The exponents are nondecreasing by subgroup inclusion. This procedure avoids any rounding decision about logarithms. For the sparse family of order $N$, take $R=N$ once $`N\ge30`$, or any fixed positive constant times $N$ rounded down for sufficiently large $N$. One output then has $`\Theta(N)`$ tetrahedra, bounded stars and the same disjoint short marks for every symmetric group through degree $b(R)$. The **five-sheet** traces are those of the source sparse family. At the other degrees the transfer preserves their own source actions and simultaneous marked evaluations, without asserting the same trace formula as at five.

By unique prime factorization $`\log D_d=\psi(d)`$ with $`\psi(x)=\sum_{p^a\le x}\log p`$, over primes $p$ and positive integers $a$. The [prime number theorem in this form](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/2016.Platt.pdf#page=1) gives $`\log Q_d=d+o(d)`$. Consequently

```math
b(R)=(1+o(1))\log R.
```

Indeed, for fixed $`0\lt\epsilon\lt1`$, at the floor of $`(1-\epsilon)\log R`$ the exponent is eventually less than $R$, and at the ceiling of $`(1+\epsilon)\log R`$ it is eventually greater. The first failed update occurs after $`O(\log R)`$ steps on $`O(\log R)`$-bit numbers, since the next least common multiple grows by at most the next index. For $`d\le b(R)`$ literal permutations require $`O(d\log(2d))`$ bits each. Transport of a given action by edge products, tree normalizations and trivial extension on the cap takes polynomial time in the printing size and $d$. The manifold and marks need no list of actions.

For an arbitrary requested $`d(N)\ge5`$ the exact linear-size criterion with this universal derived-subgroup equation is

```math
Q_{d(N)}=O(N)
\quad\Longleftrightarrow\quad
\psi(d(N))-\log N\text{ is bounded above}.
```

The upper direction is the construction. Necessity for this attachment model follows from divisibility and [the relative lower bound](cost.md), with $`Q_d`$ in place of the unrestricted peripheral period. The printed stack itself also pays at least $192q$ tetrahedra. Thus every constant $`c\lt1`$ with $`c\gt0`$ works for $`d(N)=\lfloor c\log N\rfloor`$ for large $N$, and every $`c\gt1`$ exceeds linear size in this model. With base-two logarithms the threshold constant is $`\log 2`$.

**The exact boundary matters.** Taking $`d(N)=\lfloor\log N\rfloor`$ does **not** give a uniform linear bound for all large $N$ by this equation. By [Littlewood's oscillation theorem as stated by Platt and Trudgian, p. 1539, equation (2)](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/2016.Platt.pdf#page=1), $`\psi(x)-x`$ is unbounded above and below. Replacing $x$ by $`j=\lfloor x\rfloor`$ preserves $`\psi`$ and alters the error by less than one. At $`N_j=\lceil e^j\rceil`$ we have $`\log N_j=j+o(1)`$ and $`\lfloor\log N_j\rfloor=j`$. Thus the ratio $`Q_j/N_j`$ is unbounded along one subsequence and tends to zero along another. The adaptive integer cutoff $b(N)$ gives the desired leading constant for **every** large order.

These lower statements concern the explicitly quantified peripheral equations and the marked solid torus model. The actual representations of a particular knot exterior might satisfy further restrictions. There is no general impossibility claim for extending the degree range by another construction.
