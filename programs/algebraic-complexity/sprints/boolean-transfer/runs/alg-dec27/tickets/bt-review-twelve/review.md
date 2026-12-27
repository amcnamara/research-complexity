# Exact AND count for a prescribed selector layer

**Confirmed.** For every $`m\ge2`$ and every partition into $b$ nonempty groups, the minimum over all permitted lower layers is $`4m-1`$. Every completion costs at least that many ANDs, and the zero lower layer attains the minimum.

This checks the [prescribed layer in pair.md](https://github.com/amcnamara/research-complexity/blob/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector/pair.md#consequence-for-a-prescribed-highest-layer) and its dependence on (2) at `509575d80ada2b5be32e555b5ad9ff7860639936`. The [review record](../../results/bt-review-twelve.json) contains the frozen test, exposure and four source hashes. Other applications and priority are outside this review.

Write $`A_J=\prod_{i\in J}a_i b_i`$, $`B_J=\prod_{i\in J}c_i d_i`$ and

```math
 P=\prod_J\big(s_J(A_J+B_J)\big),\qquad
 f=P+E,\qquad d=2m+b,\qquad \deg E\lt d .
```

Here the zero polynomial is allowed for $E$. The $`4m+b`$ variables are independent on the full cube. Degrees refer to the unique squarefree representative over $`\mathbb F_2`$. Products of functions are reduced by idempotence. Count only binary ANDs in an acyclic circuit. Affine operations, constants and unrestricted reuse are free. The proof assumes no bound on intermediate degrees.

## Upper bound without a correction

The two data products of a group of size $k$ cost $`2(2k-1)`$ ANDs. Sum the two outputs for free. Across groups this uses $`4m-2b`$ gates. The $b$ sums and $b$ selectors form one product of $`2b`$ inputs, costing $`2b-1`$ more. This computes $P$ itself. In particular the upper bound needs no claim about any other function in the snapshot.

## Check of the supplied lower bound

The needed part of [the parallel evaluation argument](https://github.com/amcnamara/research-complexity/blob/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector/pair.md#a-bound-for-any-two-parallel-evaluations) says that for each fixed shift $v$, a function $f$ computed with $g$ ANDs satisfies

```math
 \deg\big(f(x)f(x+v)\big)\le g+1 .
```

The pinned proof starts with corresponding affine wires differing by constants. This persists under XOR. For the first AND, if some port is unchanged, factor out that common port. When both change and the base ports are $U,V$, the two outputs are $`(1+U+V)U`$ and $`(1+U+V)(1+U)`$. In each case a common affine factor selects between two continuations. In one continuation both new wires are zero. In the other they are affine and differ by a constant. All uses of the gate see the **same** replacement. If the two continuation products are $`H_0,H_1`$ and the common factor is $w$, the actual product is $`H_0+w(H_0+H_1)`$. This raises the degree bound by at most one. At zero gates, parallel outputs are equal or complementary, so their product has degree at most one.

[Pair.lean](https://github.com/amcnamara/research-complexity/blob/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector/Pair.lean) retains all earlier wires when appending a gate. Its theorem `Selector.product` establishes vanishing of every sequence of $`g+2`$ differences. On the Boolean cube, a higher monomial would survive differences at $`g+2`$ of its coordinates. Distinct monomials containing those coordinates give distinct remainders, so cancellation cannot hide such a monomial. This verifies the degree interpretation needed here.

The source takes one $`c_i`$ per group together with every selector in its difference set. In (4) this leaves just the shortened product of all second halves. It still contains a variable in each group, including each singleton. Consequently only the all-first monomial of the original layer avoids overlap. The lower layers cannot supply or cancel the resulting degree $`4m`$ term. The next derivation supplies the degree accounting explicitly, choosing the opposite halves. The argument works on the whole cube without identifying the selectors.

## Independent derivation

I recorded the two-evaluation argument and the choice of differentiated coordinates before disclosure. My initial restriction test is recorded below. The decisive calculation fixes the changes of shared gate values, then sums over consistent assignments.

### Project the two gate constraints together

Use $g$ named AND outputs $`z_1,\ldots,z_g`$ in topological order. Each port can be written as an affine form in $x$ and earlier named outputs. The output is also affine in these names and $x$. Compare $x$ with $`x+v`$ for any fixed $v$. Guess the entire vector $`\delta`$ of changes of the AND outputs, so the second run has named outputs $`z+\delta`$. For a fixed guess the two values at a port differ by a constant, regardless of reuse.

For gate $i$ let the first ports be $`U,V`$, their changes $`p,q`$, its output variable $z$ and its guessed change $e$. The joint consistency indicator is

```math
 K=[z=UV]\,[z+e=(U+p)(V+q)] .
```

Its degree in the first input and named outputs is at most two. For $`p=q=0`$ it is zero if $`e=1`$ and otherwise $`1+z+UV`$. For a nonzero change pair the exact test is

```math
 K=[e=pV+qU+pq]\,[z=eW],\qquad
 W=\begin{cases}U & p=1,\\[0pt]V & p=0.\end{cases}
```

Indeed if $`p=1`$, multiplying $`e=V+qU+q`$ by $U$ gives $`eU=UV`$. Otherwise $`q=1`$ and $`e=U`$. Both tests on the right are affine for fixed changes. The shared gate is charged once in this calculation.

The two affine outputs differ by a constant for each guess. Their product $`H_\delta`$ is affine or zero. The function

```math
 H_\delta(x,z)\prod_{i=1}^g K_i(x,z)
```

has degree at most $`2g+1`$ in $x$ and the $g$ first-run output variables. XOR over the latter variables keeps just the monomials containing every one of them, then removes those $g$ letters. Thus the resulting degree is at most $`g+1`$. XOR over all guesses leaves exactly $`f(x)f(x+v)`$ since the two circuits have unique consistent assignments at every input. There is no charge for the size of this proof expansion.

[Projection.lean](Projection.lean) implements the same calculation one gate at a time. `Circuit` retains the original inputs and the bit appended at each gate. `Low` certifies a sum of products of at most the indicated number of affine factors. On a binary cube, the constant-increment definition of `Aff` is equivalent to an affine function by evaluating each increment at zero. `Low.sumBit` proves the degree drop on summing out a bit. `Paired.check_low` bounds the joint constraint and `Paired.paired` proves the induction for arbitrary reuse.

### A single top coefficient survives

Choose one index $`i_J\in J`$ per group. Use the coordinate set $I$ consisting of all selectors and all $`a_{i_J}`$, so $`|I|=2b`$. For the coordinate difference $`\Delta_i f(x)=f(x+e_i)+f(x)`$ put $`\Delta_I=\prod_{i\in I}\Delta_i`$. Distributivity gives

```math
 f(x)\Delta_I f(x)
 =\bigoplus_{\mathrm{supp}(v)\subseteq I} f(x)f(x+v) .
```

Every summand has degree at most $`g+1`$. On a squarefree monomial $`\Delta_I`$ deletes the specified letters if all occur and gives zero otherwise. The only term of $P$ containing all of $I$ uses every $`A_J`$. Its remainder $W$ is the product of all first-half variables except the $b$ selected names. It has degree $`2m-b`$, and the mate $`b_{i_J}`$ survives in every group.

Every term of $`\Delta_I E`$ has degree strictly below $`2m-b`$. In $`f\Delta_I f`$ any contribution using $E$ in either position therefore falls short of $`d+(2m-b)=4m`$, even before repeated letters are removed. For the two leading parts, a term using $`A_J`$ in even one group overlaps $W$ at the surviving mate. Reduction then loses degree. Only the all-second term is disjoint. The unique degree $`4m`$ monomial is

```math
 W\prod_J(s_J B_J).
```

This forces $`g+1\ge4m`$ for every completion. [Top.lean](Top.lean) proves uniqueness of the ordered pair of supports reaching the threshold. Its hypotheses record the layer sizes, membership of a chosen name and its mate, containment of $I$ in the all-first choice and disjointness of its remainder from the all-second choice. These follow from the independent variables and nonempty groups just described.

## Initial falsification test and replay

I first tried to eliminate the earliest gate using any data input by one affine restriction. This test distinguishes the two partitions at $`m=2`$.

For two singleton groups the earlier gates can depend only on the two selectors. Write the two ports as linear data parts plus functions of the selectors. If the two data parts are independent, at least one of the ports or their sum has an affine selector offset, since the space of two-bit functions modulo affine functions has dimension one. Setting that form to zero makes the AND affine in the remaining wires. At data rank one, fix the common data form. If a nonaffine selector function is already available, all two-bit functions are free linear combinations with the affine ones. Otherwise fix the common data form to cancel one nonconstant data port.

Thus a putative six-gate circuit could be reduced to at most five gates. The new degree-six layer depends only on the linear part of the restriction. Among the 1,020 linear forms with nonzero data part, its first derivative rank was eight in 120 cases and nine in 900. Five ANDs would give rank at most six at degree six. To see this, eliminate named outputs in reverse in a Boolean product of affine factors. With pivot $`y+a`$ and other factors $`Q(y)`$, substitution of $`y=UV`$ gives $`aQ(1+a)+UVQ(1+a)`$. Starting from one affine form, only the unique branch increasing the factor count at every gate can reach six factors. Its degree-six part is their exterior product. Differentiation gives combinations of the six products omitting one factor, with repeated letters zero in the exterior product. This proves the claimed rank cap.

For one group, 60 of 510 forms left rank five at degree five, including restrictions killing an entire half. The test alone does not prove the general lower bound. The paired calculation handles these cases too.

* [checks.py](checks.py) checks the direct upper construction for all 95 unordered group sizes from $`m=2`$ through $`m=9`$. It checks 256 selector-offset pairs and all 256 combinations of gate inputs, changes and Boolean continuations on the one new wire.
* The independent truth-table calculation applies the translations to the values and then recovers the entire coefficient vector. All 954 cases passed, including every single lower monomial for both partitions at $`m=2`$, the entire layer immediately below the top, and seeded combinations at $`m=2,3`$.
* The pinned [paired trials](https://github.com/amcnamara/research-complexity/blob/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector/pair.py) checked 21,456 shifts. The [layer routine](https://github.com/amcnamara/research-complexity/blob/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector/layers.py) checked 1,022 ordered compositions and 4,088 seeded lower-layer changes in the assigned range $`2\le m\le10`$. Only the relevant routines were invoked.
* The printed Lean dependencies are among `propext`, `Classical.choice` and `Quot.sound`. Interpreting the circuit models and degree certificates on the original cube, instantiating the abstract support hypotheses, and the final assembly and upper construction remain hand proofs.

Replay from the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling checkout.

```sh
set -eo pipefail
base=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
rev=509575d80ada2b5be32e555b5ad9ff7860639936
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
python3 -B - "$rev:$base/bt-selector" <<'PY'
import subprocess, sys
from random import Random
def load(name):
    buf = subprocess.check_output(["git","show",sys.argv[1]+"/"+name])
    scope = {"__name__": "pinned"}
    exec(compile(buf, name, "exec"), scope)
    return scope
print("paired translations, tight", load("pair.py")["trials"]())
check = load("layers.py")["check"]
rng = Random(276)
checks = 0
for m in range(2,11):
    for cut in range(1 << (m-1)):
        check(m, cut, rng)
        checks += 1
print("compositions, lower-layer changes", checks, 4*checks)
PY
git show "$rev:$base/bt-selector/Pair.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
python3 -B "$base/bt-review-twelve/checks.py"
for file in Projection.lean Top.lean; do
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$base/bt-review-twelve/$file"
done
```
