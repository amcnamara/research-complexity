# Which Index columns does the lifting proof use?

**A deduction from an external proof, for the large direct block.** Fix McGuire's [26 December lifting development](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG) at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df` throughout this note. I assume the cited lemmas at this revision. The [final full Index theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) **alone** would not imply a lower bound after deleting columns. The needed fact is that a specific family of surviving columns is already sufficient for its proof.

## The restricted statement

Write $`m=32768`$, $`q=2m2^m=2^{32784}`$. Use exactly the release's encoding of an address by a bit, an index in $`[m]`$ and a binary string of length $m$. For a right letter $`y=(b,j,v)`$ define a table on left letters by

```math
 T_y(a,i,u)=
 \begin{cases}
 u_j & a=b,\\[0pt]
 v_i & a\ne b .
 \end{cases}
```

In each table **each output bit occurs on at least a quarter of the addresses**. Indeed on the half with $`a=b`$, a free bit of $u$ is read. In particular the table is surjective, including when $v$ is constant.

Let $R$ be a search relation on a finite coordinate set $I$. Suppose a binary rectangle DAG with $s$ nodes, counting sinks, solves $R$ on the independently selected bits $`T_{y_e}(x_e)`$, with all left addresses and the indicated right letters independently available at every $`e\in I`$. The root is the entire product, the designated children cover their parent, and a sink has one valid output throughout its rectangle. Overlap, enlargement and shared nodes are allowed. Then, over the rationals,

```math
 \mathrm{PC}(R)\le 256\lceil\log_2(2s)\rceil .
```

Here the conclusion is a derivation of one from valid literal products in the precise [syntax of the release](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L56-L72). The same argument works over the other fields of the external simulation. In particular the conclusion applies to a DAG on **all surjective** tables by taking preimages on the right. No density assumption on the fraction of retained inputs occurs.

## Recover the simulation with fixed children

1. **Keep the graph and discard the validity requirement temporarily.** Use the independent full Index domain, leaving the left input unchanged. Map a right table in the crossed image to one fixed preimage right letter, and any other table to a fixed right letter. Take inverse images of all right sets coordinatewise under this rule. This gives a full Index DAG for the relation that permits any answer. Keep its two designated children at each internal node, and keep its sink labels. Use `first(v) = v` at a sink, exactly as in [Edges](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCTransfer.lean#L239-L259). Internal children are earlier in a bottom-up ordering. All covers and the root are preserved. Selecting arbitrary new terminal steps under the trivial relation could destroy the later argument.

2. **Stop the simulation just before it uses the answers.** Use the [sampler and contraction](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L12-L20) at the original $m$. In [PCConditional, lines 56–78](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCConditional.lean#L56-L78) use the designated edge structure in place of the existential choice. Lines 61–67 require only the earlier-child property and $`s\le 2^t`$ for $`t=\lceil\log_2(2s)\rceil`$. The construction on lines 69–78 gives `PerRequest` for those edges. Apply [per_request_witnesses](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCBudget.lean#L135-L164), stopping before `simulate`. This gives one common draw and two lists with `Success` at width $`16t`$ and degree $`128t`$. These claims about sets, reads, root and covers are valid for the trivial relation. No estimate needs to hold simultaneously for different edge choices.

3. **Restore the real labels on the sampled section.** For every draw, the right input at each coordinate in [PCSections, lines 20–48](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCSections.lean#L20-L48) is exactly the table $`T_y`$ above. Our right retraction preserves all its entries. On the two free tables of that section every old sink is therefore valid for the true relation applied to the merged selected bits, by `selected`. This remains true with any nonunique preimage, since the selected bit depends only on the table. The restricted sets, root and child **indices** agree literally with those in the two success statements. Supply the true sink proofs on that restricted DAG. The two [Lists.toSide conversions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCSections.lean#L127-L161) mention only the restricted sets, indices, read maps and ownership. They are unchanged. Invoke [assemble](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCTransfer.lean#L287-L319) on this true section. In its sink step the two realized inputs now give a valid answer for $R$. This yields degree $`2\cdot128t`$ and the usual conversion to ordinary polynomial calculus.

This uses no additional rectangle nodes. The temporary trivial relation is a way of applying the intermediate lemmas with their original type signatures. A derivation of one for the trivial relation would not give the conclusion.

## Consequence used below

For connected simple graphs on at least four vertices with odd total charge, let $b$ be the minimum size of the edge boundary over both shores of size at least one third of the order. The [connected rational degree exclusion](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) at degree $d$ applies when $`b\gt3d`$. Thus the same comparison as for unrestricted tables holds on the crossed columns,

```math
 b\le768\lceil\log_2(2s)\rceil,\qquad
 \log_2 s\gt b/768-2 .
```

This is a hand application of the external proof. It uses the crossed construction already present in that proof and makes no new claim to the lifting method. The restriction matters here because every surviving table can realize a prescribed bit on an edge while constructing a local assignment. A table constant on the whole alphabet can prevent this at a single socket.
