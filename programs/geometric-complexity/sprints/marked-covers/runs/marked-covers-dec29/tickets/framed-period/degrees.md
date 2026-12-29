# How a universal period grows with the degree

Fix $k\ge 5$, independently of the plat. Let $P_k$ be the least positive universal period for all the $1/15$ filling actions into $S_j$, $1\le j\le k$, with endpoint permutation, based meridian, preferred longitude, word evaluations and relabeling as in [the transport proof](period.md). Write $E_k=\mathrm{lcm}(1,\ldots,k)$. Then

```math
\frac{4E_k}{k^2}\ \le\ P_k\ \le\ 2\exp(A_k)\ \le\ 2E_k,
```

where $\exp(A_k)$ is the group exponent. In particular $\log P_k=\log E_k+O(\log k)=\Theta(k)$. The upper bound follows by sign on each filling and $A_j\subseteq A_k$. It preserves even the two separate paths on these actions. The lower bound needs just equality of counts with a specified meridian and preservation of wiring.

## Forcing an odd prime power

Let $P$ be any such period, necessarily even. For each odd prime power $r=p^t$, $t\ge1$, we prove

```math
r\mid P\qquad\text{if}\qquad
j=\begin{cases}r & r\equiv1\pmod 4,\\[0pt]r+2 & r\equiv3\pmod 4\end{cases}\ \le k .
```

On the residues modulo $r$ take two reflections $x(i)=-i$ and $y(i)=1-i$. When $r\equiv 3\pmod4$, include the same transposition of two additional letters in both. These involutions are even, each with a fixed letter, and $xy$ has order $r$.

**Realizing the required meridian.** For any even nonidentity involution $x$ with a fixed letter, there is a knot $J_x$ with a specified exterior action having meridian and preferred longitude both equal to $x$. Split the transpositions of $x$ into pairs, writing $x=\prod x_i$ with each $x_i$ a double transposition. For each pair take a copy of [the six-strand example](sharp.md) $K(30,3,5)$ on the four letters of $x_i$ and one fixed letter of $x$. Relabel the displayed action so its peripheral values are both $x_i$. On the complementary letters give the cyclic action with meridian $x x_i$ restricted there. Its preferred longitude is trivial by abelianization. On all letters the peripheral values of this copy are now $x,x_i$.

Connect sum the copies along the designated meridians. Splitting along the meridional annulus gives the group amalgamated along the common meridian, and the oriented zero-linking parallels concatenate, giving the product of the preferred longitudes with these basings. Thus the supplied actions glue with longitude $x$. The same fixed letter may be used in every copy. The factors are required to agree only on their meridian.

**An odd twist as a test.** Attach the closure of the two-strand braid $R^q$ to $J_x$ by connected sum, using the first braid meridian as the common $x$. Here $q$ is positive odd and will vary. At fixed $x$ the other meridian $z$ must be a conjugate involution. The braid closes exactly when $(xz)^q=1$ by the involution update in [the count proof](sharp.md). Conversely that equation on two involutions gives closure and hence the conjugacy in a knot. For every such choice the preferred longitude of this summand is one. Its two paths multiply to $x$ by the odd-power calculation, and the writhe correction is $x^{-q}=x$.

The comparison can be made with just one variable plat slot. Use the ordinary braid closures underlying the six-strand examples and place the two-strand test last. Place successive braid words on consecutive intervals of lanes overlapping by the last lane of one and the first of the next. This realizes a connected sum. Between consecutive words a sphere separates the left braid and its returns from the right braid and its returns, cutting the shared lane in the gap between the words and on its return. Closing either cut recovers the corresponding closure. The splice can be based through the common annulus as above, with the distinguished meridian on the shared lane entering the final test. The peripheral pair can be moved to a different arc of a summand by simultaneous conjugation, which leaves the construction of each pair $x,x_i$ available by choosing its relabeling there.

For an explicit plat, put a down/up cap pair at each lane. Move each return under all later complete pairs from left to right, starting with the first return, just as for $C$ in the six-strand proof. This gives the downward lanes followed by the returns in reverse order. Put the ordinary words on the downward lanes and undo the initial braid before the lower caps. This is the same closure, as the returns run behind the braid and one another in nested order. Algebraically the moves under inverse pairs have identity paths and the lower caps impose ordinary closure. There are $O(j)$ lanes and $O(j^2+q)$ crossings. In particular all the other slots stay fixed as $q$ varies.

Suppose $r\nmid P$. Take $q=p^{t-1}$. Then $P/\gcd(P,q)$ is even and coprime to $p$. Choose a positive multiple $s$ of $p$ congruent to one modulo $P/\gcd(P,q)$. This makes $s$ odd and $q'=qs$ congruent to $q$ modulo $P$. At fixed meridian $x$, every filled action on the first sum is described by an exterior action on $J_x$ and a choice of $z$ as above. The filling condition involves only the first factor since the test longitude is one. All choices for $q$ persist for $q'$ by divisibility, including their exact filling tests. But the supplied action on $J_x$ with $z=y$ now works for $q'$ and fails for $q$. Indeed $xy$ has order $r$ and $x x^{15}=1$. This strictly increases the finite number of actions with meridian $x$, contradicting the period property. The example uses all actions, allowing disconnected ones.

## Growth and limits

The [five-sheet result](sharp.md) forces $4\mid P$. All odd prime powers up to $k-2$ divide $P$ by the preceding argument. In passing from their least common multiple to $E_k$, the largest power of two contributes at most $k$, and the single odd number among $k-1,k$ contributes at most $k$. This gives the stated lower bound.

For $d=\lfloor k/2\rfloor$, $\binom{2d}{d}$ divides $E_k$. In its factorial valuation at any prime, each power at most $2d$ contributes at most one. This central coefficient is at least $2^{2d}/(2d+1)$. Together with the elementary upper estimate in [the transport proof](period.md), this gives the logarithmic estimate.

Thus there is a polynomial literal period at every fixed logarithmic degree cutoff in the source size. A superlogarithmic cutoff forces superpolynomial period length for a **single universal modulus** required to work on arbitrary plats at that degree. This does not bound general changes of diagram, adaptive choices using the given knot, or periods restricted to a particular family or to a separate size promise.
