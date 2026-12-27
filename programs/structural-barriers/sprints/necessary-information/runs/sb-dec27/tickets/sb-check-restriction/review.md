# CHECK · Nine bits for a linear restriction

**Confirmed for the chain obligation.** For every sufficiently large power of two $N$ there is a single balanced coloring for which all four conclusions hold. The supplier–reader fractional cover has weight $N$. The separate codes use nine bits at pointwise error at most $1/3$ and one bit exactly, with one bit necessary for the latter. The chain can use $p=9$ and $q=N$, but every successful chain satisfies

```math
p\gt N/2^{16}\qquad\text{or}\qquad q\gt N/2^{21}.
```

**Scope.** I reviewed the assigned restriction statement in the [construction](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md) and [comparison of maxima](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/transfer.md) of `sb-constant`. I read the six ticket files and the [result](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-constant.json) by `git show` at `22a74dbec8575523faf3008000edecd18cd23a1a` and verified their hashes. The other controls, general upper bounds and linked evidence are outside this verdict. The input alphabets can be very large. Optimality of nine bits is open here.

**Prior exposure.** I previously checked the deterministic opening, public coins, fractional cover, allocation, weighted, total-query, permutation, marked tuple and polynomial gate statements. That exposed me to program materials, searches and earlier arguments about singleton intersections, certificate simulation and information bounds. I froze my test and exposure on the isolated statement before receiving this pin. This is an informed check. I tested whether other singleton flags leak through a restriction and a short selector, and whether a rank-one discrepancy survives the probes.

The independent proof below compares the best **positive prediction bias** under two array laws. It uses a deterministic choice of colors within pairs and a different hard distribution. One selection per block makes the numerical cost of the observer's side information explicit.

## Domain and upper bounds

Use $`s=N/4096`$, $`k=N^2`$, $`J=2^{[N]}`$ and $`X=\mathbb F_2^{10N}`$. In output row $j$ of $R$ write $`D_j=(R_{j,v,j})_{v\in[k]}`$. The supplier holds $`S,R`$ with $`|S|=s`$ and $`c(D_j)=\eta_j(S)=[|j\cap S|=1]`$ for every $j$. Any balanced $c$ permits every selection since these tuples use disjoint entries. The observer holds $`u,G,W,V`$ with $W$ any proposed linear restriction to $`H_{u,G}`$, the kernel of $`z\mapsto\sum_{l\ne G}z_{u,l}`$. The reader holds $i$. Exactly $`i\in S\cap G`$ is required. On those triples the target is

```math
[W=R|_{H_{u,G}}]\, c(d_G(W)) V_i.
```

Here $`R(z)_j=\sum_{v,l}z_{v,l}R_{j,v,l}`$ and $`d_G(W)=(W(e_{v,G})_G)_{v\in[k]}`$. The two separate receivers have inputs $`(\alpha(x),y,i)`$ and $`(\beta(x,y),i)`$. In the chain only the observer gets the supplier message. The reader gets only the observer's report and $i$ besides the public tape. The first code and the chain each require success at least $2/3$ per legal triple. The second code is exact. The maps and computation are free. All control is in the fixed binary messages, with independent public coins after the triple is fixed and no other communication.

**Weight.** Take the $N$ pairs consisting of position $i$ and a supplier whose selection starts at $i$ and runs for $s$ positions in cyclic order. Two such pairs in one complete rectangle would require both positive cyclic distances between distinct starts to be at most $`s-1`$, whereas they sum to $N$. Each rectangle covers at most one of these pairs. Summing their constraints gives $`w\ge N`$. One rectangle per position attains equality.

**Exact bit.** Each $`e_{v,G}\in H_{u,G}`$. On a true restriction, $`d_G(W)=D_G`$, so the color is precisely the singleton flag. With both inputs send zero if either gate fails and otherwise send the unique common position's table bit. Vary this bit at a fixed valid singleton with the same reader input to rule out a zero-bit code.

**Nine probes.** Each probe uses a fresh uniform ambient vector $z$ and an independent uniform binary linear functional $`\lambda`$ on $`X^J`$. Send only $`\lambda(R(z))`$. Reject on a mismatch with $`\lambda(W(z))`$ when $`z\in H_{u,G}`$ and ignore the probe otherwise. The supplier needs neither $u$ nor $G$. If the difference on the hyperplane has rank $r$, a probe rejects with probability $`(1-2^{-r})/4`$ by the hyperplane fraction, kernel fraction and fair linear test. All true restrictions pass. Rank one gives the largest escape probability for a false restriction, namely

```math
(7/8)^9=40353607/134217728\lt 1/3.
```

The separate receiver returns $`c(d_G(W))V_i`$ on acceptance, zero otherwise. In the chain the observer sends the table multiplied by that color on acceptance, a zero table otherwise. The reader uses entry $i$. The bound includes false restrictions with proposed color one.

## A coloring for adaptive choices

Put $`L=|X|=2^{10N}`$, $`\epsilon=2^{-2N}`$ and $`\mathcal D=\{a/2^N:0\le a\le 2^N,\ a\in\mathbb Z\}`$. Consider scores on tuples $`t\in X^k`$ of the form

```math
F(t)=\max_{m\in\mathcal M}\frac1k\sum_{u=1}^k b_{u,m}(t_{-u}),
\qquad b_{u,m}:X^{k-1}\to\mathcal D,\qquad
1\le|\mathcal M|\le 2^N.
\qquad (1)
```

The maximizing message can depend on every entry. A coloring will work simultaneously for every such score, including scores defined using the coloring itself.

Pair the tuples arbitrarily into $`P=L^k/2`$ pairs $`(a_i,b_i)`$. For each score include both signs of the vector $`A_i=F(a_i)-F(b_i)`$. By padding with duplicate messages there are at most

```math
K=2(2^N+1)^{k 2^N L^{k-1}},\qquad
\ln K\le 3N^3 2^N L^{k-1}\lt \epsilon^2P/8=2^{6N-4}L^{k-1}
```

vectors for large $N$. Take $`r=\epsilon/4`$. Process the pairs in order, choosing a sign $`\sigma_i`$ so that the sum over vectors of the products of $`1+r\sigma_i A_i`$ so far never increases. Such a sign exists since the two possible sums average to the previous one. Every product is positive and ends at most $K$. For $`|x|\le1`$,

```math
\ln(1+rx)\ge\frac{rx}{1+rx}\ge rx-2r^2.
```

A signed sum at least $`\epsilon P`$ would therefore force its product to exceed $K$. In pair $i$, give the first tuple color one for a positive sign and zero for a negative sign. Give the other tuple the opposite color. The two color means of every score differ by less than $`\epsilon`$, using the two signs of its difference vector. This proves the needed uniform comparison on a grid that includes Boolean scores and all clipped biases used below.

## What one restriction can reveal

Two full maps having the same restriction differ by $`z\mapsto(\sum_{l\ne G}z_{u,l})a`$ for some $`a\in X^J`$, since the quotient has dimension one. Thus before imposing colors one missing vector remains in each output row. Row $G$ retains its entire diagonal. For another row $j$, a coloring depending only on a single slot would reveal its flag whenever the omitted slot differed from that one. Balance alone cannot justify the lower bound.

For fixed $S$ draw $R$ uniformly subject to the prescribed colors. Compare it to $`R^+`$ uniform subject to **all** colors being one. The latter law is independent of $S$. Let $`\nu_S`$ be any distribution of $G$ with $`\eta_G(S)=1`$. For each fixed $`S,u,m,G`$ let $`T_{u,m,G}`$ be any test of the true restricted view with values in $`\mathcal D`$. The tests may use $S$ in scoring and must be held fixed across laws. Write

```math
\mu_m(R)=\frac1k\sum_u \mathbb E_{G\sim\nu_S}
 T_{u,m,G}(R|_{H_{u,G}}).
```

I claim that for every choice $`M=M(S,R)`$ among at most $`2^p`$ messages with $`p\le N`$,

```math
\mathbb E_R\mu_M(R)\le
\mathbb E_{R^+}\max_m\mu_m(R^+)+
2^{-N}+\sqrt{\frac{p\ln 2}{2k}}.
\qquad (2)
```

**Sample first.** Sample one $`G_u\sim\nu_S`$ per slot. These draws are independent of one another and of $R$. Replace each inner expectation by its sample. For fixed $R$ the selected message's mean is unchanged in expectation. Taking the empirical maximum can only increase that expectation.

**Hold the sample fixed.** Change the zero-colored rows one at a time to color one. For each changed row $j$, every sampled $`G_u`$ differs from $j$. A common residual row for all the slots is

```math
t_v=R_{j,v,j},\qquad
C_{v,l}=R_{j,v,l}+[l\ne G_v]t_v.
```

The entries $`C_{v,j}`$ vanish. Given $t$, every other entry of the row is translated bijectively, so the residual off the diagonal is uniform and independent of $t$ under both laws. The other rows are unchanged and independent. With the residual and these rows fixed, varying only $`t_u`$ has no effect on the view for slot $u$, by the kernel identity. Consequently the empirical maximum is a score (1). Its expectation changes by at most $`\epsilon`$ in one step, even though the message attaining the maximum may change. At most $`2^N`$ such steps cost $`2^{-N}`$.

**Charge for choosing on the sample.** Fix $`R^+`$ and let $C$ now be the empirical maximizing message, with ties settled in advance. The mean excess of its sampled score over its score on fresh independent labels is at most

```math
\frac1k\sum_u\mathbb E_C
 \mathrm{TV}\big(\mathcal L(G_u\mid C),\nu_S\big)
\le \sqrt{\frac{\ln 2}{2k}\sum_u I(G_u;C)}
\le \sqrt{\frac{p\ln 2}{2k}}.
\qquad (3)
```

The first bound uses the range of the tests. The fresh score in expectation is bounded by the best population mean. This proves (2).

Here and below information is in bits. For independent $`Z_u`$, conditional entropy subadditivity gives $`\sum_u I(Z_u;C)\le I((Z_u)_u;C)\le H(C)`$. The squared variation bound used with Jensen in (3) follows by grouping the atoms where the first probability exceeds the second and grouping their complement. By convexity of $`x\ln x`$ this cannot increase relative entropy. Binary relative entropy in nats with fixed reference probability has second derivative $`1/(x(1-x))\ge4`$ and minimum zero at the reference. Thus it is at least twice the squared probability gap, with endpoints by limits. Averaging conditional relative entropy gives the stated information bound.

## An independent test of the two thresholds

Suppose $`p\le N/2^{16}=s/16`$ and $`q\le N/2^{21}=s/512`$. Divide the universe into $s$ blocks of $b=4096$ positions. Interpret selections and observer sets with exactly one position in each block as words $`A,Y\in[b]^s`$ respectively.

1. Choose $A$ uniformly and take the corresponding supplier set $S$. Pick a uniform block $t$ independently. Set $`Y_t=A_t`$ and choose each other $`Y_j`$ uniformly and independently from $`[b]\setminus\{A_j\}`$. The observer set $G$ has one hit with $S$, at position $`i=(t,Y_t)`$.
2. Given $S$, draw the compatible array independently of these observer choices. Draw a uniform independent slot, give the observer the true restriction and an independent uniform table $V$, and query $i$. This determines a legal triple with answer $`V_i`$ before drawing any public tape.
3. Fix a tape with mean success at least $2/3$, extending maps arbitrarily at unused arguments. At context $`a=(m,u,G,W)`$ define

```math
g_i(a)=\max\{0,\ 2\Pr_V[D(B(m,u,G,W,V),i)=V_i]-1\}.
```

These nonnegative scores belong to $`\mathcal D`$ and their mean at the true query is at least $1/3$. The bound for a fixed context is

```math
\sum_i g_i(a)^2\le 2\ln(2)\,q.
\qquad (4)
```

Indeed the best signed agreement on a table bit given the report is the mean absolute posterior bias. The square of that bias before averaging is four times the squared variation of the binary posterior from fair. Apply Jensen and the information inequalities above to the independent table bits and the report. This argument allows arbitrary observer encodings.

Use $`g_{i(S,G)}`$ as the test in (2) under the displayed conditional law of $G$. The scoring analyst knows the hit. The receiver needs only the context to produce the report. Averaging (2) over $S$, fix a single reference array attaining at least the average and choose its population maximizing message $`U=U(A)`$ for each supplier word. This message is chosen before any actual observer word or slot is disclosed. No supplier encoder is evaluated on an incompatible array. From now on the slot is averaged independently and the restriction is the reference array's restriction. Under the planted match, the expected score of the marked position must be at least

```math
1/3-2^{-N}-1/\sqrt{2N}\gt 1/4
\qquad (5)
```

for large $N$. It remains to disprove (5) for every such message map.

### An experiment with no matches

Under a comparison law draw $A$ as before, now choosing **every** $`Y_j`$ independently conditional on $A$ to be uniform outside $`A_j`$. Retain $`U=U(A)`$. No correctness requirement applies to this comparison. At a uniform independent block $t$, condition on $`(U,Y_{-t})`$. Write $`\pi`$ for the posterior law of $`A_t`$ and $`v=\mathrm{TV}(\pi,\mathrm{Unif}([b]))`$. The background $`(t,U,Y_{-t})`$ has the same law in the two experiments. The conditional law of $`Y_t`$ is $`\pi`$ in the planted experiment and

```math
n(x)=\frac{1-\pi(x)}{b-1}
```

in the comparison. Their variation distance is exactly $`b v/(b-1)`$ by subtraction. All the expectations in the next estimate are computed with the comparison law.

```math
\begin{aligned}
\mathbb E v^2
&\le\frac{\ln2}{2s}\sum_{j=1}^s I(A_j;U,Y_{-j})\\[0pt]
&\le\frac{\ln2}{2s}I(A;U,Y)\\[0pt]
&\le\frac{\ln2}{2s}\left(p+s\log_2\frac{b}{b-1}\right)\\[0pt]
&\le (1/16+1/1024)/2.
\end{aligned}
\qquad (6)
```

For the second line enlarge every observation to the same $`(U,Y)`$ and use independence of the supplier coordinates. For the third, $`H(Y\mid A)=s\log_2(b-1)`$, $`H(Y)\le s\log_2 b`$ and $`H(U)\le p`$. Finally $`\log_2(b/(b-1))\le2/4095\lt 1/1024`$. This charges the side information even if it interacts strongly with the message.

For a fixed background and possibility $`Y_t=x`$, let $g(x)$ be the score of position $`(t,x)`$ averaged over the slot with the resulting observer word. It is the **same function** in both experiments. In the comparison law $t$ is independent of the full word and message. By Jensen and (4),

```math
\mathbb E\sum_x n(x)g(x)^2\le 2\ln(2)q/s\le1/256.
\qquad (7)
```

Here the positions indexed by the $s$ possible blocks are distinct and use one observer context. The mean planted score is at most

```math
\begin{aligned}
\mathbb E\sum_x \pi(x)g(x)
&\le\mathbb E\sum_x n(x)g(x)+\frac{4096}{4095}\mathbb E v\\[0pt]
&\le \frac1{32}+\frac8{256}+\frac3{32}
 +\frac{11}{4}\frac{65}{2048}
=\frac{1995}{8192}\lt\frac14.
\end{aligned}
\qquad (8)
```

The first inequality uses $`0\le g\le1`$. The second uses $`x\le1/32+8x^2`$ and $`4096v/4095\le3/32+11v^2/4`$ by completing squares, then (6) and (7). This contradicts (5), including when both budgets are met with equality. The independent proof uses no recovery of a list of likely positions.

## Checks against the pinned proof

The pinned argument uses Boolean tests and lists. I checked the following points in addition to the independent proof.

* Pairwise fair orientations of $P$ pairs give a two-sided error probability at most $`2\exp(-P\epsilon^2/2)`$ per score by the exponential moment of independent signs. Even the larger grid count above fits. For a fixed reference array the sampled summands of each message are independent given that array. The pinned upper tail costs $`2^N\exp(-2k N^{-1/2})=o(1)`$. The first count runs over possible menus before fixing the coloring. The second runs over the messages after fixing the reference array.
* Listing signed biases at least $1/6$ costs at most $72q$ positions by (4) and gives hit probability at least $1/5$ from a mean signed bias of at least $1/3$. The reference comparison loses $`o(1)`$ and leaves one fixed array and a message depending only on the selection. A slot can be fixed for the mean hit rate. The list construction needs no actual query at the observer.
* In that argument the background $Z$ has size $`N/2`$ and is drawn uniformly outside a uniform selection. Given $Z$ alone the selection is uniform on the complement. For each fixed message label at most $4s$ positions can have posterior inclusion above $1/4$. Before conditioning on that label, the probability that $`t=s/16`$ specified selection slots are in those positions is at most $`(8s/N)^t`$. The union bound over slot subsets and messages costs at most $`2^p\binom{s}{t}(8s/N)^t\le(\exp(1)/16)^t`$. The target is still uniform in the selection given the selection, message and background. Thus heavy positions contribute at most $`1/16+o(1)`$.
* Conditional on the message, for a light hit $i$ the mass of selections avoiding $Z$ and containing $i$ is at most one third of the mass avoiding $`G=Z\cup\{i\}`$. This follows from the posterior odds since each admissible background has the same likelihood. Group by $G$. There are at most $72q$ listed choices and each determines $Z$. Summing the avoidance mass counts $`\binom{N-s}{N/2+1}`$ backgrounds with the added position, compared to the normalization $`s\binom{N-s}{N/2}`$. The light contribution is at most $`24q/s\le 3/64`$ without a further message factor. Hence $`7/64+o(1)`$ contradicts $`1/5-o(1)`$.

## Finite adverse examples

[The audit](audit.py) uses one scalar output row with three slots and three labels. The label of that row is zero. Its diagonal parity is an intentionally weak balanced color. Each single view leaves two possible rows with opposite colors. Two views at the same slot with labels one and two recover the row. The common residual decomposition passed $12288$ comparisons.

To test adaptive choice, write $a$ for the parity of the entries with input label two and $d$ for the diagonal parity. For label one a restricted view can evaluate $`a+d`$ over the binary field, and for label two it can evaluate $a$. A message guesses the chosen bit. With fair labels each fixed guess has mean $1/2$ in both color classes. Optimizing the guess on the population gives class means one and $1/2$. Optimizing on three independently sampled labels gives one and $3/4$. Thus an argument based only on individual message means would fail, and the sample-to-population cost can be positive.

Separately, for two blocks of three positions the audit checks all $512$ deterministic first-bit maps on nine supplier words. All $6048$ positive backgrounds give the stated miss law. The largest average variation between the planted and comparison observations is $4/9$. These are finite controls outside the asymptotic parameters.

## Verification and replay

[Color.lean](Color.lean) checks simultaneous signed-sum control from the family size bound. [Menus.lean](Menus.lean) checks transfer to one common reference array and one message per selection, assuming the single-row comparisons and the bound for fitting the sample. Use the $`2^N`$ rows in any fixed order, taking identity steps on unchanged rows. Index uniform compatible arrays for each selection by the same finite type, possible by balance. The label sampling can likewise use one common space of elementary draws for the block distribution. [Blocks.lean](Blocks.lean) checks (8) from the posterior normalization, score range and mean-square premises (6) and (7). Index the background by the uniform elementary draws that generate it.

I also replayed the pinned [view lemmas](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/View.lean) and [Python checks](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/replay.py). These reproduced the rank-one escape maximum, $98304$ slot comparisons, $46080$ legal tests and the $1/2$ gap for the parent's two-message example. I ran the pinned Lean source directly because its shell wrapper additionally reads three unpinned sources. All printed declarations use only standard axioms from `propext`, `Classical.choice` and `Quot.sound`. Counting the menus, the information bounds, the protocol reasoning and the mathematical instantiations of the finite lemmas are hand proofs. The coloring uses finite existence with no efficiency bound.

From the checkout root with the specified Mathlib build, run

```sh
set -eo pipefail
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
"$HOME/.elan/bin/lean" +"$toolchain" --version
parent=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant
pin=22a74dbec8575523faf3008000edecd18cd23a1a
git show "$pin:$parent/replay.py" | python3 -B -u -
git show "$pin:$parent/View.lean" | "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true --stdin
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-restriction
python3 -B "$here/audit.py"
for unit in Color Menus Blocks; do
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$here/$unit.lean"
done
```

## Source comparison and next decision

These comparisons concern priority. The verification above uses only the pinned claim sources and the arguments given here.

* [Lee and Shraibman, v2, Definition 1](https://arxiv.org/pdf/0712.4279v2#page=7) describe cylinder sets ignoring a coordinate. Here each sampled test omits one coordinate after the residual change. The maximum can use every coordinate, which is why the coloring counts whole menus.
* [Sundaresan, ITCS 2025, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=3) lower-bounds total communication in Chained Index. For two strings, equality of the two selected bits still constrains the first two inputs jointly at a fixed final index. Legality here factors at each such index.
* [Du, Mitzenmacher, Woodruff and Yang, Theorem 3.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) use a disjointness promise. Their [Theorem 5.7](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=15) assumes product inputs. Here the observer's restriction and the hit are correlated with the supplier. [Chen, Papadimitriou and Peng, v1, Lemma 3.4](https://arxiv.org/pdf/2204.10830v1#page=16) bound a different three-party experiment with an asymmetric message constraint and a distributional error floor of $9/200$. None of these comparisons supplies the required maximum over messages on the specified legal domain.

I searched the program, history and public semantic indexes for restricted maps, cylinder discrepancy, Chained Index and three-player communication, then checked primary papers and sampled citations. The academic graph reported S2AG CS v2 of 10 November 2026 with citing years from 2020, July 2026 Crossref links and arXiv 316 through 25 December. S2AG counts in the order (incoming, outgoing) were $`(7,0)`$ for Lee–Shraibman, $`(26,54)`$ for Chen et al. and $`(2,0)`$ for Du et al. under each preprint and conference or journal identifier checked, with $`(0,0)`$ for the separate Du journal record. Sundaresan had $`(4,32)`$ under the preprint and no resolved local ITCS DOI match. The graph and web checks are partial. Priority remains open.

**Decision.** The proposed uniform sublinear conversion fails with a fixed first budget of nine. The array alone has $`10N^3 4^N`$ bits before conditioning, and balance removes just $`2^N`$ bits of log cardinality per fixed selection. A separate question is whether a linear loss survives when each private input has polynomial length in the cover weight. The present result concerns only the charged messages at the specified access order.
