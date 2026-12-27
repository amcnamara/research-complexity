# Local descriptions of changed rows at the middle order

Use the [signed decisions and full observations](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) with $`m=2^a`$, $`w=a^2`$ and $`k=\lfloor a/2\rfloor`$. Take **any two** tables with the same profile. Choose a list of up to $a$ named data columns. Write $`u_x,v_x`$ for their words on address $x$ in the two tables, padded by common zeros to length $a$. Call $x$ changed if these words differ.

**Candidate local bound.** Fix $`b=O(\log a)`$ digit positions and split into blocks by their values. Each block of $`h=2^{a-b}`$ addresses has a description of length
```math
O(h R),\qquad R=a^{3/4}(\log a)^3. \qquad (1)
```
It reports the change flag and, **on each changed row**, both words in full. It is independent of an oracle for either table. Summing gives $`O(m R)=o(ma)`$ bits, even if the profile itself is unavailable to the decoder. Choosing the list to include all differing columns yields the entire XOR table including zeros at unchanged rows. This does not describe common values on unchanged rows.

The [earlier conditional entropy bound](https://github.com/amcnamara/research-complexity/blob/bc5e8d1b2f97d1c5a6acaab6a2f977fa2574d8d8/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-half-profile/half.md) counts alternatives given a profile and permits all $`a^2`$ columns to vary. Here the narrower width buys an explicit decoder. The proof uses only joint base counts. It also applies with any fixed multiple of $a$ listed columns by padding to that multiple and rescaling the distance cutoff for words below.

## A local matrix on the digit cube

Work inside **one** block, with $`n=a-b`$ remaining digits. All estimates are uniform in the block. Write $H$ for adjacency of the $n$-cube and $`\chi_S(x)=(-1)^{\sum_{i\in S}x_i}`$ for a digit character. These characters are orthogonal by flipping a digit of disagreement. Each is an eigenvector with eigenvalue $`n-2|S|`$ by summing over single flips.

Set $`t=\lfloor\sqrt a/32\rfloor`$. Project words onto **any** ordered list of $t$ positions, allowing repetition. Form a matrix $D$ with one row per address in the block and one column per possible projected pattern. With $`\pi`$ the projection and $`e_p`$ a coordinate vector, the row is
```math
D_x=e_{\pi(u_x)}-e_{\pi(v_x)}.
```
Each column has zero inner product with all $`\chi_S`$ of degree at most $`k-b-t`$. Indeed, first fix the $b$ block digits, the projected pattern and the digits in $S$. The resulting named counts agree, even if a repeated position makes a pattern impossible. Now take the signed sum over the settings on $S$. Hence the only eigenvalues on the columns satisfy
```math
\lambda\le a-2k+b+2t-2\le L=\sqrt n/4
```
for all sufficiently large $a$.

We need a matrix $K$ depending only on $a,b$ with
```math
\begin{aligned}
 K_{xx}&=1,\qquad K_{xy}=0\text{ if }\mathrm{dist}(x,y)\gt2d,\\[0pt]
 |K_{xy}|&\le \gamma=2\sqrt{d/n}\quad (x\ne y),\\[0pt]
 \lVert KD\rVert_F&\le a^{-10}\lVert D\rVert_F,
 \qquad d=\lceil 100 a^{1/4}\ln a\rceil .
\end{aligned} \qquad (2)
```
Here distance always counts differing positions. The last estimate is in Frobenius norm and holds for every projection just described.

**Construction.** Take the Chebyshev polynomial $`T_d`$ satisfying $`T_d(\cos s)=\cos(ds)`$. The addition formula gives the recurrence with initial terms $`1,z`$ and next term twice $z$ times the current term minus the preceding one. It gives $`T_d(\cosh s)=\cosh(ds)`$ as well. Put
```math
q(\lambda)=T_d\left(1+\frac{2(\lambda-L)}{n+L}\right),
\qquad
K=\frac{q(H)^2}{\mu},\qquad
\mu=h^{-1}\mathrm{tr}(q(H)^2).
```
On $`[-n,L]`$ the absolute value of $q$ is at most one. To bound $`\mu`$ from below, the eigenvalue at a uniformly random character has the law of a sum $Z$ of $n$ fair independent signs. Its second and fourth moments are $n$ and $`3n^2-2n`$ by expansion. At least $`3n/4`$ of the second moment comes from $`|Z|\ge\sqrt n/2`$. Cauchy-Schwarz and symmetry give $`\Pr(Z\ge\sqrt n/2)\ge 3/32`$. On this event the argument of $`T_d`$ is at least $`1+1/(4\sqrt n)`$, hence at least $`\cosh(1/(2n^{1/4}))`$ by the power series for $`\cosh`$ on $`[0,1]`$. Thus
```math
\mu\ge(3/128)\exp(d/n^{1/4})\ge a^{10}
```
eventually. This proves the norm bound.

By cube symmetry $`z_x=q(H)e_x/\sqrt\mu`$ is a unit vector radial about $x$, supported at distance at most $d$ since each step of $H$ flips one digit. We have $`K_{xy}=\langle z_x,z_y\rangle`$, proving the diagonal and support assertions. For any digit $i$, the squared mass of $`z_x`$ on addresses disagreeing with $x$ there is at most $`d/n`$. Sum over the digits and use radial symmetry. For $`x\ne y`$ pick a digit of disagreement and split the inner product by that digit. On one side the first vector has norm at most $`\sqrt{d/n}`$, and on the other side the second does. Cauchy-Schwarz gives the remaining assertion of (2).

## Many nearby representatives

At each changed $x$ choose one differing position $`i(x)`$. For **fixed** $i$ take $`\pi`$ with first position $i$ and $`t-1`$ independent, uniform further positions sampled with replacement. As $`\lVert D\rVert_F^2\le 2h`$, (2) gives
```math
 \sum_x \mathbb E_\pi \lVert(KD)_x\rVert_2^2 \le 2h a^{-20}.
```
For this $i$ discard rows where the expectation exceeds $`1/16`$. Discarding the union for all $i$ costs at most $`32h a^{-19}`$ rows. There is no union bound over all lists of sampled positions.

Fix a remaining changed row and set $`i=i(x)`$. Consider either word $`p\in\{u_x,v_x\}`$. In coordinate $`\pi(p)`$ the absolute value of $`D_x`$ is one since the first position distinguishes the words. The expected absolute residual in that coordinate is at most $`1/4`$ by Cauchy-Schwarz, even though the coordinate is random. The contribution from other rows must therefore have expected absolute value at least $`3/4`$.

Call the two words at each changed address its endpoints, counted separately. Unchanged rows contribute nothing. There are at most
```math
 M=2(a+1)^{2d}
```
endpoints at addresses within distance $`2d`$ of $x$, by listing at most $`2d`$ flips with padding. For any endpoint $p'$ at word distance greater than
```math
 s=\left\lceil\frac{a\ln(4M)}{t-1}\right\rceil
 =O\big(a^{3/4}(\log a)^2\big)
```
from $p$, the probability of a projected match is at most $`\exp(-(t-1)s/a)\le1/(4M)`$. This uses only the independent positions after the first one. All such contributions together have expected absolute sum at most $`1/4`$ since Gram entries have magnitude at most one. Each remaining endpoint on another row contributes at most $`\gamma`$. Thus at least
```math
 \frac{1}{2\gamma}
```
endpoints on **other changed rows** in the block are within digit distance $`2d`$ and word distance $s$. We allow either sign of the off-diagonal matrix entries and either side of the comparison at those rows. The argument uses signed cancellation only to remove unchanged rows.

## Building and reading the records

Select each changed endpoint as a center independently with probability $`p_0=8\gamma\ln a`$, eventually less than one. For each non-discarded endpoint the probability of missing all its nearby candidates is at most $`\exp(-p_0/(2\gamma))=a^{-4}`$. Add every uncovered endpoint, including any uncovered discarded ones, as its own center. The expected final number of centers is at most
```math
 2h p_0+2h a^{-4}+64h a^{-19}
 =O\big(h a^{-3/8}(\log a)^{3/2}\big).
```
Fix a choice at most this large in **each** block. This is an existence argument for common preparation. No random bits are used on an input.

For each address store a flag. A changed row also gets two records. Each names a center by a list of up to $`2d`$ digit flips from this address and a side bit. Store the positions of the at most $s$ errors from the center word to the requested endpoint. Pad with a reserved blank index, use $`O(\log a)`$ bits per position and include the zero-length cases. These records have size $`O(R)`$ apiece. Store the center words literally in an ordered list with their $n$-digit local addresses and side bits. The list costs
```math
 O\big(h a^{5/8}(\log a)^{3/2}\big)=o(hR).
```
This proves (1). To retrieve one bit, find the indicated center, read its bit and toggle exactly when the column belongs to the error list. If the two center references agree they still have separate error lists. There is no chain of lookups. In particular no decoder for a conditional distribution is needed.

**One work head with a live row selector.** Take $`b=\lceil 24\log_2 a\rceil`$ high digits for large $a$, in lexicographic order. Lay out the blocks in that order. Within each put fixed-width row records in order and then the center list. Include local scratch space, the block name, the short list of column names, lengths and boundary marks. Use fixed symbols on parallel tracks and the same physical head. Polynomials in $a$ per block fit in (1). Read a signed row field in order with adjacent mirror bits, checking equality and uniqueness. Take the four slots of an address at its record. At the hit the work head is already in the desired block.

For clarity, one can finish the remaining input **in this block**. Obtain the within-block index by counting preceding records in unary marks and repeatedly halving the marks, recording the parity before each halving. This takes $n$ rounds, controlled by local marks. Use the resulting index and the high digits to count the remaining row groups, requiring all zeros. Read the paired column selectors next and then the payload, with one parity update per bit and a final marker check. For long counts use a binary down-counter with a marked highest one and the head returning to the low end on each decrement. The sum of the trailing zero counts in decrements from any $q$ is $`\sum_{j\ge1}\lfloor q/2^j\rfloor\le q`$, so all these counts cost $`O(m)`$. Check both signs, missing hits, duplicate hits, copies, premature end and extra input. A scan with no row hit rejects. A hit on an unchanged row gives zero correction. Otherwise look up the two bits for a listed column. Unlisted columns have zero correction when the list contains all differences.

To carry out the local lookups, mark the required record, shuttle its two short lists to scratch one bit at a time and compute the two addresses by toggling digits there. Filter the center records by one digit or side bit per sweep, marking failures permanently on a scratch track. Column selection within a record can likewise use a marked offset. Each bit can be fetched by a full return trip, moving the source and destination marks one place after a copy. Even allowing $`O(a^2)`$ sweeps of a block of size $`O(h a^2)`$ and $`O(a^8)`$ other local moves suffices. For example a column name and its index take $`O(\log a)`$ bits, a directory of $a$ such entries has length $`O(a\log a)`$, and all local digit lists have length $`O(a\log a)`$. The record flags avoid a global count on the way to the hit. Movement is $`O(mR)`$ through halt on every finite word. The signs cancel in the XOR. On changed rows a listed target entry alone can also be tested against payload parity and both signs.

This gives a direct correction query, with a location selected by the input itself. The general target decision still needs a source value whenever the correction alone is insufficient.
