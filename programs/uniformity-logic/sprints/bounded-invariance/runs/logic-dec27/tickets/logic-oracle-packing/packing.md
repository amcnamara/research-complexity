# Can disjoint windows be used on time?

**Decision for the oracle obligation.** There is an unconditional obstruction separating numerical schedules from realized deterministic delays. The proposed implication for unrestricted inspectors at all oracles remains open here. Even the two possible answers have consequences for ordinary complexity classes.

Let **U** denote the following assertion. In the [charged common-oracle model](conditional.md#model), take any nonnegative integer radius $s$ computable in polynomial time on unary inputs. Suppose for fixed $`d\ge1,\eta\gt0`$ and every sufficiently large dyadic $m$ there are at least $`m^\eta`$ disjoint integer windows with centers between $m$ and $`m^{2d}`$. At every oracle, an everywhere correct inspector fast on empty sources and strictly outside $`|t_M-n|\le s(n)`$ implies an everywhere correct inspector fast everywhere. In both cases fast means a polynomial with a total computable exponent in the description. The inspectors and their exponents may differ.

## What can be proved

| Result | Scope | First unresolved step |
|---|---|---|
| [Deterministic delay obstruction](obstruction.md) | One ordinary polynomial-time radius defeats every finite deterministic continuation menu. Even capped adaptive replies can agree on adjacent times for almost every cut when the maps are increasing. | A general oracle inspector need not factor through those time maps. |
| [Matching positive example](control.md) | The same widths and counts of short windows permit an actual one-call transfer when a good bin has a short nondeterministic verification on the chosen levels. | A polynomial-time test on unary inputs need not supply a verification in the allotted time by direct simulation. |
| [Sparse oracle](conditional.md) | Ordinary $P=NP$ implies failure of U. All adaptive calls, direct oracle probes, malformed sources and empty sources are covered. | Unconditionally the chosen radius is computable in $`\mathrm{FP}^{\Sigma_3^{\mathrm P}}`$. Its membership in ordinary unary polynomial time is unproved. |
| [Verification transfer](realization.md) | If $`\mathrm E\subseteq\mathrm{NTIME}(2^{cN})`$ with a common $c$ on binary inputs of length $N$, then U holds. | The required fast bit verifiers are an extra assumption. |

The first two constructions both place $`2^{\lfloor k/2\rfloor}`$ consecutive point windows in a single interior bin of each sufficiently large dyadic block $`[2^k,2^{k+1})`$, with radius equal to the center elsewhere. Thus even the **per-block counts and cluster widths** fail to decide whether a deterministic clock can use them. The positive example can locate its bin deterministically. In the negative example enumeration in unary polynomial time still gives a strictly separating numerical map.

## An unconditional boundary for the common oracle

If the radius algorithm itself is allowed access to the common oracle, the answer is **negative**, even with one charged query to compute the radius. Use the recursive sparse oracle and selected bins in [the diagonal construction](conditional.md). On unary $y$ in the block beginning at $Y$, return $y$ if $y=Y$. Otherwise probe the summary through $y$ for the fixed immediately accepting source. Once that row is eligible, yes is exactly membership in the bin, so output zero on yes and $y$ on no. The address has length less than $`8Y^2`$. Hardwire the finite earlier prefix. The existing inspector and diagonal meet all the other requirements unconditionally at this oracle.

This identifies a specific use of the **ordinary** running-time hypothesis on the radius that any proof of U must respect. A proof working unchanged for a polynomial-time computation of the radius with access to the shared oracle would fail.

## A sharper consequence of an affirmative answer

Let $Z$ be the unary language of points in the selected bins in the [sparse construction](conditional.md#choose-one-bin-without-enumerating-all-long-payloads). Its definition and the recursive oracle require no class hypothesis. If U holds then **no polynomial-time subset of $Z$ has the prescribed packing of points**. Explicitly, for every $`V\in\mathrm P`$ with $`V\subseteq Z`$, every fixed integer $`d\ge1`$ and every $`\eta\gt0`$, there are arbitrarily large dyadic $m$ with

```math
\#\{y:m\le y\le m^{2d},\ 1^y\in V\}\lt m^\eta .
```

Indeed set the radius to zero on $V$ and to $y$ elsewhere. This can only enlarge the old windows. The existing exact inspector still satisfies the exterior and empty-source guarantee. The impossibility of an everywhere clock at that oracle does not depend on the radius. If the displayed scarcity failed, the points of $V$ would witness packing for this ordinary polynomial-time radius, contradicting U.

In particular U would put this explicit $`\mathrm P^{\Sigma_3^{\mathrm P}}`$ tally language outside $`\mathrm P`$, and hence imply $`\mathrm P\ne\mathrm{NP}`$. In the other direction, any actual counterexample to U yields for **each** $c$ a language in $`\mathrm E`$ outside $`\mathrm{NTIME}(2^{cN})`$, by the verification transfer. These implications do not determine the truth of U.

## Handback

The first issue for review is the separation between an ordinary polynomial-time selection rule and the higher-complexity rule used by the sparse oracle. Check in particular that the selection predicate sees earlier bins as a finite input, and that the trial uses the same marker domain for all visible levels. The independent positive test is whether a proposed radius provides fast verification of its separated times, counting work **inside** the blank simulation. A polynomial running time measured only on the caller's input leaves that test unanswered.

[Correction to the closed delay proof](correction.md) · [Prior work and scope](prior.md) · [Checks and replay](verification.md)
