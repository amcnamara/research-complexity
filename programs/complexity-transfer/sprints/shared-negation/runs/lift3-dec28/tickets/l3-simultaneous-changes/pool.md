# Counting two effective substitutions on one chain

**REDESIGN · compare · candidate.** The first step toward a sharp price for simultaneous robustness is to bound how often the first substitution can change the word at all. The bound applies to a single decision with unrestricted positive sharing, raw bypasses and interleaved NOTs. It uses no properties of the circuit's method of recovery.

## Fixed experiment

Keep the [shared-negation brief](../../../../SPRINT.md#one-fixed-comparison) and [Lift2 host](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Freeze all constants, the labelled four-regular ordered split graph, trees, request order, matching and singleton first-core charge before choosing any circuit. Set $`P=16v`$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. The positive closure $U$ contains all supersets of coherent binary edge-address rows. The negative closure $V$ contains all subsets allowed by common two-entry edge tables satisfying the given parity at each vertex. Require deterministic nonuniform zero error with other answers free. Size $s$ counts each physical binary AND or OR and unary NOT once, including input complements and shared producers. Inputs, constants, wires, fan-out and depth are free.

Fix one such circuit of size $`s\le P^8`$ with $k$ NOTs and number them in any topological order. The word is their **actual input bits**, earliest most significant. Cut at every NOT output. For a raw point $x$ and a proposed word $w$, write $`B_j(x,w)`$ for the ordinary input to NOT $j$ when all NOT outputs are supplied by the bitwise complement of $w$. The function is increasing in raw bits and decreasing in the word, and uses only earlier digits. This includes all ordinary forward uses of inputs to NOTs. Put $N=2^k$.

For a matched pair $i\lt j$ replace the output of $i$ just in the exposed positive cone of $j$ by constant $c$. This changes every such direct path, with no intervening NOT. The other producer functions and the final output function are unchanged. Multiple interventions use this same definition simultaneously. A later trial input sees the **resulting** earlier NOT outputs. A replaced supply may agree with the true output. Call an intervention effective at its target if the realized input $w_j$ differs from $`B_j(x,w)`$. In that case $w_j=c$ and the ordinary value is $1-c$ by positivity. With no earlier intervention at the point this is exactly a changed target. For later sites the comparison is with the ordinary input on the reached prefix.

If binary gates are shared, isolate the input of each affected NOT by copying its positive cone up to the raw ports, constants and NOT outputs. Preserve every ordinary use outside that input. For $u$ affected targets the total size is at most $`s+u(s-k)`$ with unchanged NOT count. None of the trials may supply extra advice or choose a new decoder.

## Which tests suffice

Choose disjoint groups of pairs $H,J$ in a matching, of sizes $a,b$ respectively, with $a,b\ge1$. Every **target** of $H$ is earlier than every target of $J$. There is no restriction on the interleaving of the sources. Require success of

* the honest decision,
* every single change at $H$ with either constant,
* every joint change at one $H$ pair with either constant and one $J$ pair with **one** as its constant.

It suffices that the trials succeed on the original residual $`X=U\cap Z,\ Y=V\cap Z`$ where $`Z=\{F_-=0,F_+=1\}`$ is the [reviewed regional disagreement](../l3-review-projections/review.md). We do not assume success of any other joint assignment in the lower bound. In particular only polynomially many tests are used even when the requested tolerance is much higher.

## One chain, paid at a fixed polynomial price

Apply [common descent](../l3-essential-arcs/descent.md#positive-guards-make-every-trial-descend) at `6912fecee8f21e58ad20b01ae53bf831c64a82ce`. Here are the price and simultaneous choice details. Use the [interior placement](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd`, assuming induced simultaneous packing, full Index lifting at the fixed alphabet $`2^{32784}`$ and connected rational Tseitin degree. Take a fixed interior weight interval of linear length. Put $`q=1+2a+2ab`$. Use disjoint tasks of order a sufficiently large constant times $`\ell`$, each of positive cost strictly above

```math
                      B=3sq+q+P^8+1.
```

This is $O(P^{24})$ even for $k=s$. For any other fixed size degree use an analogous fixed polynomial. The same placement by constants and wires gives $`m=\Omega(P/\ell)`$ independent tasks with top a success, whose conjunction is the required answer throughout the placement inside the residual. The larger auxiliary price buys simultaneous descent. The tested decision and the honest interval comparisons keep the literal cap.

Start all tasks at top, varying one fresh task at a time. In each version the word increases weakly in lexicographic order on raw chains by its first difference. Form the [positive guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-guard-for-all-later-branches) at that version's current top word. Cut all NOTs to their guessed outputs and fold the cut producers backwards into the cut decision by OR at a guessed zero and AND at a guessed one. The first discrepancy forces the comparison. On a tie this gives the actual answer. Each guard costs at most $3s$ including the copies. Their OR rejects all failures since no word exceeds its top guess. It must miss some success. Save such a success minimizing the honest word among those missed. Every version strictly drops.

For the original interval test let $l$ be this saved word and $u$ the maximal honest failure word on the task. If $l\ge u$, adding the honest guard at $u$ to the OR solves the task. If $l\lt u$ and some positive circuit of price at most $P^8$ separates $`X_{p\ge l}`$ from $`Y_{p\le u}`$ for the honest word $p$, add it instead. Either addition contradicts the choice of $B$. Thus $`(l,u]`$ is nonempty and hard at the literal price. The next maximum is at most $l$ because the fresh block starts at top. This gives the disjoint hard intervals on the same chain.

Reverse the saved points including the initial top. Every tested version has distinct words along this increasing raw chain. From now on we use only that finite hypothesis. Put $S$ equal to the honest words on the chain. Thus $`|S|=m+1`$.

## An injection per choice of constants

Fix $c$. Collect the displayed words after just the first intervention with constant $c$ at an $H$ pair, whenever it is effective. Denote this collection by $T_c$. At a fixed displayed word $w$, ordinary producer vectors $B(x,w)$ are ordered coordinatewise along the raw chain. On an effective incidence the vector differs from $w$ at just the target, replacing $c$ by $1-c$. The vectors have equal weight, hence must coincide if they share $w$. The mismatch set identifies the trial. Its word identifies the chain point by strict descent. Thus $T_c$ is a set with one element for each effective first incidence.

Likewise, among joint trials with constants $c,1$, every incidence with **both** interventions effective gives a different word. The two mismatches give the same weight change $`(1-2c)-1`$ in every such incidence, even when this is zero. The mismatch set identifies both pairs. There are at most $N$ such incidences. This is the injection from [the earlier two-change test](../l3-essential-arcs/joint.md#a-common-sequence-for-the-first-and-second-changes). We will use it without any assumption on markers or recovery.

## Pool all first trials

The set $T_c$ need not itself follow the raw order. The following weaker property is enough. For a $J$ pair $i\lt j$, suppose two words $y,z$ in $T_c$ agree before $i$ and have $y_i=0,z_i=1$. The raw point of $y$ is strictly earlier than the point of $z$. Indeed $i$ is a source, hence never a changed target. Its ordinary input with that common prefix cannot be one on a smaller or equal raw point and zero on a larger one. This works even when the two trials changed different targets **before** $i$.

On the entire word cube predict a one at $j$ when $z_i=1$ and there is $`y\in T_c`$ with

```math
    y_i=0,\quad y_j=1,\quad y_{\lt i}=z_{\lt i},\quad
    y_h\ge z_h\quad(h\lt j,\ h\ne i).                             \qquad (1)
```

Otherwise abstain. A prediction uses only the prefix before $j$. At an error on $`z\in T_c`$ add the $J$ intervention with constant one to the first trial that produced $z$. It preserves the first effective change, because its target is later. At $j$ the witness $y$ has ordinary value one, since $j$ was untouched in every first trial. The raw inputs for $z$ are larger, the new supply at $i$ agrees with the one at $y$, and the other supplies before $j$ dominate those at $y$. Thus the second intervention is effective too. Distinct errors identify distinct point and pair incidences. By the injection, at most $N$ errors occur.

For completeness use [the single-fault count](../l3-essential-arcs/matching.md#successful-predictions). Let $A,E$ count correct predictions and errors. On the uniform cube

```math
     C=(3/2)^A 2^{-E},\qquad
     \mathbb E C=1,\qquad C\ge (3/2)^{A-2E}\ge A-2E.              \qquad (2)
```

The factors $3/2$ and $1/2$ average to one conditionally on the preceding bits. Thus on $T_c$ there are at most $3N$ correct predictions. On a pair of ones where the rule abstains erase its source one. The erased word lies outside $T_c$, since membership would supply (1). If two erasures at different sources agree, the word erased at the later source would supply (1) for the earlier one. Equal erased positions identify the same word and pair. Hence there are at most $N$ such abstentions.

Let $G$ be the count of double ones among $J$, $`d=|T_c|/N`$ and $`z=\mathbb E[G\,\mathbf1_{T_c}]`$. Then $z\le4$. Under uniform bits $G$ has mean $b/4$ and variance $3b/16$. Cauchy–Schwarz gives $`(4z-bd)^2\le3bd`$. Using $`(4z-bd+3)^2\ge0`$ yields $`bd\le8z+3\le35`$. We have proved the budget

```math
          \#\{\text{effective first incidences of sign }c\}
                 = |T_c|\le 35N/b\quad(c=0,1).                   \qquad (3)
```

The factor $b$ is what is lost by counting trials on separately selected chains. [The next step](squares.md) spends this bound simultaneously on the two orientations of the honest word.
