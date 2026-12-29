# How many companions can change a bounded list?

Use the worlds and footprints of [the coupling lemma](coupling.md). This file proves a finite comparison for a deterministic oracle computation on a **fixed input**, marked index $i$ and a candidate tag $t$. Its output is rejection or a sign. The input, tag universe and clock $H$ are fixed across all worlds being compared, and $H$ bounds query count and length on every tag, including rejected ones. The tag universe can be arbitrarily large and finite. Count distinct passing tags above $i$, without cancellation. The program need not know the full list.

Take $h$ grades as before and put

```math
F=(1+15H)^h,\qquad Q=H(1+5H)^h,\qquad
C=(2QF+1)(2Q+1)^h.
```

These are polynomials in $n$ for any fixed polynomial clock. Fix a positive integer $p$. Assume that for **every legal extension of the stage** with at least four raw marks including $i$, at most $p$ tags pass above $i$. This uniformity over finite extensions is used within the diagonal argument only. It is legitimate because an extension violating the bound is itself a possible stage outcome. No bound is assumed on the one-mark or three-mark worlds.

**Lemma.** Suppose $`(p+1)HF+3\le N-1`$. For each fixed legal singleton world $B$ marking $i$ there is a set $`Z_B`$ of at most $p(HF+2C)$ indices other than $i$ such that for any two other distinct marks outside $`Z_B`$, **every compatible extension** by those two marks has the same passing tags with the same signs above $i$ as $B$.

## Old tags and new tags

A passing path in $B$ uses at most $H$ addresses. All its answers persist under a compatible addition avoiding the union of their footprints, of size at most $HF$. If $p+1$ tags already passed, choose three other marks avoiding their combined footprints. The extension lemma gives a legal world on four marks keeping all $p+1$, impossible. So there are at most $p$ passing tags in $B$. Reserve their combined footprint, excluding $i$, at cost at most $pHF$.

Call a two-element subset $S$ of the remaining raw universe excluding $i$ exceptional if some compatible extension by $S$ has a tag above $i$ passing there but rejected in $B$. We can even range over all pairs excluding $i$, regardless of the reserved set. We will prove every disjoint family of exceptional pairs has size at most $pC$. The endpoints of a maximal disjoint family meet every exceptional pair. Add those endpoints to the reserved set to get the claimed $`Z_B`$. Avoiding it preserves every old path and excludes every new passing tag.

## Collecting requests

Suppose we have $M$ disjoint exceptional pairs $`S_a`$. For each participant $a$ choose an extension $`T_a`$ by its two marks and a new accepted tag $`t_a`$. Keep its entire computation in $`T_a`$. Form a set of address requests $`R_a`$, each carrying its observed answer, by this downward recursion.

1. Start from all oracle reads on that computation, including any preprocessing and production of the sign.
2. Whenever a fresh selector address $(c,w)$ is requested, include all queries made in $`T_a`$ to verify $w$, and all queries to verify the up to four leaders of $`W_{T_a}(c)`$. This records the activity of $w$ even when it is rejected. Include these queries even when the requested pick bit was zero.
3. Recurse on the added addresses. Raw and fixed bits have no children.

The recursion has at most $h$ nontrivial levels. Each expansion adds at most $5H$ queries per request, giving $`\lvert R_a\rvert\le Q`$. Leader discovery is used to prove existence of this finite set, without charging the verifier for a search it never performs. Any prefix agreeing with the lower requests will give the same verification results on those recorded words, by replay.

## Removing address conflicts once

Draw an arrow $`a\to b`$ for distinct participants if $`S_b`$ meets $`D_B(u)`$ for some $`u\in R_a`$. Since the pairs are disjoint, the outdegree is at most $QF$. The underlying undirected graph has an independent set of size at least $M/(2QF+1)$. Indeed every induced subgraph has average degree at most $2QF$, so one can repeatedly keep a minimum-degree vertex and remove its closed neighbourhood.

Use only this independent family from here. On any address requested by two retained participants, **both requested values equal the one in** $B$. Each participant's additions avoid that address's footprint by the other's requests, and compatibility supplies the equality. Moreover all $`t_a`$ retained are distinct. If two tags agreed, the two deterministic paths would agree from the start, since each common query has the same answer. Their whole path would then use answers of $B$, contradicting rejection there.

Now mark $i$ and both elements of every retained pair in a single raw row. Raw requests agree with this union. A request on a different participant's two marks would have created an arrow. All fixed addresses already agree. We keep **this same row** even if later steps drop some participants.

## Realizing selector requests one grade at a time

Induct upwards, with the earlier grades already fixed legally and meeting all lower requests of surviving participants. Higher levels can no longer change those answers. At the current grade the combined active set $`W_*(c)`$ of each block is fixed by the lower prefix. For each participant requesting at least one of that block's cells, every requested word has the same activity in $`T_a`$ and the combined prefix. Also all leaders of $`W_{T_a}(c)`$ are active in the combined prefix. This follows from the downward recursion, applied **before** choosing any bits at this grade.

If $`\lvert W_*(c)\rvert\ge4`$, all requests in this block can be met. Shared values agree, and any required one is active. Leave unrequested picks zero. If $`\lvert W_*(c)\rvert\le3`$, every requesting participant has

```math
W_{T_a}(c)\subseteq W_*(c).
```

Otherwise either four leaders would survive, or a word in a list of at most three would fail to survive. When only one participant requests the block, extend its choices by [the block extension rule](coupling.md). Its inactive requested words must still be inactive, so this meets all requests.

Consider a small block requested by at least two participants. Then every requesting participant's $`S_a`$ misses $`G_B(c)`$, since another participant requested a cell whose footprint includes this set. Every leader of $`W_B(c)`$ thus survives in $`T_a`$. We conclude

```math
W_B(c)\subseteq W_{T_a}(c)\subseteq W_*(c),\qquad
P_{T_a}(c)\cap W_B(c)=P_B(c).
```

Indeed $`W_B(c)`$ cannot have four leaders, and the footprint of each old active cell is contained in $`G_B(c)`$ since all such words are leaders. This conclusion concerns all the old active words, including ones not individually requested.

Say a participant has a private request in this block if it requests some active word in $`W_*(c)\setminus W_B(c)`$. At most three participants can have such requests. To see this, such a word $w$ is active in $`T_a`$ and inactive in $B$, hence $`V_B(c,w)`$ meets $`S_a`$. Otherwise its rejection in $B$ would replay. No other remaining participant could have requested $(c,w)$, since its footprint contains $`V_B(c,w)`$. Thus different participants with private requests can be charged to distinct members of $`W_*(c)`$.

At this grade join the participants with private requests for each such small block in a clique. Each participant has at most $Q$ requested blocks and hence degree at most $2Q$. Keep an independent set losing a factor of at most $2Q+1$. This single choice works across **all** blocks of the grade. It leaves at most one participant with private requests per small shared block.

In such a block take the surviving participant with private requests if present, otherwise any remaining requester. Extend its entire pick on its own active set to the combined active set. This meets all its requests. Every other surviving active request is on $`W_B(c)`$ and agrees there. All requested rejections of inactive words still hold. Blocks with no surviving requests can be filled arbitrarily subject to legality. This finishes the induction. No discarded path needs to be restored and no lower-grade choice is changed.

The block extension, the bound of three private participants and the simultaneous last merge are formalized in [Blocks.lean](Blocks.lean). The grade assignment, two independent-set estimates and footprint interpretation are written arguments.

## Final count

The constructed world realizes at least $M/C$ distinct passing tags above $i$, as the full original computations replay for all surviving participants. If $`M\gt pC`$ and $`p\ge1`$, at least two participants survived. The raw row therefore has at least five marks, contradicting the assumed bound on rows with at least four. This proves the matching bound and the lemma for positive integer $p$, the regime used here.
