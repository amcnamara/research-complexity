# Diagonal scores after a common addition

**Independent CHECK of `pr-cycle` at `9edbcfc124ff54d96aa41042e2ee296497e82476`, [slack](../../../../../../OBLIGATIONS.md).** This review covers [switches, §§1–3](../pr-cycle/switches.md) and the ordered table in [cycles, §2, (5)](../pr-cycle/cycles.md). The two experiments choose their additions separately.

1. **Universal ceiling confirmed.** One addition costs $`4n(n-1)`$ extra inequalities across both lifts. On those bodies $`P(A)\le4n(n-1)`$ for every finite pooled family of ordinary register switches, including after arbitrary lift replacements.
2. **Exact realization confirmed.** For each allowed $k$, the pinned product lifts cost $`a+b+4k+6`$ in total. One physical row pays a unit on each of $k$ disjoint intervals, $`K_{ef}=1`$ everywhere and $`P(A)=k/(2+(k-2)/k)`$. An independent construction below stays within budget at $`a+b+4k+3`$. This is an existence statement for supplied lifts and choices.

Neither result requires a cheap initial pair. The ceiling concerns the [diagonal test](../../../../SPRINT.md#b-test-whole-rank-one-contributions) on the altered bodies. It does not bound the full nonnegative rank from above or force an improved unrestricted lower bound.

For start price $`w_e`$ and fixed negative end output $`q_f`$ put $`A_{ef}=d_{w_e}^{Q'}(q_f)`$, with the gap defined below. For positive diagonals, $`K_{ef}=\min(1,A_{ef}A_{fe}/(A_{ee}A_{ff}))`$. The score $`P(A)`$ maximizes $`\sum_e x_e`$ over $`x\ge0`$ subject to $`\sum_e x_e U_{ee}/A_{ee}\le1`$ for every entrywise $`0\le U\le A`$ of rank at most one. Single diagonal entries give $`x_e\le1`$, so the closed feasible region is compact.

**Prior exposure and test.** I previously reviewed the historical register experiment in `pr-check`. I had seen the sprint brief, opening assignments, some commit titles, the three-cycle control and the definitions of both scores. I had not read the new proof or verdict. I froze tests for amplification by earlier prices, ties, a strict subset ending mask, asymmetric old gaps, the shared unit payer and sharpness on odd and even orders. After pinning and before reading the proof, I recorded the weight-two segment, the ordered reciprocal table and the alternative simplex construction. The segment and table coincide with choices in the parent. The running-maximum proof of the optimum and the second positive lift below are independent checks.

## 1. The ceiling on every selection

Let $`d_w^S(q)=w\cdot q-\min_{p\in S} w\cdot p`$. For every nonempty real polytope $Q$ take any real lifts of $Q$ and $`R=Q+C_n`$ with $a,b$ inequalities, affine outputs and free equations. A product lift projects by adding the two outputs. Gaps of a sum equal sums of gaps on **any** decomposition, at all real prices. In particular every decomposition of a winner consists of winners. These facts use bounded projected polytopes and allow unbounded fibers.

Use $`d=2\lfloor n/6\rfloor`$, $`m=\lfloor n/3\rfloor`$, $`r=\lceil\log_2(d+1)\rceil`$ and $`t=\lfloor n/(3r)\rfloor`$ with the ordinary disjoint, uncomplemented bit placements of the statement. Write

```math
 z=\sum_{i\in X}x_i-u_h,\qquad F_j=z(z+1)/2-zy_j,\qquad G=z^2.
```

All readings use bit-square reduction. Take $`M\ge1`$ at least the maximum width of $Q$ under any elementary $`F_j`$ over all placements, masks, stages and payload orders. This finite maximum excludes the unbounded cumulative scale choices. With $`E_\ell,E_{\ell i}`$ denoting singleton and unordered pair coordinate vectors, use

```math
 Z=\sum_{\ell\ne i}[0,M g_{\ell i}],\qquad g_{\ell i}=E_\ell+E_{\ell i}.
```

The ordered labels matter. Each interval has two bounds. The supplied lifts of $`Q'=Q+Z`$ and $`R'=R+Z`$ thus have sizes $`a+2n(n-1)`$ and $`b+2n(n-1)`$. The all-price support difference is unchanged.

**Extreme scales.** For switch $e$, take start and end masks $X,Y$ at their shared prefix. The retained end data hit $X$ once and avoid $Y$, so there is an $`i\in X\setminus Y`$ even for $`Y=\varnothing`$. Let $`\ell`$ be the fresh register bit of weight two, available for sufficiently large $n$. Earlier stages vanish on $`g_{\ell i}`$. The singleton coefficient from $`(-2)(-2+1)/2`$ is one and the pair coefficient is $`-2\mathbf1_{\{i\in X\}}`$. Hence every current payload reading has value $`-1`$ there at the start and $`+1`$ at the end, independently of the two paying substeps. The closure has values zero and four respectively.

Write the start price as $`w_e=\alpha w_0+\sum_j c_j F_j(X)`$ through its paying substep, where $`w_0`$ is the preceding stage's closing price or zero, the coefficients are positive, and $`c_e=\sum_j c_j`$. Thus $`w_e\cdot g_{\ell i}=-c_e`$. The first end reading forces the segment parameter to zero in every terminal decomposition, because the legal cumulative prices implement successive minimization.

Fix **once per column** $f$ a decomposition

```math
 q_f=p_f+M\sum_{\ell\ne i}s_{f,\ell i}g_{\ell i},
 \qquad p_f\in Q,\qquad 0\le s_{f,\ell i}\le1.
```

The old part $`p_e`$ of the end winner and any old part of a start winner both minimize $`w_0`$ on $Q$. This follows from nesting of winning faces on $Q'$ and the summand identity. Comparing those old points cancels $`\alpha w_0`$ exactly. The remaining difference is bounded by $`M c_e`$ even with ties and arbitrarily large earlier scales. In particular

```math
 0\le S_{ee}=d^Q_{w_e}(p_e)\le M c_e .
```

**Full table.** Write $`b_{eg}=w_e\cdot g`$ and $`a_+=\max(a,0)`$. On all crosses the single choice of columns gives

```math
 A_{ef}=d^Q_{w_e}(p_f)+B_{ef},\qquad
 B_{ef}=M\sum_g\big((b_{eg})_+s_{fg}+(-b_{eg})_+(1-s_{fg})\big).
```

The forced segment contributes $`M c_e`$ on the diagonal. Hence $`0\lt A_{ee}\le2B_{ee}`$. Each of the $`2n(n-1)`$ individual nonnegative products in $B$ is dominated by $A$ on **every** entry. Sum its defining tests for any feasible weights $x$ to obtain

```math
 \sum_e x_e\le2\sum_e x_e B_{ee}/A_{ee}\le4n(n-1).
```

Nothing requires joint choices of layouts, scales or prefixes across switches. Within each switch the siblings must have the stipulated common prefix and placement. The calculation covers even these sibling losses without testing positive retention. Any new lifts on the same bodies only change which switches are available. Replacement costs count at their actual sizes, while the stated budget is for the supplied construction. Doubling the products can overpay the crosses.

## 2. Exact score without a cycle sufficiency assumption

For $`3\le k\le\binom{\lfloor d/2\rfloor}{2}`$ put $`\varepsilon=1/k`$ and set

```math
 T_{ij}=\begin{cases}
 1&i=j,\\[0pt]
 \varepsilon&i\lt j,\\[0pt]
 1/\varepsilon&i\gt j.
 \end{cases}
```

We will realize $`A=LT`$ for $`L\gt0`$. The pair products give $`K_{ij}=1`$ including the diagonal. Scaling the matrix and every allowed atom by $L$ preserves all diagonal shares. A nonzero nonnegative rank-one matrix factors as $`uv^\top`$ with nonnegative factors by taking a positive pivot and its row and column. Include the zero product too.

**Lower certificate for the score.** I get the sharp trace bound directly. Normalize a nonzero product dominated by $T$ so $`\max_i u_i=1`$. Then $`v_i\le1/\varepsilon`$. Read the indices in increasing order. Start the running maximum at $`s=\varepsilon^2`$. At the current index put $`u=u_i,v=v_i,s'=\max(s,u)`$. The entire earlier part of this column implies $`sv\le\varepsilon`$, including the initial value by the cap on $v$. Define

```math
 H(s)=\min(s/\varepsilon,s+1-\varepsilon).
 \qquad uv+H(s)\le\varepsilon+H(s').                         \qquad (1)
```

For $`u\le s`$ this follows directly. For $`u\gt s`$ check the two branches of the minimum on the right.

* The bound $`(u-s)v\le(u-s)/\varepsilon`$ handles the first.
* If $`v\le1`$, use $`(u-s)v\le u-s`$ for the second. If $`v\ge1`$, both $`uv`$ and $`s/\varepsilon`$ are in the unit interval. Their sum is at most one plus their product, and that product is at most $u$ since $`sv\le\varepsilon`$. This gives $`uv+H(s)\le1+u`$.

Now $`H(\varepsilon^2)=\varepsilon`$ and $`H(s)\le2-\varepsilon`$ throughout. Telescoping (1) bounds every trace by $`D_k=2+(k-2)\varepsilon`$, including zero. Thus $`x_i=1/D_k`$ is feasible.

**Matching upper certificate.** Take any two indices $`a\lt b`$ and the factors

```math
 u_i=\begin{cases}\varepsilon^2&i\lt a,\\[0pt]\varepsilon&a\le i\lt b,\\[0pt]1&i\ge b,\end{cases}
 \qquad
 v_j=\begin{cases}1/\varepsilon&j\le a,\\[0pt]1&a\lt j\le b,\\[0pt]\varepsilon&j\gt b.\end{cases}
```

They pay one at $a,b$ and $`\varepsilon`$ elsewhere. Every upper entry is at most $`\varepsilon`$ by checking the three column ranges. Every lower entry is at most $`1/\varepsilon`$. Take $a,b$ at the two largest weights. With $`W=\sum_i x_i`$ the constraint gives

```math
 1\ge\varepsilon W+(1-\varepsilon)(x_a+x_b)\ge D_k W/k.
```

This proves $`P(T)=k/D_k`$. At $`k=3`$ the value is $`9/7`$ and at $`k=4`$ it is $`8/5`$. The ordered triple has increasing cycle product $`\varepsilon`$, distinct from a triangle with all three forward entries $`\varepsilon`$.

## 3. Geometry and the one paying inequality

Choose $k$ distinct two-element start masks $`X_i`$ in the first half of the data and $k$ distinct two-element end masks $`Y_j`$ in the other. Use $`F_1`$ at the root for all selected prices and empty masks at later stages. Let $`w_i=F_1(X_i)`$. Take the first register one, later registers and spares zero, and payload $`e_1`$. Write $`c_0`$ for the target column with empty data and $`c_j`$ for that with just one data bit from $`X_j`$. The latter avoids $`Y_j`$ and hits $`X_j`$ once. All these first target minima are zero. Indeed $`F_j=(z-y_j)(z-y_j+1)/2`$ is nonnegative on binary words and the zero word attains zero.

First choose terminal points of the old $Q$ by successive minimization on these histories, denoting end points by $`q_j^0`$. Legal cumulative scales can be chosen afterwards by taking a large enough multiple at each node for all the finitely many projected polytopes, including the factors. This preserves the chosen optimizing faces. Define

```math
 \Delta_{ij}=d^Q_{w_i}(q_j^0),\qquad
 L\ge\max_{i,j}\frac{1+\Delta_{ij}}{T_{ij}},\qquad
 v_j=\sum_i(LT_{ij}-\Delta_{ij})E_{X_i}.
```

Here $`E_{X_i}`$ is the data pair coordinate. Each selected start reading sees just its own such coordinate, with coefficient one on a payload reading and two at closure. Selected ends see none. This subtraction is essential for exactness even when all the old losses are bounded.

### Check of the pinned product lift

Use the parent's addition

```math
 Z_0=[0,c_0]+\mathrm{conv}\{0,v_j,v_j+c_j-c_0:1\le j\le k\}.
```

A simplex with $`2k+1`$ labels and one interval costs $`2k+3`$ inequalities on each side. The lift sizes are $`a+2k+3`$ and $`b+2k+3`$. On every selected start each $`v_j`$ scores at least one throughout stage one. Subtracting $`c_0`$ costs at most one on each elementary reading and $`c_j`$ has nonnegative score. At any end, $`c_j,c_0`$ have the same scores and $`v_j`$ has score zero. All later elementary readings vanish on these columns. Zero therefore wins on all these paths, and the label $`v_j`$ also wins on end path $j$.

Use interval parameter zero and hull label zero at the negative starts and label $`v_j`$ at negative end $j$. For each end choose its old lift and this label once. On the entire table,

```math
 q'_j=q_j^0+v_j,\qquad A_{ij}=\Delta_{ij}+w_i\cdot v_j=LT_{ij}.
```

At a start lift the old terminal point plus the zero word in $R$, with interval parameter one and label zero. At end $j$ lift $`q_j^0+0`$ in $R$, with interval parameter one and label $`v_j+c_j-c_0`$. This projects to $`q'_j+c_j`$. For every selected first price the interval coefficient is one. The product dual on $R'$ has multiplier one on its lower bound. Its slack on all the chosen positive columns is one. This keeps a **single** physical source above $`1/(2b')`$ regardless of the old lift. At start $i$ the negative simplex multiplier on label $`v_i`$ is at least one and its slack at end $i$ is one, so that row alone can take the unit demand.

If positive outputs coincide, any one of the prescribed preimages with interval parameter one keeps all these payments. The negative ends have distinct table columns and cannot coincide with a selected negative start winner since all entries are positive. Keep one preimage per output and complete the other columns by arbitrary feasible preimages. Break multiplier ties in the order $`X_1,Y_1,\ldots,X_k,Y_k`$. All other first masks also have interval coefficient one. At any later substep a disjoint probe wins its earlier first price. Its first reading has either $`z=-1,y_1=0`$ or $`z=0`$ by the earlier register count. This forces zero slack on the interval lower bound. Thus other masks can follow the selected pairs and the $k$ half-open intervals are disjoint.

### Independent check with a different positive lift

Use the simplex on $`0,h_1,\ldots,h_k`$ where $`h_j=v_j-E_{Y_j}`$. Every selected start strictly prefers zero. Each end $j$ strictly prefers $`h_j`$ since its own score is minus one, others zero. These choices persist through closing and all later stages. The first-price table is unchanged. The end simplex coordinate again has capacity at least one at its paired start.

In the positive product lift with projected point $p$, add a scalar $s$ and exactly the following inequalities for the $`2k`$ selected first prices $w$.

```math
 s\ge0,\qquad s\le d_w^{R'}(p)\quad\text{for each selected }w.
```

Every gap is affine in the output. The extra inequalities preserve the entire projection since $`s=0`$ is always feasible. The negative lift costs $`a+k+1`$ and the positive lift $`b+k+1+2k+1`$. At a selected price, multipliers one on the lower and corresponding upper bound decompose the gap exactly. Other prices may use the original product dual.

Fix the same simplex label as the negative column and use the old terminal point plus the probe in $R$. For a start translate using $`c_0`$ every selected target gap is one. For an end translate with $`h_j+c_j`$ added to $`q_j^0`$, every selected end target gap is one, while at every start the simplex gap alone is at least one. Therefore $`s=1`$ is feasible on every chosen positive column simultaneously. Each own gap is exactly one. Use these fixed preimages across prices. The lower multiplier is one for all selected prices and can be zero elsewhere. The same tie order realizes disjoint intervals and unit demands at total cost $`a+b+4k+3`$. Neither witness construction requires a replacement lift to retain this source.

## 4. Coverage and limits

The diagonal functional is a restriction of [Fawzi and Parrilo, 11 April 2014, v1, Theorem 1 and (4)–(7)](https://arxiv.org/pdf/1404.3240v1#page=4). For the nonnegative orthant their atoms are precisely the entrywise dominated nonnegative matrices of rank at most one. They allow all linear functionals bounded above by one on these atoms. Here the coefficients are nonnegative and supported on the diagonal. The two geometric constructions and this exact restricted optimum require separate arguments.

I compared only the specified immutable parent locally. Public semantic search and academic references and citations for `arxiv:1404.3240` and `doi:10.1007/s10107-015-0937-7` covered the November 10, 2026 CS snapshot, July Crossref links and arXiv updates through December 29. The [publication record](https://arxiv.org/abs/1404.3240) links the 2016 journal version. I checked theorem numbering in v1. Citation coverage is partial and priority remains open.

* [Segments.lean](Segments.lean) proves prefix cancellation and the pooled diagonal bound from the width estimate, fixed-column decomposition and forced sign and setting. [Score.lean](Score.lean) proves the step inequality, trace bound, two-entry construction and exact optimum for nonnegative product tests, all finite linear orders of size at least two and $`0\lt\varepsilon\le1`$. All six printed declarations use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 at trust zero. Geometry, dual witnesses, identification of rank-one products and budgets are hand proofs.
* [replay.py](replay.py) recovers coefficients by evaluating words of weight one and two. At $`n=24`$ it pools 18 sibling losses across three layouts, both stages, varying paying substeps, large integer scales, strict subsets, empty end masks and fractional settings on free segments. It checks all 324 crosses by direct evaluation and segment sums. Three later diagonals have positive old losses. This tests the superset of sibling losses, without positing a positive payer for that control.
* For $`k=3,4,5,6`$ it checks both supplied payers on a point and an asymmetric old simplex. The 344 selected crosses include tests of all positive gaps on fixed translated columns, negative caps and the explicit two-entry products. Omitting the correction for old gaps actually gives $`K_{12}\lt1`$ on each asymmetric example. I also replayed the parent's three printed declarations in `Cycles.lean`, `cycles.py` and `switches.arbitrary_crosses` from the pin.

A point has no original negative loss. Common addition can introduce such losses while preserving the difference at every price. The obstruction is specific to ordinary placements on the supplied bodies. General encodings, the remaining old losses in a full factorization and the price of changing bodies remain outside these conclusions. No verdict is given on the other claims in the pinned directory.

### Replay from the repository root

Use the matching Mathlib build for the pinned Lean toolchain.

```sh
set -eo pipefail
ticket=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-check-02
python3 -B "$ticket/replay.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Segments.lean Score.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$f"
  done
)
node graph/github_math.cjs "$ticket/review.md"
rev=9edbcfc124ff54d96aa41042e2ee296497e82476
parent=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cycle
python3 -B - "$rev" "$parent" <<'PY'
import subprocess, sys, tempfile
from pathlib import Path
rev, parent = sys.argv[1:]
with tempfile.TemporaryDirectory() as tmp:
    for script in ("cycles.py", "switches.py"):
        data = subprocess.check_output(["git", "show", f"{rev}:{parent}/{script}"])
        (Path(tmp)/script).write_bytes(data)
    subprocess.run([sys.executable, "-B", "cycles.py"], cwd=tmp, check=True)
    subprocess.run([sys.executable, "-B", "-c", "import switches; switches.arbitrary_crosses()"],
                   cwd=tmp, check=True)
PY
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 git show "$rev:$parent/Cycles.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
```
