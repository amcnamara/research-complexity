# Affine plane distance gives a list lower bound for four or more blocks

**Confirmed** for the assigned statement in [equation (1)](https://github.com/amcnamara/research-complexity/blob/69d6ff86861e7dc4fbad791de5c1abbd5d51bf4a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-affine-converse/planes.md#statement) of `cr-affine-converse` at `69d6ff86861e7dc4fbad791de5c1abbd5d51bf4a`. This is a hand proof with partial Lean verification. It addresses [reuse](../../../../../../OBLIGATIONS.md). The [review record](../../results/cr-plane-review.json) contains the frozen test, prior exposure, pin and file hashes.

## Verdict

For every fixed integer $`m\ge4`$ and every $`n\ge1`$, the profile $p$ of the negative-count parities can vary with $n$. The target is uniform within its cells on $m$ disjoint blocks of $n$ signs. Let $D$ be the TV distance of $p$ to the convex hull of uniform laws on affine planes of dimension two in $`\mathbb F_2^m`$. Write $`\rho=\max_i p_i`$ and $`b_n=2^{-n}\binom n{\lfloor n/2\rfloor}`$. Suppose the whole-word TV error is at most $`\epsilon`$, with $`0\lt\epsilon\lt1`$. Then

```math
 \begin{aligned}
 D&\le\epsilon+4^m\rho K b_n^m\sqrt{mn-1},\\[0pt]
 D\ge\epsilon+\gamma\quad&\Longrightarrow\quad
 K\ge\frac{\gamma}{4^m\sqrt m}\,n^{(m-1)/2}\qquad(\gamma\gt0).
 \end{aligned}
```

The resource is one prechosen list of $K$ normalized visible exponential quadratics or limits, with arbitrary fixed probabilities, fields and interactions including across blocks. There are no auxiliary signs, observations or free seed. [The calculation](proof.md#one-whole-word-tolerance) charges one common cap per label and one whole-word overlap across tests. The second line gives a uniform power bound for fixed positive margin. At a vanishing margin the first line still applies.

I found no failed premise in this implication. The [parent's additional conclusions](https://github.com/amcnamara/research-complexity/blob/69d6ff86861e7dc4fbad791de5c1abbd5d51bf4a/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-affine-converse/result.md) about upper bounds and projection examples are outside this verdict. I recommend recording the plane converse as verified for this list model. To use this method in larger affine dimension one would have to handle multiple positive pairs of one difference. The proof here relies on their uniqueness.

## Independence and adverse tests

I froze my test at 08:56:53 UTC on 26 December 2026 before opening new state or evidence for this ticket. I had reviewed the earlier pairing, threshold, equality, four-cell and three-block profile claims. In particular I knew the [three-block calculation](https://github.com/amcnamara/research-complexity/blob/0ea78cdb02a20a02bbc4c3ae407501bbc00c3753/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-profile-review/reverse.md), its TV dual and the fixed-block test. The earlier record also exposed the question of extending it. The pre-pin idea of multiplying by full mass after a singleton reduction overlaps the parent argument. I pinned the designated revision once and checked the seven hashes and files, including the handback.

* **A plane-free support with six points.** In four bits take $`S=\{0,1,2,4,8,15\}`$ in integer notation. Its unordered differences are all fifteen nonzero vectors, once each. Thus every plane meets $S$ in at most three points. For the uniform law on $S$, the indicator test gives $`D\ge1/4`$. Mixing the completions of all twenty triples gives three quarters of the law on $S$, so equality holds. The least total plane mass dominating the law is $`4/3`$ by the same two witnesses. This test exercises a positive pair in every direction using $`w=(4/3)\mathbf1_S`$.
* **A majority trim can raise the score.** Take masses nine and two at two distinct labels, scores $`1/2`$ and two there, zero elsewhere, and cap two. The signed score increases from $`-6`$ to one when the first mass is reduced to two. The [retained-factor estimate](proof.md#a-product-with-a-trimmed-factor) rechecks the score using the local coefficient bound.
* **The clipping correction is necessary.** [Identity (D)](proof.md#an-exact-identity-for-the-clipping-loss) keeps the excess on each cell and the unused charge on each pair. The uncorrected comparison fails in 75 tests. The corrected one implies the needed square bound above the cutoff. For the [unequal cells](proof.md#both-orientations-of-the-unequal-cells) I used both orientations and fixed any one changed block. For the [cutoff inputs](cutoffs.md) I counted the three possible matches directly.

## Reproduction

Run in this directory with Python 3.14 and the standard library.

```sh
python3 -B -W error geometry.py
python3 -B -W error check.py
```

[geometry.py](geometry.py) checks both primal and dual certificates in exact arithmetic for 332 distances and 1,660 covering problems, including partial overlaps. It tests 16 deliberately skewed scores above two and checks 2,975,700 convolutions using the 109 resulting restricted scores, all four-point supports and all nonzero differences. Translating a pair to include zero only translates the four-point support.

[check.py](check.py) verifies 758 loss identities, 7,200 trim comparisons and 809,030 fixed-block comparisons, with 19,328 pooled pair tests in 66 systems with caps. Cases include empty blocks, dense quadratic interactions, ties and limiting maximizers through nine sites. I also reran both pinned scripts, including the parent's 8,428 mask checks. These checks cover finite instances.

[Plane.lean](Plane.lean) passes Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. In the matching Mathlib environment use

```sh
lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/cr-plane-review/Plane.lean
```

The three printed declarations prove the translated pair bound, the balanced convolution over a finite abelian group of exponent dividing two, and the retained score given the local charge. I also reran all eleven declarations in the pinned `Affine.lean`. Both files report only `propext`, `Classical.choice` and `Quot.sound`. The proofs of the cutoff inputs, clipping identity, product and mask assembly, supremum and TV transfer in this review remain hand arguments.

## Attribution and limits

[Montúfar, Kybernetika 49 (2013), Lemma 4, p. 28](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) and [arXiv v4](https://arxiv.org/pdf/1008.0204v4#page=6) relate exact family inclusion to covering. Here the guarantee is a lower bound at positive error for individual targets. [Chayes, Machta and Redner, (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) give the duplicated energy. The calculation uses the cancellation identity with arbitrary interactions. [Huczynska, Rakhmonov and Yip, Theorem 4.9, (4.4)](https://arxiv.org/pdf/2609.07855v1#page=13) give a functional rearrangement for zero sums, relevant to the [earlier weighted match argument](https://github.com/amcnamara/research-complexity/blob/d5c741c816f9dbd2360e23fa925f605baac21a9f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-attribution/reuse.md). The elementary three-match check here uses only the two specified cutoffs. Sorting a plane score can lose its incidence constraints.

I checked the program and historical indexes, semantic paper matches, references and citing records, and searched public sources for the result and corrections. The [historical mask calculation](https://github.com/amcnamara/research-complexity/blob/5fc541532cb50f44fc8da04dab026bef7dd4bf18/metrics/information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask) is an earlier use of the same factorization. Coverage included S2AG CS of 10 November 2026, Crossref to arXiv of July 2026, arXiv updates through 25 December and selected OpenAlex citations on 26 December. The rearrangement and covering preprints had two and seven such records respectively. The journal entry on doubled energies had 54. Missing reference lists, unresolved S2AG IDs, a separate covering title record and no identified separate journal edition of the rearrangement limit this comparison. I found no correction affecting these inputs. Priority remains open.
