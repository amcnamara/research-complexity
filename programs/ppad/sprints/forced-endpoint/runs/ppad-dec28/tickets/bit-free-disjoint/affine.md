# A free disjoint case still forces an exact GapP indicator

**Answer for [promise](../../../../../../OBLIGATIONS.md).** Yes. The signed verifier with both free cases unconstrained implies $`\mathsf{NP}\subseteq\mathsf{SPP}`$. The implication needs only the net signed count for bit one on promised inputs. The reverse implication holds even if every accepted term has to exhibit a pair of other endpoints of its reported colour.

The [previous comparison](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/boundary.md) treated disjoint inputs in two ways. A verifier required to have **no** witnesses there gives an immediate zero on empty instances. One required to have **some** witness there gives a totality argument for $`\mathsf{NP}=\mathsf{coNP}`$. Neither convention is imposed here. Even the set of inputs on which the verifier supplies terms can be arbitrary off promise.

## Exact statement

Use [the mutual-edge and source conventions](../../../../../../CONTROL.md). Each input consists of two source-valid binary circuit graphs, each with a Boolean label circuit. Its set $`C_i`$ consists of the labels at all nonzero genuine endpoints of graph $i$. Loops, isolates and interior vertices do not qualify. A singleton intersection $`\{b\}`$ forces $b$. An empty intersection or an intersection of size two imposes no condition. A uniform signed verifier runs in deterministic polynomial time per polynomial-length term, returning rejection or a bit and sign in $`\{-1,+1\}`$. Use unique padding for variable lengths. Correctness and counts are exact.

The following requirements are equivalent.

1. There is such a verifier with every reported bit correct and sum of all accepted signs one on singleton intersections.
2. There is a GapP function $a$ of the pair of descriptions which equals $b$ on singleton intersections $`\{b\}`$. Its values elsewhere can be arbitrary integers.
3. $`\mathsf{NP}\subseteq\mathsf{SPP}`$, where SPP consists of languages whose zero-one indicator is in GapP.

In fact for the implication from 2 to 3 it suffices to have $a$ on the fixed matching family below. Here a GapP function is the difference of the counts of positive and negative terms of a polynomial verifier. This is the GapP convention used throughout. The step from 1 to 2 takes the signed sum over **only** the bit-one terms. On a blue singleton there are no such terms, and on a red singleton they have total one.

## A binary split of a polynomial witness predicate

Fix an arbitrary NP language with a polynomial-time Boolean witness test $R(x,u)$, for $`n=n(\lvert x\rvert)`$ witness bits padded to that length. For a prefix $p$ of length less than $n$, define

```math
U_p(z)=R(x,p1z),\qquad V_p(z)=R(x,p0z).
```

The remaining suffix $z$ fills the unused positions. Write $`\ell_p`$ for the truth value that some witness extending $p$ passes. At a full word this is $R(x,p)$. At an internal node write $`c_0=\ell_{p0}`$ and $`c_1=\ell_{p1}`$.

Use the [fixed matching construction](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/support.md). For both graphs take words $(z,t,j)$, with two extra bits, and set

```math
S(z,t,j)=(z,t,1),\quad P(z,t,j)=(z,t,0),\quad
L_1(z,t,j)=t\land U_p(z),\quad L_2(z,t,j)=\neg(t\land V_p(z)).
```

Zero has predecessor zero and a genuine nonzero first step. Every word belongs to one matching edge. Every nonzero word is therefore an answer, including both ends of each detached edge. The slice $t=0$ gives the always-present labels zero in the first graph and one in the second. On $t=1$ a red label appears in the first exactly if $`c_1=1`$, and a blue one appears in the second exactly if $`c_0=1`$. This includes a zero-length suffix. Denote the signed scalar of this pair by $`a_p`$. We only know $`a_p=c_1`$ when $`c_0\ne c_1`$.

## Use one coefficient twice

Give branch one weight $`a_p`$ and branch zero weight $`1-a_p`$. The latter is a **new signed coefficient**, unrelated to the verifier's actual bit-zero weight off promise. Then

```math
(1-a_p)c_0+a_pc_1=c_0\lor c_1=\ell_p .
```

| $`c_0`$ | $`c_1`$ | Common labels | Allowed $`a_p`$ | Weighted value |
|---|---|---|---|---|
| 0 | 0 | None | Any integer | 0 |
| 0 | 1 | One only | 1 | 1 |
| 1 | 0 | Zero only | 0 | 1 |
| 1 | 1 | Both | Any integer | 1 |

The equal-child rows follow from the sum of coefficients being one. No consistency between nodes is needed, even if two nodes have identical descriptions. In particular neither a false positive at a dead node nor a missing list at a doubly live node affects the identity.

This proves an exact signed count at the root once the branching weights are implemented by legal terms. Fix a polynomial-length signed representation $`r_p(w)\in\{-1,0,1\}`$ of $`a_p`$, with zero meaning rejection. At each step the alphabet consists of the following distinct codes.

| Code | Branch | Factor |
|---|---|---|
| One constant symbol | 0 | $+1$ |
| $(0,w)$ | 0 | $`-r_p(w)`$ |
| $(1,w)$ | 1 | $`r_p(w)`$ |

Reject encodings with unused padding different from zero. Each full code word contains $n$ steps. Its branches spell a word $u$. Give the code word its product of factors times $R(x,u)$. An individual score is zero or a sign. In particular a constant symbol occurs **once**, even if the verifier has no accepted terms at that node.

Let $`T_p`$ be the sum over remaining code words from prefix $p$, with empty product one at a leaf. Partitioning by the first symbol gives

```math
T_p=(1-a_p)T_{p0}+a_pT_{p1},\qquad T_u=R(x,u)\quad(\lvert u\rvert=n).
```

Induction with the four rows proves $`T_p=\ell_p`$ at every node. The root sum is the language indicator. No verifier has to compute $`a_p`$, either child truth value, or the sum over a subtree.

**Resources.** With $s$ binary gates for the unrolled polynomial-time witness test, each pair uses $O(s+n+1)$ gates and input or output wires, including copies, constants and both labels. Two binary names and four table bits per gate, output names and headers cost $`B=O((s+n+1)\log(s+n+2))`$ bits. One can fix the prefix by constants without expanding the tree. Take $`p_w(B)`$ and $`p_t(B)`$ as monotone polynomial bounds for the scalar term length and verification time. A code uses at most $`n(2+p_w(B))`$ bits with tags and canonical padding. One score takes $n$ polynomial-time pair constructions and checks of cost at most $`p_t(B)`$ each, plus the final leaf test. The case $n=0$ uses just the empty code and the leaf. Hence the positive and negative counts are both ordinary polynomial-witness counts. This proves 2 implies 3 on the full descriptions.

## Converse and scope

Under 3, take all pairs of endpoints carrying bit $b$, in lexicographic order for each $b$ separately. For each actual pair include one positive term and subtract a signed expansion of the indicator that an earlier such pair exists. This predicate is in NP by checking the earlier pair, so 3 supplies the signed expansion. Only the first group has net weight one, while **every** term in any group still reports a genuine common pair. Thus each bit present has weight one, absent bits have no terms, and the verifier satisfies 1. On double presence the total is two, as allowed. The finite count is the same as in the [earlier converse](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/boundary.md).

The result concerns counts and actual witnesses in a signed verifier. Negative copies used to build the new scalar may cancel. One must not regard the scalar expansion as a list of correct endpoints. The converse builds a fresh list with correct labels. It supplies no mutual routing, and no equality or separation between the ordinary complexity classes is asserted unconditionally.

## Prior method and formal check

[Goldreich, Section 5.1, Theorem 5.1](https://eccc.weizmann.ac.il/report/2005/018/download/#page=19) presents the xSAT split attributed to Even, Selman and Yacobi. [Fenner, Fortnow and Kurtz (1994), Definition 5.1, Theorem 5.5 and Corollary 5.8](https://www.cse.sc.edu/~fenner/papers/gaps.pdf) use complementary weights in oracle transcripts for SPP languages. [Miloschewsky, Podder and Rudolph, v1, 7 September 2026, proof of Lemma 3.6, p. 10, equation (5)](https://arxiv.org/pdf/2609.07945v1#page=10) already give the integer substitution for unpromised queries via multilinear transcripts. That preprint caches repeated queries for completion-based access. Here the local equal-child identity permits a direct induction for the two matching graphs. The argument is self-contained. No priority claim is made for the transcript method.

[Affine.lean](Affine.lean) proves the four-case identity, the single-step signed expansion, the bound on each code score and the full sum over all finite code words. `affine_or` reports `propext` and `Quot.sound`. `score_unit` reports `propext` and `Classical.choice`. `split` and `sum_score` report `propext`, `Classical.choice` and `Quot.sound`. The complexity-class definitions, uniform resources and translation from circuit descriptions to the lemma's hypothesis are written proofs. For reproduction use Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-disjoint
# PACKAGES points to the .lake/packages directory with the dependencies built.
(cd lean && LEAN_PATH="$(printf '%s:' "$PACKAGES"/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Affine.lean")
node graph/github_math.cjs "$D/affine.md"
```
