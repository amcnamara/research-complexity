# A derivation from the earlier one-bit list argument

[Sharing and uniformity](../../../../../../OBLIGATIONS.md) · [Candidate under comparison](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md) · [Finite quantifiers](Pooling.lean)

**Attribution result.** The polynomial equivalence at a logarithmic cap, including linear **vertex** width per call, follows by composing the proof of [Grishin and Zabokritskiy, v1, §3](https://arxiv.org/pdf/2612.40947v1#page=7) with the earlier [position comparison](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md#turning-independent-mixed-replies-into-one-word) and [labelled print construction](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md). The derivation below is conditional on those results. It uses a different number of calls from the [displayed bound in the candidate](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#domains-prices-and-the-width-change). It also gives the common-length condition for removing logarithmic advice. No statement about priority or independent proof verification is intended.

## What the earlier proof gives on one set

The [preprint's Theorem 1.1](https://arxiv.org/pdf/2612.40947v1#page=2) assumes one-bit selection across all total binary transducers and a total verifiable relation with few solutions on every input. Neither assumption is available for the unrestricted set of printed graphs. Instead use the following consequence of [Lemmas 3.1–3.4 and Algorithm 2, lines 1–9](https://arxiv.org/pdf/2612.40947v1#page=10), **before** testing a candidate against the relation.

Fix integers $`w,R\ge1`$. Let $T$ be any nonempty set of at most $R$ distinct $w$-bit strings. No test for membership in $T$ is given. There is an explicit collection of $`q^2`$ Boolean labels on these strings. Given any bit from the image of each respective label on $T$, a deterministic list of at most $Rq$ proposals contains an element of $T$. The labels can use different elements. The parameters are

```math
\varepsilon=2^{1-R},\qquad \mu=\min\{2^i:2^i\gt w\},\qquad D=2R\mu,\qquad
q=\min\{2^{2^i}:2^{2^i}\gt64D/\varepsilon^4\}.
```

In particular $`\mu\le 2w`$ and $`q\le(256Rw\,16^{R-1})^2`$ since successive field sizes square. Label generation and evaluation have cost polynomial in $`w+R`$ **per specified label**, and listing costs polynomial in $`q+w+R`$. Here is why these precise interfaces follow.

1. [§3.3, pp. 9–10](https://arxiv.org/pdf/2612.40947v1#page=9) encodes the word with a delimiter in $`\mu`$ bits, uses its first $2R$ powers, and interprets the resulting $D$ bits as coefficients over the field of order $q$. Each label takes one evaluation and one binary trace pairing. The indices use $`2\log_2 q`$ bits. [Lemma 3.2](https://arxiv.org/pdf/2612.40947v1#page=7) charges field arithmetic by the bit width even for the field of order $`2^\mu`$. The powers, evaluation and trace require polynomially many such operations in $`R+\mu+\log_2 q`$. Thus a uniform deterministic simulation of an individual label has polynomial gate count in $`R+w`$. There is no table on the field of order $`2^\mu`$.
2. With signs for the answers, each reply agrees with at least one word at that position. The expectation of any even product of true code signs is nonnegative by averaging the trace character at each field point. [Lemma 3.1](https://arxiv.org/pdf/2612.40947v1#page=7) already supplies an odd subset whose product has correlation at least $`2^{1-|T|}\ge\varepsilon`$. This argument needs no fixed witness across positions and no oddness assumption on $`|T|`$.
3. [Lemma 3.3, equation (3.1)](https://arxiv.org/pdf/2612.40947v1#page=8) applies with degree below $D$, list cap $`4/\varepsilon^2`$ and agreement $`\varepsilon/2`$. These lists are bounded by orthogonality even for arbitrary input signs. There are fewer than $q$ recovered polynomials. [Lemma 3.4](https://arxiv.org/pdf/2612.40947v1#page=9) returns at most $R$ proposals for each binary coefficient vector, recovering the summands of the guaranteed odd subset. Keep every correctly formatted proposal. The first relation-membership test in Algorithm 2 occurs at **line 10**. The hitting guarantee through line 9 therefore applies to $T$ itself without a verifier.

This is a finite use of the preprint proof. In particular $R$ can exceed a logarithm of the symbol width $w$. The list cost can be exponential in $R$. Substituting the original $m$-bit answers directly for the symbols already gives polynomial cost for $`R=O(\log m)`$, including per-call width polynomial in $m$. That direct substitution alone supplies no linear gate estimate for powering on long words.

## Use the list on short symbols

Let $E$ be the unknown set of true $m$-bit words, $`1\le |E|\le R`$. Choose $w$ a power of two, with $`q=q(w,R)`$ as above, and require

```math
s=2^w\gt4mR^3 q .
```

There is a uniform choice with $`w=O(R+\log(m+1))`$. For example put $`u=R+\lceil\log_2(m+1)\rceil`$ and take the first power of two at least $64u$. Then $`w\lt128u`$ and

```math
\log_2(4mR^3 q)\le18+\log_2 m+5\log_2 R+2\log_2 w+8(R-1)\lt64u .
```

One may use the least successful power of two instead. All these sizes depend only on the parameters.

Use the field of $s$ elements from Lemma 3.2. Encode $x$ by the polynomial $`p_x`$ having its $m$ bits as coefficients of degrees zero through $`m-1`$. For every field element $a$, use the preceding labels on the symbol $`p_x(a)`$. The true symbol set

```math
T_a=\{p_x(a):x\in E\}
```

may have collisions and even cardinality. It still has between one and $R$ elements. A legal reply to a label on words is a legal reply for $`T_a`$. Thus each short list $`L_a`$ hits $`T_a`$, with $`|L_a|\le Rq`$. This is precisely the position guarantee needed in the [earlier exact-three argument](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md#turning-independent-mixed-replies-into-one-word). Its original scan of compatible triples would have to consider exponentially many tuples in $`R\log s`$ if used verbatim for growing $R$.

Counting incidences over $a$ and $x$, some one true $x$ has $`p_x(a)\in L_a`$ at least $`s/R`$ times. Use the same preprint's Lemma 3.3 a second time, now with degree below $m$, list cap $Rq$ and agreement $`1/R`$. Its strict hypothesis is exactly $`s\gt4mR^3 q`$. The result has fewer than $s$ polynomials and includes $`p_x`$. Read the binary coefficient vectors, retaining leading zero coefficients to give exactly $m$ bits. This is a uniform list of proposals for **one whole word**. The compiler needs just one labelled copy per Boolean question. No graph of pairs or tuples has been used.

## Price in the printed graph

Use [the fixed print and gates](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/three.md#prices) at fixed $`K\ge2`$, $`m\ge2`$. Require $`P(0)=P(S(0))=0\ne S(0)`$ and let $E$ consist of all nonzero vertices with exactly one reciprocal direction. Its size $t$ is positive and odd. The full length including the width header, arities, one-based names, padding and both lists of truth tables is

```math
N_K(m)=m+1+2m\left(\lceil\log_2(K+1)\rceil+K\lceil\log_2(m+1)\rceil+2^K\right).
```

Let $`R\le C\lceil\log_2(m+1)\rceil`$ with fixed $C$. For a fixed $a$, the map $`x\mapsto p_x(a)`$ is linear over two elements, with $`w=O_C(\log(m+1))`$ output bits. Partition its rows into groups of at most $`\lfloor(\log_2 m)/2\rfloor`$ rows for $`m\ge4`$. In each group at most $`\sqrt m`$ different columns occur. XOR each column class of input bits once and combine these aggregates at each row. Each group costs $`O(m+\sqrt m\log m)`$ binary gates, including expansion of XOR. There are constantly many groups. This is the [row grouping cost](https://github.com/amcnamara/research-complexity/blob/c40eaa38f1502ad1c5944b91869e67a36e0a1338/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice/transfer.md#the-physical-circuit), also obtained by applying the [older column grouping](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md#turning-independent-mixed-replies-into-one-word) to each group. The following short label costs only $`\mathrm{poly}(R+w)`$ gates. Hence a full label uses $`O_C(m)`$ gates. Finite small widths can be absorbed in the constant.

Apply [the earlier compiler](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md) using the [variable print accounting](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/printing.md#from-a-variable-print-to-those-circuits) to each such label. The necessary premise is a source-valid output at locality two with **one** other endpoint per member of $E$, carrying exactly this label, and no extra answers. Every one of the $`s q^2`$ graphs has **$t$** endpoints besides zero. Its cap must cover $t$ even if there is only one distinct symbol at this position. The lists do not change a graph's count. Zero extension preserves the count, since both ends of a reciprocal edge have zero padding. Tables can also be padded from locality two to any fixed larger locality.

For the nonuniform statement let $`F_K(m,R)`$ price the common bit on unanimous prints through count $R$ and $`W_K(m,R)`$ price one joint word on all valid prints through that count, including mixed prints. With one vertex width $`M\ge c_{K,C}m`$ and numerical cap $`R'\ge R`$,

```math
F_K(m,R)\le W_K(m,R)\le s q^2 F_2(M,R')+
\big(N_K(m)+N_2(M)+2^R\big)^{O_{K,C}(1)} .
```

The left inequality projects one output. To see the right one, an original graph at fixed locality has $`O_K(m)`$ gates once its names and truth tables are specified. The compiler takes this circuit and the label into a graph of width $`O_{K,C}(m)`$. Printing that query as a function of the original **variable** records has polynomial cost per call by clocked simulation on all the input bits. This includes computing new wire names, tables and the common padding. Distinguish the size of the circuit being compiled from the gates used by the printer. The latter can be larger.

There are $`s q^2`$ parallel separator copies, each allowed to inspect the entire transformed print. Each unanimous row forces its bit. On a mixed row either bit occurs. No agreement across replies is needed. Short lists at $s$ positions, the outer list, original endpoint checks and selecting one successful index for all output wires cost polynomially many gates in the displayed parameters. In particular $`s,q`$ are polynomial in $`m+2^R`$. Cap all simulations on arbitrary transcripts. Use fan-in-two Boolean gates with NOT, free fan-out and each physical gate charged once. Separate copies suffice for an upper bound even if another DAG shares or redesigns them. No time, error or size lower bound on the optimum follows.

The estimates recover the **polynomial** comparison and linear expansion in width. They do not recover the specific $`O(m^3R^5 16^R)`$ copy budget of the candidate or the $`O(m)`$ copies for exactly three answers. The two applications of the earlier list result explain why neither the existence of a joint word at logarithmic cap nor the linear expansion alone isolates the candidate's quantitative contribution.

## Verification boundary

[Pooling.lean](Pooling.lean) checks the counting step and the implication from independent legal replies on one token to a list hit for that token. It assumes the two list guarantees. It verifies neither the preprint's coding lemmas nor the compiler, circuit prices or uniformity. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for both statements.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-choice-attribution
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pooling.lean")
```
