# Testing linear cost even on an expanding subsequence

Use the exact format and soundness across lengths of [the early lower bound](early.md#claim-and-assumptions). Here the language may extend to other header sizes, as in REUSE's even-length control. Require the bisection bound only on an arbitrary infinite subsequence of permitted sizes. The subsequence need not contain an arithmetic progression.

**Claim.** For every fixed linear move budget $`Cp`$ there is a constant $`\zeta\gt0`$ such that on all sufficiently large sizes in that subsequence,

```math
\min_b\Pr_u\{T_b(u)\le Cp\}\le 2^{-\zeta p}.
```

The proof extracts a bounded positive header increment. It is useful when testing whether an irregular sequence of lengths allows both early machines linear cost.

## Many cells must consume final-array bits

Take $`C\ge1`$. Use $g,K$ as in [the record proof](early.md#a-class-of-paths-with-fixed-visits), bounding both fixed machines. Tile at a large **constant** width $w$. As before every such path has an offset with at most $`v=\lfloor Cp/w\rfloor`$ crossings. With the extra cut after the bundles, the number of full records is at most

```math
\mathrm{poly}(p) K^v \binom{(q+2)p+1+v}{v}.
```

Indeed the consumed counts are nondecreasing, the crossing directions determine the visited tile sequence and the extra cut costs only polynomially many choices. The log divided by $p$ is at most $`O_{C,q,K}(\log(w+2)/w)+o(1)`$. Fix $w$ so the record costs at most $`p/4`$ bits eventually.

Consider seeds with some such path using at most $`c p`$ **different cells** to advance past $y$ bits, where $`c=1/(4gw)`$. Choose one such path per seed. Its full record determines the tiles advancing past $y$ bits, at most $`cp`$ of them. Save these tiles at the cut for at most $`p/4`$ additional bits. Two equal encodings permit the second donor on these tiles after the cut, and the first donor everywhere else. The accepted mixture has the first bundle stream and the second final array. A tested permutation forces identical seeds. Consequently at most $`2^{p/2}`$ seeds have any such path.

## Many disjoint strips with bounded input consumption

Fix one remaining fast path. There are at least $`cp`$ cells advancing past final-array bits. Except at home, each has a distinct crossed inward work edge. Choose an integer $`H\gt8C/c`$. Fewer than $`cp/8`$ edges have more than $H$ crossings. Thus on some side of home at least $`cp/4`$ of these active cells have an inward edge with short record of length at most $H$, for large $p$. There are at most $`L=2K^H`$ possible such records.

In outward order group the indicated edges in disjoint groups of $`LR+1`$, for a large fixed integer $R$. Ignore a last incomplete group. In each full group the first and last occurrences of some record appearing at least $`R+1`$ times bound a strip with at least $R$ final-array advances. In fact the first $R$ of those occurrences have their outward incident active cells inside the strip. The strips are disjoint. There are at least $`cp/(16LR)`$ of them eventually.

Discard strips consuming more than $`P_R=\lceil32(q+1)LR/c\rceil`$ **data** bits. There are at most $`(q+1)p/P_R`$ such strips. At least $`\lambda p/R`$ strips remain, where $`\lambda=c/(32L)`$ is independent of $R$. They consume at least $`\lambda p`$ data bits in total. Their number $t$ is at most $`p/R`$ by the disjoint final-array advances.

## A new record only for the selected boundaries

Choose one path and its strips for each remaining fast seed. Specify the $`2t`$ selected edges by a subset of the $`O(Cp)`$ possible locations and pair them in spatial order. Record just the crossings of these edges in chronological order, each with direction, post-state, exposed symbol and consumed count. There are at most $`2Ht`$ entries. From the starting region and directions one knows which of the selected edges was crossed each time. Arbitrary motion between these events is permitted. The order and input intervals of every scan of every chosen strip are thus known. No permutation of the strips has to be encoded.

For $`t\le p/R`$ and $`v'\le 2Ht`$ the count is bounded by a polynomial factor times the largest of

```math
\binom{2\lceil Cp\rceil+2}{2t} K^{v'}
\binom{(q+2)p+1+v'}{v'} .
```

This uses $`O_{C,q,H,K}(p\log(R+2)/R)+O(\log p)`$ bits for fixed large $R$. In particular the constant does not grow with $R$. Take the accuracy $`\eta`$ of [the common-length contradiction](early.md#comparing-the-two-answers), then choose $`0\lt\zeta\lt1/4`$ so that $`3\zeta/\lambda\le2\eta`$. Fix $R$ sufficiently large that the new record costs at most $`\zeta p`$ bits for all large $p$.

If more than $`2^{(1-\zeta)p}`$ seeds are fast, subtract the at most $`2^{p/2}`$ exceptional seeds and take a largest remaining record class. It has size at least $`2^{(1-3\zeta)p}`$ eventually. Hence at most $`3(q+1)\zeta p`$ data positions are frozen. Some selected strip has frozen fraction at most $`3(q+1)\zeta/\lambda\le 2(q+1)\eta`$. This record suffices for [the independent copying argument](early.md#independent-copies-and-the-actual-header). That argument needs only the selected strip's two lists, the order of the crossings there and the consumed counts, all fixed. Its header increment is a positive integer at most $`P_R`$.

## Returning to the test lengths

If the claim fails infinitely often, take infinitely many counterexample sizes in one residue class modulo $`P_R!`$. At a sufficiently large one fix the two strips, one per selector. Each later size in this class is reachable from that base by integer repetitions of each strip separately. Their arithmetic progressions may have different steps. Both steps divide the modulus. The two finite lists of slopes now stay fixed along all later sizes in the class, and (8) and [the affine cut lemma](cuts.md) contradict their bisection guarantee.

Thus extending the format to include easy intervening lengths cannot make **both** early recognizers linear on an expanding subsequence. The stronger logarithmic lower bound (6) uses expansion on the common pumped lengths. Neither version applies if the recognizers may accept arbitrary malformed words outside a length promise or receive length-dependent initial storage.
