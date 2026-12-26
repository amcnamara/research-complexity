# Every small simulator can be forced to repeat many active inputs across a proof cut

This is a second obstruction. It applies after arbitrary inspection, redesign and sharing. It gives **necessary overlap** for arbitrary monotone DAGs, without selecting a particular cut in advance. The cut found need not balance the labels as in [the sharp example](splice.md). Here the obstruction already operates on one layer.

## Finite extraction lemma

Let $f$ be increasing on $m$ active bits. Pad to an even $`N\ge 4m`$ by ignoring the remaining bits, and put $`a=N/2`$. Let a monotone binary DAG $G$ agree with the padded target on weights $`a,\ldots,a+H`$. It has $s$ gates. Choose $`0\le p\le m`$ and fix **any** dummy word $y$ of weight $`a-p`$. These choices are held fixed across active inputs. Put $`c=\min(m,p+H)`$.

Use the [unfolded proof convention](splice.md). Group the active leaves of a proof, with each group containing occurrences of only one variable. Occurrences of a single variable may be split among groups. A group crosses a proof edge if it has a leaf on either side. The dummy leaves and constants have no charge and need no groups. Fix an integer $`0\le b\le m`$.

**Lemma.** There is a monotone DAG $J$ on the active inputs accepting exactly when $`G(x,y)`$ has a proof with at most $c$ groups and at most $b$ groups crossing each edge. It satisfies

```math
J\le f \quad\text{on the whole cube},\qquad |J|=O\left((s+N)(c+1)^3\left(\sum_{i=0}^b {m\choose i}\right)^3\right). \qquad (5)
```

Here is why whole-cube soundness follows. Let $X$ be the distinct active variables in an accepted proof. Then $`|X|\le c`$. Keep just $X$ set on the active side. With $y$ fixed, the weight is $`a-p+|X|\le a+H`$. If below $a$, turn on additional dummy bits to reach $a$. In either case the same proof accepts on the band. Thus $`f(X)=1`$, which implies $`f(x)=1`$. This argument also shows that any proof on a minterm of weight $p$ with these dummies must use **all** its $p$ active ones, since any strict subset would be a smaller true input.

### The table can be shared in a DAG

Use one table per original gate. Index by a set $S$ of at most $b$ active variable names on its outgoing proof edge toward the root and by an integer cost bound $`0\le j\le c`$. At the root take $`S=\varnothing`$ and $`j=c`$.

* At a true leaf, pay one for an active variable absent from $S$, zero otherwise. Use the input wire for the leaf test, or a constant after restriction. A false leaf cannot prove anything.
* At an OR choose one child entry. At an AND choose both. Let $U$ be the union of their outgoing sets. Pay $`|U\setminus S|`$ plus the sum of the child costs. OR all choices with this total at most $j$, using a binary AND for each pair of child entries.

All choices have fixed indices and a fixed cost test. This gives (5) by counting at most three set indices and three integer indices per transition. The DAG computes existence. Two occurrences in an unfolded proof can use different entries or different reasons for a true entry.

To verify completeness, mark each proof edge with the names of all groups crossing it. There are at most $b$ names. Each unit paid by a transition or leaf can be assigned to a group at its highest vertex, the lowest common ancestor of the group's leaves. Indeed a name charged at a transition comes up from a child and does not continue upward. The group supplying it must cross from that child to another child. A singleton group can pay at its leaf. No group has two highest vertices, so the cost is at most the group count.

For soundness unfold a true table entry and its choices. For each variable separately retain the edges marked with its name and all its leaves, including isolated ones. In each connected component group that variable's leaves, discarding components without leaves. The highest vertex of each retained component incurs a charge for that name, since the edge to its parent lacks that name. A group crossing an edge uses a name marked there, with at most one group per such name. Thus the two budgets hold. This reverse argument permits redundant marks, unrelated child choices and repeated gates.

In particular, if a proof at a minterm shares at most $b$ distinct active variables across **each** cut between one occurrence and its context, one group per variable suffices and $J$ accepts. More generally $H$ extra groups can be used when $`p+H\le m`$. This allows some distant occurrences of a repeated variable to be handled separately.

## Hard laws on fixed weights

Let $`M(f)`$ be the minimum binary monotone DAG size for the unpadded $f$. For a gate budget $R$ suppose

```math
M(f) \gt (m+1)^2(R+2). \qquad (6)
```

Then some nonempty minterm class of weight $p$ and maximal false class of weight $z$ admit no monotone separator of size at most $R$ accepting the first and rejecting the second. Otherwise AND all separators for each fixed $p$ over the possible $z$, then OR over $p$. Every true input extends a minterm and every false one extends upward to a maximal false input. The combination computes $f$ at cost at most the right hand side of (6). For $`R\ge 2m^2`$ we have $`p\le z`$ by ordinary monotone thresholds. In fact equality is also excluded at sufficiently large budgets for the family below.

Use [Fathi's separation by minimax, `10, p. 12](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12). Choose $`0\lt\eta\lt 1`$, a test size $S$ and $`T=\lceil4(m+1)/\eta^2\rceil`$ with $`TS+2T^2\le R`$. There exist distributions $`\mu,\nu`$ on those minterms and maximal false inputs respectively such that **every** monotone test $C$ of size at most $S$ satisfies

```math
\Pr_{\mu}[C=1]-\Pr_{\nu}[C=1]\lt\eta. \qquad (7)
```

Indeed if every pair of laws admits a test attaining gap at least $`\eta`$, finite minimax on ordered yes/no pairs gives one mixture with that gap on every pair. Threshold $T$ independent draws midway between minimum acceptance on the yes side and maximum acceptance on the no side. Hoeffding and a union bound give positive probability of simultaneous correctness, contradicting (6) for the selected pair. This is a directed comparison. The opposite sign of the difference is unrestricted.

Fix these laws **before** any simulator or dummy word is chosen. Whenever $s$ and the size bound (5) fit in $S$, we obtain three consequences.

1. For every $G$ correct on the band and every fixed dummy word of weight $`a-p`$, the probability over $`x\sim\mu`$ that **any** proof meets the group budgets is below $`\eta`$. Apply (7) to $J$, which rejects all of $`\nu`$ by whole-cube soundness. In particular with probability greater than $`1-\eta`$ every proof has an edge across which more than $b$ distinct active variables are repeated. The exceptional inputs may depend on $G$ and the dummy word.
2. For the same dummy weight $G$ accepts all of $`\mu`$. Thus it accepts more than $`1-\eta`$ of $`\nu`$ at weight $`a+(z-p)`$. For any fixed dummy word of weight $`a-z`$ it rejects all of $`\nu`$, hence rejects more than $`1-\eta`$ of $`\mu`$ at weight $`a-(z-p)`$. These conclusions use only correctness at $a$. In particular even one-sided global soundness is impossible for a small exact layer simulator here. This precludes a universal [consistent signed proof conversion](orientation.md), even allowing arbitrary preprocessing and requiring completeness only at the center.
3. Neither law needs to concentrate on one bad certificate. Each minterm has mass below $`\eta`$ by testing its conjunction, and each maximal false input has mass below $`\eta`$ by testing the disjunction of variables zero there, provided $`S\ge m`$. The latter test accepts every minterm. These are laws on fixed weights, with no claim of uniform density on the whole layer.

The minimax step quantifies the failure. Even without it, a globally sound simulator at weight $a$ gives a monotone circuit for $f$ by plugging in $m+1$ dummy words of weights $`a-i`$ and ORing the results. On weight $i$ the corresponding copy is exact. Similarly, if all minterms throughout these restrictions have a low-overlap proof, (5) gives a global circuit by the same OR.

## A fixed formula exponent and a growing overlap requirement

Use [Cavalar, Göös, Riazanov, Sofronova and Sokolov, v2, Theorem 2, p. 2](https://arxiv.org/pdf/2507.16105v2#page=2) as the external lower bound. Take their odd-factor predicate on a bipartite adjacency matrix of $m$ bits. For some fixed $`0\lt\alpha\lt 1`$ its monotone size is at least $`2^{m^\alpha}`$ at the hard lengths, shrinking the exponent to account for matrix encoding. All uses of that bound are by citation.

The predicate is monotone and asks whether every connected component has even order. Necessity follows by summing odd degrees in each component. For sufficiency use a spanning tree in each even component, choosing edges upward from leaves to make the non-root degrees odd. The root then has odd degree by parity. Boolean reachability by repeated squaring with self-loops gives all component membership rows at binary depth $`O(\log^2 m)`$. Test even parity on each row by a balanced tree on both rails and AND the results. Unfolding gives a De Morgan formula of size $`2^{O(\log^2 m)}`$, including leaf NOTs. Take

```math
N=2^{\lceil C\log_2^2 m\rceil},\quad b=\lfloor m^{\alpha/3}\rfloor,\quad S=\lceil2^{m^{\alpha/2}}\rceil,\quad \eta=1/S,\quad R=TS+2T^2.
```

Choose the constant $C$ large enough that the formula has size at most $N$. Ignored variables give the required padded source with fixed exponent one. We have $`\log_2 R=O(m^{\alpha/2})`$, so (6) holds for large hard lengths. For any fixed polynomial simulator budget in $N$, the logarithm of (5) is $`O(\log^2 m+b\log m)=o(m^{\alpha/2})`$. The same holds for $`s\le 2^b`$. Consequently the three conclusions apply with

```math
b=2^{\Omega(\sqrt{\log N})}.
```

In particular the overlap is forced at the requested triple iterated logarithmic width if there is a small simulator, and **already at width one**, where small simulators exist. The proof permits unlimited repetition of dummy bits and counts distinct active names, even when a single name occurs many times. It also excludes low congestion after splitting occurrences into as many as $H$ extra groups when $`H\le m-p`$.

For scale, [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) on the active interval $`[p,z]`$ gives a separator of size $`m^{z-p+1+O(1)}2^{O(\log^2 m)}`$. Since this exceeds $R$, the offset $`z-p`$ in conclusion 2 is at least $`\Omega(m^{\alpha/2}/\log m)`$. Thus the forced errors there are far outside the narrow band. The actual middle-layer question remains open. A successful construction must allow many repeated checks in its proofs and must be able to make mistakes away from the band.
