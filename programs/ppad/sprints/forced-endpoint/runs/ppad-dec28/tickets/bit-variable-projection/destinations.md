# What the simultaneous test implies for tensor networks

The [restriction argument](restriction.md) has a quantitative consequence. Let $`n=2^k`$ with $`2n+2\le m\lt4n+2`$, and let $`\lambda=\max(1,M/(nk))`$. For **every field**, a projection as in that argument supplies a fixed trivalent topology of size

```math
                      O(nk\lambda^3)
```

realizing all independent cyclic shifts on $`\lfloor n/2\rfloor`$ blocks of $`\Theta(k)`$ bits. The actual terminal pairs vary when the tables are pinned. The topology, including the port positions, stays the same. This conclusion only uses the stated exact label correspondence, including uniqueness.

## Reduction

Set $`s=\max(1,\lceil\log_2(32B/(nk))\rceil)`$ in the restriction lemma. Then $`2B/2^s\le nk/16`$ and $`2^{2s}=O(\lambda^2)`$. Apply its last construction with $`t=\lfloor n/2\rfloor`$, $`p=\lfloor k/4\rfloor`$. Choose $q$ the largest power of two with $`2q+\log_2 q\le p`$, so $`q=\Theta(k)`$. Program the **one common table** to read a pair of $q$-bit strings $A,B'$ and a shift $j$ in binary, accepting exactly when

```math
                  B'_{(i+j)\bmod q}=A_i
                  \qquad (0\le i\lt q).
```

Pin surplus input bits to zero and the $t$ checked result bits to one. Give each shift a separate pinned word. Keep all $r=tq$ input and $r$ output bits free. Pinning these parameters is a tensor operation. It does not alter the target projection. The resulting tensor is exactly the product of the $r$ indicated wire equalities. Use independent uniform shifts, so each input has uniform destination on a specified set of $q$ outputs. Counting all pins, including extra equality leaves to keep exterior bits distinct, changes the size by $O(nk)$.

## Conditional obstruction

Use [OpenAI, *The matrix multiplication exponent is nine fourths*, 24 November 2026 release, Lemma 4.1, p. 13](https://mathcommunity.github.io/oai-math-revised/papers/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf#page=13) and the [source of the lemma](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/list.tex#L41-L56). That lemma is for a field **without ports**. In the paper's terminology, having ports means there are bounded-degree regular graphs of unbounded order with a common squared-distance Poincaré bound over placements in the field's Hadamard spectral spaces. A field without ports is an additional hypothesis. Assuming such a field and the cited lemma, a trivalent topology with the above uniform destinations costs at least $`\Omega(r\sqrt{\log q})`$. Comparing costs gives

```math
 \lambda^3=\Omega(\sqrt{\log k}),\qquad
 M=\Omega\big(m\log m\,(\log\log m)^{1/6}\big).
```

In particular width $`O(m\log m)`$ would imply that **every field to which the lemma applies has ports**. The deduction uses the same projection over each field since the satisfying lift is unique. It holds with arbitrary literal repetition. It imposes no bound on computed wiring. The lemma is an external preprint input. I have not verified it independently.

## Why the many-list theorem alone does not settle this

Instead of the rotation test, program $H$ to test pairwise distinctness of $`2^w`$ words of $2w$ bits, with $w$ maximal subject to $`n_w=2w\,2^w\le p`$. Pin unused bits and require all outputs one. This gives a network of volume $`O(nk\lambda^3)`$ for $`D_w^{\otimes t}`$ over any finite field. Here $`n_w=\Theta(k)`$, $`w=\Theta(\log k)`$ and $`t=2^{k-1}`$. The general finite-field [Theorem 2.2, p. 7](https://mathcommunity.github.io/oai-math-revised/papers/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf#page=7) and its [precise range in the source](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/obstruction.tex#L40-L53) give a volume bound $`t n_w w^\sigma`$ for $`1\le t\le 2^w`$, for some field-dependent $`\sigma>0`$ and sufficiently large $w$. Our batch is far outside this range. Pinning all but $`2^w`$ lists leaves the cost of the entire network. Dividing it in proportion to the remaining lists would assume the very bound needed on sharing across lists.
