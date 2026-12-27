# Ordinary shifted Hamming distance for threshold circuits

**Confirmed for the stated interval.** Consider a nonconstant function on $`N\ge1`$ primary bits computed by a finite acyclic circuit of at most $G$ affine threshold gates, at most $d$ per path and at most $`M\ge1`$ predecessor bits per gate, allowing arbitrary reuse. Let $H$ count ordinary Hamming distance on the primary words and $J$ be all ones. Put $`U=M(M+1)!`$. For each real $`0\lt\epsilon\le U^{-d}`$ the full accepting-by-rejecting matrix $`H-\epsilon J`$ is a sum of at most $`4(N+G)-2`$ nonnegative real outer products. The coefficients in the original tests may be arbitrary reals, with the strict or weak convention fixed separately at each gate. Only the number of products is priced.

I checked [the gate proof](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md) at `71b757648e634c9f00911385f871d300d56ea915`. The [review record](../../results/bt-review-eight.json) gives the exposure, frozen test and six verified file hashes. I knew the shifted Hamming comparison and earlier label approximations. My adverse test was to exhaust one primary bit's capacity by reusing a predecessor at many depths, including parallel wires of opposite sign. I also checked ties and the cost of a smaller shift. This verdict excludes comparisons and applications.

## Getting a uniform gap from real coefficients

Treat all $`m\le M`$ input ports as independent for this step. This is permissible even for duplicate wires, since preserving the whole local truth table preserves every reachable pattern. A constant table uses bias $`\pm1`$ and zero weights. Otherwise let $a$ be the maximum rejecting score and $b$ the minimum accepting score. The fixed tie convention and finiteness give $`a\lt b`$. Subtract the midpoint and rescale by $`2/(b-a)`$.

In detail, let a row be $`(1,u)`$ times the sign of the prescribed answer on $`u\in\{0,1\}^m`$, using signs $`-1,+1`$. The resulting matrix $A$ admits $`Av\ge\mathbf 1`$. Its columns are independent by the zero pattern and the coordinate vectors. If the tight rows fail to span, choose a nonzero vector orthogonal to them. Some slack row has nonzero inner product. Choose the direction to decrease that row, and move by the least positive ratio of slack to rate of decrease among the decreasing rows. Feasibility persists and the tight rank strictly grows. At full rank solve the tight subsystem and multiply the solution by the absolute determinant. All coordinates are then integers bounded by $`(m+1)!`$ in absolute value, since even after replacing one column by ones every entry has modulus at most one. The signed gap remains at least one.

Thus for the bit $`z_j`$ at a gate and its new score $`S_j(z)`$, writing $`\sigma_i(z)=2z_i-1`$, we have

```math
S_j(z)=b_j+\sum_i w_{ji} z_i,\qquad \sigma_j(z)S_j(z)\ge1,\qquad \sum_i |w_{ji}|\le U.
```

Combining parallel coefficients can only decrease the absolute sum. This verifies the factorial estimate in the specified bit convention directly. [Goldmann and Karpinski, Theorem 1](https://theory.cs.uni-bonn.de/marek/publications/STCbMC.pdf#page=3) give the classical integer-weight background in sign coordinates. No size or running time for recovering coefficients from real data is needed here.

## An independent budget calculation

Use primary level zero and longest-path gate levels $`\ell_i\le d`$. Constants can first be folded into biases and irrelevant nodes deleted. A nonzero $`w_{ji}`$ forces $`\ell_i\lt\ell_j`$. Primary rows of $w$ are zero. For the actual output $o$ start with the **requested** shift and propagate

```math
q_i=\epsilon [i=o]+\sum_j |w_{ji}|q_j .
```

These nonnegative weights are well defined by acyclicity. To price all paths at once, multiply by $`U^{\ell_i}`$ and sum. Each gate $j$ distributes at most $`U^{\ell_j}`$ per unit of its weight since its predecessors have level at most $`\ell_j-1`$. Consequently

```math
\sum_i q_i U^{\ell_i}\le\epsilon U^{\ell_o}+\sum_{j\ \mathrm{gate}}q_j U^{\ell_j},\qquad \sum_{i\ \mathrm{primary}} q_i\le\epsilon U^d\le1 .
```

The bound pays for all occurrences of shared predecessors. It includes a primary output even at depth zero.

This also audits the pinned normalization. In (2) of [gates.md](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md#budgets-along-the-circuit) choose gate endpoints $`-b_j`$ and $`1-b_j`$ for scores without bias, giving unit gap. For a gate output the input budgets there equal $`q_i/\epsilon`$. Hence $`1\le T\le U^d`$. The cancellation in (3) uses the same two trace bits at both ends of every wire. In (4) the output orientation has a column factor identically one, so adding $`1-T\epsilon\ge0`$ to its row factor before division by $T$ needs no extra product. For a primary output the pinned direct count is $`2(N-1)+1\le4N-2`$.

## Factoring directly at the requested shift

Here is a second way to organize the nonnegative terms. At every node set

```math
\begin{aligned}
R_i(z)&=\begin{cases}(1-q_i)/2& i\text{ primary},\\[0pt]q_i(\sigma_i(z) S_i(z)-1/2)& i\text{ a gate},\end{cases}\\[0pt]
E_{ij}(z)&=\frac{q_j}{2}\left(|w_{ji}|-w_{ji}\sigma_i(z)\sigma_j(z)\right),\\[0pt]
p_i(z)&=R_i(z)+\sum_j E_{ij}(z).
\end{aligned}
```

All terms are nonnegative by the budget, the signed gap and the two possible signs. They depend on a single trace. For traces $x,y$ let $`\Delta_i=x_i-y_i`$ and $`d_i=\Delta_i^2`$. The reserve pair at a primary contributes $`d_i(1-q_i)`$ after multiplication by $`d_i`$. At a gate $j$ the analogous contribution is

```math
d_j(R_j(x)+R_j(y))=-q_jd_j+\sum_i q_j w_{ji}\Delta_j\Delta_i .
```

Indeed on disagreement $`\sigma_j(x)=\Delta_j=-\sigma_j(y)`$, and the bias cancels. The matching wire at $i$ contributes

```math
d_i(E_{ij}(x)+E_{ij}(y))=q_j|w_{ji}|d_i-q_jw_{ji}\Delta_i\Delta_j .
```

The mixed terms cancel. The recurrence for $`q_i`$ leaves just one subtraction, $`\epsilon d_o=\epsilon`$. Hence on the required rectangle

```math
H(x,y)-\epsilon=\sum_i d_i(p_i(x)+p_i(y)).
```

The primary disagreements in this equality count both directions. For each possible row bit $u$, use

```math
([x_i=u]p_i(x))[y_i=1-u]\quad+\quad [x_i=u]([y_i=1-u]p_i(y)).
```

These are two nonnegative outer products per orientation. Only $`u=1`$ occurs at $o$. Even a zero product is harmless. With $`g\le G`$ actual gates, the list has $`4(N+g-1)+2\le4(N+G)-2`$ indices.

## Verification boundary and replay

* [Allocation.lean](Allocation.lean) proves stabilization after $`d+1`$ steps, the level estimate and the existence of the weights with the joint primary bound. [Products.lean](Products.lean), theorem `ShiftCheck.rectangle`, takes arbitrary families of accepting and rejecting traces under normalized gates. It constructs the label set, its exact cardinality, the nonnegative factors and the equality. The hand argument supplies integer normalization, graph levels and the interpretation of primary squared differences as Hamming distance.
* I replayed the pinned [Threshold.lean](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/Threshold.lean) separately. Its score and routing hypotheses concern the original calculation. The new files use the direct shift construction above. With Lean 4.19.0, trust zero and warnings as errors, the printed dependencies are `propext`, `Classical.choice` and `Quot.sound`.
* [checks.py](checks.py) enumerates invertible tight row choices and signs through arity three, checking the determinant bound with integers. It finds 2, 4, 14 and 104 local tables by arity from zero through three. On nonconstant single gates the full rectangles total 1,386 pairs per shift. Additional cases include a primary with no gates, both tie conventions, constants, coefficients differing by one at scale $`2^{180}`$, canceled parallel wires, an interior output and a shared depth-83 DAG. The test uses $`U^{-d}`$ and $`2U^{-d}/7`$ with denominators cleared. The general real interval follows from the argument.
* The result concerns existence at these shifts. It gives no rank lower bound or optimal shift. The integer-weight source is background only. Historical and public index searches were partial. Priority and the other comparisons in the parent publication were outside this check.

From the checkout root use the sibling mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The temporary object files support the local import.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-review-eight
python3 -B "$d/checks.py"
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
git show 71b757648e634c9f00911385f871d300d56ea915:programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/Threshold.lean | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
python3 -B - "$d" <<'PY'
from pathlib import Path
import os, subprocess, sys, tempfile
d = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as out:
    os.environ["LEAN_PATH"] = out + ":" + os.environ["LEAN_PATH"]
    args = [str(Path.home()/".elan/bin/lean"), "--trust=0", "-t0",
            "-DwarningAsError=true", "--root=" + str(d)]
    for name in ("Allocation", "Products"):
        subprocess.run(args + ["-o", out + "/" + name + ".olean",
                               str(d/(name + ".lean"))], cwd="lean", check=True)
PY
```
