# Which gates of a full separator could serve twice?

Use the [basic law and costs](dense.md) on the full promise $D$. Write $`C_N=C(D)`$, $`U_N=U(D)`$ and $`L=4(m-2)w`$. The target is $`U_N-C_N=o(N)`$. We give a necessary test for a proposed correction from old signals, a sufficient condition on a separator, and an unconditional price for a separate branch. None requires an answer to a mixed instance.

## What a separate readout must retain

Let an ordinary full separator cost $`C_N+\delta`$. Its design is arbitrary. Consider a final Boolean answer on $E$ using raw bits, constants and any signals of the old circuit at **complete freezing**, with $d$ additional binary gates and any NOTs. We even allow arbitrary Boolean two-input gates in this count. The actual frozen operations on $E$ are special cases because the [status test](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/stable.md#what-a-single-difference-forces) depends only on the signed physical sources, and each frozen binary on $E$ is locally ordinary or complemented accordingly.

In the backward cones actually used, let $h$ count distinct old binaries of the flipping type (plain gates with at least one plain parent). One may also cut away some flipping outputs and substitute constants, one fixed bit per cut gate shared by every use and every row of $E$, provided the answer still works. Retain the **original** operation types at the other nodes and count only the flipping gates still used. In particular this covers a readout that must succeed for arbitrary values at those cuts. A correct readout satisfies

```math
L\le 2(d+h+1)+\delta . \qquad (3)
```

This is a statement about accessing old signals, including signs and arbitrary fan-out. It applies to a readout of the original circuit without feeding changes back into that circuit. It only needs the last frozen prefix on $E$.

Suppress NOTs for counting. There are at most $`t\le d+1`$ distinct inputs to the readout after trimming it to its output cone. This follows by reserving one of the $`2d`$ ports per nonfinal binary, also allowing one direct input when $`d=0`$. Count those inputs, including any raw terminals, as tips of a union of old cones. Write $p$ for its plain gates, $g$ for its guards and $l$ for its nonconstant raw terminals.

* Every raw terminal or binary is a tip or supplies a port. A plain binary has two input ports and a guard at most one nonconstant one. Consequently $`l+p+g\le t+2p+g`$.
* Every plain gate is itself a tip or feeds a guard or a flipping gate. Thus $`p\le t+g+2h`$. Even if a signal feeds many gates, the count only needs one receiving port. A port can receive only one source.
* In ordinary evaluation any old guard can be replaced by a constant or its other signed input without adding a gate. Do this simultaneously in topological order on the original ordinary circuit. Its answer on all of $D$ survives. Hence even the total number of old guards is at most $`\delta`$.
* Each of the $L$ [common opposite pairs](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md#common-errors-on-sensitive-pairs) forces its particular raw bit into these cones. Locality on $E$ excludes variation coming from a different row or from classification. Therefore $`L\le l`$.

Combining gives (3). [Readout.lean](Readout.lean) checks the overlapping finite set count, including the deduction about both possible plain input ports. The gate classifications, guard removal, cone and sensitivity hypotheses are by hand.

In particular, with $`\delta=o(N)`$, a readout that discards all old flips needs at least $`N/2-o(N)`$ new binary gates. Conversely a sublinear readout must retain a cone with at least $`N/2-o(N)`$ old flips. A readout with **one** observed signal could have a large such cone. This is why the conclusion does not charge a linear overhead for output stability. There is no rule allowing actual old flips to be replaced by independent adversarial bits.

### A stronger test on the entire promise

Suppose we ask an arbitrarily redesigned full separator of size $S$ to pass the actual stability test **and** to remain correct on $E$ in a second evaluation. In the second test keep the final frozen local operations but replace all except at most $h$ of its flipping gates by constants. It suffices to ask for **one** successful choice of the retained gates and one bit for each replacement, fixed across $E$. We do not rerun the tag tests after making these substitutions. Taking the whole design as the old circuit in (3), $`d=0`$ and $`\delta=S-C_N`$ give

```math
S\ge C_N+L-2h-2 .
```

In particular $`h=o(N)`$ forces an additive $`N-o(N)`$ loss even with all hidden wires unobserved. A [separate guarded branch](patch.md) passes this stronger test at extra cost at most $`2N+O(m)`$, even allowing every replaced gate to give arbitrary bits. This rules out a proposed normalization that would leave only a sublinear set of flipping gates doing useful work at the last prefix. Equivalently, in any positive solution at cost $`C_N+o(N)`$, **every** such simplification preserving even just the common labels must retain $`N/2-o(N)`$ flipping gates. This consequence compares to the actual ordinary optimum via guard removal, without subtracting two lower bounds.

## A sufficient condition with shared changing signals

Here is a test of a given full separator $K$ of size $S$. First make the [shared token copies](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/guards.md#which-exemptions-matter) on the $`m+1`$ eligible positions by OR with themselves and redirect all old uses. Only these copies may use raw tokens, including in additional circuitry. This preserves the ordinary computation and prevents hits outside $`T'\cup E`$. Evaluate the following conditions on this normalized physical circuit, still with the original whole-domain law.

Choose a set $A$ of gates containing their own gate ancestors, including the token copies. Let $B$ be the remaining gates, including the old output. On $E$ call an output of $A$ potentially changing if it is a flipping gate or has a flipping ancestor. NOTs count as physical gates and pass the status of their sources. Require three conditions.

1. On each row of $E$, ordinary evaluation of $B$ gives the required bit even if the potentially changing signals crossing from $A$ are assigned arbitrary bits. All uses of one such signal get the same bit. Other signals from $A$ take their ordinary values.
2. Choose $f$ distinct source wires, possibly raw inputs, crossing signals or wires inside $B$. Every flipping gate in $B$ has at least one directed path to it starting with an edge from a chosen wire **into** $B$ and continuing in $B$. The path has positive length. It suffices to check the earliest flipping gates in $B$ under reachability.
3. With $q$ added physical gates, form a signal $v$ using only $A$, terminals and these new gates. Under complete freezing on $E$ require $v$ to give the label. It may be wrong in ordinary evaluation or at any earlier time. The wires it reads in $A$ retain all their other uses.

Then

```math
U_N\le S+(m+1)+q+f+O(1) . \qquad (4)
```

For an ordinary final decoder on the frozen inputs of $A$ one can meet condition 3 by guarding each computed interface and every new binary before use. With $d$ ordinary binary gates and $n$ NOTs this costs at most $`3d+n+2`$, since there are at most $`d+1`$ incoming signals. Alternatively the decoder itself may deliberately use flips. Inequality (3) applies to either final readout with the normalized surplus and the actual fresh binary count.

To prove (4), form $`j=v\lor v`$ and $`c=j\land\neg j`$. The signal $v$ varies across $E$ when frozen, so it cannot be a signed literal constant. Thus $j$ and $c$ are plain, and $c$ flips on $E$. For each chosen wire $u$ insert just one $`u\lor c`$, redirecting its old outgoing edges into $B$ through that gate. Use the exact physical source, counting separate signs separately if both are chosen. Leave edges into $A$, the decoder and the new switch untouched. The new graph is acyclic. With the protected constant-size selector of [the joint circuit](trees.md) use $v$ for $`c=1`$ and the old output otherwise.

Ordinarily $`c=0`$ and the new computation agrees with $K$. Off $`T'\cup E`$ there are no changes. On $E$ until $c$ freezes it is exactly zero. No inserted delay gate or descendant in $B$ can freeze before it. The remaining gates in $B$ that can freeze have unchanged input ancestry and were locally ordinary by condition 2. Thus $B$ evaluates its ordinary function of the current boundary values, which suffices by condition 1. At the freeze of $c$, every gate needed by $v$ has already frozen. The switch becomes one and stays one, so condition 3 suffices for every subsequent prefix. This proof uses only precedence edges in one paid graph. No ordinary output check is imposed on a hidden branch after the handover.

A near-minimum $K$ with $`q+f=o(N)`$ would settle the question positively. The hard part is finding such a split. A small number of observed tips alone says nothing about condition 1, and (3) precludes obtaining condition 3 cheaply from only signals with no flipping ancestor.

## Testing both directions of reuse

On the parent grid $X$ alone the sufficient condition is attained. Start with an ordinary circuit having the shared pair ORs, alternating columns and ordinary row chains, and a protected readout selecting the common label from the row ORs on $E$. Put the pairs and columns in $A$. The pair values are locally exact, and the ordinary column results are ignored on $E$. One first pair input of each row suffices to delay every flipping row gate. The readout is protected. Form $v$ by reading out the frozen column ORs and the leftover raw bits with the protected common label calculation. This has $`q=O(m)`$, $`f\le k/s`$ and $`S=C(X)+O(m)`$. Condition 3 uses many flipping gates already in $A$.

On [the dense family](dense.md) with all arrays targeted, applying the same sufficient criterion relative to that family would instead require

```math
(S-C(Y_{\mathcal A}))+q+f\ \ge\ N/4-O(m) .
```

Indeed (4) works unchanged with only the required output rows restricted, so the [port lower bound](ports.md) applies. Even a completely different stable design cannot get around that comparison. The new fixed-partner tests invalidate the first shared pair gate of the old design. Allowing the two-level rewrite [recovers part of the sharing](trees.md), with the residual loss proved for all designs.

The first missing transfer to $D$ is control of ordinary optimum under restriction. The full [ordinary lower bound](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/stable.md) is already $`(9/4-o(1))N`$. Even the *upper* bound for the stable dense family is only $`7N/4+O(m)`$. A near-minimum full separator need not be near minimum on the dense family. Differences of minima are not monotone under adding rows, as witnessed in both directions by $`E\subset X\subset Y_{\mathcal A}`$ for all arrays targeted.
