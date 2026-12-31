# Independent review of the two forbidden intersection sizes

**Confirmed for all four assigned lower-bound claims. The unrestricted cubic decision stays open.** I used the complete default pin of [sf-replace](https://github.com/amcnamara/research-complexity/tree/ba1f3c98beb0491b36d004ae501880be24c03624/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace) at `ba1f3c98beb0491b36d004ae501880be24c03624`. The eight files and the [result record](https://github.com/amcnamara/research-complexity/blob/ba1f3c98beb0491b36d004ae501880be24c03624/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/results/sf-replace.json) agree with all nine recorded hashes. This verdict concerns [the two-level argument](https://github.com/amcnamara/research-complexity/blob/ba1f3c98beb0491b36d004ae501880be24c03624/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace/pairs.md) at that revision. It does not cover the separate one-level theorem, facet status, or other unassigned consequences.

**Independence.** Before freezing I had checked the starting block calculation and the mixed section, translated slack and Fourier claims in this run. I had seen the brief, opening summaries, shared program records, earlier grouped, entropy, padding, orientation and shifted disjointness arguments, filenames and search snippets. I did not recall seeing the proof of this density inequality or its constants before the freeze. My test targeted concentration on repeated directions, dependence after conditioning, group collisions and minima, and singular positive semidefinite blocks. I used a separate estimate on the dimensions remaining after all selections, and tested both a weaker hit condition and a stronger pointwise mask comparison.

## 1. Subspaces

**Confirmed for every integer $`m\ge1`$.** Allow arbitrary subspaces $`Y_B`$ of the same real space of dimension $d$, one for each subset of $`[2m]`$. Take $`S_A`$ to be their sum over columns meeting $A$ in exactly one or two labels. For the fraction $p$ of all $`3^{2m}`$ ordered disjoint pairs with $`Y_B\not\subseteq S_A`$,

```math
 p\gt0\quad\Longrightarrow\quad \frac{m^2}{288}\le d+5m\log_2(1/p).
```

[The independent calculation](density.md) gets coefficient four in place of five. It combines the two moment estimates before conditioning on success. Here are my checks of the **pinned proof's own constants and exposures**.

* Given the revealed row and union of word and mask, an eligible endpoint is inside with probability $`1/3`$. Eligibility has unconditional probability $`1/4`$ per label. Conditional independence across the disjoint edges of a fixed matching therefore gives the inverse moment factor $`1-(1/16)(1/9)(1/2)=287/288`$ after averaging eligibility. Jensen gives the asserted direction when replacing matching errors by their average. It would be unjustified to take the hidden bits independent after conditioning on success.
* Let $`q=\log_2(1/p)`$. A nonnegative weight of mean at most one has conditional mean at most $`1/p`$ on success. For positive weights Jensen bounds the conditional mean of their binary logarithms by $q$. Thus the inverse moment forces $`\mathbb E[F+M\mid E]\ge m^2\log_2(288/287)-mq`$, with $`E,F,M`$ as in the [sampling check](density.md#sampling-and-the-inverse-moment).
* In the left exposure the capped gain is determined before the bit, selected gains cost at most $d$ by telescoping, and the multiplier has mean at most one since $`(u+2/u)/3\le1`$ on $`[1,2]`$. Hence the conditional expected charge on left zeros is at most $`d+mq`$. At a left zero with charge below $m$, the dimension gain after all selected left spaces can only decrease. A selected right test spends at least one dimension, while a marked outside pair must be a tested zero since all selected spaces lie in $`S_A`$. This last point needs both hit levels. At cap $m$ the entire incident count is already covered. Summing the separate right log estimates over the $m$ indices costs at most another $`mq`$, with no joint independence assumption.
* The forbidden matching uses the mask and visible bits alone. Each of its edges excludes a double one of probability $`4/9`$. The tag injection compares mask averages at fixed successful words. This gives $`\mathbb E[M\mid E]\le mq/\log_2(9/5)`$. Together the costs total at most $`(3+1/\log_2(9/5))mq\le5mq`$. The logarithm bounds follow from $`(9/5)^2\gt2`$ and $`(1+1/287)^{288}\ge1+288/287\gt2`$.

## 2. Lists of spaces

**Confirmed for every fixed list of at most $`2^{m/5760}`$ spaces of real functions on all columns, each of dimension at most $`m^2/576`$.** Evaluation at a column is a vector in the dual. Its span escapes the sum of the hit spans precisely when a function vanishing on all the hit columns is nonzero on the chosen column. A zero evaluation cannot witness the event. The density inequality implies $`p\le2^{-m/2880}`$ for each space, including zero coverage. Summing gives a fraction at most $`2^{-m/5760}`$. The function and space can both vary from cell to cell. The list itself is fixed. For instance, once $`m\ge24`$, a space chosen afresh after seeing $B$ could just span its point indicator.

## 3. Payments for arbitrary replacements

**Confirmed for every fixed choice in the question.** Let $`n\ge2`$, $`m=\lfloor n/2\rfloor`$, $`D=n(n+1)/2`$, and $`C_n`$ the hull of word images $`v(x)`$ of singles and distinct unordered pair products. Fix any nonempty real polytope $`Q\subseteq\mathbb R^D`$ and any real lift of $`R=C_n+Q`$ with $b$ physical inequalities. All inequalities are counted, with free equations, affine output and possibly unbounded fibers.

For each nonempty $`A\subseteq[2m]`$ the linear price $`w_A`$ on word images has score $`2t-2\binom t2=3t-t^2`$ at $t$ hits. Its support on $`C_n`$ is two, attained even for singleton $A$ since one hit suffices. Choose any maximizing $`q_{g(A)}`$ in $Q$. For each chosen group $g$ and $`B\subseteq[2m]`$ fix any common preimage of $`v(1_B)+q_g`$, setting remaining bits to zero. Denote the raw nonnegative slack vector by $`s_{gB}`$.

Here the only lift input is finite-dimensional LP strong duality. On a lift $`Fy\le f`$, $`Jy=j`$, with output $`Ly+c`$, any optimal dual multipliers $`U_A\ge0`$ and unrestricted $`z_A`$ satisfy

```math
 L^\top w_A=F^\top U_A+J^\top z_A,\qquad
 h_R(w_A)=w_A^\top c+f^\top U_A+j^\top z_A .
```

The primal optimum is finite and attained since the output is the polytope and each maximizing output has a preimage. Subtracting the score at any chosen preimage cancels the equation terms. Additivity of support gives **for every group**, writing $`t=|A\cap B|`$,

```math
 U_A^\top s_{gB}=(t-1)(t-2)+h_Q(w_A)-w_A^\top q_g .
```

At $`g=g(A)`$ the last difference vanishes, including at ties. Fix one word with $`t=1`$. Each term of the nonnegative sum at that word is zero. Thus every coordinate with $`U_{A\ell}\gt0`$ has minimum slack zero over these words at this group. A zero multiplier contributes zero either way. Subtracting the specified coordinate minima therefore leaves **every individual payment** unchanged in its own group, even if the same group serves different rows. A positive minimum at another group has no bearing on this step.

Let $`P_\ell(A,B)=U_{A\ell}Y_{\ell,g(A)B}`$ with either allowed convention, and zero on the empty row. Each matrix is zero at every one- or two-hit cell. Their sum on disjoint cells with nonempty row is two. List the row spaces of all matrices of ordinary real rank at most $`m^2/576`$. A positive contribution from any such matrix witnesses coverage by its row function. Consequently whenever $`b\le2^{m/5760}`$, outside a fraction at most

```math
 2^{-m/5760}+(2/3)^{2m}
```

of all ordered disjoint pairs, **every** positive contribution comes from a matrix of ordinary rank strictly greater than $`m^2/576`$. The second term removes the empty row, with $`2^{2m}`$ possible columns. Every fixed polynomial width bound fits eventually. The same numerical bound works for all allowed choices, each with its own exceptional cells. No simultaneous exceptional set across different lifts or selections is asserted.

## 4. Positive semidefinite block count

**Confirmed for all sufficiently large $m$, in particular $`m\ge16`$.** Suppose that for all $`|A|\ge2`$ and all $`B\subseteq[2m]`$,

```math
 (|A\cap B|-1)(|A\cap B|-2)=\sum_i \mathrm{tr}(X_{i,A} Z_{i,B})
```

with real symmetric positive semidefinite matrices of order at most $`m^2/576`$ in each block. The order can vary across blocks. If $`X=L^\top L`$ and $`Z=M^\top M`$, cyclicity gives $`\mathrm{tr}(XZ)=\|LM^\top\|_F^2`$. Hence the trace is nonnegative and it vanishes exactly when $`\mathrm{range}(Z)\subseteq\ker X`$. This includes singular factors and requires no commutation.

For each block take $`Y_B=\mathrm{range}(Z_{i,B})`$. Every hit range lies in $`\ker X_{i,A}`$ because the total there is zero. At every retained disjoint cell a positive block trace is necessary, so that block witnesses $`Y_B\not\subseteq S_A`$. [Blocks.lean](Blocks.lean) proves this implication directly for varying orders. Each block defines its column subspaces on the full set of words, so Section 1 applies on the original disjoint law even though the representation omits some rows.

Deleting rows of size zero and one costs fraction $`(1+m)(2/3)^{2m}`$ by counting $`2^{2m}+2m\,2^{2m-1}`$ cells. For $`m\ge16`$ this is at most $`17/2^{16}\lt1/720`$, since $`(1+m)2^{-m}`$ decreases. Yet $`1-2^{-m/5760}\ge1-2^{-1/360}\ge1/720`$ by the chord bound $`2^{-x}\le1-x/2`$ on $`[0,1]`$. The remaining fraction exceeds $`2^{-m/5760}`$. Summing the Section 1 bound over at most $`2^{m/5760}`$ blocks is impossible. The count must therefore be **strictly greater**.

## 5. Verification coverage

* [Residual.lean](Residual.lean) proves `TwoHits.at_one` and `TwoHits.final_residual` for actual finite-dimensional subspaces under independent selections. The application to the two sides and the geometric mean over the shared right bits are checked by hand.
* [Moments.lean](Moments.lean) proves `TwoHits.density` from two bounds on weighted means and two exponential moment bounds, with the logarithms evaluated in the proof. `TwoHits.list_bound` verifies the finite union on the stated dimension and list thresholds given the single-space inequality. Hand steps include the matching estimates, identifying the uniform disjoint distribution, the conditioning that supplies the moments and the evaluation map.
* [Blocks.lean](Blocks.lean) proves `TwoHits.trace_kernel` and `TwoHits.block_witness`. The deleted-cell count, application of the subspace theorem to these ranges, the duality argument for the lift and the passage to ordinary row ranks are hand checks.
* [adverse.py](adverse.py) checks the outside moment on all 1,296 two-by-two arrays drawn from the zero space, four distinct lines and their plane, including repeated directions. Among 20,736 array and selection pairs, omitting two-hit spaces breaks the needed containment in 804 cases. The inside check tests all 65,536 success families on four labels and 81 mask and visible-word classes per family. There are 215,040 failures of the stronger pointwise comparison. The required weighted comparison holds throughout, strictly in 65,044 families. These exact tests exercise the proof steps at small sizes.
* Pinned replays passed. [Pairs.lean](https://github.com/amcnamara/research-complexity/blob/ba1f3c98beb0491b36d004ae501880be24c03624/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace/Pairs.lean) checks the mask injection, cyclic averaging, adaptive multiplier and the final combination given estimates. [Support.lean](https://github.com/amcnamara/research-complexity/blob/ba1f3c98beb0491b36d004ae501880be24c03624/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace/Support.lean) checks five separate one-level lemmas. [check_pairs.py](https://github.com/amcnamara/research-complexity/blob/ba1f3c98beb0491b36d004ae501880be24c03624/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace/check_pairs.py) checked 287,928 weighted outcomes with three cases of positive miss mass. [check.py](https://github.com/amcnamara/research-complexity/blob/ba1f3c98beb0491b36d004ae501880be24c03624/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace/check.py) checked 335,916 one-level outcomes and 8,192 successful mask cases. I used the single-level files for replay and comparison only.
* Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, reported only `propext`, `Classical.choice` and `Quot.sound` for the six new and nine pinned declarations printed. There is no claim of end-to-end formalization.

To replay from the checkout root use the following commands. The Python import and Lean standard input for the parent both use only the cited revision.

```sh
set -eo pipefail
rev=ba1f3c98beb0491b36d004ae501880be24c03624
parent=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-check-03
python3 -B "$d/adverse.py"
python3 -I -B - "$rev" "$parent" <<'PY'
import sys, subprocess, types
_, rev, parent = sys.argv
def source(name):
    loc = rev + ":" + parent + "/" + name
    return compile(subprocess.check_output(["git", "show", loc]), loc, "exec")
module = types.ModuleType("check")
sys.modules["check"] = module
exec(source("check.py"), vars(module))
module.main()
exec(source("check_pairs.py"), {"__name__": "__main__"})
PY
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --version
  for f in Support.lean Pairs.lean; do
    git show "$rev:$parent/$f" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
  for f in Residual.lean Moments.lean Blocks.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f"
  done
)
```

## 6. Comparison and decision

No extra geometric or regularity premise is required. The arguments use elementary finite probability and linear algebra, the real positive semidefinite Gram identity and standard finite-dimensional LP strong duality. I used no external research theorem for the bounds.

The [earlier triple argument](https://github.com/amcnamara/research-complexity/blob/b712922c76912b4cec0f91cb2c33fa5a62b6f04b/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-003313-triples.md) allowed some one-hit loss and a magnitude bound on two and three hits. It forced $`\Omega(n^2/\log^2 n)`$ rank in some payment under its polynomial bounds. The present claim uses two exact zero levels and controls all positive contributions outside a small exceptional set, with no bound on larger intersections.

[Kaibel and Weltge, v6, 25 February 2016, Theorem 1 and its proof](https://arxiv.org/pdf/1307.3543v6#page=3) use a disjoint-pair cover for ordinary lifts ([journal](https://doi.org/10.1007/s00454-014-9655-9)). [Fawzi and Parrilo, v1, 11 November 2013, Theorem 1](https://arxiv.org/pdf/1311.2571v1#page=3) and [Section 2.5](https://arxiv.org/pdf/1311.2571v1#page=11) treat fixed block order $d$ via one forbidden intersection size. Their exponential base $`(1-3^{-d})^{-1/d}`$ approaches one as $d$ grows. That estimate does not give the stated count for orders proportional to $`m^2`$. [Hunter, Milojević, Sudakov and Tomon, v1, 20 November 2024, Section 1](https://arxiv.org/pdf/2411.13510v1#page=2) study disjoint densities in set families and low-rank matrices. Here the column subspaces are arbitrary, and separation can use a different witness at each cell.

I checked the programs and cumulative indexes by lexical and semantic search, searched titles and abstracts for disjoint support, low rank, payments and semidefinite blocks, and compared primary statements. Academic reference and citation searches used the three arXiv identifiers and their journal or arXiv DOI records. The 31 December 2026 search included arXiv 316 updated through 29 December, S2AG CS v2 of 10 November, July Crossref matches and selected OpenAlex updates on 30 December. The cumulative index was stale. Outgoing references were sparse, the CS graph lacked a corpus ID for the Hunter et al. paper, and I did not establish separate journal versions for that or the Fawzi–Parrilo preprint. **Priority is open.**

**Unrestricted decision.** The row group can change the word profile of a single physical inequality, so its ordinary payment rank need not count distinct inequalities. In particular the common visible quadratic functions fit in dimension at most $`D+1`$. These tests give no requirement for linearly many disjoint sets of quadratic size or another bound charging that reuse to physical cost. Also, a translated payment need not have the fixed column factors required of a positive semidefinite block. The [recourse obligation](../../../../../../OBLIGATIONS.md) and [cubic decision](../../../../SPRINT.md) remain open.
