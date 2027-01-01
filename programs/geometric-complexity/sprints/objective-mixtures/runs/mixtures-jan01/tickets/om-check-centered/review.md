# Recovering the missing coordinate on the centered body

**CHECK of `om-kernel-radial` for [slack](../../../../../../OBLIGATIONS.md), 1 January 2027.** I reviewed [the cap proof](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/cap.md) and [the shorter depth](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/chain.md) at `328bc07355d2ae2b561ae46b4e75b73a61ce7ecc`. I verified the 39 pinned file hashes. I confirm the following three implications under the supplied zero-function comparison premise for $H$.

| Claim | Verdict |
|---|---|
| First bound, for each $`1\le s\le k-2`$ | **Confirmed.** $`J\le k^{O(s+\lceil k\log(d+2)/(s+1)\rceil)}`$. |
| Shorter depth, for each such $s$ | **Confirmed.** $`J\le k^{O(s+\lceil7k/s\rceil)}`$. |
| Balanced rate | **Confirmed.** $`s=\lceil\sqrt k\rceil`$ gives $`J\le\exp(O(\sqrt r\log(r+2)))`$. |

Here $J$ is the minimum, over $`\gamma\gt0`$, of the common nonnegative width of $`G_x(w)+\gamma(h_L(w)-w^\top l)`$ with columns $`(x,l)`$. Logs are natural. For each bound there is one positive dilation and one real nonnegative factorization for **all** words and **all** vertices of the specified $L$ on the full set of actual rows. The dilation can depend on the size and the chosen bound. Both ties and every losing vertex are included. The proof charges width only. Precision, polynomial width and priority remain open. I did not audit the comparison premise.

**Independence.** Before seeing the pin I froze a test of the missing uniform direction, ties at and near the uniform mixture, zero scales, invalid copies, signed differences at nonminimum indices and a common payment for losing vertices. I disclosed eighteen previous reviews in the run. In particular I knew the trace, contact, subset partition and depth arguments and had seen discussions of the centered body and auxiliary ranks in earlier searches. This review uses an explicit failure of centering alone, a simultaneous expansion and a backward sign induction.

## The adverse case

Put $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$ and $`d=\binom k2`$. Let $w$ record the pair frequencies of any law on the $r$-subsets $A$ of the labels. For $`x=(a,b,V)`$ with binary $a,b$, the loss is the expectation of $`b(1-a)+(a-b)h+\binom h2`$ with $`h=|A\cap V|`$. It is nonnegative for every integer hit count and has a known common zero word. With $`v_i'=\mathbf1_{i\in V}`$ the integral coefficients are

```math
 b_{x,il}=2b(1-a)+r(a-b)(v_i'+v_l')+r(r-1)v_i'v_l',
 \qquad r(r-1)G_x(w)=b_x^\top w .
```

This follows by summing pairs and incident pairs on each mask. The absolute entry bound $`r^2+r+2`$ gives $`\|b_x\|_1\le M_0=n^4`$. Only mode $01$ can have negative entries. In this mode $`B=b_x^\top e`$, where $`e=\mathbf1`$, depends only on $`|V|`$ and is positive. Indeed the uniform law gives a positive constant array and some mask misses $V$ or has at least three hits.

Take $`r=3`$, $`k=9`$ and $`V=\{0,1,2\}`$ using zero-based labels. Let $m$ count pairs over the 63 triples with one or two hits. Inside, crossing and outside pairs occur 6, 7 and 3 times respectively. For the mode $01$ word on $V$,

```math
 B=18,\qquad b_x^\top m=0,\qquad b_x^\top(m-3e)=-54.
```

Thus even a nonnegative centered array can lie outside the cone of mask arrays. The same failure persists along $`(1-\delta)e/12+\delta m/63`$ for every $`0\lt\delta\le1`$. All 15 outside pairs tie at the minimum. At $`\delta=0`$ every difference vanishes. The proof must restore the missing scalar in the actual representative and separately justify all graph contacts.

## Charts and the two requirements on a cap

Use the supplied padding $I$ to index $`12n^2`$, $`A_j y=(y_l-y_j)_{l\ne j}`$ and exactly

```math
 L=\mathrm{conv}\{-e_j:1\le j\le d\}+\sum_{j=1}^d (I A_j)^\top H.
```

Use a chart $`0\le y_j\le y_l`$ for all $l$. To lift $`t\ge h_L(y)`$, add the simplex support and all comparison epigraphs, bounding the sum by $t$. Equality forces equality in every summand. The remaining indices need only their epigraphs, which allow signed inputs. Only the selected index uses the comparison guarantee on $`z_0=I A_j y\ge0`$. Dropping padding and reinserting zero at $j$ gives a linear map $E$ with $`y=Ez_0+y_j e`$. If needed one can homogenize an affine epigraph lift. At homogenizing scale zero a recession direction projects inside the closed epigraph cone. Adding it to a lifted graph origin forces the same homogeneous signals at equality, since the origin signals vanish.

I use precisely the forced scales, scaled bits and positive parts of contraction errors at equality, with polynomially many copies, steps and represented bits. At a valid live endpoint prefix the supplied data obey

```math
 R_0=z_0,\quad a_i=\|R_{i-1}\|_\infty,\quad R_i=q_iR_{i-1}-a_i v_i,\quad a_{i+1}=\|R_i\|_\infty ,
```

including the last norm on that prefix even if there is a later failure. The $`q_i\ge1`$ and vectors $`v_i`$ are integral. On nonzero input at least one copy has positive live scales, $`C a_{i+1}\le a_i`$ with $`C\gt2M_0`$, and a final zero residual.

Within each chart take systems for all $`k+1`$ cardinalities sharing the graph coordinates. Fix one such $B$. For a word of this size put $`t_i=-b_x^\top E v_i`$. Choose a power of two $Q$ with $`Q-1\gt |t_i|`$ uniformly by the bit and norm bounds. This takes polynomial bit length. For a fixed prefix, earlier integers $`\sigma_l\in[-Q,Q-1]`$ and integer cap $m$ use the following admissibility condition with $`0\lt\eta\lt1`$.

```math
\begin{aligned}
 z&=v_i+\sum_{l\lt i}\lambda_l v_l+\epsilon,\qquad \lambda_l\ge0,\qquad \|\epsilon\|_\infty\le u\le 1/C,\\[0pt]
 Y&=Ez+\frac{\theta+\sum_{l\lt i}\lambda_l\sigma_l}{B}e\ge0,\qquad \theta+M_0 u\le m+1-\eta .
\end{aligned}
```

For its root bit $`I_i(m)`$ we need two implications.

1. Acceptance gives each mode $01$ word some admissible $Y$ with nonnegative reading. The arrays may differ between words.
2. If one admissible $Y$ is a positive multiple of an actual row, the root accepts.

## Why both depths work

Use the [trace rule](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words) with the displayed condition. For mandatory $U$ and disjoint optional $D$, let $`f_i`$ denote incident mass divided by $`r-1`$, and write

```math
 F_U(Y)=\frac{\sum_{i\lt l}Y_{il}}{\binom r2}
              -\sum_{i\in U}f_i(Y)+\sum_{\{i,l\}\subseteq U}Y_{il}.
```

The leaf asks for an admissible $Y$ and nonnegative masses $`\mu_S`$ on traces $`S\subseteq D`$ of size at most $s$. Their total is at most $`F_U(Y)`$, singleton masses at least $`f_i(Y)-\sum_{l\in U}Y_{il}`$ for $`i\in D`$, and pair masses at most $`Y_{il}`$ on $D$. For $`W\subseteq D`$, expanding these three terms gives

```math
 F_{U\cup W}(Y)\ge\sum_S\mu_S\left(1-|S\cap W|+\binom{|S\cap W|}{2}\right)\ge0 .
```

At positive depth perform $k$ simultaneous rounds, deleting each optional label whose child accepts at one less depth with that label mandatory and all others still optional. Use the leaf on the final optional set. The first deletion in $W$ supplies an accepting child covering the word, even if several of its labels disappear together. With no deletion the final leaf covers it. This proves implication 1 by induction from the root on **all** sets. The cardinality restriction is needed only when evaluating $`b_x^\top e=B`$.

For implication 2 hold a single admissible $`Y=\rho w`$, $`\rho\gt0`$, and its law fixed across this entire root test. Any ordinary leaf witness for this law can be scaled by $\rho$. The actual feasibility predicate can have extra successes from other arrays. The predicate is fixed, so the final set is stable after $k$ rounds. Thus a rejecting node has a rejecting final leaf and each remaining label gives a rejecting child.

**First depth.** Take a representation on at most $`d+1`$ masks by convexity in dimension $d$. If every mask missing $U$ has at most $s$ optional hits, its mass on its trace gives a witness after scaling and summing over the misses. Indeed the loss covers miss probability, ignored singleton demands are nonpositive and the retained pairs respect capacity. Otherwise among the oversized misses some remaining label occurs on at least fraction $`(s+1)/k`$. Making it mandatory removes that fraction, and further optional deletions cannot create new oversized misses. A rejecting path to depth $`h_*=\lceil k\log(d+2)/(s+1)\rceil`$ would leave at most $`(d+1)(1-(s+1)/k)^{h_*}\lt1`$ such masks, contradicting leaf rejection.

**Shorter depth.** The [independent depth proof](https://github.com/amcnamara/research-complexity/blob/38884242a408962919eee6d5a1d405f4110156ae/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/review.md#a-deletion-invariant-for-the-exact-recursion) needs only the fixed law and acceptance whenever the ordinary masses exist. For example its necessary rejection inequality compares the expected number of optional hits on oversized misses with $s$ times the probability of at least three mandatory hits. Both sides scale by $\rho$. The score in that proof increases by at least one per rejecting step and stays strictly below $`7k/s`$ at a rejection. Its conclusion applies verbatim at $`h=\lceil7k/s\rceil`$, including extra acceptances. The [charge argument](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/charges.md) and trace rule match the files reviewed earlier byte for byte. Neither depth requires any agreement between witnesses at different caps.

**Cost and exact bits.** As in the [trace review](https://github.com/amcnamara/research-complexity/blob/41e5c62236f68588a1cb318c09f50c37ba3776d3/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-trace/review.md), list all traces of size at most $s$, impose zero for excluded labels and switch singleton inequalities by membership bits. Mandatory choices can be fixed per node. Pair bounds can all remain since $`Y\ge0`$. For fixed bits the leaf has form $`A z'\le b'`$ with coefficients affine in bits, including those for $`\lambda_l\sigma_l`$. To force the feasibility value $`0\le p\le1`$ use

```math
 A z'\le p b',\qquad \nu\ge0,\qquad A^\top\nu=0,\qquad (b')^\top\nu\le-(1-p).
```

Positive $p$ implies feasibility by division and $`p\lt1`$ certifies infeasibility. Farkas’ lemma supplies the applicable witness and the other can be zero. Only **after** taking the alternative, box one choice per finite binary input uniformly. For a bit $b$ at scale $a$ and signed $z$ in $`[-Ma,Ma]`$, the bounds $`|w|\le Mb`$, $`|z-w|\le M(a-b)`$ force $w$ to be zero or $z$ at the respective endpoints. This handles all products at unit or homogenized scale. Complements and conjunctions have their usual linear bounds. Thus leaves cost $`k^{O(s)}`$, and each level needs at most $`k^2`$ children per node, including unused branches, for total $`k^{O(s+h)}`$ at depth $h$.

## The integer and the restored representative

Write $`2^b=2Q`$ and $`\sigma_i=-Q+\sum_{j=0}^{b-1}2^j d_j`$. Impose

```math
 1-d_j=I_i\left(-Q+\sum_{\nu\gt j}2^\nu d_\nu+2^j-1\right).
```

Higher positions alone determine each right side. Descending induction gives unique bits. The least zero bit gives $`I_i(\sigma_i)=1`$ unless $`\sigma_i=Q-1`$. The least one gives $`I_i(\sigma_i-1)=0`$ unless $`\sigma_i=-Q`$. No monotonicity is used. There are only $b$ tests per step, with earlier integers shared as bits.

For a word of this size tying all previous integers, acceptance at $`m=\sigma_i`$ yields

```math
 0\le b_x^\top Y=\theta-t_i+b_x^\top E\epsilon
             +\sum_{l\lt i}\lambda_l(\sigma_l-t_l)
 \le \sigma_i+1-\eta-t_i .
```

Consequently $`t_i\le\sigma_i`$ by integrality, also automatic at the high extreme. In particular the low extreme is impossible while this word still ties on the past.

Conversely at a true row $y$ set $`p_0=B y_j`$, $`p_l=q_l p_{l-1}-a_l\sigma_l`$ for earlier steps and $`P_i=\prod_{l\le i}q_l`$. At a valid contracting prefix with $`a_i\gt0`$ take

```math
 \lambda_l=\frac{P_i a_l}{P_l a_i},\qquad
 \epsilon=R_i/a_i,\qquad u=a_{i+1}/a_i,\qquad
 \theta=q_i p_{i-1}/a_i.
```

Multiplying both recurrences successively by the later $q$ factors gives

```math
 v_i+\sum_{l\lt i}\lambda_l v_l+\epsilon=(P_i/a_i)z_0,\qquad
 \theta+\sum_{l\lt i}\lambda_l\sigma_l=(P_i/a_i)B y_j .
```

The same nonnegative multipliers therefore give $`Y=(P_i/a_i)y`$. Implication 2 applies whenever $`\theta+M_0u\le m+1-\eta`$. This is the point where using a centered mask law would fail.

Intersect the actual pair polytope with each chart and each closed winning cell of $L$. On the resulting finite vertex lists take all relevant prefixes, sizes, caps and **all** earlier integer choices, before any dependence on $\eta$. Choose $`0\lt\eta\lt1`$ below every positive $`m+1-\theta-M_0u`$ in this list, allowing an empty list. A live step above the low extreme then satisfies

```math
 p_i=q_i p_{i-1}-a_i\sigma_i\ge -M_0 a_{i+1}.
```

Strict failure would give positive gap at $`m=\sigma_i-1`$, hence acceptance there, contradicting the least one bit. The signed remainder can be negative until termination.

## Feasibility across scales

The previous paragraph concerns actual vertices. A homogeneous lift needs a linear version that also tolerates copies with invalid data. At each prefix $i$ use the retained positive parts and the following constraints for every native bit $u$ at scale $`a_l`$ through that prefix.

```math
\begin{aligned}
 D_i^0&=\sum_{l\le i}(Ca_{l+1}-a_l)_+,\qquad 0\le e_u\le\min(u,a_l-u),\\[0pt]
 0&\le c_{iu}\le\min(u,a_i),\qquad a_i-c_{iu}\le a_l-u+D_i^0,\\[0pt]
 D_i^*&=D_i^0+\sum_{l\le i}\left(F_l+\sum_{u\text{ at }l}e_u\right).
\end{aligned}
```

Here $`F_l`$ is the invalid integer flag on the original scale, using the supplied endpoint conventions, in particular detecting $`q_l\lt1`$. Ordinary bit comparisons take polynomial size. At scaled endpoints the conjunction bounds $`\max(0,x+y-a)\le z\le\min(x,y)`$ force the Boolean value. Leave these validity tests, the epigraph and the allowance constraints unrelaxed. At true signals choose the smaller conjunction input, maximal $`e_u`$ and $`c_{iu}=\min(u,a_i)`$. Telescoping gives $`a_i\le a_l+D_i^0`$, making these choices feasible. At zero allowance and positive scale these choices give valid endpoint bits throughout the prefix with all earlier scales positive. On a successful live copy every preimage has zero allowance and the rescaled bits are forced.

At prefix $i$ take fresh copies of all cap and integer systems through $i$ **at scale** $`a_i`$, using the rescaled bits. By uniqueness they recover the same earlier integers at clean live prefixes. Let $`L_i`$ flag any low extreme through $i$ at this scale. Use signed shared $`p_i`$ and local $`r_i`$ with

```math
 |r_i|\le M a_i,\qquad r_i\le p_{i-1},\qquad
 -M_0a_{i+1}\le p_i\le q_i r_i-a_i\sigma_i+M'L_i .
```

Only $`r_i`$ needs multiplication by bits, covered by the signed bounds above. The scaled integer is linear in the scaled digits. Relax every added local inequality at this prefix by $`K D_i^*`$, including both sides of equations and the product constraints. Keep $`p_0=B y_j`$ fixed.

For each vertex in the finite lists use these choices.

- With zero allowance, positive scale and no low extreme use the actual recurrence and $`r_i=p_{i-1}`$. Take $`M\ge M_0`$ large enough for every such finite $`|p_{i-1}|/a_i`$.
- With zero allowance and positive scale from the first low onward take $`p_i=0`$ and $`r_i=\min(0,p_{i-1})`$. The preceding lower bound or the nonnegative start gives $`r_i\ge-M_0a_i`$. Since $`L_i=a_i`$, choosing $`M'\ge Q+M_0q_{\max}`$ suffices.
- At zero allowance and zero scale $`p_{i-1}\ge0`$ and contraction forces $`a_{i+1}=0`$. All local variables and $`p_i`$ can vanish.
- At positive allowance take the same zeros, keeping the inherited $`p_{i-1}`$ in its inequality. The allowance stays positive thereafter. One finite $K$ dominates every positive violation divided by the allowance on these lists.

Interpolation of **entire preimages** covers each closed cell, since the support is linear there. This avoids assuming a positive minimum gap over a continuum. In particular no inconsistent local choices have to be identified across ties.

## A backward check at arbitrary contacts

At $`t=h_L(y)`$ with $`z_0=0`$, we have $`y=y_j e`$ and all signs follow from the uniform law. Otherwise take a successful copy. For one mode $01$ word of matching size put $`z_i'=b_x^\top E R_i`$. We have $`z_i'=q_i z_{i-1}'+a_i t_i`$ and $`|z_i'|\le M_0a_{i+1}`$. I prove backwards that if the digits tie through $i$, then $`p_i+z_i'\ge0`$. At termination the residual is zero and the lower bound gives $`p_i\ge0`$.

Assume ties through $`i-1`$. Then $`\sigma_i\ge t_i\gt-Q`$ as shown above and no earlier low is possible. The lift gives

```math
 q_i(p_{i-1}+z_{i-1}')\ge p_i+z_i'+a_i(\sigma_i-t_i).
```

If equality holds between the digits, the induction hypothesis applies. Otherwise the right side is at least $`a_i-2M_0a_{i+1}\gt0`$ by contraction. Thus $`b_x^\top y=p_0+z_0'\ge0`$. Other modes have nonnegative entries. This argument uses only the one-sided restriction on the local copy and places no requirement on later digits after a strict one.

## One dilation and one factorization

Apply the [contact condition](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md#1-an-exact-contact-condition) simultaneously over charts. For each lifted cone take a finite generating set including both signs for a lineality basis. At a generator and a column $`(x,l)`$, write $`f=G_x(y)`$ for the homogeneous linear reading and $`D=t-y^\top l\ge0`$. If $`D=0`$ we have a graph contact, so $`f\ge0`$. Over **all** charts, generators and columns choose

```math
 \gamma=1+\sum_{D\gt0}\max(0,-f/D).
```

Then $`f+\gamma D`$ is nonnegative on every cone. By [homogeneous Farkas duality, Theorem 2.2.4](https://www2.isye.gatech.edu/~nemirovs/OPTI_LectureNotes.pdf#page=78) it is a nonnegative combination of the lifted inequality slacks modulo the equations. Pick these coefficients once per chart and column. For each actual $w$ choose one minimum index, even at a tie, and one graph preimage in that chart. Concatenate its slacks with zeros for all other charts. Pairing with the combined column coefficients gives exactly $`G_x(w)+\gamma(h_L(w)-w^\top l)`$ for every vertex $l$. No switch of row factors depends on the column.

The systems for charts, cardinalities, copies, prefixes, repeated earlier steps, digits and products contribute polynomial factors since $`n=O(k)`$. The finite lists for the constants, cells, generators and column multipliers certify existence and do not add inequalities. Hence width is $`k^{O(s+h)}`$ with either depth. Finally $`k\ge9`$ makes $`s=\lceil\sqrt k\rceil\le k-2`$ admissible. With the shorter depth, $`s+h\le8\sqrt k+2\le18\sqrt r`$ and $`k\le(r+2)^2`$ give the third bound. Polynomial width would still need a cheaper simultaneous sign certificate or a different geometric argument.

## Verification and limits

[controls.py](controls.py) checks all 2,048 words on the three-label example and uniform law. It also checks the adverse word on a perturbation of weight $`10^{-70}`$. For the two-step check let $`T=10^{70}`$, $`D=m-3e`$ and let $P$ be the pair incidence of the triple $`\{0,1,3\}`$. Take $`w=(Tm+P)/(63T+1)`$. At any outside minimum use two prescribed steps, both with $`q_i=4`$, and digits $`D,4P-D`$ in reinserted coordinates. The scales are $`(4T+1)/(63T+1)`$ and $`4/(63T+1)`$. The prescribed integers $`3B,-3B`$ give $`p_1=-3B/(63T+1)`$ and $`p_2=0`$. Of 512 mode $01$ words, 510 separate at the first step and two tie through the end. The script checks exact restoration, all 256 predicates on eight cap values, 256 scale tuples and the low reset. It evaluates neither the external signals nor the actual cap bits for the example. I also replayed the [pinned control](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/cap.py), which uses four labels.

- [Restore.lean](Restore.lean) proves simultaneous unrolling, recovery of the positive multiplier, integer comparison and the backward sign induction.
- [Scales.lean](Scales.lean) proves the rescaling estimate, copy feasibility and forcing, signed product, finite gap, predecessor estimate and clean prefix feasibility through low and zero scales.
- [Payment.lean](Payment.lean) proves uniform domination and assembled nonnegative factors for an arbitrary row set, taking the cone duality implication as an explicit hypothesis.

The 13 axiom reports here and the ten from the pinned [cap](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/Cap.lean) and [chain](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/Chain.lean) checks use only `propext`, `Classical.choice` and `Quot.sound` or a subset. Lean indices start at zero in my recurrence checks. Polyhedral interpretation, application of the prior depth results, finite vertex interpolation, duality and the full resource count are hand arguments here.

The closest general comparison I used is [Gouveia, Parrilo and Thomas, v2, Theorem 2.4](https://arxiv.org/pdf/1111.3164v2#page=4), giving a slack factorization from a proper cone lift. Here the fixed sum and all its losing columns require the sign test and uniform dilation above. The direct argument uses polyhedral duality without assuming a proper lift.

I compared the program, historical and paper indexes on slack factorization, polyhedral cones and epigraph contacts. The program matches include the [section argument](https://github.com/amcnamara/research-complexity/blob/328bc07355d2ae2b561ae46b4e75b73a61ce7ecc/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/section.md) and contact criterion. I checked titles and reference and citation searches under the [preprint](https://arxiv.org/abs/1111.3164) and [journal identifier](https://doi.org/10.1287/moor.1120.0575). The local historical search warned of staleness. The S2AG CS snapshot of 10 November 2026 covers citing years from 2020, arXiv metadata ran through 29 December 2026 and Crossref links through July 2026. Coverage and edition matching are incomplete. No inference of priority follows.

## Replay

From the repository root with the shared Mathlib dependencies built and Lean 4.19.0 available, run

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-centered
p=328bc07355d2ae2b561ae46b4e75b73a61ce7ecc:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/
python3 -B "$d/controls.py"
git show "${p}cap.py" | python3 -B -
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Restore Scales Payment; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
  for f in Cap Chain; do
    git show "${p}$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
node graph/github_math.cjs "$d/review.md"
```
