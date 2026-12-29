# A test at fixed arity with no large batch hypothesis

Here is a consequence of a positive answer to the width question. It concerns unrestricted sharing in networks of finite tables. The sole external lower-bound input below is the exact batches theorem. In particular this calculation does not extrapolate the many-list lower bound beyond its stated range.

Work over the two-element field. A bit network multiplies the values of tensors at its vertices and sums over the possible settings of every internal wire. Each exterior bit has one free wire. Volume counts tensors and wires, including exterior wires. A tensor of arity $q$ is given by a table on $q$ bits. Trivalent means arity at most three everywhere.

## Removing a constant arity at a common cost per bit

**Consequence of the projection.** If $`M=O(m\log m)`$ in the full projection problem, there is an absolute $C$ for this family such that for every fixed $Q$ there is an $`A_Q`$ with the following property. Every network of volume $s$ and maximum arity $Q$ has an exact trivalent realization of volume at most

```math
                            C s+A_Q.
```

The coefficient of $s$ is independent of $Q$, all the tables, the topology and the number of exterior bits. The additive constant can be very large.

To prove this, [the restriction](restriction.md) for $`n=2^k`$ gives a network of volume at most $`C_0 nk`$ for $n/2$ independent tests of any one function on $`p=\lfloor k/4\rfloor`$ bits at every sufficiently large $k$. Pin the checked answers to one. For a given table $T$ on $q$ bits, $`1\le q\le Q`$, choose the common function to be the product of $`\lfloor p/q\rfloor`$ independent copies of $T$, ignoring surplus bits. Pin ignored bits to zero. For $`k\ge 16Q`$ this supplies at least $nk/(32q)$ copies. For $l$ required copies take the least $k$ above both fixed thresholds for which $`nk/(32q)\ge l`$. At a noninitial choice, $`nk\lt 128lq`$ because increasing $k$ by one at most quadruples $`2^k k`$. At the initial choice pay a constant depending on $Q$. Pin unneeded copies at a setting with value one. A zero table makes the entire network zero and is handled by a zero scalar and unary exterior factors. Arity-zero tables can be handled as scalars.

This gives the **product tensor**, so the replacements remain valid when any legs are tied, even within a single group of copies. Group every factor in the proposed network by its ordered table. At fixed $Q$ there are only finitely many groups, so the additive costs sum to another constant. Summing $lq$ counts only incidences, at most twice the volume. This proves the assertion. The freedom to pin and contract a unique-extension test over the field is essential here.

## A sufficient compression statement for a negative answer

Consider the following possible property of trivalent networks over this one field.

* For every $`\epsilon\gt 0`$ there are constants $D,Q,K$ such that for every trivalent network of volume $s$ with $e$ exterior bits realizing a tensor $T$, some integer $`1\le d\le D`$ gives a network of arity at most $Q$ realizing $`T^{\otimes d}`$ of volume at most $`d(\epsilon s+K(e+1))`$.

All costs include the implementations of choices, variable-length streams and auxiliary gates. The displayed bound is for a **single exact network**. A sum of exponentially many smaller networks, with no common implementation, need not satisfy it.

**Implication.** The property would rule out the requested width even for arbitrary repetition, arbitrary projected target name fields and arbitrary extras without endpoints, subject to the exact labels in [the restriction](restriction.md).

Indeed use [OpenAI, *Circuit lower bounds for Hamiltonian cycle and the permanent*, November 24, 2026, Exact batches theorem and definitions](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/model.tex#L38-L79). Its tensor $`U_b^*`$ on $b$ exterior bits has a polynomial-size trivalent realization over the two-element field by the displayed padded-path verifier and equality forks. The theorem gives constants $`\sigma,\delta\gt 0`$ such that, for all sufficiently large $b$, trivalent volume for $j$ copies is greater than $`jb^{1+\delta}`$ when $`1\le j\le 2^{b^\sigma}`$. I use the theorem as a preprint input, without claiming independent verification.

Assume the positive width bound and the compression property. Choose $`\epsilon=1/(2C)`$, increasing $C$ to at least one. Apply compression, then removal of arity, to a current trivalent realization of $j$ copies. Including the additive constant from removal, the next volume per exterior bit obeys

```math
      \frac{s'}{djb}
      \le \frac12\frac{s}{jb}
          +CK\left(1+\frac1{jb}\right)+\frac{A_Q}{djb}.
```

All constants were fixed **before** choosing $b$. Begin with one polynomial-size copy. After $`O(\log b)`$ steps the ratio is bounded independently of $b$, and $`j\le D^{O(\log b)}`$ is polynomial. This contradicts the cited theorem in its stated range. No division of a shared network's volume by a selected subfamily is used.

Thus, assuming that theorem, a positive answer instead forces a fixed $`\epsilon\gt 0`$ for which **every** choice of constants in the property fails. The [local placement calculation](placement.md) investigates one mechanism for the property. The calculation neither realizes the compression property for arbitrary networks nor excludes it. The question left by this approach is whether one can keep a single cheap topology through enough steps with arbitrary costs fixed in advance.
