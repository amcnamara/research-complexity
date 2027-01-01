# Checking the comparison between two permutation hulls

DENSE · [faces](../../../../../../OBLIGATIONS.md). Author checks at `195397ef9407ce8d8674301bd7dad7f5c287a281` for [the switching example](switch.md). The external size premise and literature coverage are as in [the earlier comparisons](checks.md#comparisons). Independent review and priority remain open.

From the repository root with pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/switch.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switch.lean")
node graph/github_math.cjs "$d"/*.md
```

## A finite law at the exact cutoff

[switch.py](switch.py) uses $`N=2048`$ labels paired as $`(A_i,B_i)=(2i,2i+1)`$ with indices modulo $`n=N/2`$. Set $`\delta=1/2048`$. Each matched pair distributes $`2-\delta/n`$ equally to both labels at each of the next ten indices. The edge $`A_{20} A_{50}`$ carries $`\delta/4`$ through $`A_0`$. The remaining $`3\delta/4`$ goes to $`A_0 A_1 A_2`$. Record the singleton totals and all the specified edges.

Every as yet unused edge on indices at least three gets a new triangle through $`A_0`$ at the expense of $`A_0 A_1 A_2`$. Each affected spoke gets at least two contributions. To restore the singletons let $D$ be the required adjustment of third loads. Set $`u_{-1}=0`$, $`u_i=u_{i-1}-D_{A_i}-D_{B_i}`$. At source $`i-1`$ adjust the contributions to $`B_i,A_i,A_{i+1}`$ by $`D_{B_i},-D_{B_i}-u_i,u_i`$, respectively. The final flow is zero by balance.

The fixture uses $`p=2096128`$ and the prescribed $`K=780761`$, rounded with rigorous rational bounds on $`\ln 2`$. This size already has $`K\lt r`$ and the required interval of free ranks. The stronger asymptotic estimate $`K\lt p/10`$ need not hold here. The measured laws have 43,991 entries above the interval, 2,042,107 in it and 10,030 tied zeros. In particular the whole high part has zero coefficient in the comparison.

At three orders of the free entries the script checks the actual laws at both gaps $`\alpha/(256p)`$ and $`\alpha/8`$, in integer units, including positivity, readings and strict ranks. To sum the dyadic tail on each linear block it uses

```math
 \sum_{i=a}^b(c-i)2^{p-i}
      =(c-a-1)2^{p-a+1}-(c-b-2)2^{p-b}.
```

Adjacent terms telescope. Only rank $`r+1`$ varies among positions of nonzero coefficient. After scaling, the difference has form $`A-Bg`$ in the gap $g$. The script checks both signs and the interpolation identity by verifying that the numerator and denominator of the interpolated gap are $A$ and $B$ times the same positive factor. This tests a concrete tie of actual exposed faces. It does not enumerate the edges of the lift.

## Lean scope

[Switch.lean](Switch.lean) passed with warnings fatal and trust zero. The five `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The lemma `signs` checks the two signs given scaled bounds, `tie` the affine crossing and `restore` the local balance in the fixture. The lemma `crossing` proves that two fixed distinct vertex restrictions joined by a path in their union have an actual crossing edge. The lemma `unique_order` proves uniqueness of the ordering given distinct levels, fixed off-pivot positions and unique pivot completion. The geometric and probabilistic premises, network cost, general continuous crossing, connectivity of the face, the factorial estimate and the contact conclusions remain hand arguments or the cited external results.
