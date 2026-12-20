# One auxiliary prices fixed seed and interactive traffic for transitive reports

TIMING · `i20-timing-transitive` · 20 December 2026 · starting revision `b72185d80`

**The joint information in one auxiliary gives the missing seed constraint.** For every finite report channel with transitive input symmetry, the directional and total prices below are necessary for arbitrary finite interaction. At most three turns suffice. In particular the minimum total traffic with zero seed is Wyner common information between one input and the pair consisting of membership and the report.

## Model and theorem

Use [the coordinate model](i20-timing-interact.md#result-and-charges) at `14126a207`, with [the external seed charge](i20-timing-private.md#setting-and-claim) at `b72185d80`. Alice has an arbitrary word $`x^n`$ on a fixed finite alphabet. Bob knows any membership vector $`s^n`$ of weight $l$, with $`l/n\to\rho\in(0,1)`$. There is no side observation. A finite group acts transitively on inputs and permutes outputs with $`B_{gx}(gz)=B_x(z)`$. Bob must simulate the product of channel $B$ at requested sites and output a fixed dummy elsewhere. Extend the group to fix the dummy. Require joint TV at most fixed $`\varepsilon\in(0,1)`$ for every word pair after averaging the coins.

Independent private tapes are free. Charge caps $`s,f,r`$ per input site on the length of an independent shared seed and on all forward and reverse bits respectively, with sublinear overhead. Use public binary protocol trees, with every header, random prefix and choice communicating private data charged to the corresponding direction on every path. Optionally cap the forward and reverse receiver information rates at $`j_f,j_r`$ as well. Each measures information about the sender input in the transcript, conditioned on receiver tape and shared seed, maximizing over fixed receiver inputs and sender priors. Use base-two logs and $`\beta=1-\varepsilon`$.

Let $X$ be uniform, $S$ independent Bernoulli of mean $\rho$, and $Z$ the target report, including the dummy at $`S=0`$. Write $`Y=(X,S,Z)`$. Use a finite auxiliary $U$ with this marginal and

```math
X\perp(S,Z)\mid U.
```

The sharp region is given by the following simultaneous inequalities for some such $U$.

```math
\begin{aligned}
\min(f,j_f/\beta)&\ge F=I(X;U),\\[0pt]
\min(r,j_r/\beta)&\ge R=I(S;U),\\[0pt]
s+f+r&\ge J=I(Y;U)=F+R+C,\qquad C=I(Z;U\mid X,S).
\end{aligned}
\qquad (1)
```

Omit unused receiver bounds. The identity uses independence both before and after conditioning on $U$. At most $`|\mathcal X||\mathcal S||\mathcal Z|+3`$ atoms suffice. The cost $C$ may be supplied by external seed, unused capacity in either wire direction or a combination. Each replacement bit is sent and charged.

Minimizing $`f+r`$ at zero seed with no information caps, one can distribute $C$ arbitrarily across the two directions. This gives $`\min_U I(Y;U)`$ under the displayed conditional independence, the [Wyner common information formula recalled by Kumar, Li and El Gamal, v1, p. 1](https://arxiv.org/pdf/1402.0062v1#page=1). The same minimum applies to $`s+f+r`$. For erasures the enlarged flag in [the private erasure result](i20-timing-private.md) solves this optimization explicitly.

## Converse retaining the full report entropy

Take the independent uniform word and uniform fixed-weight request. Normalize overlap of the actual and ideal input, request and report laws and lift by the actual conditional record. Denote the result by $Q$, with retained mass $`\alpha\ge\beta`$, and let $`b=\log_2(1/\alpha)`$. Write $\Pi$ for seed and transcript. At an independent uniform position $I$ take the sampled letters $`X,S,Z`$ and

```math
U=(I,\Pi,X_{\lt I}).
```

In this section information quantities before passing to the limit are under $Q$. The [rectangle and directional estimates (2)–(6)](i20-timing-interact.md#the-transcript-before-and-after-conditioning) give

```math
\begin{aligned}
n I(X;S,Z\mid U)&\le b,\\[0pt]
\log_2|\mathcal X|-H(X\mid U)&\le\min(f,j_f/\alpha)+o(1),\\[0pt]
H(S)-H(S\mid U)&\le\min(r,j_r/\alpha)+o(1).
\end{aligned}
\qquad (2)
```

Conditional on the original seed and transcript the two parties' input and tape pairs are independent. Divergence at most $b$ from that law bounds the total conditional dependence after tilting. Expansion in input order gives the first line even at growing depth. Given receiver data the other input's uniform entropy is reduced by at most $b$ before charging incoming bits. The acceptance flag costs at most one bit in either original information chain. The request estimate uses $`n H(S\mid U)\ge H(S^n\mid X^n,\Pi)`$ and a binomial weight penalty of at most $`\log_2(n+1)`$.

For the extra constraint use the **same** auxiliary. If $`P_n`$ is the ideal one-site law at density $`l/n`$, then $`D(Q_{Y^n}\Vert P_n^{\otimes n})\le b+\log_2(n+1)`$ by domination and the binomial mode bound. Expanding this divergence as $`nD(Q_Y\Vert P_n)+nH(Y)-H(Y^n)`$ shows that the sampled marginal converges to the target and that the second term is sublinear. Also

```math
n H(Y\mid U)=\sum_i H(Y_i\mid\Pi,X_{\lt i})
\ge H(Y^n\mid\Pi).
```

Thus $`n I(Y;U)\le I(Y^n;\Pi)+o(n)\le n(s+f+r)+o(n)`$, using the seed length and number of leaves at that seed. This is a path-length bound under the tilted law and has no success multiplier.

Replace each conditional law given $U$ by the product of its input and membership-report posteriors. TV changes by $`O(\sqrt{b/n})`$ by (2), so the finite-letter marginal and all relevant conditional entropies change by vanishing amounts. Conditional entropy continuity here is independent of the number of conditioning values, by splitting off the common mass. Preserve the marginal and the three conditional entropies of $X,S,Y$ by finite convex combination reduction. One redundant marginal coordinate can be omitted, giving the stated size. A convergent subsequence gives (1).

## Making the auxiliary implementable

Start from any witness $U$. Draw a uniform independent group element $G$ and replace the letters by $`(GX,S,GZ)`$, retaining $`D=U`$ and $G$ as a pair of auxiliary variables. Rename the transformed letters $`X,S,Z`$. The target is invariant and given $`D,G`$ the transformation preserves all entropies by bijectivity. Thus the pair has exactly the three prices $`F,R,J`$. In addition,

```math
X\perp(D,S),\qquad G\perp S\mid D,\qquad X\perp(S,Z)\mid D,G .
```

Indeed at fixed $`D,S`$ the input is made uniform by the independent transitive action. It follows also that $`G\perp S\mid D,X`$. This gives the order needed for Bob to describe $D$ from $S$, Alice to describe $G$ from $`X,D`$, and Bob to sample a report from $`S,D,G`$.

[Yassaee, Gohari and Aref, v2, Theorem 1, inequalities (3)](https://arxiv.org/pdf/1203.3217v2#page=3) give the iid rates at fixed turns under vanishing TV. For Bob first with auxiliaries $`D,G`$ and one nonconstant output, the directional costs are $`I(S;D)=R`$ and $`I(X;G\mid D)=F`$. Their seed-plus-first-message constraint uses $`I(D;Y)`$. Providing a seed of rate $C$ in advance suffices because

```math
I(D;Y)=J-I(G;Y\mid D)\le J-I(G;X\mid D)=R+C.
\qquad (3)
```

The initial send below supplies any part of this seed taken from forward capacity. We next prove exponentially small iid error directly to allow conditioning on the exact request count. No free sequence of group actions will be needed.

## Coding with a finite shared index

Fix a positive slack $\delta$. Temporarily provide a shared uniform index of rate $`C+\delta`$. Use reverse and forward indices of rates $`R+\delta`$ and $`F+\delta`$, rounding lengths up in bits. Generate a public fixed table by the following random experiment.

1. For each shared index $k$ and reverse index $i$ draw a word $`D^n(k,i)`$ independently with iid law $`P_D`$.
2. For each table entry and forward index $j$ draw $`G^n(k,i,j)`$ independently conditional on its outer word, with product law $`P_{G\mid D}`$.

In an ideal experiment choose $`k,i,j`$ independently uniformly. From the corresponding words generate the letters by the memoryless law

```math
P_{S\mid D}\ P_{X\mid D,G}\ P_{Z\mid S,D,G}.
\qquad (4)
```

In the actual protocol the shared index and iid inputs are given independently. Bob samples $i$ with probability proportional to the first factor of (4) on the request word. Alice samples $j$ with probability proportional to the second factor on her word at the chosen entry. Bob samples the last factor. Use arbitrary fixed responses at null denominators. These are the ideal posteriors in the order $`k,S^n,i,X^n,j,Z^n`$. Hence for each table the TV between full actual and ideal experiments is at most

- the average over $k$ of the ideal request marginal TV from iid membership, conditional on $k$,
- plus the average over uniform $`k,i`$ of the ideal input marginal TV from uniform iid input, conditional on $`k,i`$.

This follows by replacing those two chain factors starting from the last one, leaving upstream weights ideal. The final comparison is between the ideal $`Y^n`$ marginal of that table and the desired iid law.

### Three covering estimates

Here are the needed finite-alphabet estimates. For ordinary independent codewords with input letter $V$ and output $W$, use a mixture of the conditional output laws over the codewords. Truncate its likelihood ratio against the iid output law at the level of individual terms, keeping only draws with ratio at most $`2^{n(I(V;W)+\delta/2)}`$. Expected discarded mass is exponentially small by the upper tail of a sum of iid information densities bounded on their support. At each output word of positive reference mass a truncated term has mean at most one and second moment at most the threshold. Thus the variance of the average is bounded by the threshold divided by code size. Cauchy–Schwarz, averaged over reference outputs, gives exponentially small expected TV for rate at least $`I(V;W)+\delta`$. This accounts also for the mean lost in truncation.

Apply this first to each shared index's $D$ words and $`S^n`$, since $`I(D;S)=R`$. Apply it also to the inner table at a fixed outer word for $`X^n`$, with reference the product of $`P_{X\mid D}`$, which is uniform. The second moment bound holds conditional on the outer word. For the discarded mass average over the iid outer word to get the iid conditional information density of mean $`I(G;X\mid D)=F`$. Both chain errors have exponentially small expectation.

For the final $`Y^n`$ marginal let $M$ count the outer words over all $`k,i`$ and $N$ count inner words at each. At a fixed target word $`y^n`$ use the individual ratio $`P_{Y^n\mid D^n,G^n}/P_{Y^n}`$, keeping a term only if that ratio and the outer ratio $`P_{Y^n\mid D^n}/P_{Y^n}`$ are at most

```math
L=2^{n(J+\delta/2)},\qquad K=2^{n(I(D;Y)+\delta/2)}
```

respectively. The discarded expectation integrated against the reference is exponentially small by the two iid tails. A diagonal second moment is at most $L$. The cross moment for distinct inner words in one outer entry is at most $K$, because they are conditionally independent given the outer word, and their common conditional mean lies between zero and the truncated outer ratio with unconditional mean at most one. Independent outer entries therefore give

```math
\mathop{\mathrm{Var}}(\text{truncated average})\le
\frac{L}{MN}+\frac K M .
\qquad (5)
```

Both terms decay exponentially by $`J=F+R+C`$ and (3). The same TV argument applies. Summing the three estimates selects one deterministic table with exponentially small iid joint error. Its fixed description is part of the protocol. Only the index $k$ is shared at run time.

### From iid to worst word pairs

The probability of weight $l$ under iid membership of mean $\rho$ is at least

```math
(n+1)^{-1}2^{-nD_{\rm bin}(l/n\Vert\rho)}=2^{-o(n)} .
```

The actual and ideal input laws in the final simulation comparison are identical. Thus even after conditioning on that weight the average of the pairwise report errors tends to zero. This works without an assumed speed for $`l/n\to\rho`$.

Randomly permute coordinates together and independently apply uniform group elements to input letters. Invert the transformations on the reported letters and restore coordinate order. At every fixed pair the expected conditional TV over the transformations is the preceding average, since the transformed input is uniform independently of the transformed request. To pay for this step, sample a table of between $`n^3`$ and $`2n^3`$ transformations, using a power of two. For a fixed pair Hoeffding bounds the probability its table average exceeds the mean by $`n^{-1/2}`$ by $`e^{-2n^2}`$. A union bound over at most $`(2|\mathcal X|)^n`$ pairs gives a table good simultaneously for all pairs. A uniform index costs $`O(\log n)`$ bits. TV of the averaged output is bounded by the average TV, giving the required worst-pair guarantee.

### Actual charges

Use [the paid split](i20-timing-private.md#replacing-the-missing-shared-bits) of $C$ among the external seed and the two surpluses $`f-F,r-R`$. Alice sends independent fair bits for the forward contribution and the transformation index. Bob supplies the rest as a fresh independent prefix of his reverse message, before the reverse table index in that word. He can use the entire index $k$ to choose his table entry. Alice returns the forward index. All headers and every extra random bit are charged. Pay the slack in communication, then decrease $\delta$ by diagonalization. No external seed is needed at $`s=0`$. Private sampling from the finite posteriors can use finite-precision coins with vanishing additional TV.

For simultaneous receiver bounds include a charged independent activation bit from Alice, active with probability approaching $\beta$ from above and chosen to keep TV within tolerance. Pad inactive paths with fixed messages. The fresh prefixes carry no sender information given receiver data and preceding transcript. Only the active reverse and forward table indices need the full information allowances of $`R+o(1)`$ and $`F+o(1)`$ on active runs. Thus (1) suffices in all directions.

## Noisy binary tests

For a binary symmetric channel of crossover $`0\lt e\lt1/2`$, at zero reverse rate the smallest forward rate is $`1-H(e)`$. Indeed $`U\perp S`$, so $`I(X;U\mid S=1)=I(X;U)`$, and data processing gives the bound. At equality, $`X\perp U\mid S=1,Z`$. Given membership one, the two output symbols have distinct input posteriors, so by $`X\perp Z\mid S=1,U`$ each supported auxiliary value determines the requested output. Hence $`C=\rho H(e)`$ is necessary at minimum forward traffic and zero reverse rate. Taking $U$ to be a potential noisy output on every site attains these values. This control would fail if a decoder's local randomness were allowed to hide this entire seed cost at equal traffic.

A second test takes two equiprobable outer labels of membership probabilities $`1/4,3/4`$ respectively. At a label take a uniform bit $G$ and pass it through independent flips for $X$ and for the requested output, both with the label's flip probability, respectively $`1/8,1/4`$. This realizes crossover $`43/128`$ at density half. Numerically $`F=0.322579`$, $`R=0.188722`$ and $`C=0.088264`$. The outer joint price $`I(D;Y)=0.196513`$ strictly exceeds $R$, so the extra outer allowance in (3) matters even though the first message carries membership information at rate $R$.

The [Python controls](i20-timing-transitive.py) check this marginal exactly, the prices numerically, and the two likelihood replacements by rational TV on all 64 one-letter tables consisting of two outer entries with two inner entries each. The [Lean checks](i20-timing-transitive.lean) verify the second moment and variance arithmetic of (5), joint entropy splitting, and (3) given its information premises. All four declarations report propext, Classical.choice and Quot.sound at trust zero.

```sh
p="$PWD/metrics/information-dec20/i20-timing-transitive"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

Entropy, coding and limit arguments are hand proofs. Priority and independent verification remain open. The result needs the input symmetry for the construction, and leaves restrictions to exactly two messages unspecified.
