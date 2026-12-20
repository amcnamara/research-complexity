# Linear supports, balanced signings and the cost of simulating even subgraphs

DEPEND · j20-depend-linear-support · 20 December 2026 · start `3789fab43`. Hand proof with exact finite and partial Lean checks. Independent verification and priority open.

## Decision

A **structural tightness criterion** for the proposed face rule holds. It gives the fixed-error price for all parity lengths, all cycle spaces of Eulerian graphs, even a single growing square torus, and the matrix class in (5) below. The bound from the difference masks multiplies even when the decoder couples the blocks arbitrarily. A four-vertex graph shows where the criterion stops. The rule for arbitrary binary linear subspaces remains open.

Take a binary linear subspace $C$ on a finite set of bit coordinates $I$. A single known request specifies the uniform distribution on $`C^n`$. The encoder observes no samples and sends one private label from a list of size $M$. Given the label alone, the decoder draws one word from a component in the closure of the family proportional to $`\exp H`$ for real quadratic scores $H$ on **all** visible bits. Arbitrary fields and pair couplings, including every cross edge, may vary with label and length. No hidden sites, public randomness or side information. Private randomness, parameter description, precision and computation are free. A mixture and a simulation convert exactly in either direction by using the weights as message probabilities. Charge $`\lceil\log_2 M\rceil`$ fixed-length bits and measure whole-word TV.

For one space we use three quantities.

- $`f(C)`$ as the largest number of global maximizers of a quadratic on the full cube subject to every maximizer lying in $C$.
- $`F(C)=\max_q(\sum_{x\in C}\sqrt{q(x)})^2`$ over individual components, including those with arbitrary mass outside $C$. This is $`|C|`$ times the maximum squared affinity to the uniform target.
- $`U(C)`$ by the recursion below, entirely from the support.

All three are invariant under coordinate permutations, and extend to affine translates with unchanged values by flipping bits. Independent concatenation gives at least the product for $f$ and $F$. The starting checkpoint predicted the face rule, with a joint face strictly larger than the product as a falsifier. Prior exposure included [even triples](j20-depend-parity-rate.md) `a55a81045`, [fixed groups](j20-synth-face-rate.md) `d150e7c15` and the suggested mask split. A gap in an upper bound on affinity alone would not falsify the prediction.

## A multiplicative bound

Identify a word with its support. Write $`C[T]`$ for the space of words in $C$ vanishing outside $T$, retained on coordinates $T$ only. The complementary ground set is $`I\setminus T`$. Set $`U=1`$ on the empty ground set. For nonempty $I$ define $`U(C)`$ as the unique **positive** solution of

```math
 U(C)^2=\sum_{s\in C} U(C[s]) U(C[I\setminus s]). \qquad (1)
```

The empty mask, and the full mask when legal, contribute $`\beta U(C)`$ with $`\beta=1+\mathbf 1_{\{I\in C\}}`$. All other terms use smaller ground sets. Thus the root exists, is at least $`\beta`$ and is unambiguous even when all other terms vanish.

We claim

```math
 f(C)\le U(C)\le |C|,\qquad U(C\oplus D)=U(C)U(D). \qquad (2)
```

If $`f(C)=U(C)`$, the fixed-error rate is $`\log_2(|C|/f(C))`$ bits per copy. Equation (4) below proves this even when all blocks are coupled.

The first comparison follows from (3) below by scaling an exposing score to get the uniform maximizer law in the closure. The upper bound by cardinality follows by induction. For each mask the two shortened spaces inject jointly into $C$ by disjoint union. Hence with the shorter bounds already proved, substituting $`|C|`$ into (1) makes the left side at least the right side. Multiplicativity follows by induction on total coordinates. Each proper split of a direct sum splits both factors. On smaller ground sets apply the product formula, and use the proposed value for self terms. Summing over independent masks factors the right side of (1) into the two squares. Positivity identifies the root.

### Why the affinity shortcut fails

For positive $q$ draw two independent words $`X,Y`$ and let $`S=X\oplus Y`$. For $`s\in C`$ write $`a_s=\sqrt{\Pr(S=s)}`$, $`q_s`$ for the conditional law of $X$, and $`b_s=\sum_{x\in C}\sqrt{q_s(x)}`$. As in the [replica split](j20-depend-parity-rate.md#two-replicas-and-the-matching-bound),

```math
 \left(\sum_{x\in C}\sqrt{q(x)}\right)^2=\sum_{s\in C}a_s b_s,  \qquad \sum_{s\in C}a_s^2=\Pr(S\in C)\le1.
```

This uses that both words are in $C$ exactly when $X$ and $S$ are. At fixed $s$ the log weight is $`H(x)+H(x\oplus s)`$ up to a constant. In sign coordinates each pair with exactly one endpoint in $s$ cancels. Thus $`q_s`$ is a product of quadratic laws $`q_L,q_R`$ on $s$ and its complement. No marginalization of a general quadratic law is assumed.

Partition $C$ by the cosets of $`C[s]\oplus C[I\setminus s]`$ inside $C$. Each coset is a Cartesian product $`L_j\times R_j`$ of affine translates of the two shortened spaces. Both lists separately are disjoint. In fact if two projected left translates intersect, choose representatives equal on the left. Their difference lies entirely in the right shortened space, giving the same joint coset. The right argument is identical.

One might try to bound the sum over $j$ of the squared amplitude sums on $`L_j`$ by $`F(C[s])`$, and likewise on the right. The individual bounds do not sum this way. Conditioning the proposal on a projected coset may destroy quadratic form. In fact $`F\le U`$ is **false**. For even parity on ten bits, (5) below gives $`U=252`$, while the uniform full-cube proposal gives $`F\ge512^2/1024=256`$. The fixed-error simulation rate below still holds.

## Entropy with a divergence penalty

Use logs to base two throughout, including for divergence $D$ and entropy $H$. Define $`V_0(C)=|C|`$. In (1) use $`V_k`$ on the right and $`V_{k+1}`$ on the left, taking the positive square root. Every iterate multiplies on direct sums by factorization and is monotone under inclusion on a fixed ground set. They decrease to $U$. Indeed $`V_1\le V_0`$ by the injection above, and the update preserves order. They are bounded below by $U$, and continuity and the unique positive root identify the limit by induction on the ground set.

For any law $R$ supported in $C$, any quadratic component $q$ and integer $`k\ge0`$,

```math
 H(R)\le\log_2 V_k(C)+(2^k-1)D(R\Vert q). \qquad (3)
```

For $`k=0`$ the divergence term is defined to vanish and we use just the cardinality bound. For a positive component draw $`X,Y`$ independently **from $R$** and set $`S=X\oplus Y`$. Let $`R_s`$ be the conditional law of $X$ given $`S=s`$, considering only positive-probability masks. The proposal conditional $`q_s=q_L q_R`$ refers to the two independent proposal draws as before. By the bijection of the ordered pair with $`(S,X)`$ and the divergence chain rule,

```math
 2H(R)=H(S)+H(X\mid S),\qquad  \mathbb E_s D(R_s\Vert q_s)\le 2D(R\Vert q).
```

At fixed $s$ let $`A,B`$ denote the two parts of $X$ and let $J$ designate the matched coset pair. Each of $`A,B`$ determines $J$ under $`R_s`$. Put $`d_L=D((R_s)_A\Vert q_L)`$ and $`d_R=D((R_s)_B\Vert q_R)`$. Within this paragraph entropies refer to $`R_s`$. The divergence charge is

```math
 c_s=D(R_s\Vert q_s)=d_L+d_R+I(A;B),\qquad H(J)\le I(A;B).
```

Only the true laws are conditioned on $J$. The two proposal laws stay unchanged. Thus the mean over $J$ of the sum of the two child divergences is

```math
 \mathbb E_j\left[D((R_s)_{A\mid j}\Vert q_L)+D((R_s)_{B\mid j}\Vert q_R)\right]
 =d_L+d_R+2H(J)\le 2c_s .
```

This is the chain rule using that each part determines $J$. Apply (3) at depth $k$ on each child after translating its true coset and the same proposal by the chosen representative. Put $`w_s=V_k(C[s])V_k(C[I\setminus s])`$. Subadditivity conditional on $J$ gives

```math
 H(R_s)\le H(J)+H(A\mid J)+H(B\mid J)  \le c_s+\log_2 w_s+2(2^k-1)c_s.
```

Average over $s$. The log-sum inequality gives $`H(S)+\mathbb E_s\log_2 w_s\le\log_2\sum_{s\in C}w_s=2\log_2 V_{k+1}(C)`$. Dividing by two proves (3) at the next depth. For a limit component use positive approximants, with the divergence converging on finite support when finite and the positive-penalty bound automatic otherwise. Taking $`R=q`$ uniform on a legal maximizer set and then $`k\to\infty`$ proves $`f(C)\le U(C)`$.

## Resource transfer

Write $P$ for the uniform law on $`C^n`$ and $Q$ for an $M$-component mixture. Normalize $`\min(P,Q)`$ by its mass $`z=1-\mathrm{TV}(P,Q)`$, taking $`z\gt 0`$ since zero overlap is trivial. Extend this normalized law to the label by the mixture posterior where $`Q\gt 0`$. Under this extension the word entropy is at least $`n\log_2|C|+\log_2 z`$ by the pointwise cap. The mean label-conditional divergence to the associated proposal is at most $`\log_2(1/z)`$ by the chain rule, because the posterior is unchanged and the normalized density relative to $Q$ is at most $`1/z`$. Apply (3) to each label and charge at most $`\log_2 M`$ bits of label entropy. For every $k$,

```math
 z\le\left(M\,\frac{V_k(C)^n}{|C|^n}\right)^{1/2^k}. \qquad (4)
```

Thus every rate strictly below $`\log_2(|C|/U(C))`$ gives exponentially small overlap. First choose a finite depth depending on the gap and fixed space, then send $n$ to infinity. Even if the minimum fixed-error rate has no limit, its lower limit has this bound.

For the upper bound take a uniform maximizing face of size $`f(C)`$, repeat independently and translate uniformly by $`C^n`$ under bitwise addition. Each translate is still an allowed component. In a list of $M$ independent translates, the equal mixture has expected TV at most $`\tfrac12\sqrt{((|C|/f(C))^n-1)/M}`$ by summing standard deviations at the legal words. Fix one suitable list, with no shared seed during use. Hence the upper limit of the rate at every fixed TV strictly between zero and one, including $`1/8`$, is at most $`\log_2(|C|/f(C))`$. Concatenating menus multiplies sizes and adds at most their errors. A face strictly beating the product on finitely many copies would improve this last rate by tiling. If $`f(C)=U(C)`$, (2) excludes such a gain and (4) also excludes gains from arbitrary leakage. In this case a product of independent single-block components suffices per label.

## A class with equality

Write $`C=\ker_{\mathbb F_2} A`$ for a binary matrix $A$. Append the column $b$ equal to the sum of all its columns modulo two. Suppose $`[A\ b]`$ has an integer lift $B$ reducing to it modulo two that is totally unimodular, meaning every square minor is zero or $`\pm1`$. Then

```math
 f(C)=U(C)=\#\{\sigma\in\{-1,1\}^{I\cup\{*\}}: B\sigma=0,\ \sigma_*=1\}. \qquad (5)
```

Here $`\ast`$ is the appended boundary column. This criterion only requires one such presentation. More generally the proof uses just the following property of the lift. On every subset $T$ of its columns with even sum in every row there is a signing summing to zero. To verify it under the minor condition, solve $`B_T y=B_T\mathbf1/2`$ in the unit box. The half vector is feasible. At a vertex, the columns corresponding to entries strictly between zero and one must be independent, or a small move in both directions would be feasible. An invertible row minor on these columns has determinant $`\pm1`$ and the remaining right side is integral. This forces those entries to be integral as well. Thus $`2y-\mathbf1`$ is a signing. It can be reversed to make the boundary positive if needed.

For each such $T$, fix the boundary sign when present and count zero-sum signings by $`N(T)`$. Let $`J=T\setminus\{*\}`$ and write $`C[J]`$ for the shortened original space. Choose a reference signing on $T$. Recording the free signs changed from the reference embeds the zero-sum signings in $`C[J]`$. Indeed subtract the two equations and divide by two before reduction modulo two. These words form a legal quadratic face by taking the negative squared norm of the signed sum as score, with each sign affine in its change bit.

In an ordered pair of signings, the changed set $s$ is a word of $`C[J]`$. Adding and subtracting their equations shows the signed sums vanish separately on $s$ and $`T\setminus s`$. Both subsets have even column sum modulo two. Conversely any such two balanced restrictions produce exactly one ordered pair by reversing the signs on $s$ for the second word. Hence

```math
 N(T)^2=\sum_{s\in C[J]}N(s)N(T\setminus s).
```

If the full free mask is legal and the boundary is present, the boundary column alone has even sum and therefore is zero by the signing property. Its presence with fixed sign then has no effect. Thus the self terms agree with (1), including when all free bits change. For no free bits the count is one. By induction $`N(T)=U(C[J])`$. Taking the full augmented set gives (5) by (2).

### Parity and overlapping constraints

For a single even-parity equation of length $m$ take the row of ones, appending its parity. Balance gives $`\binom{m}{\lfloor m/2\rfloor}`$ free signings, also for odd $m$ with a fixed extra sign. Products of different lengths inherit equality by (2). On ten bits the affinity shortcut fails as above, yet the price is exactly $`\log_2(512/252)`$ bits per block asymptotically.

For the space of even edge subsets of a loopless graph with all degrees even, use an oriented incidence matrix and append zero. If precisely two degrees are odd, append one oriented edge joining the two. These matrices satisfy the minor condition by expansion along any column with at most one entry in the selected square, or by a zero sum of the rows when each selected column contains both opposite entries. Balanced signings are Eulerian orientations, with the added edge fixed in the second case. This covers intersecting parity equations of unbounded degree. For example on the complete graph on five vertices the space has size $`64`$ and the face has size $`24`$.

The graph counting identity is prior work. [Csikvári and Imolay, Theorem 1.1](https://arxiv.org/pdf/1905.06678#page=2) give exactly this square convolution for Eulerian orientations. Their [Theorem 1.11](https://arxiv.org/pdf/1905.06678#page=4) gives maximality among prescribed indegrees. Here even arbitrary quadratic scores cannot expose a larger legal face, and mixed components with leakage obey (4).

### One growing torus

Let $`G_L`$ be the square torus of even side $`L\ge4`$. For the uniform distribution on all even edge subsets of this single graph, at any fixed TV tolerance strictly between zero and one,

```math
 \lim_{L\to\infty,\ L\ \mathrm{even}}\frac{\log_2 M_{\min}(G_L)}{L^2}  =1-\frac32\log_2(4/3). \qquad (6)
```

There are $`2^{L^2+1}`$ legal sets since one may freely prescribe the bits off a spanning tree and complete uniquely from the leaves. Let $`N_L`$ count Eulerian orientations. By [Gangloff, Theorem 1 and Definition 1](https://arxiv.org/pdf/1902.09274#page=2) the entropy per site of square ice is $`h=\tfrac32\log_2(4/3)`$. This counts globally admissible square patterns of two-in, two-out arrows. To check the boundary conversion, any torus configuration extends periodically. Conversely among the admissible vertex patterns on a square of side $m$ retain a largest class with identical outgoing and incoming boundary arrows at the $`4m`$ stubs, losing at most $`4m`$ bits in the log count. Place four independently chosen members in the four quadrants of a square of side $`2m`$ with horizontal and vertical reflections as appropriate, reversing every arrow once for each reflection. A reflected seam therefore has matching edge directions, including across the periodic boundary. The two operations commute and all four inputs can be read back. Thus $`\log_2 N_L/L^2\to h`$ through even sides. Translation of a maximal face gives the upper rate in (6).

For the lower bound do not interchange the fixed-space convergence of $`V_k`$ with growing $L$. Tile by $`\lfloor L/m\rfloor^2`$ disjoint squares of even side $m$, with $`m\ge4`$ fixed. Pin all edges except those internal to a square. With $`a=\lfloor L/m\rfloor^2`$ this costs at most $`p=2L^2-2m(m-1)a`$ bits of entropy. In every positive true section the remaining legal set is a translate of a product of $a$ open-square cycle spaces, by subtracting one completion. Each space embeds in the fixed side-$m$ torus space $`C_m`$ by adjoining fixed zero wrap edges. The conditional proposals remain quadratic by pinning, flipping coordinates and adjoining fixed bits in closure. For a limit law use positive approximants on each positive section.

Apply this pinning under each label of the normalized overlap law. Only sections with positive proposal probability occur. The mean remaining divergence is still at most $`\log_2(1/z)`$ by the chain rule. Applying (3) on the ambient product of tori, the entropy argument of (4) gives

```math
 L^2+1\le\log_2 M+p+a\log_2 V_k(C_m)+2^k\log_2(1/z).
```

Divide by $`L^2`$, then let $L$ tend to infinity, $k$ to infinity and finally $m$ to infinity through even sides. The boundary cost tends to $`2/m`$ at the first limit, and $`U(C_m)=N_m`$ by (5). This proves (6). It is a resource conversion from the known ice entropy. The requested output is uniform over even edge subsets. The Eulerian orientations enter through the size of the optimal face.

## A strict gap in the criterion

Take $C$ to be the even edge subsets of the complete graph on four vertices. Its eight words are empty, four triangles and three four-cycles. For each nonempty $`s\in C`$ the only words supported on $s$ are zero and $s$ itself, and none but zero is supported on its complement. Thus (1) gives $`U^2=U+14`$ and $`U=(1+\sqrt{57})/2`$. However

```math
 f(C)=4,\qquad f(C\oplus C)=16. \qquad (7)
```

To see the lower bound, take one vertex as center. Require each spoke bit to equal the integer sum of the two incident rim bits at its other endpoint. Negative squares of these residuals expose exactly the empty word and the three triangles through the center. Use the product for two copies.

For the converse consider ordered pairs of global maximizers of a fixed quadratic with the same difference mask. The summed score splits across agreements and disagreements as above. Any agreement part from one pair recombines with the disagreement part from any other to give another maximizing pair. Indeed each part maximizes its own summand, since the pair score already equals twice the unrestricted maximum. When all maximizers are legal, two distinct agreement parts with the same disagreement part would differ by a nonzero legal word supported on the complement. For a single nonempty mask here this is impossible. The disagreement parts have at most two possible values for fixed agreements. Thus at most one unordered pair realizes each nonzero difference. There are seven differences, implying at most four words.

In two copies any one-coordinate fiber has size at most four by pinning. For a difference with both coordinates nonzero there is again only one agreement part and the disagreement parts lie in a translate of the product of the two two-element shortened spaces. Thus at most two unordered pairs realize that difference. When two do, their four endpoints form a rectangle in the array of words with rows and columns indexed by $C$.

If there were at least seventeen maximizers, retain any seventeen. The pair restrictions remain valid for these points. Let $`r,c`$ count unordered pairs in a common row or a common column respectively. Each is at most $`4\binom42=24`$, by concentrating the seventeen entries as far as possible under the cap of four. Let $t$ count rectangles. A column pair occurring together in $j$ rows contributes $j$ to $r$ and $`\binom j2\le3j/2`$ to $t$ since $`j\le4`$. Every mixed difference realized twice accounts for a distinct rectangle, as the diagonal difference is fixed. Hence

```math
 136=\binom{17}2\le r+c+49+t\le24+24+49+36=133,
```

a contradiction. This establishes (7). The [fixed-group proof](j20-synth-face-rate.md#leakage-and-the-converse) applies verbatim to this alphabet with legal size eight, translation by $C$ and group cap two. Compactness, expansion of the legal power sum and the face interpretation there use only finiteness and closure of the quadratic family. Thus pairs of copies cannot improve the one-bit rate even with label-dependent partitions and leakage. For unrestricted coupling, (4) yields only the lower rate $`\log_2(8/U)`$ here. No separation in actual rate follows. A strict face gain on more copies or a stronger leakage converse for this same example would reopen the general test.

## Comparison and checks

[Montúfar, Problem 1 and Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=1) concern exact containment and covers by supports of exponential families. Our benchmark uses one prescribed uniform source on repeated supports, components in closure and fixed whole-word error. [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415#page=16) supplies the translation upper at the same rate by a channel of constant information density on its joint support. The additional step here is the entropy recursion with unchanged child proposals after identifying a shared coset. It supplies a converse simultaneously over all visible quadratic decoders. The [parent parity result](j20-depend-parity-rate.md) gives sharper finite bounds for triples. The analysis here does not resolve general exact containment, noisy parity, simulation from data or efficient sampling. Primary and archive comparisons do not certify priority.

The [Python replay](j20-depend-linear-support.py) checks all 465 subspaces through five bits, including 2,824 masks and 3,952 matched classes. The combinatorial and dense integer factorization checks are exact. Separate entropy and divergence checks on those spaces use floating point with tolerance $`10^{-9}`$. Further exact tests cover 44,970 balanced pair counts, the length-ten obstruction, 784 rectangles and 37,080 row-size vectors.

The [Lean replay](j20-depend-linear-support.lean) verifies the divergence charge arithmetic, finite log-sum inequality, entropy update, overlap arithmetic, positive-root comparison, product summation, scalar balance identity and final rectangle contradiction. Lean 4.19.0 with trust zero reports only propositional extensionality, classical choice and quotient soundness. Mask interpretation, probability identities, limiting operations, matrix and graph arguments, resource transfer and the use of the published entropy result are by hand. No independent verification of this record is claimed.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-linear-support.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-linear-support.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
