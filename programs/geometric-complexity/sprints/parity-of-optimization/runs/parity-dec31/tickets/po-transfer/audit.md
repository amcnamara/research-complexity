# When one bit suffices for the two implications

Audit of [TRANSFER §1, lines 5–31](../../../../TRANSFER.md#1-the-two-algorithmic-implications) at `c691460ccd4b460f8770211cf61912e67aab2ca0`, [compile](../../../../../../OBLIGATIONS.md) with the [decision convention](../../../../../../CONTROL.md#a-total-boolean-language). Both implications hold under their stated premises. **The size question remains open.**

| Given | What §1 proves | First unsupported change |
|---|---|---|
| $P=NP$ and V3, integral (1) to (4) | One polynomial-time generator on $`1^n`$, hence polynomially bounded $S(n)$ | Dropping that compiler leaves a binary value computation with no justified conversion here to one graph for all widths. |
| A polynomial-time generator on $`1^n`$ of valid polynomial-size graphs | $P=NP$, independently of V3 | Existence by length supplies no polynomial-time source for the required description. |
| Only $S(n)$ polynomially bounded | The same converse argument gives $`\mathrm{NP}\subseteq\mathrm{P}/\mathrm{poly}`$ | No removal of advice follows from the argument. |

Here $n\ge1$, $`D(n)=n(n+1)/2`$, and $`h_n`$ is the support of the hull of the binary singles and distinct unordered pair products. Each graph is fixed before all prices. Validity means equality of the last bit at **every** signed integer price, with no error or randomness and no promise on ties. Prices and zero are the only inputs. Binary addition and maximum are the only paid operations. Fan-out, repeated operands, depth and redesign are unrestricted.

## 1. What depends on the price width?

Write $L$ for the sum of signed binary coordinate lengths and $b\ge1$ for the largest magnitude width. Then $`|w_i|\lt 2^b`$. With $`M=\sum_i |w_i|`$, every word has score in $[-M,M]$ and $`M\lt D(n)2^b`$. The threshold witness is the original $n$-bit word. Summing its selected entries and comparing with the threshold takes polynomial time in the full encoding. Malformed inputs are rejected. Delimiters have polynomial cost. Under $P=NP$ the threshold language therefore has a single deterministic polynomial clock.

The binary search cited in §1 has at most $`\lceil\log_2(2M+1)\rceil`$ questions, including zero questions if $M=0$. Each threshold and the exact answer need $`O(1+b+\log D(n))`$ bits. This verifies the value bound in $n+L$, without placing a polynomial bound in $n$ on $b$. At $n=1$, prices $`2^b-1`$ already require $b$ answer bits. A time bound solely in $n$ would fail even to print that answer.

**External premise V3.** Kolman, Koreček and Tiwary, [Virtual extended formulations from efficient optimization](https://arxiv.org/abs/2612.21167v1), v1, 13 December 2026, EXTERNAL-PREPRINT. [Corollary 1.5](https://arxiv.org/pdf/2612.21167v1#page=5), items 1 and 4, and [§7.3](https://arxiv.org/pdf/2612.21167v1#page=38) explicitly invoke [Theorem 1.1](https://arxiv.org/pdf/2612.21167v1#page=4) for this direction. The family starts at one, is nonempty (zero word), integral (vertices among the binary generators), and has computable dimension $`n\le D(n)\le n^2`$. For integral families no vertex bound needs to be supplied. Even counting a sign bit, these coordinates have constant width. The general rational formulation alone would not justify item 4.

Item 1 charges the numerical index $n$ and the binary length of the integer vector. Even if $n$ arrives in binary, the polynomial budget in its numerical value covers writing $`1^n`$. Theorem 1.1 takes a fixed value algorithm and a polynomial time bound, available existentially here. Item 4 requires construction in time polynomial in $n$ alone, equivalently on $`1^n`$. The graph has polynomial size and gives **exact** support on all real prices. The bounded internal Boolean width in [§5, p. 18](https://arxiv.org/pdf/2612.21167v1#page=18) does not limit that output specification. Corollary 1.4 is nonuniform and is unused. This is a check of the statement and its application, with the external proof assumed.

## 2. Signed wires and physical gates

[V3 §§2.1–2.3](https://arxiv.org/pdf/2612.21167v1#page=8) count sign bits and allow two earlier operands, possibly equal. The signed gates are binary addition, subtraction and maximum. There are **no constants**. Zero can arise by subtraction. Fixed integer multiples in the source are charged operations. The extra sentence about constants in §1 is dispensable. For fixed additive constants it is correct because division by a positive scale commutes with all three operations on scaled values. Inductively the limits exist, constant leaves go to zero, and homogeneity leaves the exact output unchanged. This reasoning needs exact support along the rays. It licenses neither erasure of arbitrary slopes nor passage to a limit of residues.

For pairs denoting $A-B$ and $C-E$, subtraction of the two entries in each of the sum and difference rows gives the stated signed result by regrouping. For maximum the two candidates have both been shifted by $B+E$, even in a tie. The second component is precisely this shift. The pairs on inputs satisfy the invariant immediately. Topological induction therefore gives $`A-B=h_n(w)`$ at the output. All entries are integers on signed integer prices. Hence $`A+B=h_n(w)+2B`$ gives the required last bit even for negative entries.

The first two rows on gates cost two additions each. The maximum row costs three additions and one maximum. The same pair is used at every outgoing edge, including multiple edges to one parent. For $s$ signed gates the budget is $4s+1$ with the last addition. Listing two predecessor addresses and a gate type per gate, with the input order implicit and a final output address, takes $`O((s+1)\log(D(n)+s+2))`$ bits. Reindexing this finite table takes polynomial time. Exponential coefficients or a large number of paths do not expand the table.

**Attribution.** The very same three pair identities occur in the proof of [Sameh Mohamed, The price of subtraction for the assignment problem, v3, 25 December 2026, Lemma 13.1, p. 23](https://doi.org/10.5281/zenodo.25629908). That proof also treats scalars and uses a different cost measure. Its p. 9 warning concerns degree growth. It credits [Hertrich and Loho, Proposition 4.2](https://arxiv.org/pdf/2411.03006v4#page=12) on monotone maxout decompositions. [V3 Proposition 6.4](https://arxiv.org/pdf/2612.21167v1#page=36) treats general support gates. The addition of the two integral outputs for parity is the elementary step in §1. No priority claim for this combination.

## 3. Check of the published converse

Use $m$ for the number of vertices of an explicitly encoded simple graph, so the required index is $`n=m+1`$, including the bit $y$. Take $`1\le k\le m`$. The $m$ singles, one extra single, $`\binom{m}{2}`$ old pairs and $m$ mixed pairs total $`D(m+1)`$. In the displayed score of §1 the coefficients check as follows.

| Coordinate | Coefficient | Reason |
|---|---|---|
| $`x_i`$ | $-1$ | Each squared bit equals itself. |
| $y$ | $`1-k^2`$ | Includes the reward. |
| $`x_i x_j`$ for $i\lt j$ | $-2$ on edges, $-3$ on nonedges | The square counts both orders. The penalty counts one. |
| $`x_i y`$ | $2k$ | The outer minus reverses the cross term. |

There is no free constant. Magnitudes are bounded by $`(m+1)^2`$, including $m=k=1$. All prices fit in $`O((m+1)^2\log(m+1))`$ bits total with ordinary delimiters. Reading an adjacency matrix and writing the published list costs polynomial time in the explicit input length. The usual out-of-range thresholds are trivial and malformed instances can be rejected. There is no assertion for a succinct graph with exponentially many vertices.

Let $t$ be the number selected and $u$ the number of missing pairs among them. The score $`y-(t-ky)^2-u`$ is an integer at most one. Equality holds exactly when $y=1$, $t=k$, $u=0$. The all-zero word gives zero. Thus even if many words attain the maximum, it equals one exactly for a yes instance and zero otherwise. A larger clique contains one of size $k$. This is the decision bit itself. No claim of exact recovery of the support on other prices is needed.

For $s$ physical gates and initial magnitude width $b$, every available value after $j$ gates has magnitude strictly below $`2^{b+j}`$. Addition at most doubles the previous bound and maximum chooses an operand. This covers negative inputs, zero, repeated doubling and unrestricted reuse. Allow a sign bit as well. Gate arithmetic uses $`O(s(b+s+1))`$ bit operations. Parsing and accessing the table also take polynomial time even with sequential scans. Early parity fails already on $`\max(1,2)`$, whose residue differs from the maximum of the residues. The graph supplied on $`1^{m+1}`$ takes polynomial time to print and evaluate. By [Karp, 1972, Theorem 3 and Main Theorem item 3, pp. 93–94](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf#page=14) this yields $P=NP$. This implication uses the generator hypothesis alone beyond established background.

**Withhold uniformity.** For total input length $N$ in the explicit matrix encoding, all needed indices are at most $N+1$. Packaging one polynomial-length description for each of these indices, with boundaries, still costs polynomial advice in $N$. The same evaluation bound applies. This puts CLIQUE in $`\mathrm{P}/\mathrm{poly}`$, hence all of NP by completeness (bundle advice for all polynomially bounded output lengths). The unsupported step would be producing the needed descriptions uniformly in polynomial time. V3 item 4 already asks for constructibility of **exact signed** circuits. It does not supply it from mere existence of small parity graphs. This diagnoses a gap in the weakened proof, without separating uniform and nonuniform complexity for this language.

## 4. Boundary of the transfer

Under V3 a size obstruction suffices if for every exponent $a$ and every cutoff $N$ some $n\ge N$ has $`S(n)\gt n^a`$. This contradicts the first row of the table, even if the bad lengths depend on $a$. Alternatively, it would suffice to rule out each polynomial-time generator on at least one length. The audit proves neither obstruction. A polynomial bound on $S(n)$ for all lengths would falsify the size target even without uniformity. A lower bound on exact positive support alone would miss the allowed even error. Nothing here transports a parity lower bound to arbitrary real affine circuits or pairs of real lifts.

[Audit.lean](Audit.lean) proves the signed pair invariant, last-bit identity and magnitude bound for arbitrary traces satisfying the printed gate relations. It counts a gate once even when both arguments cite the same earlier value. Replay from the repository root with the pinned toolchain.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-transfer
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j2 --trust=0 -DwarningAsError=true "$d/Audit.lean"
```

Both printed theorems use only `propext`, `Classical.choice` and `Quot.sound`. These are arithmetic checks on supplied observations. Circuit description costs, the graph interpretation, external compilation and the class implications above are human arguments.
