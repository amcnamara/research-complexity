# One unrestricted Boolean reading in addition to affine readings

**Candidate theorem.** On the switched count chain, one shared Boolean function of all original bits does not reduce the asymptotic joint affine rank needed for linear signed mass under substitution. With $S$ first-link switches the minimum order is $`\Theta(S)`$. The lower bound allows arbitrary terms fixing one failed clause, including even count discrepancies in any link. It holds for an unrestricted choice of the Boolean function, with no complexity bound on its definition.

## Quantifiers and cost

Use the [generator](https://github.com/amcnamara/research-complexity/tree/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost) and [substitution model](../bit-linear-mass/packing.md#exact-identity-and-costs) at `b5c291e25952b0b1fbb9fbcf2fc13aa85a057138`. Write

```math
m=\lceil\log_2(8n)\rceil,\quad M=2^m,\quad R=512(2m-1),\quad S=RM/2.
```

There are $n$ main links and a terminal link. Each routes a word of length $M$ through $R$ rows of two-input, two-output switches requiring equality of integer counts. A main link starts with $n$ ones and the previous $2n$ activities, with $`n+1`$ extra ones replacing the previous activities in the first link. Its target repeats each new activity twice. The last link takes the last activities to $n$ ones. Pad by zeros. For each raw wire or activity site the XOR of a private pair of original bits gives its value. The clauses forbid every lifted preimage of each failed switch or comparison.

Let $X$ be all original bit positions. A proof specifies one function $`z:\mathbb F_2^X\to\{0,1\}`$ and one list of terms. The ordinary cube $`C_i`$ fixes an entire forbidden pattern of a single original clause, refined by any ordinary literals in either polarity. The product $`H_i`$ fixes any affine helper literals on consistent evaluation. Let $U$ be the span of all their linear parts over $`\mathbb F_2`$, of dimension $r$. The ordinary input literals are uncharged in this rank. Each term may additionally fix the same $z$ to zero or one, or omit it. Discard contradictions. Let $`I_a`$ consist of the indices permitting value $a$. Put

```math
A=\sum_i |c_i|,\qquad F_a(x)=\sum_{i\in I_a}c_i C_i(x)H_i(x).
```

The coefficients are real. A term permitting both settings is paid once in $A$. Require $`F_{z(x)}(x)=1`$ on every input. Helpers are fixed before evaluation, with no adaptivity, error or randomness. There are no charged gate rows in this question. If using gates, count the definition, input incidences, depth and literal uses separately. Only one unrestricted output may be read. No extra intermediate nonlinear readings are allowed.

Since either value of $z$ may be selected, the exact pointwise criterion for the existence of some such $z$ is

```math
F_0+F_1-F_0F_1=1. \qquad (7)
```

Indeed the product of the two residuals is zero. Conversely choose a setting whose sum is one, resolving ties arbitrarily. We never use independence of the setting from $x$. Expanding (7) as a new list of cubes would give only $`2A+A^2`$ as a mass bound. We evaluate the two factors together.

## Finite claim and the earlier signed law

For an integer $`t\ge64`$ let $N$ be the least power of two at least $`2^{24}t`$, and require $`4096N\le n`$. Put

```math
D=\lfloor N/(64\cdot4097)\rfloor,\quad q=\lfloor D/8\rfloor,\quad
\eta=2^{-90D},\quad h=\log_2 N+14,\quad
W=\lfloor m/h\rfloor M/(16384N).
```

In particular $`q\ge7t`$. We prove

```math
r\le W/4096\quad\Longrightarrow\quad
A\ge\frac{W}{1536t}\,2^{t/16}. \qquad (8)
```

We use the following inputs from `bit-even-violations` at `b769f6445c7f50a804bccb5646451211723359c2`, also used in [the preceding packing argument](../bit-linear-mass/packing.md#disjoint-tests).

* [Folding, (10)](../bit-even-violations/fold.md) gives $W$ disjoint windows per link in the first $`N+1`$ physical links. Group one from each link, using each once, into $W$ disjoint sets $`P_j`$. Here each set includes **both lifted coordinates** of every constituent site. For each choice separately a smaller logical chain can be substituted. Exterior raw sites become logical activities or constants, allowing complements. Each window can also use wires of just its corresponding logical link. On legal logical switch routings any physical failure must be at the first switch row following a selected window. Its complete fixed pattern forces some logical comparison mismatch, since inverting the fixed permutation on its outputs recovers intended inputs and at least one differs from an actual window output. A count change of two gives two choices. Use the first. In particular the failed pattern fixes bits in $`P_j`$.
* [The signed logical law, (7)](../bit-even-violations/activities.md) gives absolute expectation at most four on a product of at most $q$ wire signs or literals per logical link, counting tested activity literals on their incoming links. The bound is $`4\eta`$ when a comparison mismatch is fixed. Both bounds allow any additional activity parity over all layers. Substitute the raw values and independently lift each physical pair uniformly conditional on its value, including repeats and constants. Denote this normalized signed functional by $`\rho_j`$.

In the Walsh basis $`\chi_w(x)=(-1)^{w\cdot x}`$, singletons on any physical pair have moment zero. Otherwise a mask touching at most $q$ sites in each of the selected windows has moment bounded by four. This follows by collapsing exterior signs to activity parity. Most importantly,

```math
C_i\text{ fixes no bits in }P_j\quad\Longrightarrow\quad
\rho_j(C_i f)=0\quad\text{for every function } f. \qquad (9)
```

This is pointwise impossibility on the support. We will subtract these zeros before using any bounds on moments.

## One choice for the entire list

Write $`D_i\subseteq X`$ for the fixed ordinary bits of $`C_i`$ and $`b_i`$ for its number of touched sites. Thus $`|D_i|\le2b_i`$. For each coordinate $`\ell`$ let

```math
\mu_\ell=\sum_{i:\ell\in D_i}|c_i|2^{-b_i/8},\qquad
H=\{\ell:\mu_\ell\le128A/W\}.
```

Since $`2b\,2^{-b/8}\le16`$ for all $`b\ge0`$, the sum of incidences is at most $`16A`$. In particular at most $`W/8`$ bits are inactive. Use [the correlation lemma](correlation.md) on $X,U,H,t$ to choose one field strength $`\beta`$ and the reliable coordinates. At most $`1024tr`$ active coordinates are unreliable. Under the rank hypothesis in (8), the total number of unreliable or inactive coordinates is at most $`W/8+tW/4`$.

Call $`P_j`$ good if it contains at most $`q-t`$ such coordinates. As the sets are disjoint and $`q-t\ge6t`$, at least half are good. Let $`R_j`$ be the reliable coordinates in a good $`P_j`$. Use the clipped product $`G_{R_j}`$ and influence sum $`\lambda_{R_j}`$ of the lemma. On the **original** Walsh basis define the functional

```math
\nu_j(\chi_w)=B_j(w)G_{R_j}(w)\rho_j(\chi_w),\qquad
B_j(w)={\bf1}\{w\text{ touches at most }q\text{ sites in each selected window}\}.
```

Extend linearly. This gives $`\nu_j(1)=1`$ by (4). For each term assign a nonnegative cost

```math
p_{ji}=2^{-b_i/8}
\left({\bf1}\{D_i\cap P_j\ne\varnothing\}+\lambda_{R_j}(D_i)\right).
```

Write $`B'_j=\sum_i |c_i|p_{ji}`$. The sum of its first contributions over good choices is at most $`16A`$ by disjointness. For the other contributions, interchange sums and use the active incidence cap, nonnegativity and (3) to obtain

```math
\sum_{j\ {\rm good}} B'_j
\le16A+\frac{128A}{W}\,1024tr
\le48tA. \qquad (10)
```

In particular some good choice has $`B'_j\le96t A/W`$. All subsequent calculations use these same functionals, independent of which terms are paired.

## Why one factor cannot amplify the other for free

Let $`T_i=C_iH_i`$. We show, for any good $`P_j`$ and any two indices including equal ones,

```math
|\nu_j(T_i)|\le64\,2^{-t/8}p_{ji},\qquad
|\nu_j(T_iT_k)|\le64\,2^{-t/8}p_{ji}p_{jk}. \qquad (11)
```

Each affine conjunction expands into Walsh characters in $U$ with total absolute coefficient at most one by multiplying literal half-sums. Thus we may replace all helper factors in either test together by a **single** $`\chi_u`$ with $`u\in U`$. Let $`d=b_i+b_k`$ for a product and $`d=b_i`$ for one term. Call a factor exterior if its ordinary cube fixes no bit in $`P_j`$.

**When $`d\le t`$.** Each frequency is $`u+e`$ with $e$ supported on at most $2t$ ordinary bits. By (4) the clipped product is constant, zero unless $u$ vanishes on $`R_j`$. In that remaining case $u$ touches at most $`q-t`$ sites in all selected windows together and $`B_j`$ is identically one on the translated support. Evaluate directly under $`\rho_j`$. An exterior factor makes this zero by (9). Otherwise the lifted average preserves a complete failed pattern. Fixing both bits at a site gives a raw literal times a signed half, fixing one gives a constant or sign times a signed half, and untouched sites give zero, one or a raw sign. Contradictions vanish. The ordinary sites add at most $t$ observations per logical link including any target activity literals. Exterior activity signs are unrestricted. The fixed failure therefore gives the bound $`4\eta`$. All factors now touch $`P_j`$, so their costs multiply to at least $`2^{-d/8}`$. This implies (11).

**When $`d\gt t`$.** Expand the ordinary cubes separately. For a product the uncollected sum has frequencies $`w=u+e+f`$ with $e$ on $`D_i`$ and $f$ on $`D_k`$. The absolute weights are uniform on the two independent mask choices and sum to one. At each touched site the condition of two equal frequency bits imposes one independent equation. It uses at least one free mask bit, even for a partial pair or overlapping refinements. The fraction on full pairs is at most $`2^{-d/2}`$ since the union touches at least $`d/2`$ sites. For one factor omit $f$ and the same upper bound holds.

Write $`G=G_{R_j}`$, $`L=\exp(8\beta d)`$. Modify the multiplier $G(w)$ inside the uncollected sum as follows.

* If both factors are exterior, use $`G(u+e+f)-G(u+e)-G(u+f)+G(u)`$. The bound on its absolute value is $`16L^2\lambda_{R_j}(D_i)\lambda_{R_j}(D_k)`$ by (6).
* If only the first is exterior, use $`G(u+e+f)-G(u+f)`$, bounded by $`L\lambda_{R_j}(D_i)`$ by (5). Use the corresponding difference if only the second is exterior. For a single exterior factor subtract $`G(u)`$.
* With no exterior factor keep the multiplier, bounded by one.

Every subtraction is exact. For example, $`B_j(w)`$ is independent of $e$ when the first factor is exterior. For fixed $f$ the subtracted multiplier omitting $e$ can be taken outside the sum over $e$, leaving $`\rho_j(C_i\chi_{u+f})=0`$ by (9). The other subtractions work in the same way. In particular $`B_j(w)`$ stays in place throughout, so we only need the moment bound four on retained frequencies. No moment at an excessively large mask is estimated by four.

In every case multiply the costs without their $`2^{-b_i/8}`$ factors, allowing a common coefficient $`16L^2`$. Including the full-pair fraction and the moment bound costs at most

```math
64\exp(16\beta d)2^{-d/2}
\le64\,2^{-d/4}
\le64\,2^{-t/8}2^{-d/8}.
```

Here $`\beta\le1/128`$ suffices. Restoring the individual factors proves (11). No hypothesis about the signs of $`F_0,F_1`$ or their behavior on unselected settings was used.

## Conclusion

Apply the normalized functional for the good choice in (10) to (7). Both index sets are subsets of the paid list. Equations (10) and (11) give

```math
1\le64\,2^{-t/8}\big(2B'_j+(B'_j)^2\big),\qquad
B'_j\le96tA/W.
```

Hence $`B'_j\ge2^{t/16}/8-1\ge2^{t/16}/16`$ for $`t\ge64`$, proving (8).

For fixed $C$ and $`A\le CS`$, choose $t$ sufficiently large depending only on $C$. Since $`N\lt2^{25}t`$, $`h\le39+\log_2 t`$ and $`\lfloor m/h\rfloor\ge m/(2h)`$, we have

```math
W\ge\frac{S}{2^{49}t(39+\log_2 t)}.
```

The right side of (8) then exceeds $CS$ for all sufficiently large $n$. Thus $`r\gt W/4096=\Omega_C(S)`$.

More generally for $`1\le d=o(n)`$ and $`A\le S2^{Cd}`$, use $`t=\lceil C'd\rceil`$ with $`C'`$ sufficiently large depending on $C$. The condition $`4096N\le n`$ holds eventually. The factor $`2^{t/16-Cd}`$ dominates the fixed multiple of $`t^2(39+\log_2 t)`$ uniformly by increasing $`C'`$. This gives minimum order

```math
r=\Theta\!\left(\frac{S}{d\log_2(d+2)}\right)
\qquad\text{at mass } S\,2^{O(d)}. \qquad (12)
```

For the upper bound use [the binary batch proof](../bit-affine-budget/batches.md) at `445f5772c4eb338687d2c400dfc0ed4645c09be7` with [the full range of batch sizes](../bit-affine-budget/result.md#how-the-rank-changes-with-the-mass-budget). Use $`k=\max(1,\lfloor\log_2 d\rfloor)`$ consecutive directions and $`2^k`$ positions, with $`\Theta(m/k)`$ slabs. The signed units cost $`O(S)2^{O(d)}`$, each with $`O(d)`$ literals and at most one affine reading. Substitution uses $`O(S/k)`$ binary XOR definitions and input incidences, depth $`O(\log n)`$, and the claimed joint rank. It uses no unrestricted helper, so its additional Boolean circuit cost and additional occurrences are zero. The upper exponent is absolute and lower constants may depend on the fixed exponent. The case $`d=1`$ attains linear rank with linear total mass.
