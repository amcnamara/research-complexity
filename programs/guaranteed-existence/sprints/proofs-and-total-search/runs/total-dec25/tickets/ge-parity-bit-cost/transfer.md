# Receiving decision on separate pointer bits

The [prediction](prediction.md) was recorded before opening SYNTH's argument. My starting point was the [whole-pointer obstruction](../ge-parity-mobile/proof.md) at `eb4a39e6bbd1deb9cebe4b6dffb1bc2cf4c52cfd`. I expected a possible loss in general even for narrow predicates, but a linear bound for these tags once the logarithm of the number of labels is charged.

## What the joint observation budget says

Let $`L=|W|`$ and $`h=\lceil\log_2(L+1)\rceil`$. Grouping $h$ bit trees into a single name can charge $`hq`$ rows and $`ha`$ extra residuals per pointer. Simulate the bits with the same input and the same initial residual at that label. The previous theorem gives

```math
t\lt64(4hq+4ha+r+\ell+3).
```

If $`C=\log_2 L+q+a+r+\ell+1`$, then $`h\le 2C`$ and this inequality alone gives $`t\lt704C^2`$. Thus whole-name simulation by itself yields only a square-root lower bound on $C$.

The [actual span test](../ge-parity-mobile/proof.md#a-reporting-transcript-with-no-valid-tag-in-its-span) also survives. For every nonzero nonroot transcript combine the bit logs of the two proposals, their reciprocal calls and the decoder. An absent name needs no reciprocal check. Count every named check even when the proposals disagree. Take $k$ to be the maximum rank of the lifted tags in the combined log and $s$ the maximum number of distinct rows, over these transcripts. Then $`t\lt64(k+s)`$. The maxima may occur on different paths. If $`k+s`$ itself is bounded linearly in $C$, this proves a linear lower bound already. Per-bit pricing alone provides no such union estimate. For example different bit trees can each read a different row even when each budget is one. Our [decoder bound](proof.md) avoids a premise on these overlaps.

## What the replay transfer preserves

**Accept the sufficient condition** in [SYNTH's replay argument](../ge-synth-pointer-bits/replay.md) at `7084ac73d1edc0ddf54a95be3bba87b99f332867`. The fixed name contains a proposed Boolean history. A mutual edge verifies every stored answer on its own prefix. This is why the access needed to recompute a coordinate at the later label matters even on an impossible history. Rechecking just the newly appended answer can leave extra reporting endpoints.

With a common free tag, each legal earlier bit test remains legal at later history labels. With distinct free tags that implication requires a proof. At two sites take zero targets and the later observation tag zero. In one input every block vanishes. In the other, flip the first coefficient of the first output bit in the block from site two to site one. The later free view is identical. For an earlier tag with just the affected bit at site two set, the first residual bit changes. No function of the later free view and a fixed name replays that bit on both inputs. One extra full residual suffices to restore this particular observation.

**Reject a sublinear total cost via replay for these tags.** If the only reporting labels are the $`2^k`$ possible completed histories of $k$ Boolean answers, apply (5) just to their decoders. The inputs on which a given history is true need never be characterized. With $`D`$ as in (4), a common initial tag gives $`1\le(3/4)^t+2^k D(t,r,\ell)`$. Even with different initial tags,

```math
t\le r+\ell+1+\frac{k+\log_2(2^\ell+1)}{\log_2(4/3)} .
```

This lower bound does not depend on the cost of computing the Boolean answers. It applies even when each bit can access the entire input. The conclusion is stronger than the fixed-list obstruction from zero blocks, since it allows input-dependent answers and arbitrary adaptive decoder trees. If extra legal labels are introduced, count the entire covering family.

## Why the bounded-width comparison differs

[Göös et al., v3, 22 July 2024, §3.1](https://arxiv.org/pdf/2205.02168v3#page=11) discuss larger alphabets and the cost of binary encoding. The [mutual line in §3.2](https://arxiv.org/pdf/2205.02168v3#page=12) permits a defective distinguished vertex as an answer. Here the distinguished vertex is always a proper source, with no predecessor. Both settings require every other proper source and proper sink to decode, and isolated nonroot vertices are silent. [Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13) takes depth per encoded bit and per complete decoded output. [Lemma 4](https://arxiv.org/pdf/2205.02168v3#page=22) reads four complete pointer values and a solution tree within five times the depth. The [prior comparison](../ge-synth-simultaneous/pointers.md) at `5b51ce16f677e9a161030ff6f415a34bef327772` explains the cost of explicitly concatenating the bit trees.

The [pyramid argument](../ge-synth-pointer-bits/pyramid.md) at `a85a610753a405d95c44b3ddbdaeb0d4c2c9deab` gives evidence against width alone preventing a loss. Its width-eight three-block clause relation admits short histories of Boolean tests with a cheap final clause decoder. At pointer-bit depth of order $`\sqrt n`$ the claimed log size is $`O(\sqrt n)`$. The whole-name lower bound of order $n$ depends on the cited [integer mass premise](../ge-synth-simultaneous/product.md). My receiving decision is conditional on that premise for the separation. The tagged result uses neither the pyramid upper bound nor that premise.

There is also a basic verification difference. In the [query verification convention of Definition 1](https://arxiv.org/pdf/2205.02168v3#page=10), testing a fixed answer uses the original input bits. For the fixed tag with every bit one, every input bit participates in exactly one required zero residual coordinate. At the all-zero input this tag is valid. Flipping any single input bit invalidates it. An exact test on this input must read all $`t(2+6(t-1))`$ bits, while the residual oracle tests the tag in one call. The two-bit predicate at one site gives no constant-width violation certificate for the full tag on the raw input. No separation for arbitrary constant-width formulas follows from this ticket.
