# Checking the component entropy estimate

This verifies the finite entropy inequality in [the halving proof](tails.md#deficiency-at-each-prefix). It also covers [the earlier ternary component estimate](rounds.md#the-component-entropy-estimate) with its improved constant.

## Counting pairs inside a class

Take a finite collection of distinct rows indexed by $`\Omega`$, with coordinates indexed by a finite set $I$ and any name for each row. For $`S\subseteq I`$ let $`B_S(x)`$ consist of the rows with the name of $x$ which agree with $x$ outside $S$. Write $`w_S(x)=|B_S(x)|`$ and $`L(S)=\sum_x\log w_S(x)`$.

For disjoint $S,T$ and $`U=S\cup T`$ we have

```math
\sum_x \frac{w_S(x)w_T(x)}{w_U(x)}
=\sum_y\frac{1}{w_U(y)}\sum_{x\in B_S(y)}w_T(x)
\le|\Omega|.
```

The equality exchanges $x$ and $y$ in the sum over $`y\in B_S(x)`$, which share a block for $U$. For the inequality the $T$ blocks of the different $x$ in the inner sum are disjoint subsets of $`B_U(y)`$. A common element would force two such $x$ to agree outside $T$, and they already agree outside $S$. Applying $`\ln z\le z-1`$ gives $`L(S)+L(T)\le L(U)`$. This direction holds for any common logarithm base above one. Summing over coordinates gives $`\sum_i L(\{i\})\le L(I)`$.

## Lines and names

Now specialize to the full product with alphabet sizes $`b_i\ge2`$. With uniform $x$ let $Z$ be its name and $`x^{(i)}`$ the result of changing letter $i$ uniformly to another letter. Then

```math
\begin{aligned}
H(Z)&=\sum_i\log_2 b_i-\frac{L(I)}{|\Omega|}\\[0pt]
&\le\frac{1}{|\Omega|}\sum_i\sum_x\log_2\left(\frac{b_i}{w_{\{i\}}(x)}\right)\\[0pt]
&\le\frac{1}{|\Omega|}\sum_i\sum_x
\frac{b_i-w_{\{i\}}(x)}{b_i-1}\log_2 b_i\\[0pt]
&=\sum_i\log_2 b_i\Pr[Z(x)\ne Z(x^{(i)})].
\end{aligned}
```

Here use base two in $L$. The second inequality uses the chord bound on the negative logarithm over $`[1,b_i]`$. For the connected components of the graph of short edits, a pair of different names must be a long edit.

[Entropy.lean](Entropy.lean) verifies the disjoint block count, the sum of ratios, superadditivity in `joint`, the chord bound and the resulting inequality `bound` from the first expression through the third after multiplying by the order and using natural logarithms. Its explicit assumptions are distinct address rows, sizes greater than one and the upper bound by the corresponding size on each one-coordinate block. The probability interpretations in the full product, conversion to bits, graph application and random history argument are hand steps. Lean 4.19 reports only `propext`, `Classical.choice` and `Quot.sound` on all three printed theorems.

## Finite checks

[halving.py](halving.py) checks the following samples.

* A fixed edit graph on two coordinates of eight letters each, with every choice of surviving halves in both orders. All 5,041 boxes pass the entropy inequality and the average fraction of long pairs on each axis is preserved exactly for each pair of sizes. All 9,800 complete ordered histories have nested components.
* One coordinate with sixteen letters and two successive halvings, using a cycle with two chords as the short-pair graph. All 14,691 boxes pass the inequality. All 900,900 nested histories have the required component nesting and the multiplicity of each four-element outcome is the same.
* The separation probability for two designated letters in a uniform balanced split up to eighteen letters. The cap and scale inequalities are tested through one million letters.
* The [active star calculation](alphabet.md#a-count-of-active-triples) on all 2,018,699 unordered triples of distinct stars for alphabet sizes three through six. All spans have dimension three and contain three or four stars.

The entropy comparisons are exact integer inequalities obtained by exponentiating and clearing denominators. These graphs are tests of the restriction step. They need not be realized as a particular reduction.

```sh
python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/halving.py
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Entropy.lean"
```
