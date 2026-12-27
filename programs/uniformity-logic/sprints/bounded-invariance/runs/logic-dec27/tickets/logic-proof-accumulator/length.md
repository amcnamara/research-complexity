# Arbitrary proof choice at the unmarked completion

**Strengthening.** The two nonimplications admit a stronger conclusion than defeating writers. With a modified stage, there are recursive oracles $X,Z$ with

```math
 P^X(B_0)\ \land\ \neg E^X(A_1),\qquad
 P^Z(A_{\rm fin})\ \land\ \neg E^Z(B_{\ast}).
```

The notation is from [the ordinary comparison](transfer.md#what-one-accumulator-can-certify). Each positive assertion gives actual writers for one unrestricted proof system. Each negative assertion excludes **every** unrestricted sound polynomial-time system as a common target even if arbitrarily expensive translation is allowed and only the resulting proof lengths are bounded by a polynomial per competitor. Here formula truth, all producers and all verifiers use the same charged oracle.

Both statements hold with the negative classes replaced by $`D_1`$ and $D$ respectively in the unbounded case of [the joint budget test](threshold.md). The oracles can depend on the functions. These results imply the corresponding writer failures since writing time bounds length. They do not give an example separating length from writing for a single fixed class.

## The quantifier that changes the stage

In the [writer diagonal](diagonal.md#elimination-or-diagonal-step) at `dabee553c37fff233917e1b95f8c9664f4a84741`, the object preserved is the query transcript of a proposed writer followed by the target. For arbitrary choice of a short proof, enumerating all choices and verifying them may read the whole new table many times. But there is **no need to preserve the search** for a proof. We change the stage, making no assumption about length failure for the previously specified writer-only oracles.

For the budget variant use [the smaller banks](threshold.md#smaller-banks-for-the-lower-implication) at `f2a202694e24b564a000072593bd8308bd925a2f`. Use the same candidate $`D_i`$ for each proposed target $`V_i`$ and keep the same positive flag rule. Enumerate all pairs of a clocked target index $i$ and a positive integer $k$. At a trial let $n$ be the full length of the typed source proof $`z_x`$, independent of $x$. Put $`b=(n+2)^k`$. Choose a constant $D'$ for this pair so that $`p=2^{D'a}`$ covers all of the following for sufficiently large scales.

- The source proof length, all current raw addresses and $b$.
- The entire verification of **any one** word of length at most $b$ by $`V_i`$, including forming its output, writing and receiving queries and evaluating the clocked default if needed.

This uses $`n=2^{O_i(a)}`$ and a fixed clock for the proposed target. The length bound is measured on the original full source proof. A multiplicative constant in any proposed polynomial bound is absorbed by increasing $k$.

### After the elimination test

Keep the first finitely many active positive descriptions and the retries on a false proof exactly as in [the finite stages](diagonal.md#finite-stages). They depend on the cutoff but require no writer. Suppose elimination is impossible. For each $x$, let $`O_x`$ be the unmarked completion through $p$ with $`G_x`$ and empty $R$, and let $`F_x`$ be the exact text on $`z_x`$. This test may enumerate all possible words $z$ of length at most $b$, including the empty proof, the complete branch, malformed frames and alternate encodings. Determine whether

```math
 \exists z,\quad |z|\le b,\qquad V_i^{O_x}(z)=F_x . \qquad (1)
```

1. If (1) fails anywhere, keep **that entire unmarked prefix**, flags included. Absence is permanent. Every execution in this finite set stays within the frozen prefix no matter which longer bits are eventually set. The source output is true there. This is a length failure.
2. Otherwise choose a particular witnessing word $`z(x)`$ for every $x$, for example the first in length then lexicographic order. It can encode arbitrary facts discovered during the search. For the rest of the argument use just the transcript of **one target execution** per $x$, on $`z(x)`$ in $`O_x`$. This choice is made before drawing any path labels $y$.

In the second case the [bad-fraction estimate](diagonal.md#why-a-surviving-family-of-tests-rarely-detects-the-planting) or its [joint budget form](threshold.md#counting-pieces-inside-a-block) applies to this same family of active new flags. Its quantifier allows **any eligible proof selected as a function of** $x$. In particular a good $x$ works for every one of the at most $p$ flags queried on the selected target execution. For that fixed $x$, the probability over $y$ that a direct query or a relevant production trace hits a changed triple, or that a queried flag changes despite its trace avoiding such a hit, is at most

```math
 p(1+T)2^{-8s}+p\,2^{-s}\lt1,\qquad
 s=a^2,\quad T=2^{O(a)} .
```

Here $T$ bounds the production traces for the fixed finite set. The calculation is conditional only on $x$ and the resulting fixed transcript in the unmarked completion. An unqueried flag may change. The transcript may contain arbitrary dependencies on the exact proof string. Some planting leaves all answers **on this execution** unchanged. Keep the corresponding planted prefix with genuine flags.

On the very same word $`z(x)`$ the proposed target now prints the very same $`F_x`$, which is false on the planted path. No demand that $`z(x)`$ still be found, or even be designated by a translation procedure in the planted completion, enters this contradiction. The soundness requirement quantifies over **all** words. Later bits cannot remove the falsifying assignment or change the run. All searches are finite, including the search for a preserved transcript. The original large-scale guarantees imply termination.

### One competitor for all lengths

A target sound in the resulting oracle could never have had the planted case at its own index. The arguments for global soundness of its single competitor $`D_i`$ and for covering all positive systems by actual writers are unchanged. For every $k$ we have preserved some source proof whose exact text has **no** target proof of length at most $`(n+2)^k`$. Thus for this globally sound competitor no common polynomial bound works. A finite set of missing short proofs for a complete target would have been absorbed by a larger $k$.

By the [walk proof maps](diagonal.md#consequence-for-the-earlier-walk-comparison) each new oracle also satisfies $`P^O(W)`$ and $`P^O(Q)`$ but fails $`E^O(C)`$. The failure uses the polynomial map of the original competitor's supplied proofs into $C$, since a polynomial length bound after this map would still be polynomial in the original length. The calculation does not identify the inspection test with either translation property. In particular the same finite inspection equivalences can coexist with unequal translation requirements.
