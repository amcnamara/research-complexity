# Exact separation on the entire contracted face

**SUPPORT · circuit · candidate hand theorem.** A single binary monotone circuit of size $`O(P^3)`$ separates **all** legal endpoints on the specified face and their complements. This works for every binary matrix $C$ and every admissible auxiliary list in [the assigned construction](https://github.com/amcnamara/research-complexity/blob/16bc0b2886a14935ccbb0b41fe3e2ea184af792f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-law-cover/matrix.md#the-endpoint-construction). The auxiliary columns absorb the entire gap, leaving a common data weight. This survives missing and doubled pairs. The circuit uses no auxiliary input bits.

## Which words are legal?

Take $`P=16v`$, $`g=\lceil\lg\lg P\rceil`$, $`d=g+1`$, $`H=3P+2d+1`$, $`m=P/4`$, $`k=P/2`$, $`r=k+g`$, with binary logarithms. In data dimension $`2m+1`$ use axes $`u_i,v_j,\theta`$, target $`t=\sum_i u_i`$ and designated column $`w=t+\theta`$. The data positions are the pairs

```math
 L_i=(u_i,u_i+\textstyle\sum_j C_{ij}v_j),\qquad
 R_j=(v_j,v_j+\theta).
```

All $`2k+g`$ auxiliary variables and the other $g$ independent designations $F'$ belong to a separate space of dimension $r$. Require full rank of the original list with designations and target. Use the [orthogonal augmentation](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#extending-arbitrary-lists-by-fixed-positions). On the ordinary face require all $`2(P+d)+1`$ private identity pivots high and all copied and zero-top variables low. Contracting these pivots just projects to the original rows. It subtracts their count from enabled rank and weight, preserving dependencies modulo their span, including membership of each designated vector and of the target. The other orientation complements every variable bit of the augmented word. By [paired duality](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#the-scalar-test) the required answer then reverses.

Write $D$ for the ordinary selected data positions and $U$ for the ordinary selected auxiliary positions. Spans and bases below refer to the original columns, with occurrences distinguished.

* For a positive, $`|D|+|U|=P`$ and the selection together with $`w,F'`$ is a basis, with $t$ spanned by the selection alone. Thus $`|D|\le 2m`$ and $`|U|\le k`$ by the two independent summands. Both are equalities. The auxiliary condition is exactly that $`U,F'`$ form a basis. The data are independent and span $t$ but miss $w$.
* For a negative, the selection is independent of size $`P+g`$ and spans a hyperplane through $`w,F'`$ missing $t$. Thus $`|D|\le2m`$ because the data miss $t$, and $`|U|\le r`$. Again both are equalities. The auxiliary condition is exactly that $U$ be a basis of its whole space. The data are independent and span $w$ but miss $t$.

All these conditions are sufficient by the same direct sum. In particular neither a shortage of data pivots nor a surplus can be offset by the auxiliary choice. In the opposite orientation the observed data have weight $`4m-2m=2m`$ as well.

## All possible pair deviations

For either endpoint the data span omits $`\theta=t+w`$ since it contains exactly one of $`t,w`$. Thus projecting modulo $`\theta`$ takes the selected data to a basis. Each left pair must be hit to supply its $`u_i`$ coordinate. No right pair can be doubled since its two projections coincide. Let $I$ be the doubled left indices and $J$ the absent right indices. Counting selected positions gives $`|I|=|J|=s`$.

The exact additional condition for a projected basis is

```math
 C_{I,J}\text{ is nonsingular}. \qquad (1)
```

Indeed subtract the first choice from the second on each doubled left pair. Keep one left pivot per row and the available right units. The remaining rows on the missing coordinates are precisely this submatrix. This also proves the converse. Include the empty minor.

For each such basis there is a unique normal $`\lambda`$ annihilating $D$ with $`\lambda(\theta)=1`$. Its existence follows because the projected basis lifts to a complement to $`\theta`$. Write $`a_i,b_j`$ for the choices on single left and right pairs respectively, zero for the first position. Let $`y_j=\lambda(v_j)`$. Then

```math
 y_{\bar J}=b,\qquad C_{I,J}y_J=C_{I,\bar J}b,\qquad
 z=\lambda(t)=a^{\mathsf T}
 \big(C_{\bar I,\bar J}+C_{\bar I,J}C_{I,J}^{-1}C_{I,\bar J}\big)b .
```

Indeed doubled left pairs force $`\lambda(u_i)=0`$ and $`(Cy)_i=0`$ there. Elsewhere $`\lambda(u_i)=a_i(Cy)_i`$. The displayed formula is over the binary field. The ordinary positive data have $`z=0`$ and ordinary negative data have $`z=1`$ since $`\lambda(w)=z+1`$. Combine with the respective auxiliary test above. For $`s=0`$ this recovers the earlier bilinear law. A maximum-rank minor leaves only positive-type data.

For fixed $`I,J`$ satisfying (1), the displayed Schur complement has rank $`\rho=\mathrm{rank}(C)-s`$ by block elimination. The count of data choices for bit $z$ is

```math
 \frac{2^{2(m-s)}}{2}\left(1+(-1)^z2^{-\rho}\right).
```

Averaging the sign first over $a$ leaves the fraction of $b$ in its kernel. Multiply by the number of auxiliary bases of the required kind for full endpoint counts. This classifies the departures without enumerating the minors inside the test.

## One shared monotone circuit

There are $`4m=P`$ observed data bits $`x_i`$. Let $p$ be one raw private pivot bit and $e$ the raw zero-top variable. These have values $`(1,0)`$ on the ordinary face and $`(0,1)`$ on the opposite face.

1. Compute $`y_i`$ testing whether at least $`2m`$ observed data bits remain after deleting bit $i$. At data weight $`2m`$ this is exactly $`1-x_i`$. For all prefixes and suffixes keep unary thresholds using the OR of the previous same threshold with the AND of the new bit and the preceding smaller threshold. Empty and impossible thresholds are constants. Both triangular tables cost at most $`2P(P+1)`$ gates. For each deletion take the OR over $`2m+1`$ splits of the required count of the AND of the prefix and suffix tests. This costs at most $`P(P+1)`$ gates over all deletions.
2. Supply the two wires $`(p\land x_i)\lor(e\land y_i)`$ and $`(p\land y_i)\lor(e\land x_i)`$. These give the **ordinary** data and their complements in either orientation, for $`6P`$ gates.
3. Using one copy of the [signed full-rank circuit](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/local.md#binary-gate-count), test whether the selected ordinary data together with the always enabled $w$ have rank $`2m+1`$. It accepts exactly ordinary positive data on these promises. It takes only $C$ and the fixed data designations as wiring choices. Keep both signs of the result $`R_+,R_-`$. With the complementary input wires of step 2, AND and OR suffice by dual gates, swapping the wires for any negation. Even doubling the cited budget $`D_n=20n^3+4n^2+n`$ for $`n=P+1`$ suffices for both outputs.
4. Output $`(p\land R_+)\lor(e\land R_-)`$ at cost three.

Thus the total physical size, including all sharing across the orientations, is at most

```math
 3P(P+1)+6P+2D_{P+1}+3 .
```

No unary NOTs are used. Constants, wires, depth and fan-out are free. Every gate is monotone on the full cube even when the rails cease to be complementary. Hence the one output accepts the upward closure of these positives and rejects the downward closure of these negatives with zero error. Other answers are arbitrary. Even the data pair structure is unnecessary for the upper bound after the direct-sum count. Any data list of this length in this summand with the stated designated columns and endpoint conditions works.

## Scope and price

On the specific hard choices of $C$ and auxiliary list from [the parent](https://github.com/amcnamara/research-complexity/blob/16bc0b2886a14935ccbb0b41fe3e2ea184af792f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-law-cover/matrix.md#a-common-estimate-for-signed-tests), the face contains every supported word of the selectable-gap laws. An exact separator has advantage one on each, so that counting lower bound gives $`\Omega(P^2/\lg P)`$ gates. The earlier upper bound of the same order used one choice per pair. Its off-support extension here is cubic. The lower estimate is conditional on the parent's hand proof and is not claimed for arbitrary $C$.

For the [fixed host comparison](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/transfer.md#one-family-before-budgets) retain the ordered whole-link four-regular family with earlier-end ownership and the first core vertex alone charged, fixed once at each order before budgets. Use $`P=16v`$, the full closures of Alice and Bob images, arbitrary answers elsewhere and zero final error. Charge each physical binary AND, OR and unary NOT including input complements once. The lower comparison keeps simultaneous induced packing, fixed-alphabet Index lifting to rational polynomial calculus and the connected rational Tseitin degree bound. The [weak-test price](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/transfer.md#weak-test-through-to-zero-final-error) **would** give total size $`O(P^5(\lg P)^6)`$ and at most $`\lceil\lg P\rceil-\lfloor\lg(g+1)\rfloor`$ NOTs at cap eight if $`(\sigma,\eta)=(3,0)`$ held at all large orders for **all** matrices and laws. The fixed face supplies neither the remaining words of this matrix nor the other matrices. There is no new host saving. The first missing implication is a reduction preserving the common data weight or a replacement for the deleted-bit thresholds when that weight varies.

[Checks and provenance](checks.md) distinguish the hand proof, formal statements and finite cases.
