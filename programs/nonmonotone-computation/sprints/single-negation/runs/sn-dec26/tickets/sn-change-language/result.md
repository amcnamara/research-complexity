# Which changes can make a positive replacement cheap?

**Changing the support language on the same producer does not suffice.** There are increasing bits with a linear one-NOT source, a minimum-size producer for its exact one cofactor and linear total rectangle count for the maximal sound language. Every sound covering language on this producer forces every allowed positive replacement to have size $`n^{\Omega(n^{1/10})}`$ or larger along the constructed lengths. This includes changes with no restriction on the new counts. The decision itself has linear positive size.

For this family even optimizing over **all minimum-size** producers fails. Increasing the producer size from $n-1$ to $n$ lets the maximal sound language attain a linear replacement with linear total rectangle count. The change is a binary AND with both wires reading the old output.

## What the language can control

Fix the increasing target $f$, the zero cofactor $A$, and the proof supports of a producer $Q$ of the one cofactor $B$. Write $`J_K`$ for existence of an enabled proof accepted by $K$. Assume $`A\lor J_K=f`$ for at least one language. Let $M$ accept every proof on whose support $f$ is true. Evaluating at the support shows every sound language is contained in $M$. Monotonicity shows $M$ is sound, so it also covers. With no new price cap, feasibility for a positive $J$ under **some** new language is precisely

```math
 \uparrow\{x:f(x)=1,\ A(x)=0\}\ \subseteq\ J^{-1}(1)\ \subseteq\ J_M^{-1}(1).
```

The lower inclusion follows from required agreement and monotonicity. Both inclusions suffice by choosing $M$. This step uses no rectangle hypothesis. With a price cap the inclusions remain necessary. They also suffice whenever $M$ meets that cap, as it does here.

In the [construction](construction.md), $Q$ takes one point-value label in each of $2d$ groups and one of two selectors. On the zero selector the misses are exactly the words with no common polynomial fit. The other selector is optional. A full polynomial graph, using many labels in each group and the zero selector, satisfies $A$. Every proof available there selects just one label per group, hence has a **false** support. The upper inclusion consequently forces rejection even on these true inputs. The [separator estimate](separator.md), using [conditional moments](moment.md), charges every gate of any positive DAG once. It gives the lower bound from these two obligations alone.

The [one-hole covers](covers.md) work because the opposite half of a proof supplies a complete interpolation basis. The total price, including leaves and all source gates, is $`s+b+R+1=O(n)`$. Prime row and column counts can be exponential in the interpolation dimension at the same cut. They play no role in the price.

## Changing one requirement at a time

The same instance can start from the default language accepting a proof just when the positive guard $G$ vanishes on its support. On $Q$ that means non-fit for either selector. It covers all misses and has the same linear upper bound on rectangles by dropping the selector exception in the cover.

For **any** exact producer of $B$, the default enabled answer is

```math
 E(x)=[\exists y\subseteq x:\ B(y)=1,\ G(y)=0].
```

A low proof supplies such a $y$ by its support. Conversely take a proof enabled at $y$ and use monotonicity of $G$ on its support. Every language requiring low supports has enabled answer at most $E$. In this family every $B$-true subset of a full polynomial graph with selector zero contains a fitting word and therefore has $G=1$. So these graphs remain excluded by $E$ on **all** producers. This proves a second obstruction even if changing the producer costs nothing.

| Changes allowed from the default rule on $Q$ | Result on this family |
|---|---|
| Any acceptance rule, same producer | The graph inputs have only false proof supports. |
| Any producer, require low supports | The same inputs have no low subset satisfying $B$. |
| Any rule and any producer with $n-1$ gates | Counting wires forces minimal supports, so the first obstruction persists. |
| Both changes, one extra gate | Two independent uses of $Q$ can witness a collision. The maximal language enables exactly $f$. |

## Why simplification of the one cofactor matters

In general, keeping the entire positive circuit $`H(x,1)`$ **before constant folding** makes $`J_M=f`$. When $A$ holds, a proof of $`H(x,0)`$ never uses the zero pin. It survives at the one pin and its support already satisfies $A$. On a remaining positive input, $B$ holds and $G$ vanishes. Every enabled proof then has a low support by monotonicity of $G$, hence a true support. This identifies the upper endpoint but gives no general small cover for $M$.

In our example retain the source expression $`Q\land((C\lor u_1)\lor 1)`$ before folding constants, where $C$ is the collision test. Use separate internal gates for $C$. The maximal language enables $f$ by taking a collision proof or the second selector on $A$, and the constant branch for remaining positives. Inside $Q$ the constant branch retains the original matrices and all other columns accept every row. Inside $C$ all completions accept. At the two extra ORs the constant choice is the only kind of row that can reject, and leaves have one row. Thus this unsimplified producer also has linear covers. The question allows a fixed exact producer, including the simplified $Q$.

## Prediction, controls and decision

The pretest prediction was that the zero cofactor could settle large inputs all of whose available supports were false. It matched. I knew the [earlier fixed-language construction](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/explicit.md). There the [cheap selector alternative](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/controls.md#what-changes-on-the-explicit-source) accepts all proofs using the requisite selector. Here accepting all proofs of the compulsory selector admits fitting words with false answers, and ignoring that selector misses positives. The [reversed guard](https://github.com/amcnamara/research-complexity/blob/9bc66f9abda13c7922e3532a64207eb6dc195d97/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-090558-guard.md) has a different outcome. Full occupancy and an adjacent pair of one-ports already give the upward closure of its misses by retaining that edge and completing an orientation. This cheap test lies below every covering language. Its prime-width comparisons do not imply a rectangle lower bound here.

**Decision for reuse.** Drop the implication from small covers to cheap replacement on an arbitrary fixed producer. If the producer can also be enlarged, [the scope calculation](covers.md#scope-if-producers-may-be-optimized) reduces unrestricted new covers to the cost of the positive decision. For support-only languages with polynomial new counts, the remaining question is whether a producer can always add the needed true supports without making membership expensive across the original cuts. A branch tag would separate the new proofs, but equal supports can occur on both branches. This example allows the joint change even with polynomial new counts. It leaves unrestricted removal of a single NOT open.

See [checks and sources](checks.md) for replay and formal coverage. This is a structural counterexample by hand, awaiting independent review.
