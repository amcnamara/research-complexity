# A single law for local sums on inexpensive tables

**ORACLE · [locality](../../../../../../OBLIGATIONS.md) · candidate.** Use binary logarithms. Take $`N=2^n`$, $`s=n^2`$, $`H=s\log_2 s`$ and $`B=\Theta(n^4\log n)`$ integral. Let $Y$ consist of address tables computed with at most $s$ binary AND and OR, unary NOT and constant gates at unit cost. Inputs, fanout and output choice are free.

There is a distribution supported on $Y$, chosen from $n$ alone, giving the following bound for any fixed $`u\ge1`$ and $`0\lt\epsilon\lt 1/2`$. Take at most $B$ functions into $`[-1,1]`$, each reading at most $u$ raw positions. Give each a private subset of its positions used nowhere else. Other positions can be shared arbitrarily. Assume the mean over fair independent private bits is zero for each setting of the other positions. Then
```math
 \Pr\left[\left|\sum_j f_j(X)\right|\gt\epsilon B\right]
 \ \le\ 2^{-\Omega(R)},\qquad
 R=\frac{n^2}{(\log n)^2\log\log n}.
 \qquad (1)
```
This includes disjoint centered functions by declaring all their bits private. The list is fixed before the draw. There is no conditioning on particular shared values in the **conclusion**. The estimate improves on an exponent of order $`n\log n`$. It leaves a factor of order $`(\log n)^3\log\log n`$ to the question about $H$.

## One random shift and one random functional

Choose $`r=2\cdot 3^h`$ largest at most $`cR`$ for a sufficiently small absolute constant $c$. Eventually $`r\ge n`$ and $`r=\Theta(R)`$. Embed every address $x$ as a distinct field element $`e_x`$ in $`K=\mathbb F_{2^r}`$ by zero padding in the basis below. Independently take a uniform field element $a$ and a uniform binary linear functional $b$ on $K$. Output
```math
 X_x=b\big((a+e_x)^{-1}\big),\qquad 0^{-1}=0.
 \qquad (2)
```
The same two choices are used everywhere. For every nonempty set $S$ of $m$ distinct positions,
```math
 0\le\mathbb E(-1)^{\sum_{x\in S} X_x}
 \ \le\ (2m-1)2^{-r}.
 \qquad (3)
```
Average first in $b$. The expectation is exactly the probability that the sum of the $m$ reciprocals vanishes. Count all $m$ poles as possible exceptions. Elsewhere the numerator on clearing denominators is
```math
 P_S(t)=\sum_{x\in S}\prod_{y\in S\setminus\{x\}}(t+e_y).
```
It has degree at most $`m-1`$. At $`e_x`$ only the summand indexed by $x$ survives and it is nonzero. Hence there are at most $`m-1`$ further exceptions. This works even in characteristic two when the highest coefficients cancel. In particular the bias bound holds for arbitrary structured sets, including the full address space.

Compare [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10), where the inner product uses successive powers. In (2) the address specifies an additive shift. The degree test uses distinct poles, while the circuit needs one field inverse independent of the bit length of an exponent supplied as input.

## Every choice fits the paid basis

Put $`q=3^h`$, so $`r=2q`$. Use the polynomial basis modulo
```math
 F(t)=t^{2q}+t^q+1.
```
This polynomial is irreducible over the binary field. Its roots are exactly the elements of order $`3q`$, since $`(t^q-1)F(t)=t^{3q}-1`$ has no repeated roots. The order of two modulo $`3^{h+1}`$ is $`2\cdot 3^h`$. Indeed the exponent of three dividing $`4^{3^j}-1`$ is exactly $`j+1`$, starting at one and rising by one on cubing, by the binomial expansion. The order divides $`2\cdot3^h`$, is even, and cannot be a smaller even divisor. Every root therefore has binary Frobenius orbit of length $r$, proving irreducibility.

For any fixed nonnegative $j$, powering to $`2^j`$ costs $`O(r)`$ gates. Send basis exponents to their products by $`2^j`$ modulo $`3q`$ using fixed wires. Exponents $`2q+i`$, $`0\le i\lt q`$, contribute to both $i$ and $`q+i`$. Add contributions with binary XOR. The same reductions after wrapping exponents modulo $`3q`$ cost $`O(r)`$ for an ordinary product of two polynomials of degree below $r$.

For the unreduced polynomial product, the [Cantor–Kaltofen theorem, Acta Informatica 28 (1991), p. 700](https://kaltofen.math.ncsu.edu/bibliography/91/CaKa91.pdf#page=8) supplies a fixed arithmetic circuit with $`O(r\log r)`$ coefficient multiplications and $`O(r\log r\log\log r)`$ additions or subtractions. Apply it to the binary field. Each multiplication costs one AND, each addition or subtraction at most four paid gates via the AND of the OR with the negation of the AND. There is no unit-cost arithmetic on long words.

For $`v=a+e_x`$ form $`g_j=v^{2^j-1}`$ for positive indices along a binary addition chain for $`r-1`$, starting at $`g_1=v`$. Use
```math
 g_{i+j}=g_i^{2^j}g_j .
```
Doubling and appending a one need at most $`2\log_2 r+2`$ such steps. Square $`g_{r-1}`$ to obtain the inverse, also giving zero at zero. The shift and final functional need $`O(r)`$ gates including the two shared constants. The entire cost is
```math
 O\!\left(r(\log r)^2\log\log r\right)\le n^2
 \qquad (4)
```
for the stated choice of $c$ and sufficiently large $n$. The constants are uniform in $a,b$. For finitely many small lengths one may use the zero table. All random choices are fixed in the circuit.

Even without the fast product theorem, splitting binary polynomials into halves, multiplying the low halves, high halves and the sums of halves, and recovering the cross term by XOR gives three products of half size plus linear work. Pad once to a power of two. This costs $`O(r^{\log_2 3})`$ per product. Taking $`r=\Theta(n^{6/5})`$ of the same form costs $`o(n^2)`$ in total and already improves the exponent beyond $`n\log n`$.

## From parities to signed loads

Put $`k=\lceil r/\log_2 n\rceil`$ and $`Z=\sum_j f_j`$. In the uniform table law, fix all bits outside the union of private sets. The private words are then independent and uniform, and each summand is centered. A term in the expansion of $`Z^{2k}`$ with a singleton index has conditional mean zero. Every other term uses at most $k$ indices and has absolute value at most one. Consequently, with $`k\le B/2`$ eventually,
```math
 \mathbb E_{\rm unif} Z^{2k}
 \le\sum_{j=1}^k\binom Bj j^{2k}
 \le k(eBk)^k .
```
Here $e$ is Euler's number. The estimate follows from $`\binom Bk\le(eB/k)^k`$.

Each product in the expansion is a bounded function of at most $`2ku`$ raw bits, repetitions merged. Expand it in binary sign characters. Every coefficient has absolute value at most one by the uniform averaging formula. The empty character agrees under the two laws, and (3) bounds every other expectation by $`4ku\,2^{-r}`$. After summing at most $`B^{2k}`$ terms and applying Markov's inequality,
```math
 \Pr\big[|Z(X)|\gt\epsilon B\big]\le
 k\left(\frac{e k}{\epsilon^2 B}\right)^k
 +4ku\,2^{-r}\left(\frac{2^u}{\epsilon}\right)^{2k}.
 \qquad (5)
```
The first term is $`2^{-(2+o(1))r}`$ since $`\log_2(B/k)=(2+o(1))\log_2 n`$. The second is $`2^{-r+o(r)}`$. This proves (1), in fact with exponent at least $`r-o(r)`$. We use the uniform conditional mean only in the reference moment. A shared bit could have arbitrarily many occurrences. No conditioning loss for the actual table law is being assumed away.

More generally (5) permits growing arity $`u=o(\log n)`$ at fixed $`\epsilon`$. For any fixed family of at most $`2^{(1-\delta)r}`$ allowed lists, fixed $`\delta\gt0`$, a union bound gives joint success except with probability $`2^{-\delta r+o(r)}`$.

## Limits

At $`b=0`$ every address is zero. The event that all values at a prescribed set of $B$ positions are zero thus has probability at least $`2^{-r}`$. The list of $B$ disjoint signs $`(-1)^{X_x}`$ on those positions therefore has failure probability at least $`2^{-r}`$. Thus one cannot improve the exponent to order $H$ by reanalyzing this law at the dimension in (4).

For an arbitrary law, there is always an atom of mass at least $`2^{-O(H)}`$ by counting circuit descriptions. Use disjoint signs directed toward that atom. This upper limit still allows the proposed target. The evaluation cost in (4) is an upper bound, so it cannot rule out a cheaper implementation or a different law.
