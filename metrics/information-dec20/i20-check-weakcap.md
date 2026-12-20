# One projection controls the integer error sum

CHECK · `i20-check-weakcap` · 20 December 2026 · start `717d2ea1e`

I confirm [MIX (1)](i20-mix-weakcap.md) at `329f4afc6`. Before reading I knew [the fixed cap control](i20-check-sixletters.md) at `ae3013869` and the supervisor's synopsis of tensor lines, translated information sets and Gray digits. I flagged mixing under integer division, sign changes, translation in the original coordinates, combined coefficients and accumulation across partial groups. The proof below sums the integers directly by reserving part of the exponent to control translates. It uses no external weight theorem.

## Law and label cost

Keep $`p(x,y)=2^{xy}/7`$ on $`\{-1,1\}\times\{-1,0,1\}`$. For all sufficiently large lengths use the pin's parameters

```math
 s=\lfloor\sqrt{\log_2 n}/2\rfloor,\quad k=s^2,\quad L=2^s,\quad q=2^k,\quad d=q^2,\quad N=Ld.
```

At each fixed slope the signed lines on one plane give orthogonal columns of squared length $L$ by disjointness or cancellation of nonconstant characters. For two slopes every inner product has magnitude one from the single intersection. Taking $s$ factors with common slope within a column, the full frame is a union of $L$ orthogonal bases of squared length $q$. Thus on *any* group of $`m\le N`$ sites its submatrix $B$ with $m$ distinct columns satisfies $`BB^\top\preceq Lq I`$. The off-diagonal entries of $`B^\top B`$ have magnitude at most one. A slope varying independently within each column could invalidate this bound.

Use each distinct sign sum $`h=Bx'`$ once. With $`\kappa=\ln 2`$ the unnormalized positive table is

```math
 p^{\otimes m}(x,y)\exp\big[(\kappa/q)(h-Bx)^\top By-\|h-Bx\|^2/k\big].
```

Its mixed diagonal cancels $`\kappa\sum_i x_i y_i`$. The pure first-coordinate diagonal is constant, with no second-coordinate square. The combined coefficients on an edge are $`-(B^\top B)_{ij}`$ times $`2/k,\kappa/q,\kappa/q,0`$ in the two-by-two order. Their magnitudes are uniformly at most $`2/k=O(1/\log n)`$. All other terms are constants or linear fields. Select normalized tables with probability proportional to original mass. Across groups the tuple of labels is a single preselected label with product weights, and intergroup coefficients are zero.

The sign coordinates give at most $`(2N+1)^d`$ labels per group. Since $`4k\le\log_2 n\lt4(s+1)^2`$, we have $`N\le n`$ and $`\log n=O(k)`$. Even charging the final partial group at the full price gives $`\log M/n\le2\log(2N+1)/L=o(1)`$.

At a fixed word the correct sum gives the target exactly. All other sums give distinct nonzero $`z=(h-Bx)/2`$ in $`\Lambda=B\mathbb Z^m`$. Enlarge to all nonzero span vectors before averaging. Under the unconditional target the ternary coordinates are independent with moment generating function $`(2+5\cosh t)/7\le e^{t^2/2}`$. Hence excess mass is bounded by

```math
 \sum_{z\in\Lambda\setminus\{0\}}
 \exp\big[-4\|z\|^2/k+2\kappa^2\|B^\top z\|^2/q^2\big]
 \le\sum_{z\in\Lambda\setminus\{0\}}e^{-3\|z\|^2/k},
```

since $`2\kappa^2 kL/q\to0`$. Normalization bounds group TV by the excess divided by one plus the excess.

## Verifying the quotient in the original coordinates

Let $U$ span the binary unsigned lines within the plane's binary coordinate space $V$. Over the extension field, expanding $`1+(v+au+b)^{L-1}`$ by Frobenius assigns each binary exponent to $u$, to $v$ or to neither. This bounds rank by $`3^s`$ including the constant. Extension preserves rank of binary matrices by minors.

Let $`C_j`$ be the sum of product spaces with at most $j$ unrestricted factors and $U$ on all others. The crucial inclusion is that for $`z\in\Lambda`$ divisible by $`2^j`$, its quotient modulo two belongs to $`C_j`$. To check it by duality, take any product of binary linear functionals of which at least $`j+1`$ annihilate $U$. Lift their coefficients to integers. Pairing with each signed tensor column gives a product with at least $`j+1`$ even factors. Thus the quotient modulo two is annihilated by every such product. These span the annihilator of $`C_j`$, as seen by taking a basis extending one for $U$ and using its dual tensor basis. This avoids any assumption of an integer inverse.

Take $`J=\lceil2\log_2 k\rceil`$, $`C=C_J`$, $`R=\dim C/d`$. For large $n$, $`J\le s/2`$ and

```math
 0\lt R\le2^s(3/4)^{s(s-J)}\le e^{-c k}
```

for a fixed $`c\gt0`$. Each plane translation permutes its line indicators. The product translation group therefore preserves $C$ and acts transitively on the original $d$ indices. This requires no invariance of the selected columns of $B$.

## Direct bound with one projected tuple

Choose $`Rd`$ coordinates giving an injective restriction of $C$ by column rank. Let $I$ be a uniform translate of that information set. Each site is included with probability $R$, and each restriction stays injective. For fixed $I$ the exact integer values $`z_I`$ determine **all** residues of $z$ modulo $`2^J`$. Indeed if a difference vanishes on $I$ and is divisible by $`2^j`$ for $`j\lt J`$, its quotient modulo two belongs to $`C_j\subseteq C`$ and vanishes on $I$. It is zero everywhere, proving divisibility by the next power. Start at $`j=0`$.

Split the exponent and use Jensen only on the second part,

```math
 e^{-3\|z\|^2/k}\le e^{-\|z\|^2/k}\,
 \mathbb E_I\exp[-2\|z_I\|^2/(kR)].
```

At fixed $I$ sum first over completions of one projected tuple. Every remaining coordinate is in a fixed residue class of period $`H=2^J`$. Choose the representative of magnitude at most $`H/2`$. At distance $l$ periods from it in either direction the magnitude is at least $`lH/2`$ for $`l\ge1`$. Hence a residue class contributes at most $`1+2u/(1-u)`$ to the first factor's one-coordinate sum with $`u=e^{-H^2/(4k)}`$. This includes a possible nearest-distance tie. Relax the remaining coordinates independently, omit the first factor on the projected coordinates and sum the second factor over all integer tuples there. With $`v=e^{-2/(kR)}`$ the whole sum including zero is at most

```math
 (1+2u/(1-u))^{d-Rd}(1+2v/(1-v))^{Rd}.
```

All summands are nonnegative. The log is $`O(d(u+v))=o(1/n)`$ because $`H\ge k^2`$, $`1/R\ge e^{ck}`$, $`\log(nd)=O(k)`$. Removing zero gives the required bound uniformly for every selected submatrix. Summing TV over at most $n$ groups, including the last even at one site, gives vanishing global TV.

## Audit of the signed digits

In the pin a prefix of Gray digits recovers the ordinary residue by successive exclusive-or starting at bit zero. For a negative integer the ordinary bits eventually equal one, so the Gray digits eventually vanish. A highest change at $`j\ge1`$ forces distance at least $`2^{j-1}`$ from zero modulo $`2^{j+1}`$ in either direction. The weighted digit sum through $j$ is at most $`4^{j+1}/3`$, giving the factor $`16/3`$ on the squared integer. Change only at zero and the all-zero case satisfy the bound directly. Two completions have identical lower residues and the same preceding ordinary bit. Their next Gray difference is therefore the quotient parity used above. Restriction to each translated information set is bijective on any full coset by dimension. Jensen on the restricted Hamming weight yields (7) without counting an extra sign. The unrestricted tail starts with exponent at least $`k^3/2`$. This verifies the pin's separate summation as well.

## Controls

[Python](i20-check-weakcap.py) tests three binary planes with all 128 common-slope tensor columns. At every translate discard rows with at least two exceptional coordinates. The 54 retained positions determine the entries modulo four by summing over two free factors, since each signed line has even sum. All 81,920 omitted entries are recovered. A sum of two columns is even everywhere and zero on the smaller 27-position parity information set, yet has four nonzero entries modulo four. This checks why carries require the enlarged space. Another 180 finite shifted sums test the tail estimate. [Lean](i20-check-weakcap.lean) proves the projected divisibility induction given the quotient tests, and the representative shift bound, at trust zero with standard axioms. Parent diagnostics replayed. Tensor linear algebra, Gaussian summation and asymptotics remain hand proofs. No claim for other alphabets, general completion, the optimal decay rate or priority.

```sh
python3.13 -B metrics/information-dec20/i20-check-weakcap.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-weakcap.lean)
```
