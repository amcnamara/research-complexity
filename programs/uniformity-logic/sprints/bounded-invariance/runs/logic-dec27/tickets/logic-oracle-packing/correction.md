# Correction to the polynomial delay at the closed revision

The sentence describing $`R_j`$ as monic in [slack.md, lines 30–45 at the handback](https://github.com/amcnamara/research-complexity/blob/917c07679082c4263cfe77982e199af5b9dc20a6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-slack/slack.md#L30-L45) is false for every positive degree. The following corrects that passage here, leaving the closed source intact.

## Corrected argument

Set $`R_0(x)=1`$ and $`R_{j+1}(x)=3+2x+xR_j(x)`$. For $`j\ge1`$, $`R_j`$ has degree $j$, leading coefficient three and nonnegative integer coefficients. Indeed $`R_1(x)=3+3x`$. Each subsequent multiplication by $x$ raises the degree by one and the added linear polynomial leaves the leading term unchanged. Equivalently,

```math
R_j(x)=3+5\sum_{i=1}^{j-1}x^i+3x^j\qquad(j\ge1).
```

For $`x\ge6`$, the original upper induction $`R_j(x)+3\le4x^j`$ starts at equality and uses $`6+2x\le3x`$. For $`D\ge1`$, put $x=t+6$ and $`F_D(t)=7+2t+R_D(x)`$. The leading term alone contributes $`3((x+1)^D-x^D)\ge3D x^{D-1}`$ to the increment. All remaining contributions are nonnegative. In particular the two previously displayed estimates hold as written,

```math
F_D(t)\le 6x^D,\qquad F_D(t+1)-F_D(t)\ge D x^{D-1}.
```

## Checks of downstream uses

* At degree 101 and $x=n+6$, $`N=F_{101}(n)+12x^{100}\le8x^{101}`$ and $`N^{99}\le(8x^{100})^{100}`$. The two margins remain at least $`12x^{100}`$ and $`89x^{100}`$ at every bound, including zero.
* The fixed power-saving argument and the [finite choice of degrees](https://github.com/amcnamara/research-complexity/blob/917c07679082c4263cfe77982e199af5b9dc20a6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-slack/criterion.md#a-finite-choice-of-delays) need only those upper and lower estimates. At $`D\ge2`$, adding $`x^{D-1}`$ leaves both margins at least $`x^{D-1}`$. The grid and packing arguments use no claim of monicity.
* I reran [Delay.lean](https://github.com/amcnamara/research-complexity/blob/917c07679082c4263cfe77982e199af5b9dc20a6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-slack/Delay.lean) at the same revision with Lean 4.19.0 and warnings as errors. Its increment lemma works directly from the recurrence. The printed axioms use only `propext`, `Quot.sound` and, for some statements, `Classical.choice`. The pinned `checks.py` also passed, including 64 head and reply traces, 87 degree-101 bounds and 1,032 finite-choice endpoint tests.

The correction changes the explanation of the increment. It leaves the charged timer, gap inequalities and conclusions unchanged.
