# Nearly cubic cost of the numerical corner table

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author proof awaiting review.** At active radius $1/m$ and $p=m$, the matrix on atoms with **neither** bank all ones has nonnegative rank

```math
             \Omega(m^3/\ln^2 m)=\omega(pm^{3/2}).
```

This already follows using only the entries at winners and single changes, with a fixed zero in both banks. It holds for a single factorization with arbitrary nonnegative real factors. The minimum active inequality count over all admitted bodies and all their real lifts is asymptotic to this matrix's nonnegative rank, with additive difference $`O(m^2)`$. Thus there is no upper bound $`O(m^{3-\epsilon})`$ for any fixed $`\epsilon\gt0`$. A logarithmic saving over cubic cost is still possible.

The main step is to charge the squared length of each factor's sign averages. On one changed line, rounding inner products against the free bits must retain enough information to distinguish far-apart words. This forces a large sum of squared lengths on that line. The sign matrix is common across lines and labels. A single factor has limited total squared length, and its support on winners limits how many labels can use the same line.

## 1. Statement and weights

Use the [mixed experiment](../../../../SPRINT.md#the-common-experiment) and the [numerical matrix](../mf-endpoint/isolation.md#3-removing-the-equality-columns-changes-width-by-at-most-quadratic-order-at-balance) at `b6f72de65714d470a8463deea3defb123b607ad8`. Take $`m\ge2`$, $`p\ge1`$. A row is a test $T$ and a sign matrix $`H\in\{-1,1\}^{m\times m}`$. The test prescribes a bank and a word $`q_j`$ independently at every label. On a column with label $j$, write $x$ for the word in the prescribed bank and $y$ for the opposite word, in this order only for evaluation. Put $`H^j=H`$ when prescribing the left bank and $`H^j=H^\top`$ otherwise. The entry is

```math
 S^\circ_{T,H}(j,x,y)=m\,d(x,q_j)+(x-q_j)^\top H^j y\space
                      =\sum_{i=1}^{B} f_i(T,H)g_i^j(x,y).                  \qquad (1)
```

Here $d$ is Hamming distance, both words differ from $`\mathbf1`$, and $`g_i^j`$ evaluates one fixed column function $`g_i`$ in physical bank order, swapping the arguments back when necessary. It cannot depend on the test in any other way. Suppose all factors are nonnegative. We prove

```math
                    p(m-1)^2\le 192000 B\,\ln(64Bm)\log_2 m .              \qquad (2)
```

In fact only the following subfamily of (1) is required. Put $n=m-1$. Draw each prescribed side by an independent fair coin, and each $`q_j`$ independently uniformly from the words starting with zero. Take all $y=(0,z)$ with $`z\in\{0,1\}^n`$. In addition to the winner $`x=q_j`$, use each $`x=q_j^a`$ obtained by flipping bit $`a\in\{2,\ldots,m\}`$. All of these columns survive. At a change the entry is $`m+\sigma(H^j y)_a`$ with $`\sigma=1-2q_{ja}`$. The random choices in the proof only average required identities. There is no error or randomness in the representation.

Fix $T$. Average over a uniform independent sign in each entry of $H$. For each $i$ put $`\mu_i=\mathbb E_H f_i(T,H)`$. Ignore zero means, for which the entire row function at this test vanishes. Write

```math
  V_i=\frac{\mathbb E_H[f_i(T,H)H]}{\mu_i},\qquad\space
  R_i=\max_H\frac{f_i(T,H)}{\mu_i}.
```

Every entry of $`V_i`$ lies in $[-1,1]$. Tilting the sign law by $`f_i/\mu_i`$ gives mean $`V_i`$. By Jensen in this law and the product of the ordinary sign moment generating functions,

```math
 \exp(\|V_i\|_F^2)\space
 \le\mathbb E_H\left[\frac{f_i}{\mu_i}\exp\langle V_i,H\rangle\right]\space
 \le R_i\exp(\|V_i\|_F^2/2),\qquad\space
 \|V_i\|_F^2\le2\ln R_i .                                                  \qquad (3)
```

Here $`\cosh u\le\exp(u^2/2)`$ follows termwise from $`(2k)!\ge2^k k!`$. This argument includes row factors with arbitrary higher sign moments.

Fix $j,a$. Write $`v_i`$ for row $a$ of $`V_i`$ or $`V_i^\top`$ according to the chosen side, dropping the first entry. With $`w_i(z)=\mu_i g_i^j(q_j^a,(0,z))`$, averaging the entry and then multiplying by each sign on the indicated line and averaging gives

```math
              \sum_i w_i(z)=m,\qquad \sum_i w_i(z)v_i=\sigma z .          \qquad (4)
```

Indeed distinct signs have zero product mean. At a sign matrix maximizing $`f_i`$ the single summand is bounded by the entire entry, at most $2m$. Hence $`R_iw_i(z)\le2m`$. Call $i$ small enough to keep if $`R_i\le64 Bm`$. For **every** word the combined weight of all discarded indices is at most $1/32$.

## 2. Information on a line

Call $i$ eligible at $(j,a)$ if $`g_i^j(q_j^a,(0,z))\gt0`$ for at least one $z$. Make a record of the following integers for **all** eligible kept indices of positive mean, with the list fixed before choosing $z$.

```math
            W_i(z)=\left\lfloor 16\langle v_i,2z-\mathbf1\rangle\space
                     +\tfrac12\right\rfloor .
```

If $z,z'$ have the same record, $`|\langle v_i,z-z'\rangle|\le1/32`$ on the list. Elsewhere a bound $n$ suffices, and ineligible indices have zero weight on both words. Subtract (4) for these two words, take the inner product with $`\sigma(z-z')`$ and use the mass bounds. This gives

```math
      d(z,z')=\|z-z'\|_2^2\le 2m/32+2n/32\le n/4 .                        \qquad (5)
```

Under uniform $z$ every record therefore has probability at most $`\exp(-n/8)`$. Indeed take one word in its fiber as center. The ball of radius $n/4$ requires a sum of $n$ fair signs to be at least $n/2$. Apply the exponential moment bound with parameter $1/2$. Thus the joint entropy in nats is at least $n/8$.

Here is a self-contained upper estimate for the individual entropies. For $`X=\langle v,2z-\mathbf1\rangle`$, $`s=\|v\|_2^2`$ and $`W=\lfloor hX+1/2\rfloor`$, $`h\gt0`$, we have $`|W|\le 2h|X|`$, $`\mathbb E X^2=s`$, and $`\mathbb E X^4=3s^2-2\sum_b v_b^4\le3s^2`$ by expansion. Put $`u=\Pr(W\ne0)`$. Then $`u\le\mathbb E W^4\le3(2h)^4 s^2`$. The entropy of the nonzero flag is at most $`2\sqrt u`$, using $`-u\ln u\le\sqrt u`$ and $`-(1-u)\ln(1-u)\le u`$. Conditional on nonzero, compare the law to the probability mass $`2^{-|k|-1}`$ on nonzero integers. By nonnegativity of relative entropy, with the conditional cost zero when $u=0$,

```math
 \begin{aligned}
 \mathcal H(W)&\le 2\sqrt u+(\ln 2)\mathbb E[|W|+\mathbf1_{W\ne0}]\\[0pt]
 &\le 2\sqrt u+2(\ln 2)\mathbb E W^2\space
 \le (2\sqrt3+2\ln 2)(2h)^2s .                                            \qquad (6)
 \end{aligned}
```

At $h=16$ this is at most $6000s$. Entropy subadditivity now forces

```math
                  \sum_{i\ \mathrm{on\ list}}\|v_i\|_2^2\ge n/48000          \qquad (7)
```

for every $T,j,a$. The record need not identify the free word exactly. Its small fibers are what make (7) possible.

## 3. Sharing across both sides and labels

For a fixed factor $i$ let $`E_i`$ be the event over $T$ that **no** label has a winner with $`g_i^j(q_j,(0,z))\gt0`$ for any $z$. A positive $`\mu_i`$ implies $`E_i`$ by (1) at a zero and nonnegativity. Let $`K_{ia}`$ count labels eligible at the change $a$, including both sides in one count and ignoring whether the mean is positive.

For one label let $U$ be the event of a winner hit and $D$ that of eligibility. The map $`q_j\mapsto q_j^a`$ preserves the law, so $`\Pr(U)=\Pr(D)`$. No independence of these two events is needed. In particular

```math
 \mathbb E[\mathbf1_{U^c}2^{\mathbf1_D}]\space
 =\Pr(U^c)+\Pr(U^c\cap D)\le 1 .
```

Independence **between** labels lets us multiply these inequalities. Jensen then gives

```math
 \mathbb E[\mathbf1_{E_i}2^{K_{ia}}]\le1,\qquad\space
 \mathbb E[\mathbf1_{E_i}\max_a K_{ia}]\space
 \le\log_2(1+\sum_a\mathbb E[\mathbf1_{E_i}2^{K_{ia}}])\le\log_2 m .        \qquad (8)
```

In the second step exponentiating the maximum with the indicator gives one off $`E_i`$ and at most the sum on $`E_i`$. This allows the choice of the most reused line to depend on the entire test.

Sum (7) over all $pn$ choices. For fixed $T$ and kept $i$ with positive mean, its contribution to the left side is at most

```math
        \mathbf1_{E_i}(\max_a K_{ia})\,2\|V_i\|_F^2\space
        \le 4\ln(64 Bm)\,\mathbf1_{E_i}\max_a K_{ia} .
```

Indeed at position $a$ charge at most $`K_{ia}`$ copies of the sum of squared lengths of row $a$ and column $a$. Every sign entry is charged in only these two directions. Zero-mean and discarded indices contribute zero. Averaging and applying (8) yields (2). Restricting all tests to the left bank also works and halves the constant. There is no sum of lower bounds for separate factorizations.

For the complete table $B$ can be taken at most $`4pm^2`$ by using indicators for each label, pair of positions and two bit values. The coefficients are the corresponding local nonnegative mismatch costs $`1\pm H_{ab} y_b`$ or their transposes, zero at a match. Consequently (2) implies $`\Omega(pm^2/(\ln(2pm)\ln m))`$ in general. For the partial table the same estimate follows by the same upper bound on its minimum width.

## 4. Exact transfer and its limit

Let $`R=r_+(S^\circ)`$ for the **complete** retained matrix. On the active piece take label weights summing to one, zero selector pairs, selector-bank coordinates between zero and their label weight, and bank singles equal to sums of those coordinates. The mixed output is $Z$. For each test $T$ subtract from $Z$ the sum of the prescribed words times the opposite selector-bank coordinates, in physical order, to form $A$. Let $L$ be the sum of scaled mismatches. Require every one-selector atom and, at every feasible point,

```math
                  mL+\langle H,A\rangle\ge0 \quad\text{for all }T,H .
```

These inequalities are equivalent to $`\|A\|_1\le mL`$ at each test, also equivalent by continuity and scaling to nonnegativity throughout the open price box of radius $1/m$. The designer may optionally be required to impose the four ordinary pooled product bounds per entry, in which case write $`c=4m^2`$, otherwise $c=0$.

Append the omitted columns to recover the full price table, then append rows for all $4pm$ selector-bank bounds and the $c$ optional bounds, evaluated on the same atoms. Call this augmented table $`S^+`$. For the minimum inequality count $`B_*`$ over all active bodies and their real lifts,

```math
                  R\le B_*=r_+(S^+)\le R+8pm+c .                          \qquad (9)
```

* Each price has minimum zero on actual winners. Every appended bound also attains zero on an atom. On any lift, LP duality gives a nonnegative combination of inequality slacks for each such row, modulo the free equations, with zero constant gap. Use a single preimage per atom throughout, with no regularity requirement. The choices at different prices can be unrelated. This works on any replacement lift, including unbounded fibers and affine output.
* Given a factorization of $`S^+`$, introduce one nonnegative variable per factor. Impose the identities equating each affine row in the output to its linear combination of those variables by free equations, together with the active equations. The column vectors lift all atoms. Every feasible point satisfies the required bounds. The two bounds on any selector-bank coordinate imply nonnegative label weight. The price inequalities bound $Z$ even when $c=0$. At $L=0$ each positive label has prescribed bank exactly fixed and $A=0$. Mixing the labels with their weights and taking independent bits in each free bank with the normalized selector-bank means realizes the entire output. Conversely all such mixtures are present. Thus all prescribed faces agree, including every tie and every fractional mixture.
* The [endpoint comparison, §3](../mf-endpoint/isolation.md#3-removing-the-equality-columns-changes-width-by-at-most-quadratic-order-at-balance) restores the price columns at cost $4pm$. Partition them by label and by the bank fixed at ones, breaking ties once. On each part use the $2m$ literals of the other bank, extended by zero elsewhere. Each price is nonnegative affine on that cube, hence a nonnegative sum of literals by shifting to its minimum and using a complementary pair for the constant. Pad the original factors by zero. Each appended row costs at most one additional factor.

At $p=m$ this gives $`B_*/R=1+O(\ln^2 m/m)`$. The [alternating lift](../mf-active-radius/alternating.md) at `7f718b6a82164196a57b568b62f7411722897731` supplies $`B_*\le3pm^2+O(pm)`$ at balance. The same asymptotic equivalence holds for the full projected problem **if the active conditions hold on the section where the linearized selector square vanishes**. Taking this section costs only an equation. Conversely join the active body to the [inactive piece](../mf-red/paired.md#1-two-pieces-with-independent-choices-of-the-fixed-bank) at `8d6aef0cda9519b38b63a5a01118a93526c5f044` by scaled formulations with weights summing to one. That piece includes all other atoms and contributes at least its weight to the square and to $L$, so the zero section and every winner are active. At scale zero a homogenized lift can contribute only recession directions projecting to zero since its projection is bounded. This adds $`O((p+m)^2)`$ inequalities. No radius is required of the inactive piece.

Without the active radius, the [reviewed sampling bound](../mf-check-sharp/review.md) at `6dd708330572f4ef982f24e467cb1251dfa4b244` remains a separate $`\Omega(pm^{3/2})`$ result. Mere equality of winning faces gives no common numerical bound $m$ on the mass in (4). For an added polytope the price minimum can shift and a fixed choice of lifted columns need no longer give these winner zeros. No bound on cancellation or signed scalar computation follows here.

## 5. Checks and attribution

* The proof combines sign averages, a rounded entropy estimate and a count of labels avoiding winners. Compare [Rothvoss, Lemma 5, Appendix C](https://arxiv.org/pdf/1104.4597#page=25) on the entropy of rounded sign sums. The fourth-moment version (6) suffices here. Compare [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) on nested polyhedra. In (9) actual tightness removes the possible constant term. These references concern ingredients. Priority for the combination is unresolved.
* Local history, program and academic searches included entropy rounding, partial coloring and slack matrix nonnegative rank. Reference and citation checks included the two preprints and the [SODA](https://doi.org/10.1137/1.9781611973099.32) and [journal](https://doi.org/10.1287/moor.2014.0694) identifiers. Coverage includes arXiv 316 through 29 December 2026, S2AG CS dated 10 November, July Crossref links and selected OpenAlex updates on 30 December. The SODA DOI did not resolve in the local citation index. Reference lists are incomplete and edition differences were not checked.
* [Finite replay](corner.py) checks 65,535 Boolean sign tilts for $m=2$, 49,408 winner or single-change prices and 51,176 pairs of support projections for $m=2,3$, and 111,110 rounding and fourth-moment cases. [Lean](Corner.lean) checks the binary distance identity, the weighted difference estimate given the scalar readouts and residual bounds, its single-change specialization, the local moment inequality, the adaptive sum bound and the final finite summation. Lean 4.19.0 with trust zero and warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. Entropy, exponential moments, independence, factorization and lift transfer are hand proofs. No independent review.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-table
python3 -B "$d/corner.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Corner.lean")
```
