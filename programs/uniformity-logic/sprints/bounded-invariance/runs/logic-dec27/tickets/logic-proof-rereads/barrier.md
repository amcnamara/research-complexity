# A relative obstruction for the translation itself

**PROOF · candidate oracle separation.** There is a recursive oracle $A$ such that a single deterministic inspector solves $`H_2^A`$ in polynomial time per fixed description, yet **no** total sound polynomial-time oracle system translates all the sound competitors with arbitrary proof rereads. Every surviving target has one fixed sound competitor defeating all its polynomial-time oracle translators. The output varies, the formula strings must match exactly and the query tape is charged, even for the competitor. This addresses translation separately from the cost of inspecting unsound descriptions.

This tests a relativizing implication. The output language here is oracle tautologies, and all machines share the same oracle. It leaves the ordinary implication open.

## Common model

Start with the [specified producer](../logic-proof-space/windows.md) at `7be3c90d3` and remove only the proof head's retreat bound to get R. To relativize, use one membership oracle in every role. A query tape takes at most one bit per step. The query instruction consumes a step, branches on its bit, clears the tape and returns to its origin. Every visited cell still counts. There is **no** query on a long substring of a read-only proof at unit cost. A bounded-space machine must write every query within its budget. Unrestricted polynomial-time machines pay for the entire query too.

An oracle atom is $`A(b_1,\ldots,b_j)`$, where each argument is a constant bit or a Boolean variable. An assignment gives the binary word to test. Use ordinary formula syntax with these atoms added, and $`\mathrm{TAUT}^A`$ for truth on all assignments. Count each printed variable argument in textual order for the name condition. On the custom branch allow an oracle atom as a literal, with at most $`w=kL(m)^2`$ arguments for input length $m$ and $`L(m)=\lceil\log_2(m+2)\rceil`$. Reject an excess by the usual fallback $`\tau`$. This extra limit ensures even evaluating a literal fits the window budget. The competitor below uses just **one** such atom. The common branch is the same padded truth-table construction for the enlarged language. It performs each query explicitly when evaluating a row. The target is an arbitrary deterministic polynomial-time oracle function onto $`\mathrm{TAUT}^A`$. Each competitor may have its own translator, with full polynomial time and oracle access.

The proof that bounded sweeps admit inspection from $`H_2`$ also works here. The sequential falsification check can form the current oracle argument bit by bit and ask the shared oracle. Interleave producer and evaluator query work by storing partial words on ordinary bounded tapes and copying a completed word to the query tape. This adds only polynomial time and a constant factor in visited space. An answer in a purported local computation must be verified by a real query.

## The part of the oracle that gives inspection

Use the [padded summary construction](../logic-oracle-space/separation.md) of the ORACLE ticket, at `4e7190926`. Raw words start with zero. A summary address begins with one followed by three self-delimiting strings for $M,c,u$ and then zero padding. For example frame each field $x$ by $`1^{|x|}0x`$, encode integers in canonical binary and use explicit transition tables, with tape count in unary. Only a canonical header of length $h$ padded to exactly the following length is valid.

```math
 b=\min\{u+1,cL(u)^2\},\qquad
 \lambda=\max\{h,u+2,c,2^{|M|},2^{\lceil\sqrt b\rceil}\}.
```

At this address put the truth bit of $`H_2^A(M,c,u)`$. Other nonraw words return zero. Here a blank multitape machine first accepts at some actual time $`t\le u`$ and uses at most $`cL(t)^2`$ cells on each tape including the origin. To evaluate that bit, fix the proposed terminal time $t$ first. Impose $`\min\{t+1,cL(t)^2\}`$ throughout that particular run and discard a violation before making any oversized query. Thus all needed queries have length at most $`b\lt\lambda`$. Given the raw words, induction on length uniquely determines every summary. For fixed $M,c$, $`\lceil\sqrt b\rceil\le\sqrt c\,L(u)+1`$, so one deterministic procedure can print the address in time polynomial in $u+1$ and read the answer.

Two facts about **all** summaries of length at most $`p=2^r`$ will matter.

1. Their number is at most $`J=2p^3`$. Indeed $`|M|\le r`$, $`c\le p`$ and $`u+2\le p`$.
2. After substituting constant replies for shorter summaries, any one summary computation is a layered nondeterministic program over the remaining raw probes as in [the splicing lemma](splice.md). It has at most $p$ original steps and per-tape cap $`b\le r^2`$. At most $r$ tapes are described and each state or symbol can be encoded in at most $r+O(1)$ bits. Store visited prefixes, head positions, bounds, chosen $t$ and current time. The complete state uses $`O((r+1)^4)`$ bits for a fixed explicit encoding. Thus take an effective polynomial $w_0(r)$ bounding that many bits, including control overhead. One can also compute a bound by enumerating the finitely many possible headers and counting these configurations. Use a common source to guess $t$, a common accepting sink, and idle **program** transitions after verification to fill $`T=4p=2^{r+2}`$ steps. This neither extends a machine run nor changes the tested $t$. Every transition uses at most one oracle bit. No limit on the time to build this program is needed.

## Proofs with a row of labels

Enumerate all syntactically clocked deterministic polynomial-time oracle transducers as $`V_i`$, and independently as $`T_j`$, starting indices at zero. Fix total defaults on timeout. The enumeration covers every polynomial-time machine on the final oracle with some sufficiently large clock, regardless of its behaviour on other oracles. Indices are used here to run a diagonal construction. A selector or common bound on translators is unnecessary.

For each $i$ give a single candidate $`D_i`$ access to the following raw addresses at every scale $`a\ge1`$.

```math
 n=2^a,\qquad s=a^2,\qquad h=2s,\qquad K=2^h.
```

For each $h$-bit row name $z$ the raw words describe an $n$-partite graph with $K$ labels per part and a separate set of $h$-bit payloads. Use exactly these two encodings with fixed-width part indices and labels.

```math
 \begin{aligned}
 E(i,a,z,l,v,l',v')&=00\,1^i0\,1^a0\,z\,\mathrm{bin}_a(l)\,v\,\mathrm{bin}_a(l')\,v',\\[0pt]
 Q(i,a,z,y)&=01\,1^i0\,1^a0\,z\,y .
 \end{aligned}
```

Require $`0\le l\lt l'\lt n`$ and $`|z|=|v|=|v'|=|y|=h`$. Other raw words stay zero. The address lengths are $`O_i(a^2)`$. All graph edges are undirected, with just their increasing-part address used.

On custom input $x$, require length $`m=(n+1)h`$ for some $a$ and parse $`x=zv_0\cdots v_{n-1}`$. Check **every** pair of the chosen vertices against its edge address. If the format fails or any edge is absent, return $`\tau`$. Otherwise print $`R_{i,a,z}`$, the negation of a single-clause, single-positive-literal CNF whose atom queries

```math
 Q(i,a,z,X_0X_1\cdots X_{h-1}).
```

The prefix in this word is printed as constant arguments. Thus $`R_{i,a,z}`$ is a tautology iff the corresponding payload set is empty. All variable names appear in increasing order, once each. Distinct rows and scales give distinct strings. The producer never needs the truth value of the printed formula.

The scale is recovered by scanning increasing $a$ to the first length at least $m$, with comparisons clipped at $m+1$. Loop over the pairs, reread the specified label blocks on the single proof tape, and write one charged query at a time. This costs polynomial time in $m+1$ and $`O_i(L(m)^2)`$ cells per tape, including query cells. Choose the description constants to cover the finite overhead, the maximum name, the entire atom and the clock also on invalid inputs. The fixed branch supplies all tautologies. Hence $`D_i`$ is sound whenever each row of index $i$ admitting an $n$-clique has empty payload set.

## Stage for one target and one translator

Visit every pair $(i,j)$ once in a computable order. Earlier raw choices through some length $p_0$ are permanent. The stage will fix **all** raw words through a larger length $p$, allowing new ones only at index $i$ and a fresh scale $a$. Every raw word of that index and scale has length in $`(p_0,p]`$. This convention includes both edge and payload words. All other newly fixed raw words are zero.

For this pair choose a positive integer $D$ and let $`p=2^{Da}`$, $`r=Da`$. Choose $D$ large enough that, at all sufficiently large $a$, $p$ bounds the combined running time of $`V_i(T_j(1x))`$ at the indicated proof length, for every oracle. This is possible from the two supplied program clocks since $`m=(2^a+1)2a^2`$. Include the address lengths in the bound. Choose $a$ so large that with $`d=r+2`$, $`w=w_0(r)`$ the hypotheses of [the lemma](splice.md) hold for $`k=n=2^a`$ parts. Also require

```math
 pJ\lt K,\qquad 2J+p\lt K.
 \qquad (3)
```

All the tests are effective. For a fixed pair $r$ is linear in $a$, $`w_0(r)`$ is polynomial, and $`K=2^{2a^2}`$. Thus the required scale exists. There is no fixed degree cap on the list of translators.

### Reserve the short summary answers

During this phase temporarily allow **any** assignment to the new raw addresses subject to the following conditions.

- In every one of the $K$ rows the graph has no $n$-clique.
- All raw replies reserved so far in the stage are respected. Payload bits are otherwise arbitrary.

Start with no reservations. Process all valid summary addresses of length through $p$ in order of increasing length. In each summary program substitute the previously recorded constant replies for shorter summaries. All needed nonraw replies are then determined.

If the program accepts for **some** currently allowed assignment, record yes. Choose one such assignment and one accepting path. Reserve each raw reply it used, including negative ones. This fixes at most $p$ new addresses. There is still an allowed assignment, namely the one just used. Otherwise record no. These are finite choices and tests. Use a fixed ordering if needed. Every recorded yes now has a path protected by the reservations and earlier summary replies. Every recorded no holds on every allowed assignment remaining at the end, with smaller summary replies held to their recorded values.

At most $pJ$ raw addresses were reserved. By (3) choose one row $z$ with **neither** an edge nor a payload address reserved. Choose any allowed completion on the other rows. Keep these backgrounds fixed. For example one may keep just the reserved ones and set the other free bits to zero, since deleting graph edges cannot create a clique.

### Change one row beyond the reservations

In row $z$ consider a uniformly random label vector $`v\in[K]^n`$ and the graph $`G_v`$ consisting of its clique alone. Independently choose an $h$-bit payload $y$ uniformly. Compare two completions of this same row.

- In the **empty** completion every payload bit is zero.
- In the **marked** completion only the bit at $y$ is one.

First keep using the recorded summary replies as constants. Every reserved yes path works under both completions. For a summary recorded no, with either payload choice fixed, the program rejects **all** graphs in that row having no $n$-clique. Otherwise the accepting graph combined with the chosen backgrounds would have been allowed when this answer was recorded. Every other raw probe is now a constant. The only remaining tests are single edge probes to that row, with the time and state bounds already given. The lemma therefore makes its acceptance probability less than $`1/K`$ in the empty case and also less than $`1/K`$ for **each fixed** $y$ in the marked case. The union of failures of the no replies has probability at most $`2J/K`$.

In addition run the deterministic composite $`V_i(T_j(1x))`$ on $`x=zv_0\cdots v_{n-1}`$ with the empty completion and recorded summaries. For each $v$ this computation is independent of $y$. It directly probes $`Q(i,a,z,y)`$ with probability at most $`p/K`$. This counts all adaptive probes in both computations. By (3) there is a pair $v,y$ avoiding **all** the failures. Find one by finite enumeration.

For that pair the constant replies used in these tests are genuine in both completions. Induct by increasing summary length. Substituted shorter answers are correct by induction, so a preserved positive path proves yes and a preserved rejection proves no. This handles nested queries, even to summaries encoding other machines and other space coefficients. The composite has the same transcript on the two completions. A first change would require either a changed short summary or the one direct probe excluded above.

### Make the comparison permanent

The word $1x$ is a valid proof on the custom branch in either completion since every checked edge is present. Its output $`R_{i,a,z}`$ has the **same text** in both.

- If $`V_i(T_j(1x))\ne R_{i,a,z}`$, keep the empty completion. This is a permanent translation failure for the pair, on an output which is a tautology.
- If the strings agree, keep the marked completion. The assignment given by $y$ falsifies $`R_{i,a,z}`$. Now $`V_i`$ itself has a permanent false output on the proof returned by $`T_j`$. No translator promise is needed to rule out that target.

Both computations, the graph and the truth of the output depend only on the raw prefix through $p$. Fix that prefix and proceed to the next pair. The lengths strictly increase. Replaying stages until a given length is settled decides a raw word, and the summary recursion then decides the whole oracle. No running time bound for this recursive oracle is needed.

## Why a fixed sound competitor survives

Suppose $`V_i^A`$ is sound on all strings in the resulting oracle. The marked case could never have been kept at **any** of its stages. At each of its scales, only the selected row can contain an $n$-clique and that row has no payload. Rows at unused scales of that index have no edges. Other indices have distinct namespaces. Therefore $`D_i^A`$ is sound on every proof and complete by the common branch. Its custom outputs vary across the infinitely many stages of index $i$.

For every $j$ the stage for $(i,j)$ then supplies an input on which $`V_i^A(T_j^A(1x))\ne D_i^A(1x)`$. This quantifier order gives **one** genuine competitor against all polynomial translators to that target. It also explains why simply making a candidate unsound would not be a translation argument.

**Scope.** This construction separates the two existence assertions in the specified shared-oracle model. It uses neither a free long oracle query nor a restriction on how the target or translator uses its polynomial time. The obstacle is the combination of a long proof with arbitrary rereads and a family of outputs whose truth can be changed without changing the tested transcript. It gives no ordinary separation and no lower bound on lengths of proofs that might exist without efficient translation. The oracle construction and machine bounds are hand arguments. The graph lemma has the partial formal checks listed [there](splice.md).

## Replay

Run `python3 -B probe_checks.py` here. [The finite checks](probe_checks.py) range over 5,832 pairs of signed edge logs and fixed sets on three vertices. They retain 838 cases, detect 3,114 collisions and exclude 1,880 cases of disagreement with a fixed edge. The sampler check preserves both marginals on 64 vectors for each of two partitions, including a rare midpoint. Five explicit parameter choices test the sufficient inequalities. Of 256 abstract eight-stage schedules, one leaves every translation incorrect and 255 would falsify the target. These are checks on the combinatorial rules, without implementing a graph decision procedure or constructing the infinite oracle.

## Related comparisons

[Egidy, Definition 17 and Observations 18–19](https://arxiv.org/pdf/2602.02294v1#page=13) pads oracle entries for soundness facts. [Upward Translation of Optimal and P-Optimal Proof Systems, Theorem 27 and Figure 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol272-mfcs2023/LIPIcs.MFCS.2023.44/LIPIcs.MFCS.2023.44.pdf#page=12) compares oracles for optimality across complexity classes. Here the summaries cover the inspected blank machines. Even one short summary reporting existence of a row with both a clique and a payload would break the last choice in a stage. The [earlier summary padding](../logic-oracle-space/separation.md) alone cannot hide that conjunction, since all individual row addresses fit a squared-logarithmic query. The necessary extra step is the bound for short programs rejecting every clique-free graph. This oracle need not be sparse. Priority remains open.
