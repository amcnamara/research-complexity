# Why some outputs need linearly many addresses

Keep the [printed domain, costs, hit convention and symmetry](local.md#domain-and-comparison). Let $`L=o(N)`$. Suppose each promised row can be hit by a circuit of size at most $L$, but every circuit of that size hits at most $`R=2^{o(N)}`$ rows. Then for all sufficiently large $m$,

```math
\max_x |B_x|\ \ge\ k=\frac{m-2}{2}. \qquad (4)
```

In fact at least $`(2k-1)!!=2^{(1/4+o(1))N}`$ different outputs each require at least $k$ other rows. Combined with [the construction](local.md), the minimum possible maximum is $`\Theta(m)`$. The lower bound uses no hypothesis on the running time of an operation, the forced labels or the sharp mark count of the earlier model. It addresses fixed sets of possible probes per output, even if an individual evaluation sometimes reads fewer of them.

## The fixed rows of a matching

Leave coordinates zero and one fixed. Take an arbitrary perfect matching $M$ on the remaining $`2k`$ coordinates. Let $`G_M`$ permute the $k$ pairs freely and swap members independently. Every action is the simultaneous reprinting of both maps, including the values of used names.

There is a simple promised print $`x_M`$ with successor colour constantly one, successor at coordinate one constantly zero and each other successor copying the **partner** of its coordinate. Use nullary zero predecessors. The only edge goes from the origin to $`e_0`$. The print is fixed by $`G_M`$. These are distinct even as proposal maps, although their mutual graphs are identical.

**Orbit fact.** If the orbit of any print under $`G_M`$ has size less than $k$, the print is fixed by that group.

* A fixed output naming a moving coordinate gives at least $`2k`$ images. A moving output naming a coordinate in a different pair gives at least $`2(k-1)\ge k`$ images just by fixing its own pair and changing that name.
* Otherwise the records at a moving coordinate can use only zero, one, self or partner. Replace the names by these four roles. Regard the two maps' records together as a symbol at that coordinate. If two pairs differ as multisets of symbols, the set of pairs of one multiset type can be moved to at least $`\binom ka\ge k`$ positions for some $`1\le a\lt k`$. If the multiset is constant but its two symbols differ, independent swaps give $`2^k`$ images.
* In the remaining case all moving symbols are the same, and only zero and one occur at the fixed outputs. This is a fixed print.

The fixed prints thus have a constant list of possible templates, since arities and tables are bounded and only a constant number of name roles are available. Keep the promised ones. Their membership in the promise is independent of $M$ at each fixed $m$, since transporting the matching transports the entire template. Split them into two lists.

1. Templates avoiding the partner role are the same literal printed words for all $M$. Denote this common list by $C$.
2. Every remaining template reads the partner in some moving slot. Its instantiation determines $M$. Write $`A_M`$ for the list, indexed by the same template set $I$ across matchings. The sets of rows in these lists are pairwise disjoint over different matchings. They include $`x_M`$.

Thus $`|C|+|I|=O(1)`$ even though the names are written in $w$ bits. This use of bounded locality is essential.

## Only the moving templates need to have small probe sets

A nonlocal address is essential for an output if changing that address alone in one operand can change the output, with both operand columns allowed to be arbitrary. It must be in any allowed set for that output. The essential addresses together with the output row suffice, by changing ignored bits one at a time. Equivariance implies that the essential addresses for a fixed output are unions of orbits of any group fixing it.

Call $M$ deficient if each row of $`A_M`$ has fewer than $k$ essential nonlocal addresses. On such a matching every operation at a row of $`A_M`$ depends only on the parents' bits on $`C\cup A_M`$, by the orbit fact. The gates evaluated at $C$ themselves may access the whole domain. Consequently closure of the fixed rows is **not** assumed.

We bound the number of deficient matchings. For one such matching, take a hit of size at most $L$ on $`x_M`$. In a topological order truncate at the **first error anywhere on** $`A_M`$. Errors at $C$ or other rows are allowed earlier. Save the following information.

* The gate operation and the template in $I$ where this error occurs, choosing one in case of a tie.
* The two actual approximate parent profiles on the common list $C$ and on the moving list $`A_M`$ in template order.
* The subset of raw input positions used by the truncated circuit and the bit at every such position for each row of $`A_M`$. There are at most $`2L`$ positions, since each physical gate has at most two input ports.

Run one representative truncated circuit for all matchings with a given record. Let $M$ be the representative and $Q$ another member. If this circuit already hit $`A_Q`$ before the final gate, it succeeds. Otherwise the parents of its final gate are ordinary on both $`A_M`$ and $`A_Q`$. The saved partial assignments make these ordinary values agree template by template, since **the circuit being run is the same**. At $C$ this representative always has its own saved profiles, even if there were earlier errors there. Consequently at the final gate the parent values on $`C\cup A_Q`$ agree with those saved by the original witness for $Q$. The operation at the recorded template in $`A_Q`$ must give the same error as that witness. This argument uses the local rule at that very print. A permutation need not transport raw terminal columns into other raw terminal columns.

Write $`a=|I|`$ and $`c=|C|`$. Each record class has at most $R$ members since one circuit hits all of them and the moving lists are disjoint. Hence

```math
\#\{\text{deficient matchings}\}
\le 2a\cdot 4^{a+c} R
      \sum_{j=0}^{\min(2L,N)}\binom Nj\,2^{aj}
=2^{o(N)}. \qquad (5)
```

Indeed $`a,c`$ are bounded independently of length and the logarithm of the sum is $`O(L\log_2(eN/L)+aL+\log_2(L+1))=o(N)`$ for positive sublinear $L$. The bound does not charge the entire circuit description, which could take linear length even for this gate budget.

On the other hand the number of matchings is

```math
\frac{(2k)!}{2^k k!}=2^{k\log_2 k+O(k)}=2^{(1/4+o(1))N}.
```

The group fixing zero and one acts transitively on matchings, transporting the template lists and essential sets. Thus either every matching is deficient or none is. By (5) none is, eventually. The required large sets occur on distinct rows, at least one per matching. This proves (4). In particular, arbitrarily large sets at a few globally fixed outputs cannot evade the conclusion.

## A simpler consequence and its limits

If the maximum were below $k$ on **all** rows, $`C\cup A_M`$ would itself be closed under the gate operations for each $M$. The [closed-group argument](https://github.com/amcnamara/research-complexity/blob/7e595592ac8f3ae760acfc939a8a265b3f60adaa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models/blocks.md#why-a-first-violation-needs-few-distinct-input-bits) would bound the minimum hit size by a constant on each such row. Briefly, on a constant-size closed set only constantly many column patterns occur. A shortest hit need never recompute an earlier pattern before its last gate. There are polynomially many constant-size circuits, so one hits exponentially many of the matching rows. The transfer argument above handles unrestricted activity at the common rows as well.

This proof does not require large probe sets specifically at $`x_M`$. A different moving template for its matching may bear the cost. Nor does (4) follow just from the same-length separator comparison. Its simultaneous sparsity premise is substantial.

## Verification

[TemplateReplay.lean](TemplateReplay.lean) proves agreement of earlier values on clean rows under matched terminal assignments, the first-error transfer with unrestricted earlier activity on the common rows, and the class counting inequality from a bound on hits per representative. The derivations refer to earlier gate values and do not count branches. Turning a physical circuit into these derivations, the template and orbit arguments, record count and estimates are hand proofs.

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-probes
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/TemplateReplay.lean"
```

Use Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Lean 4.19.0 reports `propext` for `same` and additionally `Classical.choice` and `Quot.sound` for `transfer` and `capacity`.
