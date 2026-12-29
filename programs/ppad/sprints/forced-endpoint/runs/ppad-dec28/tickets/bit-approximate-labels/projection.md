# Recovering exact simultaneous comparisons and applying the conditional obstruction

Keep the model of [the common input test](physical.md). Let $R$ be the maximum total genuine reads over the [blue cube](live.md), and put $`W=m\log_2(m+1)`$ and $`\lambda=\max(1,R/W)`$. The following implication is structural. It compares tensors for exact simultaneous outputs and does not recover an endpoint from an approximate label.

## One restriction for a batch

Fix $`0\le\delta\lt 1`$. Use $`r=\lfloor\delta m\rfloor`$, $`\beta=(1-\delta)/4`$, and the largest power $`n=2^k\le\beta m`$ in the two-edge construction. In every specialization $R$ is measured on the cube with the chosen array size. The proof of (7) also works for any fixed smaller positive array fraction that still gives $`q=m-n-3\gt r`$. Choose any common Boolean function $H$ on $`p=\lfloor k/8\rfloor`$ bits.

**An array that tolerates chosen pins.** Use $`h=\lfloor k/2\rfloor`$ bits of a query for mask controls and a disjoint $`d=\lfloor k/4\rfloor`$ bits for data. There is a map from $h$ bits to $d$ bits that is onto even after any $`\lfloor k/16\rfloor`$ or fewer control bits are fixed arbitrarily. Choose independent uniform output strings for every control word. The probability any partial assignment misses a mask is at most

```math
             3^h 2^d \exp\left(-2^{h-\lfloor k/16\rfloor-d}\right)<1
```

for large $k$, by a union bound over restrictions and outputs. Fix one such map. Interpret a mask of weight $p$ by applying $H$ to its $p$ designated data bits in order. Use zero on all other masks and ignore the remaining bits. Set **all** $X$ entries to this interpreter. It is just a choice of old instance, regardless of the complexity of the mask map. The printer still uses only fixed literals and constants.

Apply (7) with $`\eta=\beta/16`$. Call a query good when at most $k/16$ of its bits were pinned. At most $`\beta m`$ queries are bad. At least $`(1-2\beta)m-3`$ are good, so for large $m$ take $`t=\lceil(1-3\beta)m\rceil`$ good queries. Each has at least $`d-\lfloor k/16\rfloor\ge p`$ free data bits. Select any $p$ of them, set its remaining controls to realize that exact mask, and fix unused free bits arbitrarily. These are further restrictions only. The selected inputs $`u_i`$ are independent even for queries using identical masks. The true answer at position $i$ is $`H(u_i)`$.

Compute the [signed endpoint tensor](correction.md) on these $t$ readable positions. Equation (7) gives $`V=O_\delta(W\lambda^2)`$, and (1) holds with the **full** budget $r$, even if all errors fall on these positions. It permits opposite endpoint types, differing error sets, repeated queries and cancellation. The total is one before the correction. The calculation assumes neither a fixed reliable query position nor a common orientation.

For the **one percent** case one may avoid the routing theorem entirely. Take $n$ the largest power of two at most $m/16$, $`\eta=1/256`$, so at most $m/16$ queries are bad. At least $`m-2\lfloor m/16\rfloor-3`$ are good, enough for $`t=8\lceil m/10\rceil`$ by [Peel.lean](Peel.lean). Then $`r\le t/80`$. Use [the elementary routing construction](routing.md) to take $b=7t/8$. For general $`\delta`$ take $b=r$ using the exact-capacity construction there. In that case $`t-b\ge\beta m`$. For $`\delta=0`$ the exact tensor is already present.

## Cost for an arbitrary number of outputs

Over any field, for every number $N$ of independent records there is one trivalent bit network for the product tensor

```math
      \prod_{i=1}^N [z_i=H(u_i)]\qquad
      \text{of volume at most}\quad K_\delta Np\lambda^2+A_m,\qquad
      A_m=O_\delta(t2^p).                                            \qquad (8)
```

Indeed use the charged signed expansion (2) and replacement count (3). Each call at the **same** width removes $`\Omega_\delta(m)`$ slots at a cost $`O_\delta(W\lambda^2)`$, and $`p=\Theta_\delta(\log m)`$. The remaining fewer than $t$ exact tests are paid **once**, at full tree cost. With one percent errors the full calls process at most $8N$ slots. Topology may depend on $H,m,N$ but cannot change with any input, requested bit, internal choice or pattern of errors. The one-percent derivation through (8) is elementary. The other fractions use the published routing result. No tensor lower bound has been invoked so far.

Hereafter the preprint results are external premises. The remaining compression property is an explicit conditional input from [the parent candidate](../bit-variable-projection/compression.md) at `4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b`. It is neither verified nor strengthened here. The two cases below use exactly the conclusions needed from those inputs.

## If the two-element field has no ports

Use OpenAI, *The matrix multiplication exponent is nine fourths*, November 24, 2026, [Uniform destinations, Lemma 4.1](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/list.tex#L40-L57). Having ports here is the common squared-distance Poincaré bound for a bounded-degree family of regular graphs of unbounded order over the indicated Hadamard spectral spaces. Use the lemma only when the field lacks ports.

As in [the earlier rotation test](../bit-variable-projection/destinations.md), choose the largest power of two $l$ with $`2l+\log_2 l\le p`$. Thus $`l=\Theta(p)`$. Program one $H$ to test whether two $l$-bit blocks are cyclic shifts by the given shift bits. Use (8) with all $`z_i`$ pinned to one, surplus bits pinned to zero and a separate shift pin for every block pair. Keep both blocks free in every pair. The topology is fixed for all shifts. With independent uniform shifts each of $Nl$ inputs has uniform destination amongst $l$ outputs. Counting the pins too, the lemma gives

```math
       \Omega(Nl\sqrt{\log l})\le O_\delta(Np\lambda^2)+A_m .
```

For each fixed $m$ one can take arbitrarily large $N$. The additive cost disappears after division by $Np$ and passage to the limit. This yields $`R=\Omega_\delta(W(\log\log m)^{1/4})`$ in this case. We never discount the cost of a shared network by retaining a small subset of its exterior positions.

## If the two-element field has ports

Use the following **fixed-reservation hypothesis** over $`\mathbb F_2`$. For every $`\epsilon\gt 0`$ there are constants $D,Q,K$ such that any trivalent realization of a tensor $T$ with volume $s$ and $e$ exterior bits gives, for some $`1\le j\le D`$, a **single** realization of $`T^{\otimes j}`$ of arity at most $Q$ and volume at most $`j(\epsilon s+K(e+1))`$. All selector and wire costs must be inside this bound. A collection of individually small summands with varying uncharged topologies is insufficient. This is the exact place where the unreviewed parent result would be needed.

Suppose $R/W$ were bounded on an unbounded subsequence. Equation (8) then has one common coefficient on $Np$ along that subsequence for every $H$. As in [the arity argument](../bit-variable-projection/arity.md) and [its subsequence version](../bit-variable-projection/sink.md), it follows that for each fixed $Q$, every network of volume $s$ with arity at most $Q$ can be made trivalent in volume $`C_0 s+B_Q`$, where $`C_0\ge1`$ is independent of $Q$.

For detail, choose one good $m$ with $`p\ge2Q`$. Group tensors by their ordered tables. For $a$ occurrences of one nonzero table on $d'$ bits with $`1\le d'\le Q`$, program $H$ to multiply $`v=\lfloor p/d'\rfloor`$ disjoint copies of that table over $`\mathbb F_2`$. Use $`N=\lceil a/v\rceil`$ records, require all outputs one, and pin surplus table copies at an entry one and unused bits to zero. This realizes the product with all its original legs free, so any later contractions are permitted. Here $`Np\le2ad'+p`$. The additive payment for this type is bounded after choosing $m$. There are finitely many types at fixed $Q$. Scalar factors are immediate and a zero table can be replaced by a zero scalar and constant-one unaries. Summing $ad'$ charges at most twice the volume. This proves the stated arity conversion with a common coefficient.

Use OpenAI, *Circuit lower bounds for Hamiltonian cycle and the permanent*, November 24, 2026, [signed verifier, volume conventions and Exact batches theorem](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/model.tex#L38-L79). Its tensor $`U_n^*`$ on $n$ exterior bits has a polynomial-size trivalent realization by counting the padded verifier with a sign, using equality forks. We use the theorem only in this port case, over $`\mathbb F_2`$. It requires volume greater than $`a n^{1+\gamma}`$ for $a$ copies whenever $`1\le a\le 2^{n^\sigma}`$ for some fixed $`\gamma,\sigma\gt 0`$ and sufficiently large $n$.

Choose $`\epsilon=1/(2C_0)`$ and the constants of the hypothesis, then choose the good width for this $Q$, all before choosing the verifier size $n$. Starting with one copy, compress and convert back to arity three. From $a$ copies in volume $s$ we obtain $ja$ copies in volume $s'$ with

```math
        \frac{s'}{jan}\le\frac12\frac{s}{an}
                      + C_0K\left(1+\frac1{an}\right)
                      +\frac{B_Q}{jan}.
```

After $`O(\log n)`$ steps the ratio is bounded independently of $n$ and the number of copies is at most $`D^{O(\log n)}`$, within the theorem's range. This is the contradiction. The bounded-arity conversion uses a large single good width, never a density assumption about such widths.

## Consequence for the projection

Under those premises, for every fixed $`\delta\lt 1`$ with $`\delta\ge0`$,

```math
              3M\ \ge\ R\ =\ \omega\big(m\log(m+1)\big).
```

Thus the same obstruction applies to vertex width and to the **peak total genuine reads**, even if arbitrary length, unused coordinates and literal repetition are free. The maximum is on a single print for the two lists together. This does not prove that each direction separately needs superlinear reads. Without the conditional tensor inputs [the physical floor](live.md) still gives $`R=\Omega_\delta(W)`$ and [the separate counts](physical.md) both hold on one input.

Equivalently, for a family with $R=O(W)$ on all blue two-edge inputs, enforcing only the first colour bit, the maximum fractional Hamming error over those inputs and nonzero target endpoints must tend to one under the premises. Otherwise some fixed $`\delta\lt 1`$ works on a subsequence. The cube used in the proof can depend on $`\delta`$. This conclusion concerns worst-case per-endpoint error and gives no specific rate of convergence.
