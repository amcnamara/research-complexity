# Independent check of the forced endpoint bit

**Confirmed for the pinned baseline.** This review of `bit-model` covers the assigned claims in [CONTROL.md, lines 5–25](https://github.com/amcnamara/research-complexity/blob/2139d0d6124d90480ecb0406e0071046c1f85062/programs/ppad/CONTROL.md#L5-L25) at `2139d0d6124d90480ecb0406e0071046c1f85062`. It addresses `model` and the decision implication in `implication`. Later MODEL work, search reductions, and any proposed lower bound are outside this verdict.

I had general background in degree balance and NP verification and no prior exposure to the parent proof or result. Before reading the baseline I froze a test of unmatched pointers, loops, extra sources, and accidental acceptance of the blue origin. I built the finite check and the Lean cut argument before opening the pinned file.

## Count all sources as well as sinks

For any finite vertex set, form the matrix $`A_{uv}=[S(u)=v][P(v)=u]`$, using brackets for indicators. Row $u$ has only one possible nonzero entry, at $S(u)$. Column $v$ has only one, at $P(v)$. Thus at vertex $v$ the outdegree is $`[P(S(v))=v]`$ and the indegree is $`[S(P(v))=v]`$. An unmatched proposal adds nothing. A loop contributes to both sums.

Write $d$ for indegree minus outdegree. Its nonzero entries are exactly the endpoints. A sink contributes $+1$ and a source contributes $-1$. At $`s=0^m`$ the equations $`P(s)=s`$ and $`S(s)\ne s`$ exclude an incoming edge, while $`P(S(s))=s`$ supplies an outgoing edge. Summing all columns and subtracting all rows gives zero. Consequently the other vertices contribute $+1$ in total, so another endpoint exists even before imposing colour agreement.

Let $r$ be the first bit, $R$ and $B$ its one and zero sets, and $`a_R`$ the number of red sources. Write $`T_R`$ for the number of red endpoints. Without a colour promise we have

```math
\begin{aligned}
F_R &= \sum_{v\in R}d(v)
     = \sum_{u,v}A_{uv}\bigl(r(v)-r(u)\bigr)
     = \#E(B,R)-\#E(R,B),\\[0pt]
T_R &= F_R+2a_R.
\end{aligned}
```

Each edge contributes the colour of its head minus the colour of its tail. The correction in the second line changes each red source contribution from $-1$ to $+1$. This accounts for disjoint paths, cycles, loops and isolates without assuming reachability from $s$. Under agreement all nonzero contributions away from the blue origin have colour $b$. If $b=0$ none are red. If $b=1$ all are red. Hence $`F_R=b`$ and $`T_R\bmod 2=b`$.

## Both certificates and the time quantifiers

For each fixed $`K\ge 1`$ and $`c\in\{0,1\}`$, define $`L_c`$ on all binary strings. Require the fixed-width syntax, all three source tests above, and a witness $`v\ne s`$ of length $m$ with $`r(v)=c`$ and exactly one true degree flag. Reject malformed or invalid-source strings. This makes the source requirement in the assignment explicit in reading line 15 of the baseline.

The upper bound $`N=O_K(m\log(m+1))`$ alone would not bound the witness length. The two lists each contain $m$ explicit tables with at least one bit per table, so $`2m\le N`$. Check $`1\le m\le N/2`$ against the actual input length before allocating space or iterating over a declared dimension. Check the widths, arities, index ranges, table lengths and complete consumption of the input. These are polynomial-time checks on the usual fixed-width format. Each output lookup uses at most $K$ index reads and a table of at most $`2^K`$ entries. Even rescanning the input and vertex for each output takes polynomial time in $N$ at fixed $K$. A constant number of map evaluations suffices for the source and witness tests. Thus both languages belong to $`\mathrm{NP}`$.

Existence and agreement imply that exactly $`L_b`$ accepts on promise. In particular $`\mathbf{1}_{L_1}=b`$ there. Both languages accept mixed source-valid descriptions. Neither verifier has to recognize agreement.

Fix $K$ before quantifying over machines and polynomial bounds. Any deterministic polynomial-time decider of $`L_1`$ would be a single separator at that same $K$, with access to the whole description, exact on every promised input and polynomial time on every string. Its particular answers elsewhere are allowed. Excluding **every** such separator therefore puts $`L_1`$ in $`\mathrm{NP}\setminus\mathrm{P}`$, implying $`\mathrm{P}\ne\mathrm{NP}`$. The missing premise is the unrestricted separator lower bound. Hardness of just one completion on mixed inputs would leave other completions available.

## Independent tests and limits

[Finite replay](enumerate.py) constructs edges by testing ordered pairs and compares the result with the composition predicates. Counts are for distinct pairs of maps. The unary rows are subsets in which each output depends on at most one input coordinate.

| Bits | Maps | Invalid source | Blue | Red | Mixed |
|---|---|---:|---:|---:|---:|
| 1 | All, also unary | 14 | 0 | 2 | 0 |
| 2 | All | 62,464 | 912 | 1,824 | 336 |
| 2 | Unary | 1,215 | 28 | 41 | 12 |

Of the 336 mixed pairs, 224 have net red flow zero and 112 have flow two. Two three-bit controls add an extra source, a two-cycle, a loop and an isolate under each promised colour. A third has edges $`0\to4`$ and $`1\to2`$ with loops elsewhere. It gives flow and parity one even though both colours have witnesses. Thus agreement cannot be inferred from the two numerical tests.

[Lean 4.19.0](Endpoint.lean) uses an arbitrary duplicate-free list containing every vertex and a Boolean colouring. Specialize to all $m$-bit strings in lexicographic order and the first bit. `column` and `row` verify the mutual-edge degrees, `another` gives existence, `cut` and `correction` work without unanimity, and `identities` and `witnessColour` check the promised conclusions. The printed axioms are confined to `propext` and `Quot.sound`, with `Classical.choice` also used by `another` and `witnessColour`. Parsing, bit costs and complexity classes are proved in prose. The finite replay enumerates maps, so it does not test serialized inputs.

Run from the repository root.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-model
python3 -B "$ticket/enumerate.py"
(cd lean && ~/.elan/bin/lean "../$ticket/Endpoint.lean")
```

**Attribution.** [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, §3.2, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) give the same source and endpoint tests and a fixed-locality search result. That theorem has no common-colour requirement. The argument here needs no external hardness result. The academic snapshot covered arXiv through 25 December 2026, S2AG CS through 10 November and Crossref-to-arXiv through July. The citation lookup had no S2AG identifier for the preprint. Priority remains open.
