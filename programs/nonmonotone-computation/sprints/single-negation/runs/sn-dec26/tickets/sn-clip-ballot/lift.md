# A weight clip with different laws at conflicting slots

This is a structural transformation of the [supplied prefix controls](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/prefix.md#finding-a-step-that-pays-for-both-covers). It allows each slot to carry a copy of a hard rejecting input. Each pair of conflicting slots together supplies enough information to check the two rejections. The list of letters used to label either slot alone is independent of its input. On a packing this holds simultaneously on all the chosen slots.

## Claim and parameters

Start with a nonconstant increasing bit $f$ on $n$ bits, a split $`1\le p\le n`$, and the two positive circuits

```math
L=f\lor[|x|\ge p],\qquad U=f\land[|x|\ge p].
```

In particular these are the lower and upper clips of the ticket even when the old $f$ is forced to one above an endpoint $b$. Let $s$ pay for the two clips, the threshold and the single-NOT implementation. Let $u$ be an available ordinary exact circuit size for $f$, possibly $u=s$. Let $F$ be any simple conflict graph on $m$ types with maximum degree at most a fixed $D$. Each type corresponds to one private slot of the ballot. All slots use the same enlarged seed function.

For a sufficiently large fixed integer $A$ use base-two logs and let

```math
k=\left\lfloor\frac{n}{A\log n}\right\rfloor,\qquad
l=\left\lceil\frac{4n}{k}\right\rceil,\qquad
N=mnk\,2^{Dl},\qquad p'=kp .
\qquad (11)
```

Take $n$ sufficiently large that $k\ge1$. There is **one** increasing bit $g'$ on $N$ bits, with endpoint $b'=N$, so $f'=g'$. The supplied positive clips $L',U'$ at $p'$ and the full one-NOT source cost altogether

```math
s'\le O(m(s+1))+(m+n)^{O_{A,D}(1)}(u+1)\binom{nk}{k}^{2}.
\qquad (12)
```

All costs are nonuniform, with each binary AND and OR and each unary NOT charged once. Inputs, constants, wires and sharing are free. The ordinary circuit of size $u$ is used only through positive simulations charged in (12).

For any law $`\mu`$ on rejecting words of $f$, there is a joint random word $`Z_i`$ of length $N$ at each type $i$ with the following guarantees.

1. Each word rejects under $f'$ and the join at every conflict rejects under $f'$.
2. The words on every independent set of $F$ are mutually independent.
3. Each marginal is the law of $`\pi_i(X)`$ for $`X\sim\mu`$ and a random projection independent of $X$. **Every** projection used satisfies $`f'(\pi_i(x))=f(x)`$ on all $x$. Coordinates of a projection are constants or uncomplemented bits.

Thus a positive cover of $f'$ that rejects noticeable mass on one such marginal would give a positive cover of $f$ of at most the same price, by fixing that projection. The projections can be different for different types. No independence of the words at conflicting slots is required.

## Labels recoverable from any specified set of cells

Inside each type there will be $nk$ cells indexed by $`[n]\times[k]`$. Fix linear maps over the two-element field

```math
E_a:\{0,1\}^{2n}\longrightarrow\{0,1\}^{l}
\qquad(a\text{ a cell index})
```

such that the combined map on **any** $k$ distinct cell indices is injective. Indeed choose all matrix entries independently and uniformly. For each fixed nonzero vector and each choice of $k$ cells the chance of a zero image is $`2^{-lk}`$. By a union bound the failure probability is less than

```math
2^{2n}\binom{nk}{k}2^{-lk}\le 2^{-2n+2n/A}\lt1 .
```

Here $`\binom{nk}{k}\le(nk)^k\le2^{2n/A}`$. For each fixed set of $k$ cells hardwire a linear left inverse, extending from the image to the full range by completing a basis. Thus no enumeration of possible $2n$-bit messages is needed. On inconsistent values the inverse still gives some output. Only its correctness on the image is used.

Number the incident conflicts at each type by distinct ports in $`[D]`$. Each cell has a raw bit per possible letter in $`(\{0,1\}^{l})^D`$. These are independent input bits. A cell is **occupied** if at least one bit is set. We will explicitly handle multiple set bits in a cell.

## The two positive circuits

For each type $i$, form $n$-bit words $`a_i,d_i`$ whose bit at position $j$ is, respectively, the AND and the OR of the occupancy bits of the $k$ cells for $j$. Write $H'$ for the threshold at $p'$ on **all raw bits**, including multiplicities. Use

```math
B=\bigvee_i L(a_i),\qquad L'=B\lor H',\qquad U'=H'\land V .
\qquad (13)
```

Here $V$ is the OR of the following positive tests. A type is present if any of its cells is occupied.

* A cell has at least two set bits, at least three types are present, or two distinct nonconflicting types are present.
* Some $`U(d_i)`$ holds.
* For a conflicting pair $i,j$ in a fixed order, choose **every** set of $k$ distinct cell indices on each side in parallel. Gate each test by occupancy of all its selected cells. Read their letters at the respective incidence ports for this pair. Apply the two specified left inverses, one per side, and take the bitwise sum modulo two of the two $2n$-bit outputs. Split the result in order as $`(v_i,v_j)`$. This test fires when

```math
f(v_i)\lor f(v_j)\lor[d_i\not\subseteq v_i]\lor[d_j\not\subseteq v_j] .
\qquad (14)
```

Use both signs of each letter bit as ORs of the cell bits whose letters give the corresponding value. On occupied cells with exactly one set bit these are truthful. Run the linear maps, bitwise sums and ordinary circuits for $f$ with both signs propagated by positive gates. An AND uses OR on the negative signs, an OR uses AND, and a NOT interchanges wires. A parity of two bits uses the two products of opposite signs and their OR, with the analogous products for its complement. A containment failure uses $d_i$ positively and the negative signs of $v_i$. The entire construction is positive. Empty cells disable the selected test, and multiple bits in any cell already force $V=1$.

### Why every raw input works

Define the mathematical bit

```math
g'=\bigvee_i f(a_i)\ \lor\ (H'\land V).
\qquad (15)
```

This is increasing. There is no need to implement the first disjunction in (15) by separate copies with NOTs. We verify that (13) gives its exact two clips.

Below $p'$ every $`|a_i|\lt p`$ because each set bit of $a_i$ needs $k$ set raw bits. Hence $`B=\bigvee_i f(a_i)`$. Now suppose $H'=1$ and $f(a_i)=1$ for some $i$. We prove $V=1$. Assume the first two kinds of tests in $V$ are off. Monotonicity gives $f(d_i)=1$, so $`|d_i|\le p-1`$ by $U(d_i)=0$. There are at most $`k(p-1)`$ set bits in type $i$, since there is no multiple cell. There are at least $k$ occupied cells there because $f(0)=0$ and $a_i$ is nonempty. The total of at least $kp$ forces at least $k$ further occupied cells, necessarily in one other type $j$ conflicting with $i$.

Take any $k$ occupied cells on each side. Whatever the two inverses produce, either $`d_i\not\subseteq v_i`$ or $`f(v_i)=1`$. Thus (14) fires. This argument also handles arbitrary partial, unrelated or inconsistent letters. It proves $`g'=V`$ when $H'=1$. Consequently $`L'=g'\lor H'`$ and $`U'=g'\land H'`$, and

```math
f'=U'\lor(L'\land\neg H')
\qquad (16)
```

is exact with one NOT. In particular no test of the **absence** of another type is used.

### Gate price

The alphabet size $`2^{Dl}`$ is polynomial in $n$ at fixed $A,D$ since $`l\le8A\log n+1`$ eventually. Occupancy, both letter signs, multiple bits, pairs and triples of types and the full threshold all cost a fixed polynomial in $m+n$ with those constants. For example prefix threshold tables take at most $`2N^2`$ gates. Pay for the two supplied positive runs per type. For each of at most $`m^2`$ pairs use at most $`\binom{nk}{k}^2`$ selected tests. A left inverse needs $`O(nkl)`$ gates with both signs. The other operations, occupancy checks and two ordinary simulations use $`O(n+k+u+1)`$ further gates per selection, after the letter signs are available. Binary accumulation and (16) fit (12). The inverses and the incidence order are fixed circuit descriptions. All uses of them are included in the gate count.

## Projections and the joint drawing

For a type $i$ and any list of one letter per cell, put the uncomplemented bit $x_j$ on the designated letter of each of the $k$ cells for $j$. Set every other raw bit, including all other types, to zero. Then $`a_i=d_i=x`$ and $`H'=[|x|\ge p]`$. No mixed test is enabled. Equations (13)–(16) compute exactly $f(x)$ on this projection, even if the letter list has no consistency.

Draw independent $`X_i\sim\mu`$ for all types. For each conflict $ij$ in its chosen order draw an independent uniform $2n$-bit vector $`R_{ij}`$, also independent of all the $X_i$. For that incidence put the following values into the designated letters of every cell index $a$,

```math
E_a(R_{ij})\text{ at type }i,\qquad
E_a(R_{ij}\oplus(X_i,X_j))\text{ at type }j .
\qquad (17)
```

Here $`(X_i,X_j)`$ is concatenation and $`\oplus`$ is bitwise addition modulo two. Fill unused ports with zero. Use those letters for the projections just described on the respective inputs $X_i$. This gives the words $Z_i$. The draws are only for the lower-bound argument.

Each word rejects by projection. On the join of two conflicting words there is no multiple cell, no third type, and the tests $U(d_i),U(d_j)$ are false. Every enabled choice in (14) recovers exactly $`(X_i,X_j)`$, so both rejections and both containments hold. All other pairs are disabled. Hence $V=0$ and (15) rejects. This covers joins even when one side has no occupied cells.

Finally fix an independent set of types and condition on **all** payloads $X_i$. At most one end of each conflict enters this set. The vectors feeding the incident maps there are independent uniform vectors, since each is a distinct fresh uniform vector or its translate by a fixed vector. The conditional distribution is the same for every choice of payloads. Thus these projection lists are independent across the set and independent of the payloads. Removing the conditioning gives the required mutual independence and the marginal law. In particular, two members with a common neighbor still use different random vectors.
