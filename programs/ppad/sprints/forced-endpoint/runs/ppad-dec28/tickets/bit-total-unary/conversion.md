# From a parity list to disjoint positive products

**Candidate structural lemma.** Let $`f:\{0,1\}^n\to\{0,1\}`$ have a sum of $s$ literal products modulo two. Each product may use any number of bits, in either polarity. Suppose that **after every restriction**, fixing at most $h$ additional bits in some way makes $f$ constant. Here $`h\ge1`$. It suffices that one such face exists for each restriction, with no fixed colour and no requirement that it contain any designated input.

Set $`\ell=\lceil\log_2(s+1)\rceil`$ and $`B=(2h-1)\ell`$. Then the cube partitions into at most

```math
 \sum_{j=0}^{\min(n,B)}\binom{n}{j}\ \le\ (n+1)^B
```

monochromatic cubes. In particular, keeping just the one-coloured parts gives an exact integer and real sum with **unit positive coefficients** and at most this much absolute mass. The result permits an extra free bit in the starting parity representation. A constant one on the output side still costs one term. This is an existence statement for a single list valid on the entire cube. It assumes no procedure for finding minimum lists or certificates.

## A drop in one branch

Write $`t(g)`$ for the minimum number of products for $g$ modulo two when a constant bit is free. Thus $`t(g)=0`$ exactly on constant functions. Take any nonconstant restriction $g$ and write $`t=t(g)`$. Fix one minimizing list. Let $`p_i`$ count its products mentioning free coordinate $i$. Products may be assumed consistent and repetitions inside a product removed. Let $`g_{i,b}`$ denote substitution of $`x_i=b`$, extended to be independent of coordinate $i$. Then

```math
 t(g_{i,0})\le t,\qquad t(g_{i,1})\le t,\qquad
 t(g_{i,0})+t(g_{i,1})\le 2t-p_i .
```

Each product mentioning $i$ dies on one branch. Furthermore $`g-g_{i,b}`$ costs at most $`p_i`$ products, even charging constants. On a product omitting $i$ the difference is zero. On $`x_i Q`$ or $`(1-x_i)Q`$ it equals $`[x_i\ne b]Q`$ modulo two, where $Q$ omits $i$.

Let $S$ be a set of at most $h$ free bits and $a$ an assignment to them making $g$ constant. Pin them one by one in any order. The change at step $i$ is $`g-g_{i,a_i}`$ with the earlier pins applied. It therefore still has cost at most $`p_i`$. Summing the changes telescopes to $g$ plus a constant on the **whole** remaining cube. By minimality,

```math
 t\ \le\ \sum_{i\in S}p_i
 \le\ \sum_{i\in S}\big(2t-t(g_{i,0})-t(g_{i,1})\big).
```

Hence some single coordinate in $S$ has a branch with

```math
 t(g_{i,b})\le \left(1-\frac{1}{2h}\right)t .
```

The proof allows different minimum lists in the two children. A product meeting several pinned bits can contribute at several steps, all charged to its actual incidences.

## Accounting for long branches

Split on the chosen bit and mark one branch having the displayed drop. Reapply the argument at both children, terminating at constants. All decisions can be fixed before seeing any input. Every path fixes at most $n$ distinct bits. Unmarked branches never increase the residual minimum, even if they do not decrease it at all.

Put $`q=2h-1`$. Since $`(1+1/q)^q\ge2`$, every $q$ marked moves at least halve the residual minimum. After $B$ such moves the residual is at most $`s/2^\ell\lt1`$, hence zero. A leaf is specified by the set of positions of its marked moves, taking every other move unmarked until termination. Even variable orientation can change at different nodes, because the tree already fixes which branch is marked. This gives the binomial count. Padding the increasing list of positions to length $B$ with zeros gives the power bound. Leaf products include only original input literals and are disjoint. This also covers $`s=0`$ and a cube with no free variables.

A long conjunction illustrates why counting all moves as drops would fail. Every restriction has a constant face of codimension at most one and one parity product suffices, but a decision tree may need to inspect every variable on an accepting path. Also, one short face only at the root would be insufficient. Multiplying a long parity by a fresh bit gives such a face, yet fixing that bit to one restores unrestricted parity.

## Scope and precedents

The hand argument also applies to an exact weighted cube representation over any field, with the output known to be Boolean. A changed term has coefficient equal to the old coefficient or its negative, and one cube suffices. The conclusion concerns support on the input side, with no bound on the magnitudes of those coefficients. The proof does not extend by this reasoning to arbitrary affine-subspace indicators. A parity equation can be nonconstant in every variable and survive on both branches of each.

* [Knop, Lovett, McGuire and Yuan, v2, 22 October 2020, Lemma 4.6](https://arxiv.org/pdf/2010.08994v2#page=14) already use a frequent variable, a multiplicative drop on zero branches and monotonicity on the others. Their monomials are uncomplemented in the real multilinear expansion. Here a small constant face need not hit all products. The telescope forces enough **total incidence** for an optimized list with mixed polarities over the binary field. Either branch can be the cheap one.
* The relation between the number of exceptional branches and leaves is classical. See [Dahiya and Mahajan, FSTTCS 2021, Proposition 2.5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.15/LIPIcs.FSTTCS.2021.15.pdf#page=5) citing Ehrenfeucht and Haussler. The position count above gives the bound needed here directly. [Chattopadhyay, Dahiya and Lovett, v1, Definitions 4.1–4.3](https://arxiv.org/pdf/2507.13963v1#page=20) give the generalized real sparsity and weight terminology. No external theorem is a premise.

## Verification

[Conversion.lean](Conversion.lean) checks the structural lemma with the power bound and the free parity constant. `Rep` uses subtraction in the binary field, hence XOR. Its only inputs are constants and products of independent one-bit masks. `split_cost` accounts for the change out of the combined branch savings. `telescope` and `shrink` establish the drop. `Short` requires the small constant face after every sequence of fresh pins. `convert` bounds the leaf count under an integer budget. `Tree.list` and `positive` produce a list whose pointwise **natural-number** sum is exactly the target, using $`s\lt2^\ell`$. Each output mask accepts a subset of the two bit values, so it denotes a literal, the full bit or the empty set. This checks disjointness of the surviving one-products as well as their count. The four printed declarations report only `propext`, `Classical.choice` and `Quot.sound`. The sharper binomial count, the field generalization and the application to unary graphs are hand arguments.

[cube_check.py](cube_check.py) independently tabulates minimum XOR lengths, with and without the constant charged, for all 65,814 truth tables in zero through four variables. It adds one of the $`3^n`$ nonempty cubes at each distance step. It checks both cofactors on 262,928 variable and nonconstant function pairs. For all 2,301,504 constant faces of those functions it checks the telescope using the actual charged minimum change lengths, the branch savings and the shrinkage factor. It also tests the integer bounds for small parameters. These are finite checks.

Run from the repository root with the sibling math checkout and its built dependencies.

```sh
set -eu
ev="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary"
python3 -B "$ev/cube_check.py"
node graph/github_math.cjs "$ev/conversion.md"
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  lean -t0 -j 1 -DwarningAsError=true --root="$ev" "$ev/Conversion.lean"
)
```
