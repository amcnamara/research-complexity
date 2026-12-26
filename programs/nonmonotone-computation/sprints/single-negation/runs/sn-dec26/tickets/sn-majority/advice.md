# How much information about the branch descriptions suffices?

The two targets in the [first obstruction](statement.md) expose a sharp limitation of that proof. One bit indicating their type destroys the lower bound. This note gives a single-output construction requiring a growing number of bits even when they can be chosen by unlimited inspection of the entire source. It still permits an easy positive answer given the descriptions.

## A menu of constructions

Use the [common access model](statement.md#common-access), now allowing a **menu** of constructions fixed for a given dimension and guard. Each has cost at most $`Q=2^{d/32}`$. Each target can be assigned any entry using full knowledge of its gates, but that choice applies to all inputs. Within the selected entry all further access to the target is through the sites. Each entry needs total increasing calls only for the targets assigned to it. A randomized entry can use a law fixed for that entry, with the same cap on each draw and the totality guarantee on every draw for its assigned targets. Count the bits for a fixed-length entry index separately from site, port and call costs.

**Claim.** For all sufficiently large $d$, there are targets with a common positive guard and $`N=n+2b`$ inputs, where

```math
n=2^{15}d^7,\qquad b=\lfloor d/256\rfloor ,
```

for which the minimum number of menu entries is **exactly** $`2^b`$. This holds for exact computation and for pointwise success at least $`1/2+\epsilon`$ with any fixed $`0\lt\epsilon\le 1/2`$. Thus the exact advice price is $b$ bits even with the above exponential cost allowance. The targets have ordinary one-NOT sources of size $`O(N^2)`$. The upper bound uses only $`bn`$ sites and no lifted calls. [If the draw precedes selection](#when-the-public-draw-precedes-selection), the leading advice rate changes to one minus the binary entropy of the allowed error.

## One bit suffices for a single choice

Write $G$ for the block guard in the [statement](statement.md#the-source), and use its two types $`h_X(w)=[X\subseteq w]`$ and $`g_Y(w)=[w\not\subseteq Y]`$. For every position $a$, $G$ is one on the word missing only $a$ and zero on the singleton $`\{a\}`$. For type zero use the $A$ reply at the first word, which is one if and only if $`a\notin X`$. For type one use the $B$ reply at the singleton, which is one if and only if $`a\notin Y`$. The two positive reconstructions are

```math
h_X(w)=\bigwedge_a\left(w_a\lor A(\overline{\{a\}})\right),\qquad
g_Y(w)=\bigvee_a\left(w_a\land B(\{a\})\right).
\qquad (14)
```

Each needs $n$ sites and at most $`2n-1`$ binary gates in addition to the replies. The type bit chooses the wiring. The first obstruction already excludes one common entry.

## Combining many choices into one answer

Choose an arbitrary $b$-bit type word $t$, earliest bit most significant. At index $i$ choose any allowed target $`h_i`$ of type $`t_i`$. The raw inputs are the old data $w$, $b$ selector bits $p$ and $b$ address bits $z$. For index $i$ let $`r_i(t)`$ be the integer represented by the **bitwise complement** of the first $`i-1`$ type bits. Write $`a_i(z)`$ for the corresponding unsigned prefix of the address. At the first index both numbers are zero. Use

```math
\begin{aligned}
J_i(z,w)&=[a_i(z)\gt r_i(t)]\lor
  ([a_i(z)=r_i(t)]\land h_i(w)),\\[0pt]
H_t(p,z,w)&=[|p|\ge 2]\lor\bigvee_{i=1}^b (p_i\land J_i(z,w)),\\[0pt]
A_t&=G(w)\land H_t,\qquad B_t=G(w)\lor H_t .
\end{aligned}
\qquad (15)
```

The target is $`A_t\lor(B_t\land\neg G(w))=H_t`$. The notation suppresses the chosen sets defining the rows. The address tests are positive. Starting at $`h_i`$, process the prefix backwards, using OR with the address bit at a required zero, AND at a required one. Thus each row costs at most $`n+i-1`$ gates before selection. Combining rows and detecting multiple selectors takes at most $`2b+2b^2+1`$ gates with the prefix table. Add $`4dm^2+6d`$ for the one shared guard and five more gates including the NOT. Every choice of rows gives a total increasing bit, also on arbitrary simultaneous selector patterns and unused last address bits.

With advice $t$, isolate any row by setting just its selector and fixing the address at the complementary prefix, filling the rest by zeros. This recovers its two branches from a site on (15). Apply (14) to each row, then the very same positive address and selection circuits on the actual inputs. This gives the stated upper bound. In ordinary gates one can charge a whole pair of supplied branches at every site, plus $`2bn+3b^2+2b+1`$ gates for reconstruction. The bound is polynomial even after paying for every copy.

## Why first differences defeat smaller menus

For the lower bound sample $b$ independent incident pairs $`(X_i,Y_i)`$ with law $\pi$ of [equation (1)](proof.md#1-endpoints-and-the-first-reply-that-drops). In the **same** sample form a target for every $t$, selecting row $`h_{X_i}`$ or $`g_{Y_i}`$ according to its type bit.

Fix $`t\lt t'`$ and let $j$ be the first differing bit. Condition on all sampled pairs except number $j$. Run the two targets at the same selectors isolating $j$ and the same address giving equality there. Their data inputs are $`X_j,Y_j`$ respectively. The required answers are one and zero. The whole lower target depends only on $`X_j`$ and the fixed data, and the upper one only on $`Y_j`$ and the fixed data.

Consider a site with two arbitrary **ordered** queries, including ordered selector and address inputs. If $`H_t`$ accepts on the left and $`H_{t'}`$ rejects on the right, the left cannot have two selectors on because the right would then accept. Thus some selected row must drop.

* Earlier rows are identical functions in the two runs.
* At each later index $i$ we have $`r_i(t)\gt r_i(t')`$. If the lower row accepts, the upper address prefix strictly exceeds the upper cutoff. That row accepts on the right whatever the chosen target is.
* Only index $j$ remains. The two cutoffs are equal. A drop forces both prefixes to equal that cutoff and the lower row to accept and upper row to reject on their data. Thus for the data queries $`u\subseteq v`$ we have $`X_j\subseteq u\subseteq v\subseteq Y_j`$.

Consequently an $A$ drop at the site forces $`G(u)=1,\ u\subseteq Y_j`$ and a $B$ drop forces $`G(v)=0,\ X_j\subseteq v`$. These are precisely [the two events (2)](proof.md#1-endpoints-and-the-first-reply-that-drops), with no constraint on which rows the construction tries. This is why separate selectors for unrelated copies without the ordered address tests would not justify the argument.

### Application on restricted target sets

Fix one entry and one draw. Let $U$ be the set of lower endpoints whose target is assigned this entry, and $V$ the corresponding upper endpoints. They depend separately on the respective endpoints. Outside those sets its calls need not be total. With $`\eta,\lambda,\delta`$ as in [the proof](proof.md), put

```math
D_d=Q\eta+2\delta/\lambda+\delta=O(2^{-d/32}).
```

The **unconditioned** probability under $\pi$ that both endpoints are assigned the entry and the output drops is at most $`D_d`$. Here is the precise specialization.

1. Start the filtering in (3) with lower set $U$. Keep all mass thresholds relative to the original uniform population. The fixed selectors and address are equal in the two runs. Interpolate each incoming port as a function of the $n$ data bits alone.
2. Restrict events (6) and the ordinary site events to $`U\times V`$. In each event both calls are total, so the off-code comparison still applies. For a fixed parity point the lower queries depend at most on $`X_j,Z`$ and fixed data, the upper ones at most on $`Y_j`$, or the reverse allocation of $Z$. Extend any unspecified query outside the assigned targets arbitrarily on its own side. Bound the site events **without conditioning on assignment**, using the preceding row argument. Thus the same union bound (8) applies.
3. In the induction of Section 5 take only upper endpoints in $V$. All lower witnesses for a port are in $U$ by construction. The exceptional losses are unchanged, giving the claim. No division by the probability of a label occurs.

For a randomized entry average this bound over its common draw. For every pair assigned to that entry both answers are correct on the same draw with probability at least $`2\epsilon`$, by the union bound. Hence for this fixed type pair, the probability both targets are assigned this particular entry is at most $`D_d/(2\epsilon)`$. This estimate also holds after removing the conditioning on the other sampled pairs.

If the menu has fewer than $`2^b`$ entries, **every** sample has two distinct type words assigned the same entry. A union bound over entries and ordered choices $`t\lt t'`$ gives

```math
1\le 2^{3b}D_d/(2\epsilon)=o(1),
```

a contradiction. This completes the advice lower bound.

**Scope.** A menu entry can encode an arbitrarily complicated choice of positive wiring, port maps and off-code extensions through its sites. The theorem charges information selecting the entry, even if that information is extracted nonuniformly. It gives no cost lower bound for a separate positive circuit for each source. In fact (15) itself is such a small circuit here.

## When the public draw precedes selection

Now let an input-independent public draw supply the **whole** menu of $R$ entries. After seeing this draw and the entire source, select one entry, still before seeing the data. The assignment can vary on each draw. Charge the largest menu and the same cost cap $Q$ on each entry. Require correct answers with probability at least $`1-e`$ at each input of each source, for fixed $`0\lt e\lt 1/2`$. Every selected call must be total increasing for its assigned source on that draw. In this model the optimal size $`R_*`$ satisfies

```math
\log_2 R_* = b(1-H_2(e))+O_e(\log(b+1)),\qquad
H_2(e)=-e\log_2 e-(1-e)\log_2(1-e).
\qquad (16)
```

The result concerns the size of a list available **on a given draw**, not the number of different entries across the support of the law. At zero error the exact $`2^b`$ bound continues to hold since at each finite dimension all source and input combinations in the test family are finite.

**Lower bound.** Assume $`R\le 2^b`$. Draw the tuple of incident pairs and the public menu independently. For each type word use a canonical source describing just its own choices in (15). In particular its description contains only the selected member of each sampled pair. Define its $i$-th anchor by isolating index $i$, using its complementary address prefix with zeros thereafter, and supplying $`X_i`$ or $`Y_i`$ according to that type bit. The correct answer is $`1-t_i`$.

Call it a collision if some two words assigned the same entry are **both correct at the anchor of their first difference**. The two anchors there have identical addresses. For each fixed draw apply the restricted-target estimate to each entry and type pair. Assignment may now depend on that draw, which is fixed before applying the estimate. The probability of any collision is at most

```math
\gamma=2^{3b}D_d=O(2^{-5b}).
```

On a collision-free sample, assign each entry a prediction of the next type bit at **every prefix**. If an assigned type with that prefix is correct at that position, predict its bit. Two conflicting such choices would collide since the prefix agrees. Use arbitrary predictions where none is forced, and use arbitrary trees throughout on the collision event.

For a uniform type chosen independently of the sample, let $J$ be the number of wrong predictions in its selected tree, using the true earlier bits at every step. Thus $`\mathbb E J\le b(e+\gamma)`$. Correctness at each fixed anchor uses the original pointwise guarantee over draws, before any conditioning on collision.

For each fixed sample, the map from a type to its entry and prediction-error string is injective. Reconstruct the true bits successively by using the recovered prefix and the next error bit. Give a string of weight $J$ mass $`e^J(1-e)^{b-J}`$. These masses sum to one per entry. By the arithmetic-geometric mean inequality over all types on that sample, followed by averaging over samples,

```math
\begin{aligned}
\log_2 R &\ge b+\mathbb E J\log_2 e+(b-\mathbb E J)\log_2(1-e)\\[0pt]
&\ge b(1-H_2(e))-b\gamma\log_2((1-e)/e).
\end{aligned}
```

**Upper bound.** Take a binary covering code of length $b$ and radius $`a=\lfloor eb\rfloor`$. With $`V=\sum_{i=0}^a\binom bi`$, a list of $`\lceil (b+1)2^b/V\rceil`$ independent uniform words misses any particular word with probability at most $`\exp(-b-1)`$. A union bound gives a fixed cover of this size. Its log size is at most $`b(1-H_2(e))+O_e(\log(b+1))`$. Indeed $`\binom ba\ge 2^{bH_2(a/b)}/(b+1)`$ since $a$ is a mode of the binomial law at parameter $`a/b`$, and the derivative of entropy is bounded near fixed $e$.

Draw an independent uniform mask and a uniform permutation of positions. XOR the type with the mask and then permute it. Choose the first covering word for the result. The menu consists of the inverse transforms of the fixed codewords. For every type the transformed word is uniform independently of the permutation, so the inverse permutation distributes the at most $a$ erroneous positions uniformly. Each original bit is recovered wrongly with probability at most $`a/b\le e`$. The transform and entry selection act on the description alone. No data wire enters these operations.

Given an entry's estimated type, evaluate each row on the **actual** address $z$ by fixing only the selectors in its queries. To recover $`J_i(z,w)`$ use (14) with the estimated bit and with $z$ wired to every site. Also AND the candidate with the $A$ reply at all-one data and OR the result with the $B$ reply at all-zero data. Those two replies are the actual row values at the respective extremes. Thus either constant row is always handled correctly. At equality of address and cutoff, the candidate is correct when the estimated bit is right. This construction does not require earlier type bits to be right. Select rows as in (15), including the multiple-selector test. With no selector or several selectors the answer is exact. With one selector only that bit of the estimate matters. This proves pointwise success.

The upper bound takes $`b(n+2)`$ sites, no lifted calls and at most $`b(2n+1)+2b+2b^2+1`$ other binary gates per realized entry, with all connecting maps given by raw wires and constants. Each site can be replaced by a fresh copy of both supplied positive branches. This proves (16) in the claimed model.

## Prior comparison and receiving verdict

I worked out the sparse interpolation and successive-call obstruction before seeing [SYNTH's threshold comparison](https://github.com/amcnamara/research-complexity/blob/0fa86fdaab1d5067e8a0ecdc7d477771bcf048cc/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/ports.md). The fixed-label first-difference construction above was also drafted before that disclosure. Count the shared use of switching and parity once. I adopt its comparison with [the earlier port interpolation](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/ports.md) and [public menus](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/menu.md#finding-a-shared-choice). Those arguments already use density increments, short DNFs and collisions among addressed choices. SYNTH's application uses one final weighted threshold and a guard with a small formula. I have not independently reviewed its estimates.

The public-draw test (16) was motivated by that comparison. First-difference addressing permits one varying pair even in the presence of many other queries. Predictions now depend on the recovered prefix. Forcing multiple selectors to accept enables the matching upper bound with a single potentially wrong row per input. The [successive-call proof](proof.md#5-successive-calls-and-reuse) uses a different sampling law, with each retained term supported by a large family of actual lower endpoints and a single upper deletion after preparing all ports. These distinctions matter for which choices of wiring have been excluded. None supplies an unrestricted gate lower bound.
