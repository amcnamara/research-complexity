# Decoder cost, controls and replay

This note uses the exact DAG model, two row maps, score cuts and notation of [the selector proof](proof.md). A record is an attained word of inputs to the NOTs. An upper bound of $R$ records from a cut construction gives $`\lceil\log R\rceil`$ NOTs by bisection. A lower bound of $R$ records forces **at least** that many NOTs after taking the same logarithm and ceiling.

## How many extra NOTs does the decoder need?

Let a size-$`B`$ outer one-bit circuit $Q$ take arbitrary raw data and auxiliary bits as well as the $t$ answer wires. It has $p$ NOTs as a circuit on independent inputs. The composed circuit may be redesigned in full. Put $L=2^{p+1}-1$ and assume $w=w_s(h)$ is finite.

* Every composition on either row map has a circuit with at most $`1+Lw+\lfloor L/2\rfloor`$ records, at cost polynomial in $m,t,B,L,s,w$. The NOT budget is the ceiling of the logarithm of that number.
* If $t\ge L$, there is a total selector of outer size $O(t+L^2)$ with $p$ NOTs for which every size-$`s`$ composed circuit needs at least that many records. The comparison is between a size-$`s`$ lower bound and a polynomial resynthesis. It need not be exact within a common gate cap.

**Upper bound.** Use the numerical word of inputs to the outer NOTs as an integer $u$ from zero through $2^p-1$. The $L$ cuts of $2u+Q$ at indices one through $L$ each have a positive circuit of size at most $B$ by the frozen sweep. Their sum is $2u+Q$, so their parity is $Q$. This step applies before substituting the answer wires.

After substitution, (3) realizes each threshold as $`H_j=h(Z_j)`$ for an $m$-bit positive preprocessing of the original data and auxiliary inputs. Pay $P+LmB$ gates for all such inputs. Use the width-$`w`$ representation of $h$ on each $`Z_j`$ to obtain cuts of $`2r_j+H_j`$. Count the threshold wires for indices one through $2w+1$ for each score, including constants and repetitions, to give the integer

```math
T=\sum_{j=1}^L(2r_j+H_j)\le L(2w+1).
```

Then $T\bmod 2$ is the desired bit. Sorting $M=L(2w+1)$ unary wires provides all cuts of $T$. Bisect $`\lfloor T/2\rfloor`$ via its even cuts, and use the appropriate odd cut at the leaf. The record is determined by this integer rank, whose maximum is $`Lw+\lfloor L/2\rfloor`$. The additional cost is $O(M(s+1)+M^2)$. With a supplied seed circuit using $k$ NOTs one may take $w=2^k-1$ as an upper bound. The resulting budget is at most $p+k+1$ NOTs. In the monotone matching example, $p=O(\log N)$ makes this a polynomial construction. To retain the joint requirement of at least $d+1$ gates there, the decoder itself needs $p\ge d-O(\log d)$, even allowing it to read the raw data.

**Matching lower bound for a total selector.** Give the decoder masks $c$ and $b$ and take the parity of the following $L$ slots.

```math
\left(\bigvee_{i=1}^t(c_i\land V_i),\ b_2\land V_2,\ldots,\ b_L\land V_L\right).
```

Every mask has defined behavior. Setting all $b$ low and $c$ to a unit vector reads any one output. Setting all $b$ high and $c$ to the first unit vector gives parity of the first $L$ answer wires. On independent slot bits the weight has $`2^p`$ possible half-weights after rounding down. Sorting and bisection as above use $p$ NOTs and $O(L^2)$ gates beyond positive slot construction. With the second mask setting, along intervals (2) the composed target alternates between $h$ and $\neg h$, starting with $h$.

In this model $w_s(\neg h)=w_s(h)+1$ for an endpoint-preserving $h$. Adding one to a score for $h$ reverses parity and shifts the cut indices at cost zero, with at most one extra rank. In reverse a score for $\neg h$ of width $v$ is at least one at the bottom and at most $2v$ at the top. Its cuts force monotonicity. Subtracting one gives a score for $h$ of width at most $v-1$. This proves the equality. Restrict the composed circuit's rank to each interval and subtract that interval's bottom rank as in (2). The endpoints telescope, forcing $`Lw+\lfloor L/2\rfloor`$ increments. Thus the upper bound is sharp even among total selectors with the singleton readings. In particular for the guarded odd parity seed of the main proof, unrestricted-size falls give the same lower bound, and the stated polynomial constructions realize it.

## Control with entirely private outputs

For a different input model let every address $a$ in the $\ell$-cube name its own endpoint-preserving function $`h_a`$ on a private block. All $t=2^\ell$ addresses occur. Write $`w_a=w_s(h_a)`$ and assume the widths finite. The corresponding lower bounds on size-$`s`$ record counts, attainable with polynomial overhead in $s,t$ and the sum of widths, are

```math
R_{\rm binary}=\max_{C\ {\rm chain}}\sum_{a\in C}(1+w_a),
\qquad
R_{\rm joint}=1+\sum_a w_a.
```

For the joint bound traverse all blocks bottom to top and use the designated outputs as in (2). For the reader take any increasing address chain. At each address raise only its own block from zero to one. The rank difference is at least $`w_a`$. Every address switch incurs one further strict increase, since the answer drops from one to zero on the untouched next block. Other input bits remain fixed during each switch. This proves both lower bounds.

The joint upper bound uses the shared inverter on all the even cuts. For the reader, assign each $a$ an offset $`d_a`$ equal to the maximum chain sum strictly below it, zero for the empty chain. Thus $`d_b+w_b\lt d_a`$ whenever $b\lt a$ coordinatewise in the strict partial order. With a local rank $`r_a`$, use $`d_a+r_a`$ at address $a$. The global score cut at $j$ is

```math
\bigvee_b\left([a\ge b]\land [2r_b+h_b\ge j-2d_b]\right).
```

The first factor is a conjunction of address bits. Every earlier interval lies strictly below the current one, so its contribution cannot make a false positive. The current term ensures correctness. Computing every cut separately costs $O(R_{\rm binary}t(s+\ell+1))$, followed by bisection. For three-bit parity blocks (unit width at any sufficiently large cut budget) at eight addresses the two counts are eight and nine, giving three and four NOTs. At four addresses the counts are six and five, both costing three. Giving a **subset OR** mask instead changes the conclusion for private blocks. Its all-ones restriction is a quota and Fathi's Theorem 9 already forces the joint count. The shared-data construction in the main proof defeats that transfer.

## Prior results and boundaries

* [Fathi, v1, December 23, 2026](https://zenodo.org/records/25582128), external working paper. The [pinned PDF](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf) matches SHA-256 `45d5ef2ff93d7d3ee5ed7b8c8db35dd3ceea352d321aad378d9ee7d0eec6236c`. Lemma 7 and (6) supply the score method. Theorem 9 and Proposition 11 give private quota addition and a common sum construction. Theorem 19 uses special tie addresses on ballots, and Theorem 30 chooses a matching truncation with a size gap for fixed arity. Theorem 90 treats monotone decoding of a score under its weight constraint. Our comparison concerns a common vector of bottleneck thresholds versus **all** bounded-negation scalar decoders, with fixed input sharing and no such score constraint.
* **Rounding control.** Theorem 73 and Corollary 74, pp. 72–73, concern agreement of individually chosen circuits for edits at specified predecessors. At length $2^p-1$ write $M=2^{p-1}$. For the stated $m+1\lt M/2$, both $M-m$ and $M-m+1$ lie in $(M/2,M]$ and cost $p-1$ NOTs by lower bound and bisection. Failure to agree at the first count alone gives no one-gate penalty. Nor is predecessor agreement required of the restrictions of an arbitrary reader. The sharp gate gap here uses actual falls through (2) or the size bound on matching.
* [Jukna, IPL 89 (2004)](https://doi.org/10.1016/j.ipl.2003.10.003), [author PDF, Lemma 2.2, p. 4](https://web.vu.lt/mif/s.jukna/ftp/last.pdf#page=4), gives the power-of-two elimination for outputs on disjoint blocks. The boundary specialization in the main proof allows the same elimination under overlapping output supports. [Markov](https://doi.org/10.1145/320941.320945) and [Fischer](https://doi.org/10.1007/3-540-07407-4_9) give the classical feasibility and shared inversion background. [Wendt, Coyle and Gallagher, 1986, §III](https://doi.org/10.1109/TASSP.1986.1164871) treat stacks of positive Boolean functions. The threshold ordering itself is classical. The use here is to bound every one-output query in the original DAG model.
* The only external size lower bound needed for the monotone example is [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1, v2, November 2025](https://arxiv.org/pdf/2507.16105v2#page=1), [STOC 2026](https://doi.org/10.1145/3798129.3800824), published, used without re-audit. The other counterexample uses elementary parity. [Kardeş v1, `5–6](https://arxiv.org/pdf/2612.00464v1) concerns single-output families and different thresholds. No improvement at the class threshold is asserted.
* At `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1` the [promised matching comparison](../../../../../../../../branches/sharing-negations-across-promised-matching-decisions.md) has a one-hot request and four matrix layers. Neither promise is needed here. The [source ledger](../../../../../../../../metrics/2026-12-25-circuits/README.md) and its incoming citation table, local semantic and lexical search for shared inversion and forest parity, and scholar title, page and citation checks supplement the primary sources. S2AG CS snapshot November 10, 2026, arXiv updates through December 23, 2026, and selected Crossref/OpenAlex records are partial. Fathi had no resolved S2AG corpus ID, and the latest Zenodo version check returned the pinned record. Recent citations, parallel deposits and editions can be missing. Priority is open.

## Verification scope

From the checkout root set the ticket path and run

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share
~/.elan/bin/lean +leanprover/lean4:v4.19.0 "$d/Query.lean"
PYTHONPATH=experiments uv run --no-project --with networkx==3.7 python -B "$d/replay.py"
PYTHONPATH=experiments uv run --no-project --with networkx==3.7 python -B "$d/forest.py"
node graph/github_math.cjs "$d/proof.md" "$d/checks.md" "$d/forest.md"
```

[Query.lean](Query.lean) imports Std. The declaration `commute` reports `propext` and `Quot.sound`. The declarations `universal_iff` and `multiplicity` also report `Classical.choice`. This checks the Boolean identity and universal chain criterion. DAG cost, cuts, interval extraction, external matching bound and decoder theorem are hand arguments.

[replay.py](replay.py) uses the archived binary gate, sorting and level routines. For all 512 three-by-three row arrays, every pair of nonconstant monotone maps commuted exactly on the 230 chain arrays. The gate test checks all addresses and inputs in the table, 98,688 answer bits total. Each case is repeated with the same first row at every address, leaving unused data as padding. It verifies frozen cuts against actual NOT transcripts, merges equal cuts by finite truth tables and replays the rebuilt circuit. For distinct rows it also checks joint falls and initial parity decoders on the indicated raw chain. A separate slot test checks all masks on four independent answers for $p=1$, and singleton and parity readings for $p=2$ at seven answers. This is a finite audit, independent of the asymptotic matching claim. [Forest replay](forest.md) is separate.

| Reader NOTs | Outputs | Distinct cuts | Rebuilt NOTs | Common row cuts | Common row NOTs |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 0 | 0 | 0 | 0 |
| 1 | 2 | 2 | 2 | 1 | 1 |
| 1 | 4 | 4 | 3 | 1 | 1 |
| 2 | 2 | 6 | 3 | 3 | 2 |
