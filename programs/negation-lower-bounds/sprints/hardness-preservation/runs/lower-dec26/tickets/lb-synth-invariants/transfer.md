# When relabelled means agree

SYNTH · candidate for [native](../../../../../../OBLIGATIONS.md). The comparison is with NATIVE's [game condition (31)](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md). The obstruction used here is NATIVE's [second control](https://github.com/amcnamara/research-complexity/blob/f3691831e66719323ca2eb97ddf28b868ff70fe5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/contrast.md#an-invariant-of-one-layer-that-separates-game-equivalent-graphs). The results below give a sufficient condition on **functions of intermediate gates**, a price for violating it, and two different costs for imposing wiring symmetry.

Use $V$ vertices, $`N=\binom V2`$, $`K=\lfloor N/\log_2 N\rfloor`$ and $`k=\lfloor V/16384000\rfloor`$. Fix graphs $X,Y$ equivalent in the [bijective game](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/controls.md) with $k$ pebble pairs. Let $`\Omega`$ be the union of their two full relabelling orbits. Put $`\bar F(X)=\mathbb E_\sigma F(\sigma X)`$ for a uniform vertex permutation. Inputs are unordered edge bits, gates may share children and depth is unrestricted. Work at sufficiently large orders, in particular $`4\le k\le V-2`$.

## A sufficient condition on just these inputs

A set $S$ of vertex **names** supports a bit function on $`\Omega`$ if every permutation fixing $S$ pointwise preserves it there. For an *even support* require this only of even permutations. Assign even supports $`S_g`$ of size at most $k$ to the intermediate bits we choose to expose. The support is common to the two orbits. Inputs use their two endpoints and constants use the empty set. There is no action required on the gates.

**Transfer.** Arrange the exposed bits in evaluation order. For each exposed internal bit $g$ require, on $`\Omega`$ only,
```math
g=\left[\sum_M c_M \prod_{h\in M} h\ \ge 0\right],
\qquad
\left|S_g\cup\bigcup_{h\in M}S_h\right|\le k
\quad\text{for every summand}. \qquad (1)
```
Each $h$ is earlier. Errors at ties are excluded, the empty product is one and the coefficients may be signed real numbers. Then **each exposed bit has equal means on the two graphs**. The same holds for an arbitrary polynomial readout without the outer threshold if the union for each monomial fits $k$ without a readout support. Thus the output need not even be invariant. One can use different presentations on different pairs.

For an ordinary threshold, including an AND or OR of arbitrary fan-in, only each individual child support together with the parent support has to fit. For a binary implementation we may leave whole subcircuits unexposed by proving (1) at their interfaces. These are sufficient representations for comparing values. They grant no free threshold gates or free expansion into monomials in the native price.

### Proof by transporting separate summands

Describe a labelling by a bijection from names to actual vertices. A matched assignment of some names is a pair of injections into the graphs that gives a winning position for the second player. Restriction is legal. One can continue to simulate the forgotten pebbles in a private play until their slots are used. The empty assignment is matched.

From a matched assignment extend to any prescribed list of new names, with total at most $k$. Fix a continuation strategy. At each step its announced bijection pairs the unused vertices exactly. This gives a bijection between the two sets of injective extensions, since an extension on either side determines both sequences. All resulting assignments are matched. If at least two names remain, this also gives a bijection of **complete labellings with any one prescribed parity on each side**. For each extension there are equally many completions of either parity, by exchanging two unused names. Parities are relative to arbitrary fixed reference orderings.

Inductively, for any matched placement of $`S_g`$, the bit is constant over all completions on both sides with the same value. This holds for edges by partial isomorphism. For the induction step fix any two parities, one on each side. The bit is constant within each of these two fibers by even support. For one summand of (1) extend the placement to its indicated union. Now restrict to each child support. By induction the corresponding child bits agree on all completions of this extension. Thus **this summand** has a value-preserving bijection of the two fibers. Summing gives equal total scores, regardless of whether the bijections for different summands agree. On a nonempty fiber with constant threshold bit, the sum of scores is nonnegative exactly when that bit is one. Hence the two bits agree. Varying both parities independently proves the induction. Every placement on one side is reachable from the empty assignment with a partner on the other side.

Apply the extension from empty to the output support and then take all completions. This gives equality of means. The polynomial readout case follows term by term from empty. In particular a threshold after a sum of many terms and a sum of threshold bits have different requirements.

[Transport.lean](Transport.lean) proves the real-sum implication `transportGate` from arbitrary termwise bijections and constant signs on two finite nonempty fibers. The game construction, the existence of supports and the induction are on paper.

## The cost in orbits of gate functions

Write $`o_g`$ for the number of distinct translates of the **function** of $g$ on $`\Omega`$. For $`V\gt8`$ and $`1\le s+1\le V/4`$,
```math
o_g\lt \binom V{s+1}
\quad\Longrightarrow\quad
g\text{ has an even support of size at most }s. \qquad (2)
```
Indeed the stabilizer in the alternating group has index at most $`o_g`$. Apply the small-index theorem of Dixon and Mortimer in [Dawar and Wilsenach, v3, Theorem 4.10](https://arxiv.org/pdf/2107.10986v3#page=14) with parameter $`s+1`$. Only this group-theoretic input is used for (2). Strict inequality matters. One can also test the product of the separate orbit counts on the two graphs, an upper bound by restriction to each.

Taking $`s=\lfloor k/2\rfloor`$ gives equal means for every threshold circuit with all gate orbits below this bound. This includes $`2^{o(V)}`$ orbit bounds, irrespective of the total number of gates. The supports can depend on the pair. A wiring action on a circuit sends every gate to a gate computing the translated function, hence gives the orbit bound whenever the structural gate orbits meet it. Even if extensions are nonunique, each distinct translate requires a different gate.

### A necessary concentration of large orbits in a binary DAG

Fix any $`2\le s\le\lfloor k/2\rfloor`$ and call an internal gate large when $`o_g\ge\binom V{s+1}`$. If the output means differ, **one backwards traversal from a single gate through large gates only, stopping on each path at the first small gate or input, must encounter at least**
```math
\lfloor k/s\rfloor-1 \qquad (3)
```
**distinct large gates**. We can start at a child of a small gate or at a large output. This works separately for every such $s$.

Indeed start at a large gate. If there are $b$ distinct large gates reached, at most $`b+1`$ distinct frontier bits occur. At most $`2b`$ child wires leave the visited gates in the backwards traversal and at least $`b-1`$ lead to other visited gates. A small starting gate presents one bit with $`b=0`$. Express the starting bit as a real polynomial in the frontier bits by the ordinary truth-table expansion. No bound on the length of this expression is needed.

Expose only small gates. At a small parent use the affine threshold for AND or OR, substituting the two child polynomials **separately**. Each term including the parent support uses at most $`(b+2)s`$ names for its own child traversal. At a large output use the polynomial readout with at most $`(b+1)s`$ names in any term. If (3) fails everywhere, (1) applies, a contradiction. Inputs have a two-name support. The proof charges distinct gates and allows shared frontiers and arbitrary overlap among the traversals.

### Rank implication

Let $`r\in\{0,\ldots,L-1\}`$ with $`L=O(K)`$ and $`F_t=[r\ge t]`$. Since $`r=\sum_{t=1}^{L-1}F_t`$, a mean difference of $D$ requires at least $`\lceil D\rceil`$ cut indices with unequal means. Every binary realization of each such cut incurs (3) on **that pair**. The same gates can pay for many indices.

Conversely allow $B$ exceptional indices for this pair. Suppose the other cuts have comparison functions $`G_t`$ as above with mean absolute errors $`e_{t,X},e_{t,Y}`$ under the two orbit laws. Then
```math
|\bar r(X)-\bar r(Y)|\le B+\sum_{t\ \mathrm{nonexceptional}}(e_{t,X}+e_{t,Y}). \qquad (4)
```
Uniform bounds $`B=O(V^{1-\delta})`$ and $`e_{t,Z}=O((\log V)/V^{1+\delta})`$ suffice for (31). There is no restriction on the projected level tests in this argument. Those tests remain a separate requirement of the common rank.
