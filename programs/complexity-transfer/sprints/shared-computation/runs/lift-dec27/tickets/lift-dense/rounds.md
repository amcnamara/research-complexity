# Checks on restriction rounds

These checks concern the [marked argument](proof.md) and [the random restriction for selector changes](changes.md). They supplement the earlier verification notes.

## The partition used for fixing selectors

Here is a short argument for the vector case of [matroid intersection, Theorem 6.1](https://math.mit.edu/~goemans/18453S17/matroid-intersect-notes.pdf#page=4). For lists $`p_h,q_h`$ indexed by $E$ and with span dimensions denoted by $`r_p,r_q`$, both lists are independent on some common $d$ indices if

```math
r_p(S)+r_q(E\setminus S)\ge d\quad(S\subseteq E).
```

Necessity follows by splitting those indices. For sufficiency use induction on $`|E|`$, with $`d=0`$ immediate.

If a nonempty proper $S$ is tight, set $`T=E\setminus S`$. On $S$ use the original $p$ vectors and quotient the $q$ vectors by their span on $T$. The target is $`r_p(S)`$. For $`U\subseteq S`$ the required inequality follows by subtracting $`r_q(T)`$ from the original inequality for $U$. On $T$ instead quotient $p$ by its span on $S$ and leave $q$ unchanged. The target is $`r_q(T)`$, and for $`U\subseteq T`$ use the original inequality for $`S\cup U`$. Apply induction separately. The union works since independence after quotienting gives independence from the vectors selected on the other side.

Otherwise choose an index $h$ with both factors nonzero. It exists since taking all indices with zero first factor as $S$ would violate the hypothesis if there were no such $h$. Delete $h$ and quotient both lists by their respective factors at $h$. The target decreases by one. In any partition of the remaining indices into two nonempty sets, include $h$ on the first side in the original inequality. There was at least one unit of slack and the new sum is at most two less. For an empty side use the original full rank of the other list, which loses just one. Apply induction and put back $h$. This proves the required implication for both applications, including [splitting a diagonal matrix into blocks](networks.md#conserved-products).

## Accounting for all projections in a round

In [Rounds.lean](Rounds.lean), $V$ is the old space and $q$ consists of **all surviving** coordinate readouts. Its evaluation map has kernel the old vectors supported on discarded edges. `kept` identifies this kernel with the annihilator of the span of the readouts and computes its dimension. In `drop` use those readouts outside the deficient set of equation (4) in the [marked argument](proof.md#a-space-of-coefficient-changes). This gives the cost bound before any additional coordinates disappear. In `adjoin` use the final readouts and the new column $z$ on them. The failure indicator records membership in the final projection, including columns lost after an initially independent addition.

For `Run` take $`D=\lfloor4D_{\rm real}\rfloor`$, where $`D_{\rm real}`$ is the bit deficiency in that argument. A round costs at most one bit for its first address and at most $r$ bits for the selector restrictions, where $r$ is the sum of their ranks. It saves at least a quarter bit for each of the $a$ additional addresses fixed in density repairs because $`(6/5)^4\gt2`$. Hence the next integer deficiency $E$ obeys $`E+a\le D+4+4r`$. If the old and new dimensions are $l$ and $m$ then $`m+r\le l+1`$ by the dimension drops and the single attempted addition. Write $d$ for the old loss over the entire round and $f$ for the failure indicator. Then $`m+d+f=l+1`$. The combined inequality is

```math
(1+a)+E+5l\le D+5m+9(d+f).
```

The Lean induction `account` telescopes it over arbitrarily many rounds. The corollary `total` starts at zero and uses the two separate bounds on marks and failures. In particular it suffices to use $`|F|\le9(b(H)+N/(\alpha_\rho g))`$ in the final comparison, rounding down the failure budget.

## The component entropy estimate

In equation (3) of the [random restriction](changes.md#components-with-short-selector-changes) the coefficient 3 can be replaced by 1. On any ternary line the conditional entropy of the component name is at most $`\log_2 3`$ times the fraction of unordered pairs on that line longer than the threshold. A constant name is immediate. Three distinct names require all three long pairs. Two names require at least two long pairs and have entropy $`\log_2 3-2/3\le(2/3)\log_2 3`$. Apply the same chain rule and average over revealed letters. This gives $`\mathbb E D\le n\delta\log_2 3`$ for a fixed revealed set independent of the hidden row. The argument needs no assumption on the joint short-pair graphs of different lines.

For the adaptive step, fix the ordered prefix and its letters. For each current component $X$, **every** row in $X$ has this same history of components. Each earlier induced graph contains all current paths, so there is only one possible component at every earlier prefix. It follows inductively that the choices of columns and projected spaces along this history are fixed. The event specifying this history and $X$ is exactly membership in $X$ given the ordered prefix. Thus the hidden row is uniform on $X$, and the next unrevealed index remains uniform independently of it. Goodness at previous times is never imposed as an extra condition.

## Verification boundary and replay

[rounds.py](rounds.py) checks all 20,736 pairs of four-entry lists in binary dimension two with nonzero first factors and 2,500 seeded pairs on seven entries in dimension four. It compares maximum joint independence to the minimum partition sum. For fully marked spaces it checks projection onto every subset of coordinates using explicit enumeration of the original words and the kernel of each projection. Of 23,236 pairs, 2,365 were deficient. There were 580,896 projections tested, with 116,393 losing at least two dimensions. The test also checks all 262,144 possible short-pair graphs on two ternary addresses, including induced components after fixing either address. Entropy comparisons use floating point with tolerance $`10^{-12}`$.

Lean 4.19 reports only `propext`, `Classical.choice` and `Quot.sound` for `kept`, `drop` and `adjoin`. For `total` it reports `propext` and `Quot.sound`. Constructing the run from the original reduction, the density and entropy estimates, matroid intersection, conservation, the physical graph bounds and the earlier path test remain hand proofs. These finite and formal checks provide no independent review.

```sh
python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/rounds.py
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Rounds.lean"
```
