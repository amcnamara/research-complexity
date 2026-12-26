# What goes wrong with a family of restrictions?

[Deletion](restriction.md) uses positive boundary tests recursively. Here we test the simpler direct method of computing restricted branch answers and then combining them positively. The example and its bound are elementary. [The size comparison](price.md) separately addresses unrestricted circuits.

## Two exact ways to combine restrictions

For an increasing $`F=A\lor(B\land\neg G)`$ in the normalized form $`A\le B`$, let $`\mathcal D`$ be the maximal zero words of $G$ and $`\mathcal U`$ the minimal ones. Then

```math
F(x)=A(x)\lor\bigvee_{D\in\mathcal D} B(x\cap D)
=B(x)\land\bigwedge_{U\in\mathcal U} A(x\cup U).
```

A positive answer on a restricted low word forces a positive answer on its supersets. Above the switch the first branch $A$ already decides. Below it some $D$ contains the whole input. The other expression follows dually, using the usual empty OR and AND conventions. Thus either a small monotone CNF or a small monotone DNF for the switch suffices, by using the maximal zero masks of its clauses or the minimal one masks of its terms. A family of $h$ masks costs $`O((s+1)(h+1))`$ gates.

## A single increasing function requiring exponentially many calls

Fix $`l\ge2`$, $`n=4l`$, and let

```math
G=[|x|\ge 2l],\qquad
F=[|x|\gt 3l]\lor(x_1\land[|x|\ge l]),\qquad
A=G\land F,\quad B=G\lor F.
```

These are positive circuits of size $`O(n^2)`$, and the normalized expression recovers $F$. Allow **target-dependent** choices of any of the following calls, with any number of positive gates and arbitrary sharing. Count the distinct call sites.

1. Read any of $`A,B,G`$ at $`x\cap D`$ or $`x\cup U`$ for any fixed mask. Calls need not stay on a promised side.
2. Also allow any positive map $`d(x)\subseteq x`$ whose image always has $`G=0`$, or $`u(x)\supseteq x`$ whose image always has $`G=1`$, with the same choice of branch. The maps can use raw input bits. They need not be coordinate restrictions.

The final positive circuit receives these answers and constants. This condition matters. No raw input bits go directly to the final circuit. Any such construction, even with a distribution over the whole construction and pointwise error at most $`\epsilon\lt1/2`$, needs a call budget of at least

```math
(1-2\epsilon)(4/3)^{l-1}. \qquad (12)
```

Choose independently a uniform $`l`$-set $P$ containing coordinate one and a uniform $`3l`$-set $Q$ omitting coordinate one. Their required outputs are one and zero. For fixed coins the final output can drop from $P$ to $Q$ only if some call drops. Two kinds are possible.

* A deletion at $P$ stays low, so only $B$ can drop. It must retain **all** of $P$, a minimal true word. At $Q$ the answer must be low. For a fixed mask this forces $`|D\cap Q|\le2l-1`$, hence $`|D|\le3l-1`$. For a globally low map, its value on the full word contains all its outputs and has size at most $`2l-1`$. In either case the chance of containing $P$ is at most $`\binom{3l-2}{l-1}/\binom{4l-1}{l-1}\le(3/4)^{l-1}`$.
* An insertion at $Q$ stays high, so only $A$ can drop. Its argument must equal $Q$, a maximal false word. For a fixed mask, being high at $P$ requires $`|U|\ge l`$ and we need $`U\subseteq Q`$. For a globally high map the value on the empty word has size at least $2l$ and must be in $Q$. The chance of containing a prescribed $`l`$-set is at most $`\binom{3l}l/\binom{4l-1}l\le (3/4)^{l-1}`$. Bound each factor by $`3l/(4l-1)`$ and use $`(1-1/(4l))^l\ge 3/4`$ by Bernoulli’s inequality.

Use the same seed at both endpoints. By the error guarantee the probability of a drop is at least $`1-2\epsilon`$. A union bound proves (12). In particular the exact two formulas above cannot in general be replaced by a polynomial-size mix of such calls, even using a different positive circuit after the calls.

**Boundary of the claim.** Passing the single raw bit $`x_1`$ directly already suffices via $`A\lor(x_1\land B)`$. The original thresholds defining $F$ can also be computed from unrestricted raw inputs. Allowing a mask to set some coordinates to one and others to zero permits any raw bit to be isolated by one majority query. The exponential bound concerns the specified interface. It is distinct from the [BAND call bound](../neg-band/barrier.md) at `4ea374e7852e83c010466d04f5c8ce75a1f64b42`, which permits raw inputs to a target-independent signed template and compares different targets. Here the target, its two branches, and the switch are all fixed before choosing the masks.
