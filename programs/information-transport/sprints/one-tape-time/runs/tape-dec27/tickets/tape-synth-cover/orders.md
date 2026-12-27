# Both polarities on physical splits

SYNTH · Candidate · Same genuine predicate as [the NO proof](reject.md) at `8627476030210bc9314291cc072af6abc8212dc9`

Let $a$ be the smaller number of positions in the two fragments of a word. Use $`P_1,P_0`$ for the logarithmic fractional prices of YES and NO and $A,C$ for their indicators. Recall $`h=\lfloor\log s\rfloor`$, $`\ell=\lceil\log(h+1)\rceil`$, $`J=6\lceil\sqrt{h\ell}\rceil`$ and $`L=s\log s`$. The $a$ positions need not be the first positions.

**Every prefix cut** obeys the following estimates, with the same bounds for the position sets specified below.

```math
\begin{aligned}
P_1&=\min(a,L)+O(s\ell),\\[0pt]
P_0&=\min(a,L/2)+O(sJ),\\[0pt]
\log\gamma_2(A),\ \log\gamma_2(C)&=\min(a/2,L/4)+O(sJ).
\end{aligned}
\qquad (15)
```

Each upper bound using $a$ holds with **no** additive loss. On tiny sides the lower estimates can be vacuous. In particular, when $`a=O(\log M)`$ both cover charges are $`O(\log M)`$, and a wholly local word needs no charge.

**Physical scope.** For (15) it suffices that one can select at least $`\min(a,V)`$ positions on the smaller side and $V$ on the larger, in a total of $q$ intervals with $`mq=O(s/h^2)`$, where $`V=s(h+\ell)`$. It suffices in particular that the two owners together use that many runs along the submitted word. Intervals are contiguous in the original increasing address order. Only the selected positions must be in few intervals. There is no such hypothesis on **balanced** splits, even with arbitrary interleaving. For those, [equation (1)](reject.md#claim) and [equation (8)](factor.md) already give the NO and norm estimates. For arbitrary splits with $`a\gg L`$, meaning $`a/L\to\infty`$, the YES price is $`(1+o(1))L`$ by the last argument below.

These are fixed-split bounds. They hold separately for each partition. The lower-bound distributions may depend on it.

## General upper bounds and the identity mechanism

For either answer group by the entire fragment on the smaller side and take all returning partners. There are at most $`2^a`$ rectangles. Unit vectors there and incidence vectors on the other side cost at most $`2^{a/2}`$ in factorization norm. Singletons for YES give price at most $`\log K\le L+O(s)`$. The remaining two upper bounds are [the half-logarithmic estimate](reject.md#upper-bounds-and-lower-bound-strategy) and [the fourth-root estimate](factor.md).

Use [Li, *Tight Ordered Width for Exponential-Threshold MCSP*, v3, Lemmas 3–5 and (8)–(10)](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download) for the following mechanism. Given a family of $H$ true positives determined injectively from either side, join two distinct members by an edge if either mixed pair is accepted. A mixed word identifies the ordered pair. If at most $E$ such words are accepted, an independent set has order at least $`H^2/(H+2E)`$. Indeed retain each vertex preceding all neighbors in a random order and apply Cauchy–Schwarz to $`\sum_v 1/(1+\deg v)`$. This gives an identity submatrix. A safe YES rectangle hits at most one diagonal entry of it, giving a lower bound on fractional cover weight by averaging. In contrast, NO **on this submatrix** costs at most two bits by randomly coloring the common labels with two colors and taking prescribed opposite colors. Both norm costs there are bounded by two. This is why the NO proof needed a different family.

## Address accounting for intervals

Take the needed positions on each side in increasing order, truncating the selected lists to any desired shorter lengths. Fix all other values to zero. A circuit can recognize the selected intervals and supply the selected rank and side. In each interval use comparison with the two endpoints and add a fixed offset to the address, reducing modulo $`2^m`$ if needed. This maps the interval to its consecutive ranks starting after earlier selected intervals on that side. An endpoint $M$ is handled as a constant test. A comparison or a constant offset uses $`O(m)`$ gates by a one-bit ripple of borrow or carry with bounded truth tables. Mask the resulting bits by their interval tests and OR across intervals. Output zero if none matched.

One may divide either rank range into two consecutive pieces. Within a piece the row and column labels for a fixed row length are quotient and remainder of the offset in that piece. The selected ranks have $`O(h)`$ bits since they are at most $V$. Comparing and subtracting a fixed divisor, with a conditional selection at each of $`O(h)`$ bit positions, takes $`O(h^2)`$ gates. Skip absent pieces. The total cost is $`O(mq+h^2)=O(s/h^2)`$. This assigns internal address wires. The physical input table stays in its given order. No side tests or arithmetic are supplied for free.

## The YES family with a fixed tail

Let $`R=2^{h-3\ell}`$, $`d=h-30\ell`$ as in (6), and set

```math
P=R\left\lfloor\frac{s(h-40\ell)}R\right\rfloor,\qquad
b=R\left\lfloor\frac{\min(a,P)}R\right\rfloor .
```

Place a free $b$-bit string $x$ in both selected fragments, then an independent $`(P-b)`$-bit string $z$ only on the larger side. Every such table is YES. Store the independent bits as two bands of $R$ rows each, using ordinary consecutive pieces of length at most $d$ per row from [the indicator construction](reject.md#paying-for-the-dictionary-and-all-remaining-bits). The two copies of $x$ address the same indicators with the same row and column. The library has $`O(h^4)`$ columns per band and the segment tests and indicators take $`O(s/h^2)`$ gates. Row rounding and masks cost $`O(R)`$ in addition to $`P/d`$ selections. Including address work, $`P/d+O(s/h^2)\le s`$.

The mixed tables now have $x$ on the smaller side and $`(y,z)`$ on the larger. All triples yield distinct words, so choose one fixed $z$ with at most $`K/2^{P-b}`$ accepted ordered pairs. The identity mechanism gives an identity of order at least

```math
\frac{2^b}{1+2K/2^P}.
```

Its logarithm is at least $`b-O(s\ell)`$ by (3). This proves the first line of (15) including the case where $a$ is a fixed fraction of $L$. The extra independent string before fixing $z$ is needed for this count at small widths.

## The NO family with a fixed tail

Keep $`B,d,R,T`$ of (6). Set

```math
G=\left\lfloor\frac{\min(2a,V)}{RB}\right\rfloor,\quad
N=RG,\quad U=NB,\quad W=R\left\lfloor\frac{V-U}R\right\rfloor.
```

Use $`U/2`$ private positions on each side, exactly half of each of $N$ blocks. On the larger side also use $W$ further positions for an ordinary independent payload. If $`N\lt T`$, then $`\min(2a,V)\lt TB+RB=O(sJ)`$ and the lower bounds in (15) follow from nonnegativity. Otherwise (6) and the rounding give $`V-R\lt W+U\le V`$. When there are at least $T$ dictionary hits, pack the joint blocks as in [the circuit assertion](reject.md#paying-for-the-dictionary-and-all-remaining-bits) and the larger side's extra data as an ordinary band. Since $`G=O(h^3)`$ and $`W/R=O(h^4)`$, including addresses and both libraries gives a gate bound of

```math
(W+U-T(B-d))/d+O(s/h^2)\le s .
```

The true YES fraction before fixing the extra string is at most $`2^{-s\ell+O(s)}`$ by counting all independent bits. Fix it to a choice with at most that YES fraction. Inside the private product, [the spectral test](factor.md#a-matrix-equal-to-one-on-every-no-in-the-product) gives $`\log b(W_{\mathrm{test}})\le -U/4+O(sJ)`$. The two pairings there give $`P_0\ge U/2-O(sJ)`$ and $`\log\gamma_2(C)\ge U/4-O(sJ)`$. Use the complement inequality for $A$, losing at most one bit in the log when $`\gamma_2(C)\ge2`$, and use nonnegativity otherwise. Since $`U=\min(2a,L)+O(s\ell)`$, this proves (15).

## YES for arbitrary position sets

Use the same $P$ bits as for the interval YES construction in one band of $R$ rows of length $`P/R`$. Give the band $k$ address wires by rounding the column count up to a power of two, so $`2^k\lt2P`$ unless equality $`2^k=P`$ holds. Take $k$ random affine forms of the physical $m$ address bits with independent fair coefficients and constants. The labels of any two distinct addresses are pairwise independent and uniform, as their augmented binary vectors are linearly independent. For one band position the number of preimages on a side of size $t$ has mean $`t/2^k`$ and variance at most this mean. The probability of no preimage is at most $`2^k/t`$ by Chebyshev. For $`a\gt0`$ fix forms with at most $`4P^2/a`$ of the band positions missing either side.

Set those missed labels and all unused labels to zero and pack free bits at all others. Computing the forms costs $`O(mk)=O(mh)=o(s/h^2)`$ here, including $`s=m^2`$. This tighter accounting matters because a reserve of $`4m^2`$ would exhaust the latter budget. Every resulting table is YES, and either fragment determines all the free bits. The identity mechanism with $`E\le K`$ yields

```math
P_1\ge L-O(s\ell+L^2/a).
```

On balanced splits this proves (15) since $`L^2/M=o(s)`$. It also shows $`\log K=L+O(s\ell)`$. The sufficient hypothesis $`a/L\to\infty`$ gives the announced asymptotic more generally.

On the leading split one can choose the identity from duplicated halves alone. The ordinary packing on $`m-1`$ input bits supplies at least $`2^P`$ such halves. Apply the identity mechanism with $`E\le K`$. By pigeonhole one exact half cost contains at least a $`1/(s+1)`$ fraction of the retained labels. It is at least $`s-O(s\ell/h)`$ by (3). Hence the full leading YES price can already occur among paired equal-cost duplicates. These are the very words for which a rank obstruction alone would miss the distinction between fractional covering and factorization.
