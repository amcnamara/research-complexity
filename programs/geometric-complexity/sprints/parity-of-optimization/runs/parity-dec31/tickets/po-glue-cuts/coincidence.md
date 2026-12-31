# Even preserving nearby extra equalities can prevent deletion

**Failure test for [bit restriction](restriction.md) at `83586d89d18f9048817743f36d41341d4a98fd9b`.** In the original problem the opposite-parity wires may agree away from the prescribed boundary. The designer of a new witness is free to lose those extra agreements. Here is a quantitative reason that freedom matters.

For any supplied contact on $`d\ge6`$ bits of size $s$, and any integer $`L\ge1`$, there is additional work on that contact costing at most $2L+D+30$ gates, where $D=d(d+1)/2$. It makes **every** bit, both sides and **every** relative interior center leave at least $2L+1$ physical **additions**. This lower bound tolerates arbitrary redesign preserving only the two formal height parities and the resulting equalities **locally near** the residual contact boundary. The two wire values, their difference, its sign and its scale may all change. Even the extra equalities need only be retained in one direction of inclusion.

There is also a minimum-specific version for a **different minimum**. Add one explicit coincidence condition (5) below to the required contact and call the new minimum $`J_*(d,L)`$. A minimizer exists at finite integer cost given the supplied graph. **Every** minimizer satisfies the same lower bound on all of its restrictions. For example with $`L\ge d(s+D+30)`$, the fraction lost is at most $1/(2d)$, below $`c d^{-1+\eta}`$ for any fixed $`c,\eta\gt0`$ eventually. Both the raw deletion inference and the inference relying on minimization subject to keeping all coincidences fail. **This does not refute the conjecture for $J(d)$.** For large $L$ the original supplied contact itself is cheaper than any graph meeting the extra test.

## One additional equality

Use two fixed complementary words, the indicators of odd and even positions. Call their larger **listed** score $B(y)$. Take the three fields on pairs $(1,2),(3,4),(5,6)$, write $`z_1,z_2,z_3`$ for their positive parts, and let $W$ be the middle of those three values. Write $K=2^L+1$. The extra condition is

```math
             U(a,y)=V(a,y) \quad\text{whenever}\quad
             K(a-B(y))+2W(y)=0.                                      \qquad (5)
```

No value for either wire is specified. One could require (5) just locally near the original boundary, with a separate positive neighborhood at each boundary point. This suffices to obtain the directional restrictions used below. The listed scores are of two specified words only.

**Cost on a supplied witness.** To keep the original contact and impose (5), take $`R=\max_{i\lt j}(z_i+z_j)`$ and $`T=\max_i z_i`$, so $W=R-T$. Set $P=KB+2T$, $Q=Ka+2R$ by repeated doubling and addition. All formal heights of $P$ are zero, those of $Q$ are $K$. For the supplied $U,V$ and these $P,Q$ form

```math
  A=\max(2U,2V),\quad H=U+V,\qquad
  C=\max(2P,2Q),\quad N=P+Q.
```

The distinguished wires are $A+C$ and $`\max(A+N,C+H)`$. Their difference is $`\min(|U-V|,|P-Q|)`$, hence they agree on both sets. Each of $A,C$ has only even heights, each of $H,N$ only odd. In particular the doublings were taken **before** the maxima on the separate parity classes. Doubling a maximum of opposite parities would admit a mixed formal term through independent choices on repeated slots. The two displayed scores use at most $D-2$ additions and one maximum together. The positive parts, pair sums and two maxima over triples use ten gates. Forming $P,Q$ uses $2L+6$ additions. Forming $A,H,C,N$ and the distinguished pair costs twelve gates. This proves the advertised bound with all additions charged and reuse retained. This adverse operation only imposes extra zeros on a supplied pair and needs no access to the target value.

## The extra patch survives every center

Take any center in [equation (2)](restriction.md#the-entire-set-of-centers). Exactly one listed word has the retained bit, so $B=a$ there with a strict choice. At most one of the three disjoint pair fields is incident to that bit. Thus $W=0$. In retained directions the derivative of $B$ is the listed score $`p(b)\cdot y'`$ for the surviving word with the fixed position omitted. The word $b$ has at least two selected free positions. Each retained listed pair still joins different classes, so its product coordinate in $p(b)$ is zero.

At least two listed pair fields remain free. Pick one of them, $q$. There is an open region in the free prices on which the derivative of $W$ is exactly $`y'_q\gt0`$.

* If the discarded listed field is strictly positive at the center, the derivative is the larger remaining positive part. Use a negative price on the other free listed field.
* If the discarded field is nonpositive it contributes zero in retained directions. Take the other free listed price equal to one and $`0\lt y'_q\lt1`$.
* If none was discarded, take the other two prices one and minus one.

In all cases the prescribed comparisons persist on open sets. Choose free singles $+4$ on selected positions of $b$ and $-4$ elsewhere, with the other pair prices zero. The total absolute pair price is less than four, so $b$ wins strictly, even for $`y'_q`$ tending to zero. In particular the extra patch

```math
                 K(a'-p(b)\cdot y')+2y'_q=0                           \qquad (6)
```

approaches a point of the required residual boundary as $`y'_q`$ decreases to zero. Every point of this relatively open patch is a direction satisfying (5) along a sufficiently short original ray from the center. Subtracting the equal center values proves residual equality there. Even cleanup retaining extra agreements only in a neighborhood of **each** required residual contact retains a nonempty relatively open part of (6). This uses the neighborhood at the limiting point itself. Retaining just the equality on the prescribed boundary imposes no such requirement.

## One price forces both large coordinates

Consider any admissible graph with equal outputs on this open part and opposite formal height parities. Choose a generic point of (6) and one shared winning arm at every maximum. Exclude all cross-output formal equalities whose hyperplanes do not contain this patch. Then the two selected slopes have difference parallel to its normal with nonzero odd height difference. Order them so the height difference is $`k\gt0`$. At the coordinate $q$ the difference $m$ obeys $Km=2k$, because $`p(b)_q=0`$. Odd $K$ makes $m$ even, hence $`k\ge K`$. The difference at any selected free single is $-k$.

Restrict the two selected slope vectors to height and this single. They are of the form $`(u+k,v),(u,v+k)`$ with $`u,v\ge0`$, so their determinant is

```math
                  k^2+k(u+v)\ \ge\ K^2\ \gt\ 2^{2L}.                    \qquad (7)
```

At this **one price** keep the coefficient pairs of all wires in the same trace. Initially all two-row minors have magnitude at most one. A selected maximum introduces no new row. A sum introduces one row whose minor with any earlier row is the sum of two earlier minors. Thus $`A_0`$ physical additions permit at most $`2^{A_0}`$, even with repeated inputs. Equations (6) and (7) force $`A_0\ge2L+1`$. No comparisons at different prices were charged. This is the classical determinant method of [Morgenstern, 1973](https://doi.org/10.1145/321752.321761), see also [Theorem 3.1 in this linear circuit survey](https://igorssergeev.github.io/papers/linear.pdf#page=29). The extra step is obtaining two simultaneous large, oppositely placed coefficients just from local coincidence and formal parity.

## Quantifiers and verification

The augmented minimum is at most $`s+2L+D+30`$ by the supplied transformation. The universal residual lower bound just proved applies to **every** graph satisfying (5), including any such minimum. Hence any of these minima, or the displayed enlargement itself, loses at most $s+D+29$ gates of total cost. The original restriction rules preserve all residual coincidences. So does cancellation of a common summand or a common nonzero rescaling of the difference whenever the re-expressed pair is admissible. In contrast the original $J(d-1)$ only asks for equality on the prescribed boundary and formal parity. Its minimizers need not realize (6), even locally. Allowing $L$ to depend on $s$ makes no assumption on the growth of $s$.

[Exact checks](coincidence.py) cover 48,114 chart centers on six to eight bits, 288,684 scaled witnesses on the tilted planes, 6,561 scalar gap identities, four formal height tests including a mixed doubling failure and 1,920 simultaneous minors. [Lean](Coincidence.lean) checks integer gap identities, parity combination, the ordered median identity, the induction over all simultaneous coefficient pairs with one new row per sum, primitivity, determinant growth from the opposing coefficients and the final exponent inequality. The identities on real inputs also follow immediately by order cases. Geometry, the trace reduction, residual neighborhoods and accounting of the additional gates are hand proofs. The determinant bound is prior art. Priority on the combined test and independent correctness remain open.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue-cuts
python3 -B "$d/coincidence.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Coincidence.lean")
node graph/github_math.cjs "$d/coincidence.md"
```
