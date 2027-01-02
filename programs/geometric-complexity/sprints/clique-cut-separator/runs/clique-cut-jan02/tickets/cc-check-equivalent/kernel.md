# What the rank on equivalent words measures

For [the specified separator](../cc-adversary/slots.md#statement) let $B$ be the real linear decoder from $N$ bit coordinates to $d$ edge values. Let $H$ be the matrix of the linear parts of the simultaneous separating readings, with one row for each forbidden word. Then the rank $a$ in the question satisfies

```math
 a=\dim H(\ker B)
   =\mathrm{rank}\begin{pmatrix}B\\[0pt]H\end{pmatrix}-d,
 \qquad 0\le a\le N-d.
```

In particular $a=0$ precisely when every reading factors affinely through the decoder. Adding a different decoded affine function on each row leaves the rank unchanged. Such additions need not preserve validity or strict separation.

## Test the genuine pairs

Fix an edge. Write $`p_h,q_h`$ for its columns of $H$ at positive and negative bit $h$, respectively. Let $M$ be the linear span of the observed differences of readings on pairs of genuine words with identical decoded values. We have $`M\subseteq H(\ker B)`$ by linearity. The reverse inclusion uses only these two families on every edge.

* For $`0\le h\lt w`$, toggle the two bits from zero to one, keeping other fields zero. Both words encode zero, giving $`p_h+q_h\in M`$.
* For $`0\le h\lt w-1`$, take a clique through the edge with weight $`2^h`$. On that edge replace the two fields $`(2^h,0)`$ by $`(2^{h+1},2^h)`$, keeping all others unchanged. This gives $`p_{h+1}+q_h-p_h\in M`$. In particular the lowest carry works with a unit clique. The last allowed change uses the highest positive bit.

Subtracting gives $`p_{h+1}\equiv 2p_h\pmod M`$. Thus every change with real field coordinates $`u_h,v_h`$ has response on this edge congruent to

```math
 \left(\sum_{h=0}^{w-1}2^h(u_h-v_h)\right)p_0\pmod M .
```

The sum over edges is in $M$ if every decoded change vanishes. This proves the reverse inclusion. Taking $H$ to be the identity proves the corresponding span assertion for the word differences themselves. Projection to the first $d$ coordinates of the stacked image is onto since each edge has a unit positive bit. Its kernel has dimension $a$, proving the formula. In particular a family of arbitrarily many collinear nonzero differences contributes just one dimension.

## Formal coverage

[Kernel.lean](Kernel.lean) proves the modular recurrence, the field identity and the full inclusion for every real change of decoded value zero given the two move families in a submodule. The binary realizations, surjectivity and final dimension argument above are by hand. Run from the repository root with the pinned Lean 4.19.0 toolchain and the sibling Mathlib checkout.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-equivalent
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Kernel.lean")
```

All three declarations report only `propext`, `Classical.choice` and `Quot.sound`.
