# How much rank must already appear in the values on the walls?

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** With polynomially many physical maxima, the values alone on the high boundary have rank at least $`(\tfrac12-o(1))k^2\log_2 k`$ modulo raw prices. With rank $`O(k^2)`$ there must be exponentially many maxima. Height readings are unnecessary for this tradeoff. The previous lower bound on total size has the same leading order. This gives a new necessary condition for efficient coverage and leaves superpolynomial growth of $`L(k)`$ open.

Use the [exact output-free model](../../../SPRINT.md). Inputs are the height price $a$, base prices $y$ on the singles and distinct pairs and zero. Count each physical binary addition and maximum once, including discarded wires, allowing unbounded sharing and depth. Write $`p(x)`$ for the singleton and pair indicators of a binary word, $`H_x=(1,-p(x))`$ and $`h_x(w)=H_x\cdot w`$ for $`w=(a,y)`$. On the high cone all gaps are nonnegative. On a simple wall exactly one vanishes. Require a nonpoint maximum face on every generic part of every simple wall, with all real prices and the brief's within-wire exceptions.

Let $g$ count physical maxima and let $r$ be the rational dimension of the span of all wire values on the boundary of the high cone modulo the raw linear forms. Values on any dense sample of each entire open simple wall suffice. Indeed, all functions are continuous and one may approach any multiple tie through one of its simple walls. Subtract a small Hamming distance penalty against the other words from their scores, adjusting height for the constant. We have $`r\le g`$ since additions contribute no rank.

For any sequence of covers, with all logs below to base two, put

```math
 p=\log\frac{k}{1+\log(2g)} .
 \qquad p\to\infty\quad\Longrightarrow\quad
 r\ge(\tfrac12-o(1))k^2 p .                                      \qquad(1)
```

For example $`r\le (\tfrac12-\epsilon)k^2\log k`$ for fixed $`0\lt\epsilon\lt1/2`$ forces $`g\ge 2^{k^{2\epsilon-o(1)}}`$. If $`r=O(k^2)`$, unbounded $p$ would give a contradictory subsequence, so $`g=2^{\Omega(k)}`$. Dependence on $g$ matters. One terminal $`\max(a,p(x)^\top y)`$ per word gives a cover with $`g=2^k`$ and $`r=0`$. Its additions are linear and every terminal equals $a$ on the boundary. Thus one cannot simply drop the readings in the [absolute comparison minimum bound](wall-rank.md).

## Three prices with identical choices on a basis

In physical order select a maximum whenever its boundary value is independent of the raw prices and earlier selected values. This gives $r$ basis comparisons. Fix an expression for every other wire in raw prices and preceding basis values, valid on the boundary. Retain the ternary record of left strict, tie or right strict at just the basis comparisons.

**Slot bound.** Take boundary prices $`w,w',w''`$ with the same record. Among words $x$ tight at $w$, the pairs

```math
                    (h_x(w'),h_x(w''))
```

give at most $`2(g-r)`$ distinct nonzero rays.

Fix such a word with nonzero pair. Approach $w$ along its simple wall while keeping all comparisons strict at $w$ strict with the same sign. Take a generic open patch there with all linear choices fixed on the patch. This is possible by deleting the finitely many proper cuts of the wall by equalities of formal slopes. At a first nonpoint maximum the two inputs have point faces since earlier faces are points, and their attained slopes differ by a nonzero multiple of $`H_x`$. Both choices are available on the patch.

Choose one attaining input per physical maximum throughout this patch and propagate linear slopes. At least one of the two choices just described gives a mismatch between some slope's evaluations at $`w',w''`$ and that wire's actual values there, since the two slopes differ on at least one test price. Take the earliest mismatch for such a choice. It cannot be raw or an addition. Its chosen input attains at $w$ by strict persistence. At a basis comparison this input would therefore attain at both test prices by the common ternary record, contradicting first mismatch.

So this is a maximum outside the basis. Subtract from its chosen slope the same linear combination of raw and earlier basis slopes as in its fixed value expression. The result vanishes on an open wall patch and hence equals $`\lambda H_x`$. At the two test prices the earlier slopes evaluate correctly. Thus the two actual slacks of this one physical input slot, maximum minus that input, equal $`-\lambda(h_x(w'),h_x(w''))`$. They are nonnegative and at least one is positive. Each such slot accounts for only one ray. This proves the bound even if the original contact is always supplied by the same last maximum.

## Many independent orders with a full cube remaining

At a current size $K$ use $b$ blocks of $`\ell\ge2`$ payload bits, $`n=b\ell`$ in all. Take $`m\ge1`$ selector bits $`z_i`$ with sum $z$, and a number $`u_j`$ in each block encoded in $`d=\lceil\log(\ell+1)\rceil`$ extra bits. Thus $`K=n+m+bd`$. Choose a permutation of ranks $`\pi_{ij}`$ independently in each row and block. For payload bits $`x_{jh}`$ of block weight $`s_j`$, use height price zero and base score

```math
 \sum_{j=1}^b A_j\left(2u_js_j-u_j^2-2\ell(1-z)u_j
   -\sum_{i,h}(2\pi_{ij}(h)-1)z_i x_{jh}
   -8\ell^2\binom z2\right).
```

The fixed weights $`A_j`$ will be positive. These are legal quadratic prices. For $`z=0`$ every payload is tight with all counters zero, and these are the only ties in this branch. For $`z=1`$ at row $i$, ties require exactly a prefix in each block with $`u_j=s_j`$, since the least sum of $s$ distinct positive odd numbers is $`s^2`$. For $`z\ge2`$ each parenthesis divided by $`\ell^2`$ is at most $`1+4(z-1)-4z(z-1)\lt0`$, using $`u_j\le2\ell`$. All centers are on the high boundary. With $`Q=\ell!`$ there are $`Q^{mb}`$ centers, in linear dimension at most $`D=1+mb(\ell-1)`$ by the fixed row sums.

Consider three centers with a common record and fix a selector row. Let $t$ count blocks where the three permutations are pairwise distinct. In each such block use prefixes of the first order. The two gaps in the other orders before weighting are twice the cumulative sums of the two rank differences from the first, taken in first-order sequence. The two difference vectors are independent since three distinct permutations lie on one sphere and cannot be collinear. Cumulative summation is invertible, so two prefix lengths give linearly independent pairs of gaps.

Choose one of these two lengths per such block and empty prefixes elsewhere. For any two different choices the determinant of the total pairs as a polynomial in the weights has nonzero coefficient of $`A_j^2`$ at any differing block $j$. Fix positive weights once avoiding the zeros of all these finitely many nonzero polynomials over all triples, rows and choices. For $`t\ge1`$ this gives $`2^t`$ distinct nonzero rays from words tight at the first center. Hence $`t\le J=\lfloor\log(2g)\rfloor`$, using even the initial graph's $g$ throughout successive reductions.

## Counting records and losing rank

For each row in a fixed record the set of possible strings of $b$ permutations has size at most $`3^b Q^{3J}`$. Indeed in any three strings at most $J$ positions have three distinct symbols. Induct on $b$, starting with the empty string. Count the first two possible last symbols per prefix by twice the shorter bound. Every excess symbol for a given prefix can be charged to a distinct triple of its possible last symbols. For each fixed triple the prefixes allowing all three have budget $`J-1`$ because one can append three distinct symbols to any three of them. For $`J=0`$ no triple is possible even on a single prefix. Otherwise the sum is bounded by

```math
 2\cdot 3^{b-1}Q^{3J}+Q^3\cdot 3^{b-1}Q^{3(J-1)}=3^b Q^{3J}.
```

Take the product of the row bounds. Let $T$ be the largest number of strict **basis** comparisons at a center. For a binary completion of the basis signs, substitute chosen inputs for basis comparisons and the fixed value expressions for all other wires. This gives linear forms for the basis gaps. They are correct on every compatible center by induction on physical order. The support of the nonzero gaps determines the ternary record given the completion.

On a space of dimension at most $D$, the number of different supports of size at most $T$ for linear forms is at most $`\binom{D+T}D`$. Split at a form nonzero on some representative. On its zero branch the dimension drops, on its nonzero branch the remaining support budget drops. Discard common zeros and use Pascal induction, as in [the strict count](strict.md). Each center admits at least a fraction $`2^{-T}`$ of the completions. Counting incidences gives

```math
                   Q^{mb}\le 2^T\binom{D+T}D (3^b Q^{3J})^m .          \qquad(2)
```

At a maximizing center $w$, expose every face, bypass every strict maximum and project to height and payload. The smaller graph still covers. Indeed for a smaller simple wall price $v$ use $`w+\tau\widehat v`$ with a sufficiently small positive multiplier of the zero lift. All labels slack at $w$ stay slack. The zero-selector branch ensures a tight extension, and every tight label now projects to the designated payload. Approach through generic simple full walls as above. Some wire has positive exposed height width in the limit by finiteness, since a generic nonpoint direction is parallel to a wall normal with height one. For sufficiently small $`\tau`$ the faces are successive exposures by finiteness. Projection preserves height and commutes with the second exposure. Positive width passes through a bypass to its child and through a sum to at least one child. At generic smaller prices a remaining physical maximum therefore supplies the required face.

Moreover the new boundary rank is at most $`r-T`$. For **every** smaller boundary price $v$ the same perturbation remains on the full boundary for all sufficiently small positive $`\tau`$, also at multiple ties. Right differentiation at zero thus carries all fixed value relations to the projected exposed supports, since each support is a finite maximum of linear forms. The $T$ strict basis maxima become copies of earlier inputs. Eliminate them in order in these relations, leaving only raw prices and the other basis values. This rank drop uses one physical graph over the entire smaller boundary.

## Summing the drops

Assume $`p\to\infty`$ in (1). Keep $`b=\lceil(1+\log(2g))p\rceil`$ fixed, using the initial count $g$. While $`K\ge k/p`$ choose

```math
 \ell=\left\lfloor\frac{K-\lceil K/\sqrt p\rceil}{b}\right\rfloor,\qquad
 n=b\ell,\qquad m=K-n-b\lceil\log(\ell+1)\rceil .
```

Uniformly, $`K/b`$ is between constant multiples of $`2^p/p^2`$ and $`2^p/p`$, so $`\log\ell=p-O(\log p)`$ and $`b\log(\ell+1)=o(K/\sqrt p)`$. Thus $`m\sim K/\sqrt p`$, $`n\sim K`$ and $`J/b\le 1/p`$. If $`T\le mnp`$, the log binomial in (2) is $`O(mn\log p)`$ by $`\binom{D+T}D\le(e(1+T/D))^D`$ and $`D\asymp mn`$. Using $`\log Q=\ell\log\ell-O(\ell)`$, (2) gives $`T\ge(1-o(1))mnp`$, also immediate for larger $T$. Replace $K$ by $n$ and repeat. Since $`mn\sim(K^2-n^2)/2`$ uniformly, summing the rank drops to below $`k/p`$ gives (1).

## Scope and checks

I compared [strict profiles](strict.md), [the two-reading table](wall-rank.md), CHARGE's [transfer](../tickets/ac-charge-rank/transfer.md) and [direct survival example](../tickets/ac-charge-rank/survival.md) as published at `77321847de41a4b2a96fd5cc1e654afc371f879c`. The new steps are the common-record slot bound, block orders with bounded triple multiplicity and the charge to boundary values. There is no dependence on a particular pruning example, output decomposition, external compiler or sensitivity theorem. Independent review and priority remain open.

The price argument needs exact generic coverage at arbitrarily small positive margins. Accurate support approximation with missed walls does not suffice. An exact subtraction identity gives no extra payment here. Multiple witnesses, shared ancestors and arbitrarily many irrelevant breaks are allowed. The rank estimate is additive under these restrictions. No saving relative to a fixed fraction of the comparison minimum follows, and there is no class conclusion.

[Lean](ValueRank.lean) checks the local mismatch and slack implications, ray collision, sphere and determinant calculations and the numerical row induction step. The existing [sparse calculation](SparseSigns.lean) was replayed too. The six new and two prior Lean 4.19 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Integer checks](value_rank.py) cover 12,264 permutation triples, 240 nonzero terminal slot cases and 8,000 three-block rows. The passage to physical traces, counting application, geometric reduction and asymptotics are written arguments.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/value_rank.py"
for F in ValueRank SparseSigns
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/$F.lean") || exit 1
done
```
