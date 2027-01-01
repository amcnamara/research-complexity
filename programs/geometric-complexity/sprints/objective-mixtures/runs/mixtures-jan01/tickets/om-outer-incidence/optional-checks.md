# Checking the optional facet

Author checks of [the separate prescription test](optional.md) at `3325c1982169c35b224be52dd382e2e7bf611c8d`.

* [Integer arithmetic](optional.py) at $`r=4`$ averages over all 375 masks satisfying $`0\in A\Rightarrow 1\in A`$. Perturb their **sum** by $`2^{-40}`$ times the pair unit and divide by its new mass. In the mass-one hyperplane put a box of radius $`2^{-20}/(375\cdot 2^{40}\cdot 6+1)`$ on the first 65 coordinates. The last coordinate compensates. The maximum of $`3(p_0-w_{01})`$ is strictly negative. The 16,357 nonzero slopes are strictly positive on both the original law and the entire box by exact linear minima. There are 27 zero slopes. This tests signs before the generic choice of a vertex cone for the supplied outer body.
* Separately the same file checks the three-axis summand with every segment weight in $`\{0,1/2,1\}`$. Only eight out of 19,683 choices have zero value of the cut function. The centers of all 19 positive-dimensional cube faces survive the same positive threshold. This checks the crop formula in the summand alone.
* [Lean 4.19.0](Optional.lean) proves the endpoint bound, concavity under finite averages, the Boolean zero set in the cube, positivity off the face given the vertex and concavity inequalities, and a common finite threshold. All five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The full lift comparison, geometry, sign count and asymptotic conclusions are by hand.
* The semantic paper search identified [Hrubeš and Talebanfard, Theorem 2.1](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=3), [preprint v1, Theorem 1](https://arxiv.org/pdf/2105.11996v1#page=3). Their unrestricted Boolean separation lower already gives the exponential order needed for a hard prescription. The direct minors count uses the sign bound with zeros, [published Theorem 5.1](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf#page=7), [preprint Theorem 10](https://arxiv.org/pdf/2105.11996v1#page=7). The separate point here is that these membership choices can be confined to one unforced face in the stated mixture geometry while all other memberships and nonzero slices agree. I sampled citations and references for `arXiv:2105.11996` and `10.1007/s00454-022-00419-3` on the [same snapshots](incidence-checks.md). Other edition changes, priority and independent verification remain open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/optional.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Optional.lean")
```
