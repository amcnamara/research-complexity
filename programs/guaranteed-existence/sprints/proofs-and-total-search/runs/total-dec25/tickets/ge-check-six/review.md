# A check of the functional pigeonhole bound for every surplus

**Confirmed.** For integers $`m\gt n\ge1`$ write $`d=m-n`$ and define

```math
I(d,n)=\int_0^1 u^{d-1}(2-u)^n\,du,\qquad A=n^2mI(d,n).
```

Let $`T_F`$ be the infimum of $`\sum_\alpha |c_\alpha|`$ over finite pointwise identities $`1=\sum_\alpha c_\alpha W_\alpha`$ on all Boolean boards with $m$ rows and $n$ holes. A column $`W_\alpha`$ indicates an empty row, a pair of ones in one hole in distinct rows, or a pair of ones in one row in distinct holes, with arbitrary extra literals of either polarity. Coefficients are real. There are no new variables, degree bound or error. Let $`T_{\rm map}`$ use the same columns with equality required only on boards with exactly one mark per row. I obtain

```math
\frac{A}{12e}\le T_{\rm map}\le T_F\le 6A,\qquad e=\exp(1).
```

The requested lower constant was $`1/(24e)`$. Keeping the factor $`m-1`$ through the last cost comparison gives the improvement. The middle inequality is restriction. Neither bound assumes that the infimum is attained.

## Scope and adverse test

This checks the assigned statement of `ge-surplus-transition` at `2422111e1b38ffc1406b4b0c6c7e0deeac3940b4`. The default pin contains [boundary.md](https://github.com/amcnamara/research-complexity/blob/2422111e1b38ffc1406b4b0c6c7e0deeac3940b4/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-transition/boundary.md) and [boundary.py](https://github.com/amcnamara/research-complexity/blob/2422111e1b38ffc1406b4b0c6c7e0deeac3940b4/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-transition/boundary.py). I used the bytes at that commit. Later results and separate projection conditions are outside this verdict.

I froze the test and exposure before opening the linked proof. I had read the sprint question, program notes, related literature and ticket names and had reviewed five earlier statements concerning ordering, degrees and communication. I did not recall this particular proof. The [result record](../../results/ge-check-six.json) preserves the exact disclosure and plan.

I started with one and two holes, small and large surpluses, then tested refinements that exclude many choices repeatedly. I counted partial injections by size, checked arbitrary ordered products of allowed sets and built a board identity using the last mark of each line. The most informative failure was a single product at $`(m,n)=(31,30)`$ for a tempting fixed midpoint choice. It distinguishes that choice from the endpoint in the pin. The calculation appears below.

Expanding $`(2-u)^n=(1+(1-u))^n`$ and integrating by parts gives

```math
I(d,n)=\sum_{h=0}^n\frac{\binom nh}{d\binom{d+h}h}
=\frac{\sum_{j=0}^n\binom mj}{d\binom mn}.
```

Indeed the integral of $`u^{d-1}(1-u)^h`$ is $`(d-1)!h!/(d+h)!`$, and multiplying the summand by $`d\binom mn`$ gives $`\binom m{n-h}`$. In particular, $`A=(m+1)/(m-1)`$ for one hole and $`A=4(m^2+m+2)/((m-1)(m-2))`$ for two. With one hole the single map has cost one by a forced pair and the triangle inequality. The full board admits three terms by splitting on row one being empty, row one marked and row two empty, or both marked. With two holes and three rows, $`A=28`$.

## Upper bound on all boards

Let $z$ count empty holes. A line with $k$ marks contributes $`(k-1)_+`$ as follows. Choose a pair of marked positions in order and require all positions after the second to be zero. The second then has to be the last mark. Each pair costs one allowed conjunction.

Add these counts over holes, subtract them over rows and add the indicators of empty rows. For $L$ total marks and $q$ empty rows this gives

```math
(L-n+z)-(L-m+q)+q=d+z.
```

The row subtraction matters. On the all-ones three-by-two board, omitting it gives four instead of one. The identity also covers simultaneous empty and multiply marked rows. It uses $`R=m+n\binom m2+m\binom n2`$ terms.

For each subset $H$ of holes, conjoin all the zero literals in those holes and multiply the coefficient by

```math
g_{|H|}=\int_0^1 u^{d-1}(u-1)^{|H|}\,du
=\frac{(-1)^{|H|}}{d\binom{d+|H|}{|H|}}.
```

Sum over every $H$. On a particular board only subsets of its empty holes survive, so the multiplier integrates $`u^{d-1}(1+(u-1))^z`$ and equals $`1/(d+z)`$. This gives exactly one on every board. Repeated literals cost no additional terms and contradictions disappear. Summing absolute values on the remaining products before merging gives exactly

```math
m I(d,n)+n\binom m2 I(d,n-1)+m\binom n2 I(d,n-2)\le R I(d,n).
```

Omit the last term at $`n=1`$. The three kinds force marks in zero, one or two distinct holes respectively. All other holes can be included freely in $H$. This accounts for every refinement by expanding the absolute weights.

If $`m\le3n`$ then $`R/m=1+n(m+n-2)/2\le 2n^2`$. Otherwise use only the first $`3n`$ rows. The identity remains valid for every completion, and $`u(2-u)\le1`$ gives

```math
I(2n,n)=\int_0^1u^{n-1}(u(2-u))^n\,du\le1/n.
```

Thus the cost is at most $`6n^2\le6A`$, since $`I(d,n)\ge1/d`$ on the original dimensions. With $`m'=\min(m,3n)`$ and $`R'`$ computed there, this uses at most $`R'2^n`$ unmerged terms, degree at most $`m'n`$ and rational magnitudes at most $`1/(m'-n)`$. Each denominator is at most $`m'2^{m'}`$. This upper proof uses the within-row sources.

## Lower bound by counting partial injections

Put $`D=\min(m,2n)`$, $`r=n/D=\max(n/m,1/2)`$, $`N=m-2`$ and $`t=d-1`$. Here $D$ is a scale factor. I use $`Z_*`$ below for the permanent corresponding to the bracket called $D$ in the pin.

On a map $`w\in[n]^m`$, a matching $P$ selects a subset of rows whose images are distinct. Give the map signed weight

```math
Y(w)=\sum_{P\subseteq w\ \text{matching}}(-1)^{n-k}(m-k-1)!\,D^k,\qquad k=|P|.
```

Give every other board zero weight. Write $`Y(W)`$ for the sum against any indicator $W$. In particular $`Y(1)`$ denotes total mass. This is one functional for the whole identity. It depends on the dimensions alone.

Choose $k$ holes and place them in ordered distinct rows in $`(m)_k=m!/(m-k)!`$ ways. Fill the other rows arbitrarily. Summing first over matchings gives

```math
\begin{aligned}
Y(1)
&=\sum_{k=0}^n(-1)^{n-k}\binom nk(m)_k(m-k-1)!\,D^k n^{m-k}\\[0pt]
&=m!D^m\sum_{k=0}^n(-1)^{n-k}\binom nk\frac{r^{m-k}}{m-k}\\[0pt]
&=m!D^m\int_0^r s^{d-1}(1-s)^n\,ds
\ \ge\ m!(D/2)^m I(d,n).
\end{aligned}
```

The inequality uses only the first half of the interval from zero to one, by $`s=u/2`$ and nonnegativity up to $r$. In particular it includes $`m=2n`$ and arbitrarily large surpluses.

### Arbitrary refinements

On maps the empty-row and within-row sources vanish. The remaining source pins two rows to one hole $j$. Every extra literal on these rows is either redundant or contradictory. On the other rows arbitrary conjunctions give products of allowed sets $`S_i\subseteq[n]`$, including empty or full sets. Conversely negative literals can specify every such set. This step also covers a column that specifies more than one collision.

For each outside row $i$ let $`f_i`$ be its set indicator and $`h_i=|S_i|`$. Make a row of $m$ slots with entries

```math
D f_i(\ell)-h_i\quad(\ell\in[n]),\qquad
h_i\quad(d\text{ further slots}).
```

Let $`Z_\ell`$ be the ordinary permanent after deleting hole slot $`\ell`$ and one further slot. Let $`Z_*`$ delete two further slots when $`d\ge2`$ and be zero otherwise. These are square matrices of order $N$ when defined. Use the empty permanent one. The refined collision $W$ satisfies

```math
Y(W)=2D Z_j+t Z_*-\sum_{\ell=1}^n Z_\ell. \qquad (1)
```

To see this, fix a compatible partial injection $P$ from the outside rows with $k$ assigned rows and image $U$. Write

```math
w_P=(-1)^{n-k}(N-k)!\,D^k\prod_{i\ \text{unassigned}}h_i.
```

In the sum for $`Y(W)`$, omitting both pinned rows from the matching contributes $`(N+1-k)w_P`$. Using exactly one contributes $`-2D\,\mathbf1_{j\notin U}w_P`$. Using both would repeat the hole.

In a permanent, expand each hole slot by choosing either $`D f_i(\ell)`$ or $`-h_i`$. The first choices form a partial injection. Each remaining bijection of slots to rows gives the same product, with $`(N-k)!`$ such bijections. Therefore

```math
Z_\ell=-\sum_{P:\,\ell\notin U}w_P,\qquad
Z_*=\sum_P w_P\quad(d\ge2).
```

There are $`n-k`$ omitted holes. Since $`N+1-k=t+n-k`$, summing gives (1) even when $`t=0`$. In that case no two further slots need exist.

### Normalization against the pin

The number of size-$k$ matchings in a fixed word is the elementary symmetric function of degree $k$ of its occupancies. Thus $Y$ equals the weight in equation (6) of the pin multiplied by $`m!D^m/(d\binom mn)`$, because $`r/n=1/D`$. The finite expansion above gives $`I(d,n)=2^m F/(d\binom mn)`$ with $`F=2^{-m}\sum_{j=0}^n\binom mj`$. Here $`d\binom mn=m\binom{m-1}n`$.

In equation (4) there, evaluating on doubled indicators multiplies each surviving slot by $`2/D`$ in my units. Averaging over assignments of slots divides by $`N!`$. Thus the brackets are $`(2/D)^N Z_\ell/N!`$ and $`(2/D)^N Z_*/N!`$. Using

```math
\beta=\frac{\binom Nt}{n^2 2^N},\qquad
\frac{d\binom mn}{m(m-1)2^N}=n\beta
```

and the same multiplier as for the word weights yields exactly (1), including the two ways to use a pinned row. This checks the endpoint derivative calculation by counting instead.

### Uniform cost of a collision

Before deleting any slots, a row with $h$ allowed holes satisfies

```math
4\left(h(D-h)^2+(m-h)h^2\right)\le mD^2.
```

At $`m\le2n`$ the slack is $`m(m-2h)^2`$. At $`m\ge2n`$ it is $`4(n-h)(m(n+h)-4nh)`$, nonnegative by $`h\le n`$. Deleting slots can only reduce the sum of squares.

For an $`N\times N`$ matrix with squared row norms at most $`R_0`$ and $`N\gt0`$, the absolute permanent is at most $`N!(R_0/N)^{N/2}`$. This follows by transposing in [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=2). Here is a direct verification of the needed form.

Take absolute values entry by entry and let $X$ be their squares. On nonnegative matrices with row sums at most $`R_0`$ and permanent of the entrywise square roots at least its starting value, minimize $`\sum_{i,j} X_{ij}^2`$. The set is nonempty and compact. Average two columns of $X$ in every row. Pair each permutation with the one exchanging the two slots. If rows $i$ and $k$ have entries $`a,b`$ and $`c,d'`$ in the chosen columns, the two contributions, up to a common nonnegative factor, satisfy

```math
\sqrt{a d'}+\sqrt{bc}\le\sqrt{(a+b)(c+d')}.
```

The right side is exactly their sum after averaging. Row sums stay fixed and the minimized quantity strictly decreases if the columns differ. Thus all columns at the minimum are equal. Every entry of the minimizing matrix is at most $`R_0/N`$, proving the bound by summing the $`N!`$ products.

Use $`R_0=mD^2/4`$ and $`C=N!(D/2)^N`$. For $`N\gt0`$ each absolute permanent is at most $`C(1+2/N)^{N/2}\le eC`$. For $`N=0`$ the same bound holds since $`C=1`$. Equation (1) now gives $`|Y(W)|\le(2D+m-1)eC`$ for every column, since $`n+t=m-1`$.

Apply $Y$ to any identity required only on maps. With $`B=\sum_\alpha |c_\alpha|`$,

```math
\frac{m(m-1)D^2}{4}I(d,n) C\le Y(1)
=\sum_\alpha c_\alpha Y(W_\alpha)\le B(2D+m-1)eC.
```

The inequalities $`n\le D`$ and $`n\le m-1`$ imply $`n^2(2D+m-1)\le3(m-1)D^2`$. Canceling gives $`B\ge A/(12e)`$. There is no symmetry assumption on the identity, no restriction on the signs, and no loss for the number of possible refinements.

## A single box defeats a fixed midpoint

The midpoint $`r=1/2`$ always gives the required total mass estimate. Does it also control all refinements? To test this, set $`m=31`$, $`n=30`$ and pin two rows at one hole. Restrict every remaining row to the same 24 holes, excluding the pinned hole. This box uses only extra negative literals. All outside rows are identical, so with $`G=(D-24)^{24}(-24)^6`$ the collision has weight

```math
Y(W)=29!\left(2D\frac G{-24}-24\frac G{D-24}-6\frac G{-24}\right).
```

For the fixed midpoint $`D=60`$, the exact ratio is

```math
\frac{Y(1)}{A\,|Y(W)|}
=\frac{186264514923095703125}{21025777458579121373184}
\lt\frac1{72}\lt\frac1{24e}.
```

Thus that choice alone cannot certify the requested lower bound. For the prescribed $`D=31`$ the ratio on this box exceeds $`1/24`$. The proof for all boxes is the energy estimate above. The script checks both values by also counting matchings directly.

## Verification and limits

- [verify.py](verify.py) uses exact integers and fractions. Its 177 parameter cases include $`m=2n`$, both sides of the transition, the truncation at $`3n`$ and $`m=10^6 n`$. The largest cases check the cost, row inequality and final constant without forming giant factorials. The total mass is also checked against the binomial sum for $`m\le3n`$.
- It evaluates every product in the untruncated upper construction on 1,089,892 boards over eight dimensions. At $`(3,2)`$ the unmerged mass is 19. At $`(5,4)`$ the 520 consistent products have mass 251. Truncation is checked separately by the parameter comparisons.
- For 13 dimensions it computes all word weights and sums over 1,421,917 ordered boxes with one fixed pair and hole. Relabeling suffices for this witness. It compares singleton sums along the separate row axes to inclusion-exclusion permanents, caching the latter up to row order. At $`(3,2)`$ and $`(7,4)`$ the exact ratios of total mass to largest absolute column weight are $`52/11`$ and $`89912/2385`$ respectively. I also reran the nine cases of the pinned program. These are finite checks.
- [Integral.lean](Integral.lean) verifies the inverse, the upper price inequality, both integral estimates used for truncation and the half-interval comparison. [Permanent.lean](Permanent.lean) proves the smoothing inequality, the permanent bound and the loss of at most $e$ after deleting two slots, including size zero. [Boxes.lean](Boxes.lean) checks (1) given the matching expansions, the energy estimate, the collision price and the final implication for arbitrary real coefficients given the mass and price bounds.
- All twelve printed declarations use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 at trust level zero. Connecting boards to conjunctions, enumerating matchings and permanent expansions, and combining the lemmas into the full theorem are hand proofs.

Run from the checkout with Python 3.10 or newer and the sibling Lean environment. The pinned replay reads only the reviewed script.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-six
git show 2422111e1b38ffc1406b4b0c6c7e0deeac3940b4:programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-transition/boundary.py | python3 -B -
python3 -B "$d/verify.py"
node graph/github_math.cjs "$d/review.md"
(
  work="$PWD/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for name in Integral Permanent Boxes
  do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
  done
)
```

## Comparison and decision

[Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 13, Proposition 12 and [§4 question 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13), give the coefficient model and ask about extra pigeons and functionality. Boolean and twin equations vanish on evaluation. Expanding the paid multipliers gives precisely the allowed refinements, and collecting equal terms can only reduce their absolute sum.

[Tripodo, Hexagon v1, Proposition 14 and Lemma 15](https://hexagonmath.org/pdf/2611.01187v1#page=6) already give the upper construction of cost $`R I(d,n)`$ and, for $`n\ge4`$, the matching lower estimate $`m I(d,n)`$. The latter uses boards with unassigned rows, so it does not give a map witness. The checked lower estimate gains a factor of order $`n^2`$ over that estimate. [Corollary 16](https://hexagonmath.org/pdf/2611.01187v1#page=7) already gives order $`n^2`$ uniformly above any fixed ratio greater than two. The constant-factor comparison here reaches the transition itself. At $`m=2n`$ the substitution $`v=1-u`$ gives $`I(n,n)=\int_0^1(1+v)(1-v^2)^{n-1}\,dv=\Theta(n^{-1/2})`$ by restricting to $`v\le1/\sqrt{2n}`$ below and using the Gaussian bound above. Hence the mass there has order $`n^{5/2}`$.

I checked the program and historical indexes, the citation ledger and primary texts, including the [earlier preprint](https://arxiv.org/pdf/2205.03577v1). The local computer science citation graph is dated 2026-11-10, Crossref to arXiv coverage 2026-07 and arXiv metadata 2026-12-25. Links from the published DOI were incomplete and the Hexagon source required a separate check. Priority remains open.

**Decision for surplus.** Accept both inequalities and the map restriction for the pinned claim. No unsupported implication surfaced. Reassess if either pinned file or the column model changes. A matching upper bound with the within-row sources removed would require another argument, since a board can have several marks in one row. The comparison concerns coefficient mass alone and leaves binary proof length open.
