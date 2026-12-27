# How much table coverage forces extra gates?

**CHECK · [redesign](../../../../../../OBLIGATIONS.md) · confirmed in all four directions.** The claim is the revised pair of costs in the [published result](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-missing-wires.json). The earlier conjecture that both costs have the exact deterministic order fails.

For an integer $`n\ge1`$ set $`h=2^n`$ and take an integer $`0\le s\lt h`$. Put

```math
u=\lfloor\log_2(s+1)\rfloor,\qquad B=2^u,\qquad m=n-u,\qquad
b=\min\{j\in\mathbb Z_{\ge0}:n\le 2^j\max(1,m)\}.
```

| Cost | Upper verdict | Lower verdict |
|---|---|---|
| Exact deterministic $E$ | Confirmed, $`E\le(8+2m)h-4`$ | Confirmed, $`(1+m)h\le6003E`$ |
| Pointwise public coins $U$ | Confirmed, $`U\le36h(1+m/(1+b))`$ | Confirmed, $`(1+b+m)h\le6003(1+b)U`$ |

**Scope.** Return $`[x=i]V_i`$ for every pair of $n$-bit addresses and every binary table of length $h$. A seed fixes a finite acyclic branching program with one binary wire query at each nonterminal and no outside state. Every path reads all address wires and at least $h-s$ table wires, with no repeats. Orders can depend on answers, with no layer or run bound. Descriptions are free. Count all gates including terminals, maximized over seeds. For public coins require success with probability at least $`2/3`$ on each input fixed before the independent draw.

**Review record.** I checked all 21 files at `a66bf941472ee92715a34b725cf758d95d13d45d` for [sb-missing-wires](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/README.md) with `git show` against the immutable SHA-256 list. The [lower proof](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/proof.md) and [constructions](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md) suffice. The script's five external Lean imports enter only its replay. The deductions here do not take other project results as premises.

**Prior exposure.** Returning reviewer with seventeen earlier checks through the grid menu, including address and table bounds, gate and interval arguments, public coins, prediction and related source searches. I froze the adverse test and exposure before reading this parent. My proposed merge test overlaps the parent's own small controls. The five-history test, entropy argument and two Lean files below are separate checks developed after disclosure.

## The first attempted failure

Fix a reachable vertex. Write $P$ and $S$ for the unions of wires on incoming prefixes and outgoing suffixes. Count a query at the vertex on its suffix. Every syntactic path can be run by prescribing its edge answers. Even under a rule stated for actual executions, a first repeated test could be reached by prescribing the earlier fresh replies, contradicting the rule. Thus prefixes and suffixes splice freely. In particular $`P\cap S=\varnothing`$. Every required address wire in $P$ occurs on **every** incoming prefix.

For actual prefix and suffix sets $A$ and $C$ and the whole wire set $W$, the exact budget is

```math
\lvert P\setminus A\rvert+\lvert W\setminus(P\cup S)\rvert+
\lvert S\setminus C\rvert
=\lvert W\rvert-\lvert A\rvert-\lvert C\rvert\le s.
\qquad (1)
```

The union of the exceptions over histories can be much larger. In [checks.py](checks.py) with $n=3$ and $s=1$, read $i$ and cell seven. Among cells zero through three omit $`(i+V_7)\bmod 4`$ except when $`i\ge4`$ and $`V_7=1`$, when all four are read. Merge before cell four. Five prefix sets occur, with four varying cells. A common depth or at most one varying cell would be false.

[Cut.lean](Cut.lean) proves (1), splicing, required-wire agreement, strict inclusion of pasts across a traversed edge and the table growth estimate. Its labelled walks forget answers. The hypotheses apply to all complete walks. Each edge adds its queried wire and possibly other wires, so assigning rank $`\lvert P\rvert`$ gives at most $s$ missing integers on a path in $`[0,L]`$ for $`L=h+2n`$. Replacing each terminal's past by $W$ preserves that count. For available ranks $`a\le t`$ the table past $R$ grows by inclusion and gains at most $t-a$ cells. This also holds beyond $L$ with a full terminal as a common endpoint, since the remaining table cells at $a$ number at most $L-a$.

## Lower bounds

Average over a uniform common address and an independent fair table. Pointwise success implies that **one seed** achieves at least $`2/3`$ on average. Fix it and let $N$ count reachable gates. A skipped target has unchanged path under its flip, giving half success across the pair. At least a third of diagonal runs query their target, so at least $`h/3`$ distinct table labels occur. This settles $`m\lt32`$. Also $`N\ge nh`$ suffices immediately. For the remaining cases put

```math
k=\lfloor m/2\rfloor,\qquad F=2^{n-k},\qquad
c=\begin{cases}0&\text{exact},\\[0pt] b&\text{public},\end{cases}
\qquad Q=2^{6+c}.
```

Here $`32s\le F`$ by $`s\lt 2^{u+1}`$, and $`F\ge n^2`$ by checking $n=32,33$ and doubling every two steps. The integer count in the parent's spoiled interval uses $`Q\mid F`$. Indeed $`2^b\le 2n/m`$ by minimality, so $`Q\le 128n/m\le 4n\le F`$ and both are powers of two. This fills the implicit divisibility step in the prose. [SparseTrace.left](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/SparseTrace.lean) explicitly uses divisibility.

### Charges near an address

Fix the table. For each index whose diagonal path tests its target, call that test the pivot and denote its rank by $p$. The target stays outside the table past through $p$ by suffix avoidance, then belongs forever. Let $G$ consist of these indices with a pivot at $`p\lt F`$ or an address test in $`[p-F,p)`$.

For each such index use scales $`d=F,2F,\ldots,h/2`$. Give each integer $`p+d\lt t\le p+2d`$ weight $`1/d`$. Compare the table pasts at $t$ and $`a=t-5d`$ when $`p\ge4d`$, using the root on the left otherwise. Deleting missing endpoints loses at most $`2s/d`$ per scale. For the root case the left endpoint is always present. The sets differ on the target and on at most $6d$ cells in total, since the rank difference is $5d$ or the root comparison ends before $6d$.

**Why exactness helps.** At a given vertex consider only indices still to be queried on their diagonal paths. Take two such prefixes for $i,j$. Complete both with identical fresh answers, filling remaining address positions from $i$. Repeat with cell $i$ toggled. The first required answer changes. If $j$ disagreed at any previously touched position in either address, the second pair could never be $`(i,i)`$, so its required answer could not change. Yet the two computations from the vertex agree for each completion. This uses the actual earlier set for each prefix, and exactness on mixed inputs. Thus if $z$ positions have been touched at most $`2^{n-z}`$ indices qualify. The bound need not hold for a single seed of a public program.

In the exact case pay directly for nonroot left endpoints with $`z\ge m`$. At most $B$ indices use such a vertex for a direct charge. Each index pays at most $`2/F`$ there by a geometric sum, since $`t=a+5d`$ is forced on each scale. Total direct charges are at most $2N$.

For the remaining nonroot left endpoints the next address rank $y$ exists before $p$, since $`a\le p-3d`$ and $`d\ge F`$. Delete if $`y-a\lt d/Q`$. For fixed $p,y$ this requires

```math
(3-1/Q)d\le p-y\lt4d,\qquad y+5d-d/Q\lt t\le y+5d .
```

Thus at most one dyadic scale and at most $`d/Q`$ integers are lost. In the exact case the next address belongs to the first $2m$ address queries since at most $`2(m-1)`$ were read before $a$. In the public case allow all $`2n\le2^{1+b}m`$. Each index therefore keeps, including direct charges, at least $`k(1-2s/F)-m/32\ge m/4`$.

On a fixed table the delay to the next address depends only on the left vertex. A remaining nonroot delay lies in $`[d/Q,4d]`$, leaving at most $`9+c`$ scales and one time per scale. Each right vertex costs its own rank once. Include root and auxiliary endpoint at every time through $`L+2h`$ since $`L+2h+1\le3(L+1)\le6N`$ by path length. The sum of endpoint counts is at most $`(22+c)N`$.

At each time each target occurs at most once by disjoint bands. Choose a heaviest comparison of weight $`1/d`$, erase every coordinate on which its endpoints differ and remove comparisons indexed by erased coordinates. This costs at most six. Identify the chosen endpoints, now identical on surviving coordinates. Each surviving comparison still separates its target and has no more differences than before. Iteration gives

```math
m\lvert G\rvert/4\le 2N+6(22+c)N,\qquad
m\lvert G\rvert\le560(1+c)N.
\qquad (2)
```

### An independent entropy check for the other targets

Fix a residue modulo $F$. Mark table vertices of that rank residue. Use only the first mark of each maximal table run on a path. From a given mark $v$ the table determines the next address vertex or terminal $J$, even if the path of interest never visits $v$. For a **proposed** exit $w$ put $`D_w=R(w)\setminus R(v)`$. For each index in this set, predict the continuation from $w$ on that diagonal address if $v$ is its first mark in the run. Otherwise remain silent.

Both the list and its guesses are fixed by the cells outside $`D_w`$. A prefix into $v$ is stable since all its table replies lie in $`R(v)`$. Apply the same argument in reverse to exclude new visits. A suffix from $w$ avoids $`R(w)`$. For the actual exit these guesses agree with the graph. Along a path the differences for used segments are disjoint by nesting. An omitted index may enter a difference, but no index is assigned twice.

The chosen exit can destroy fairness. In the five-history graph, $`V_4=0`$ leads immediately to an address gate, while $`V_4=1`$ reads cell five first and takes a different exit. Their masks are $`\{4\}`$ and $`\{4,5\}`$. The output is $`V_4`$. For period eight and the phase of the merge the choice alone predicts cell four perfectly. This deliberately biased seed tests the path argument alone.

Here is a check independent of the exponential moment calculation. Use natural logarithms and the parent's gains $5,-7,0$ for correct, incorrect and silent predictions. Fix $w$ and an outside assignment $o$. Put $`\rho=\Pr[J=w\mid V_{\overline{D_w}}=o]`$. For positive $`\rho`$ the originally uniform masked string becomes uniform on a fraction $`\rho`$ of its cube when we further condition on $J=w$. Its entropy loss is $`\ln(1/\rho)`$. For each guessed bit write $`1/2+\delta_j`$ for the conditional chance of being right. The chain rule and the fact that conditioning reduces entropy give

```math
\sum_j 2\delta_j^2
\le\sum_j\bigl(\ln 2-H_{\rm bin}(1/2+\delta_j)\bigr)
\le\ln(1/\rho).
```

The binary entropy deficit has value and derivative zero at the center and second derivative at least four, with endpoints by continuity. Unguessed bits can only add nonnegative deficits. Each expected gain satisfies $`12\delta_j-1\le36\delta_j^2`$ by squaring $`6\delta_j-1`$. Multiply by $`\rho`$, average over the outside values for this proposal, and then sum over exits. Concavity of $`z\ln(1/z)`$ including zero gives

```math
\mathbb E[\text{gain at }v]
\le18\sum_w\mathbb E_o[\rho\ln(1/\rho)]
\le18 H(J)\le18\ln N.
\qquad (3)
```

The averaging uses a different complement for each exit. There is no independence assumption after selection. The parent's exponential argument also works since $`\cosh t\le\exp(t^2/2)`$ by the power series.

Average over a uniform independent residue. At most $`N/F`$ marks occur in expectation. Unassigned skipped targets pair with their flips because the path, marks and actual exits stay fixed, for combined score $-2$. For an unassigned queried target outside $G$, the preceding $F$ ranks have no address. Every present rank there gives a phase with a mark in the same run before the pivot and hence an assignment. At most $s$ phases fail. Pay five for every unassigned index in $G$. The average score is at least $h$ by the chosen seed's success. Thus (2) and (3) imply

```math
h\le 2800(1+c)N/m+5hs/F+18N\ln(N)/F.
```

Use $`5s/F\le1/2`$, $`\ln N\le2n`$ and $`nm\le F`$ to get $`mh\le6000(1+c)N`$. Adding the linear bound proves both lower verdicts. In the public case only the chosen seed's diagonal average entered this calculation.

## Upper bounds

**Exact.** Paired address reads retain the prefix of $i$ and agreement, with two flag values and three gates per flag and prefix. This costs at most $`6(h-1)`$ gates. Use $2h$ target gates to save the answer even on disagreement. For each $`e=u,\ldots,n-1`$ scan the sibling of the aligned size $`2^e`$ block and forget its last block-number bit. Every cell outside the initial block occurs at its highest differing bit with $i$. Only $`B-1\le s`$ cells are skipped. The entering block number, saved answer and place in its sibling determine the gate. Each stage costs $`2(h/2^e)2^e=2h`$. Two terminals give the displayed bound, including $s=0$ and $s=h-1$.

**Public.** For $m=0$ or $`b\lt8`$ the exact bound suffices. Otherwise use the parent's parameters

```math
q=\lfloor b/4\rfloor,\quad T=q2^q,\quad p=\lceil m/q\rceil,\quad
g=qT,\quad C=pg.
```

Since $`q\le2^q`$, $`3q\le b-2`$, $`2^{b-1}m\lt n`$ and $`1+b\le9q`$, we have $`p\le m`$, $`C\le m2^{3q}\le m2^{b-2}\lt n/2`$ and $`(1+b)p\le1+b+9m`$. The first all-zero chunk of a fresh group of $T$ chunks of $q$ bits determines a child. Each successful class has fraction at most $`2^{-q}`$. All failures together have fraction $`(1-2^{-q})^T\le e^{-q}\le2^{-q}`$. Every child occurs because the groups are disjoint. After $p$ stages each leaf size is at most $`h2^{-pq}\le B`$.

Read each tested chunk of $x$ in full. On failure scan that child's cells and continue testing. After a success finish the current group for the checks and descend. After all failures descend to the final child. Induction on the stages shows that exactly the earlier leaves have been read when the selected leaf is reached. Finish $x$ and query $i$ in the selected leaf's prefix tree. A missing edge goes to the surviving child. Each step leaves a nonempty set, preserving $i$ if present. Read the representative's table bit. Save it if both parity checks are zero, saving zero otherwise. Scan all later leaves, sharing those final chains by saved answer. The only omitted cells are the other members of this leaf, including on unequal pairs.

[Redirect.lean](Redirect.lean) checks the candidate filtering and the error bound. Draw an independent uniform pair of binary coefficients for each position and share it across both addresses. Add the pair modulo two whenever the **actual input bit** is one, including on redirected edges. The sum is over the differing positions. For equal addresses the representative is correct and the sum vanishes. For unequal addresses take any one differing position. Among seeds giving a wrong answer its coefficient is determined by the others, since the sum must vanish. Overwriting that coefficient with an arbitrary pair injects wrong seeds times four choices into all seeds. Thus even for a fixed adversarial table the success is at least $`3/4`$. For example, redirecting address one into the first child for address zero can yield representative zero. Checking the representative instead of the true bits would accept this mismatch for every seed.

**Explicit inventory.** Let $`\ell`$ count leaves and $J$ internal bucket nodes. At a chunk bit keep a running zero flag and the two parity bits. Then $`TJ=\ell-1`$ and $`\ell\le2^C`$. The $x$ tests, completions of successful groups and final tails use at most $`8gJ+4nTJ+4n\ell\le16n\ell\le16h`$ gates since $`n\ge129`$ and $`C\lt n/2`$. The rejected children at a fixed stage are disjoint. Their scans use at most $4h$ gates per stage, each with a fixed next test or descent and four possible check values.

Across all second-address trees, depths below $C$ cost at most $`4\ell(2^C-1)\le4h`$ gates. Each prefix of length $C$ belongs to one leaf and admits all suffixes, so deeper internal gates cost at most $4h$. Target reads cost $4h$, and later-leaf scans with two answers cost at most $2h$ plus two terminals. The bound is $`(30+4p)h+2\le36h(1+m/(1+b))`$ for every seed.

## Coverage and decision

The [parent replay](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/verify.sh) passed with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Its fourteen modules include proofs of the lower bounds from diagonal paths and, for exactness, the mixed-prefix interface. The upper modules cover scan and bucket arithmetic. The parent's merge controls, 133,136 deterministic executions, 1,052,672 small public executions and larger samples reproduced. All printed axiom lists in both replays were contained in `propext`, `Classical.choice` and `Quot.sound`.

The additional [tests](checks.py) cover 262,144 pairs of probe completions with independent past sets, 16,384 full inputs to the merge graph and all phases of periods one, two, four and eight. There were 5,632 assigned and 2,048 residual skips over diagonal path and phase pairs. All 129,024 proposed exit and table cases passed the invariance check. The entropy comparison in code uses floating point only as a diagnostic. The proof is (3).

The exact scan passed all 21,844 triples of address length through seven, allowance and target. For $`q=2,T=8`$ I exhausted all 65,536 words against all nine children, including 524,288 redirections. The largest fraction is one fourth. For $`n=128m+1`$ and $`m\in\{1,2,3,4,5,7\}`$ I counted the larger trees by products of these group counts. No table of exponential size was materialized in that test. The arithmetic sweep covers all 525,824 pairs with $`1\le n\le1024`$ and $`0\le m\le n`$.

**Formal boundary.** The two independent Lean files verify the graph cut properties and the redirected choice with its pointwise error. Instantiating every field of [Paths](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/Paths.lean) and [Prefixes](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/ExactPrices.lean), averaging seeds, the alternative entropy proof and compiling and counting the complete upper graphs remain hand deductions. To instantiate the interfaces put a fixed dummy vertex at unavailable ranks, use full terminals at $L$ and reuse one terminal beyond $L$. A visit is preserved by agreeing on its table past. Two visits with equal address and equal answers outside that past have identical continuations. On skipped inputs the toggle preserves every visited vertex. For the exact interface take the actual prefix separately for each index. Common suffix avoidance proves agreement for every fresh completion. No assumption of a common earlier table set is needed.

**Decision.** Retain this as a restricted redesign result. For a growing integer $`t\ge2`$ take $`n=2^t`$ and $`s=h/n-1`$. Then $m=t$ and $`b=\lceil t-\log_2 t\rceil`$, so public size is linear in $h$ while exact size is of order $ht$. At full coverage both costs have order $hn$. At one mandatory table read both are linear. The first obstacle to allowing repeated tests is suffix avoidance in (1). Reopen that transfer only with a replacement charging rule that pays for rereads. This gives no unrestricted decision or class lower bound.

## Prior work and search limits

* [Bollig, TR07-110, Definition 2 and Theorem 1, p. 2](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) gives $`2h+1`$ for exact single-address direct storage with optional reads ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)). [Bollig and Wegener, TR99-048, Definition 5 and Section 2 result announced on p. 4](https://eccc.weizmann.ac.il/report/1999/048/download/#page=4) give order $`h^2/\log h`$ for the complete ordered multiplexer ([journal](https://doi.org/10.1006/jcss.2000.1733)). I used indexed report text because the direct report servers returned 503. I did not recheck the journal numbering. One endpoint allows omissions freely and the other requires a common order.
* [Amarilli, Capelli, Monet and Senellart, Definition 8.1 and Lemma 8.4, pp. 46–47](https://pierre.senellart.com/publications/amarilli2019connecting.pdf#page=46) allow a completion factor of one plus the variable count for nondeterministic free diagrams. This loses the dependence on $s$. I looked up the [preprint](https://arxiv.org/abs/1811.02944), [article](https://doi.org/10.1007/s00224-019-09930-2) and [correction](https://doi.org/10.1007/s00224-020-09971-y) separately and used the authors' PDF for the lemma.
* [De Colnet, Ordyniak and Szeider, Artificial Intelligence 351 (2026), Theorem 1, p. 5](https://eprints.whiterose.ac.uk/id/eprint/234745/9/1-s2.0-S0004370225001778-main.pdf#page=5) separate constant ordered width from linear smooth ordered width on an infinite family. Their resource is width under a common order. The present comparison prices total gates under adaptive orders and a pathwise coverage budget for a specified task.

I searched program, local and public indexes for read-once paths, missing reads, free and quasi-reduced diagrams, storage access, multiplexer and public coins. Local and DOI vectors were stale. The academic graph used S2AG CS v2 dated 10 November 2026, citing years from 2020, arXiv 316 with changes through 25 December and July 2026 Crossref links. I checked both directions for the two storage DOIs, the completion preprint and journal, its correction, the later width paper, Wegener's book and chapter, and the encoding comparison under both identifiers in the parent. S2AG reference and citation counts were respectively 0 and 0 for direct storage, 0 and 2 for ordered storage, 0 and 35 for completion and 30 and 0 for the width paper. The chapter was unresolved. Historical edges, edition coverage and the search sample are incomplete. **Priority remains open.** No external theorem is needed for the verdict.

## Replay

From the checkout root with the sibling Mathlib packages built, verify the sorted digest list, then run the pinned checks and the independent ones.

```sh
set -eu
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-omissions
python3 -B "$here/checks.py"
python3 -B - "$here" <<'PY'
from hashlib import sha256
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import json
import sys

rev = "a66bf941472ee92715a34b725cf758d95d13d45d"
result = "programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-missing-wires.json"
def blob(path):
    return check_output(["git", "show", f"{rev}:{path}"])

paths = [result] + json.loads(blob(result))["evidence"]
files = {path: blob(path) for path in paths}
lines = "".join(f"{sha256(files[p]).hexdigest()}  {p}\n" for p in sorted(files))
assert len(files) == 21 and sha256(lines.encode()).hexdigest() == "90cfdc7caa0e4d943327e5d83fa89b2ada78ee31b9bdad5fa7d5d63dc8756a2d"
with TemporaryDirectory(dir=sys.argv[1]) as tmp:
    root = Path(tmp).resolve()
    for path, data in files.items():
        (root / Path(path).name).write_bytes(data)
    run(["node", "graph/github_math.cjs", *sorted(root.glob("*.md"))], check=True)
    for name in ("merges.py", "diagrams.py"):
        run(["python3", "-B", root / name], check=True)
    run(["sh", root / "verify.sh"], check=True)
PY
pkgs="$PWD/../math/.lake/packages"
export LEAN_PATH="$(printf '%s:' "$pkgs"/*/.lake/build/lib/lean)"
for src in Cut.lean Redirect.lean
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/$src"
done
node graph/github_math.cjs "$here/review.md"
```
