# Checking posterior clipping by sequentially restoring the two margins

**CHECK · i20-check-payoff · 20 December 2026.** The [payoff gap](i20-value-payoff.md) at `d09fe76ca` holds against **all** correlated priors. I give an alternative coupling with a quadratic local divergence bound and verify the [both-informed price](i20-value-conversion.md) at `f573e657e` directly for this example. Before reading the proof I recorded potential failures from rare correlated states, asymmetric divergence on zero cells, restoration of the observation and observation timing. Prior reviews concerned VALUE list experiments and COINS fixed-error tilts.

## Model and conclusion

Input words $X$ and reports $Z$ use three letters. Given any input of length $n$, the target $B$ independently chooses each report letter uniformly among the two other letters. Call such a report valid. Observation $Y$ independently reveals each letter with probability one half, and otherwise supplies a tagged noisy copy through $N$ with diagonal $`4/9`$ and off-diagonal $`5/18`$. Write $A$ for this observation channel. For a preselected singleton event on a site, answer yes only on a reveal showing a different letter from that singleton. Complements and constants cover all events, and integrating superlevel sets covers unit-interval functions. Substituting such tests on word sections one coordinate at a time preserves every input expectation by independence.

For a prior $`\pi`$ on whole words put $`P=\pi A`$ for the joint input-observation law. For any $`0\le f(x,z)\le1`$ let $`v(y)=\max_z\mathbb E_P[f(X,z)\mid y]`$. The clipped deficit is the maximum over these priors and functions of

```math
\mathbb E_{\pi B} f(X,Z)-\mathbb E_{P_Y}\min(1,Lv(Y)).
```

It lower bounds maximum report TV with $L$ messages. Given the observation and independent shared coins, drop each encoder message probability from the nonnegative payoff sum. Every decoder distribution then earns at most $`v(y)`$ since the posterior is unchanged by the seed. Also the payoff is at most one. This proves the bound after averaging, even when Alice sees $Y$ along with $X$. Bob sees $Y$ and the message. They must generate one reusable report. The target is tested after averaging observations and all coins.

Use bits and put

```math
d=\tfrac12(H(4/9,5/18,5/18)-1),\qquad \eta=2^{-32}.
```

At $`L\ge2^{n(d-\eta)}`$ the deficit is at most $`2^{1-n2^{-64}}`$. Yet any rate below $d$ has optimal maximum TV tending to one, even with unlimited independent shared coins. Every rate above $d$ permits vanishing TV.

## Direct operational comparison

Let $D$ have diagonal $`1/9`$ and off-diagonal $`4/9`$. The reference $`\Lambda`$ draws $X$ from the prior, then $Z$ from the target. Draw independent fair tags, reveal the input on reveal sites, and generate the noisy letters from $Z$ through $D$ independently. Composing the target row with $D$ gives $N$. The proposal $`K_D`$ draws a uniform different letter on reveals and applies $D$ to the noisy observation on other sites. Symmetry cancels $D$ in the conditional likelihood, giving

```math
\Lambda(x,y,z)=P(x,y)K_D(z\mid y)\mathbf 1_{\rm valid}(x,z)2^{J(x,y)},\qquad J(x,y)=\sum_{i\ {\rm noisy}}(-1-\log N_{x_i}(y_i)).
```

Here the noisy value excludes the tag. At every input, including inputs outside a chosen prior, $J$ is a sum of independent scores in the unit interval with mean $d$ per site. On any compatible observation the proposal validity probability is exactly $`2^{-J}`$. Alice sees both words, so she can send the index of the first valid report in a shared independent list generated given $y$. On success this produces the reference conditional law. Use the first report on failure. For $`2^{n(d+2a)}`$ proposals rounded up, failure is at most $`\exp(-2^{na})`$ on $`J\le n(d+a)`$, with the exceptional probability tending uniformly to zero for fixed $`a\gt0`$. Rounding the finite list law can give any desired additional error if the seed must consist of fair bits.

Conversely take uniform independent inputs for this operational lower bound alone. Given $y$ with $k$ noisy sites the posterior mass of $x$ on compatible inputs is $`2^{-k-J(x,y)}`$ by double stochasticity of $N$. Each report is valid on at most $`2^k`$ such inputs. Condition on $y$ and shared coins. For each message average over its decoder distribution and drop the encoder probability. Thus for $M$ messages

```math
\Pr(\text{valid})\le\Pr(J\lt n(d-a))+M2^{-n(d-a)}.
```

Both terms vanish below rate $`d-a`$. Invalidity lower bounds worst-row TV after averaging the input. This converse can test joint typicality of the input and observation inside the proof. The clipped test has only the report and input in its payoff.

## A large deficit forces two directional divergence bounds

Suppose a deficit exceeds $`\delta=2^{1-n2^{-64}}\lt1`$. Otherwise the asserted upper bound either holds or is trivial. Write $`R=(\log L)/n`$, $`t=\log(2/\delta)/n=2^{-64}`$. Form

```math
G=\{f(X,Z)\ge\delta/2\}\cap\{Lv(Y)\lt1\},\qquad Q=\Lambda(\cdot\mid G).
```

The expectation on the second event alone exceeds $`\delta`$, because the complementary charge covers its entire payoff. Hence $`\Lambda(G)\ge\delta/2`$ and $`D_{\rm KL}(Q\Vert\Lambda)\le nt`$. Under any reference $PK$ formed with an observation-only decoder, for every supported $`y,z`$ the posterior of $X$ is the original one. Markov bounds its mass on the allowed states by $`2v(y)/\delta\le2^{-n(R-t)}`$ for observations in the second event. Any law $F$ on $G$ absolutely continuous with respect to this reference therefore satisfies

```math
D_{\rm KL}(F\Vert PK)\ge D_{\rm KL}(F_{YZ}\Vert P_YK)+n(R-t). \qquad (I)
```

This is the chain rule and conditioning the reference posterior on the allowed set. Empty sets cannot carry positive mass under $F$. This proves parent (4) where needed.

The likelihood above gives parent (5). Under a tilt with divergence at most $`nh`$ from a law of independent bounded unit-interval scores, their expected average increases by at most $`\sqrt h`$. Project to the score vector, bound the sum of marginal divergences by the joint divergence, then use Pinsker and Cauchy–Schwarz. Here the reference score law is the same product for every state word, so it remains product under an arbitrary prior. Applying (I) to $Q$ yields parent (6),

```math
D_{\rm KL}(Q_{YZ}\Vert P_Y K_D)\le ne,\qquad e=d-R+2t+\sqrt t .
```

Negative $e$ is impossible. Let $C$ be the tagged positions and the revealed letters, and $V,W$ the report and observation restricted to noisy sites, in order. At fixed $C$ their common length $k$ may be zero. By projection and the chain rule,

```math
\begin{aligned}
\mathbb E_Q D_{\rm KL}(Q_{W\mid C,V}\Vert D^{\otimes k}_{V})&\le nt,\\[0pt]
\mathbb E_Q D_{\rm KL}(Q_{V\mid C,W}\Vert D^{\otimes k}_{W})&\le ne .
\end{aligned} \qquad (II)
```

The first uses $`\Lambda`$, the second uses $`P_Y K_D`$. Neither comparison reverses the order of arguments of divergence.

## Independent replacement of (7)–(9)

Let $`D'`$ have diagonal $`1/18`$ and off-diagonal $`17/36`$. Write $`\Lambda'`$ for the reference with the noisy observation generated by this matrix. We construct $F$ retaining both $`Q_{X,C,Z}`$ and $`Q_{C,W}`$ and prove

```math
D_{\rm KL}(F\Vert\Lambda')\le nb,\qquad b=t+11664(e+t). \qquad (III)
```

**Localize the two bounds.** At each noisy position condition on $C$ and the joint past of $V,W$ under $Q$. Call the resulting current-letter joint law $H$, with margins $p,q$ in that order. Put

```math
r=\mathrm{TV}(H,qD),\qquad s=\mathrm{TV}(H,pD),
```

where the two references on the ordered pair have entries $`q(w)D_w(v)`$ and $`p(v)D_v(w)`$. The expected sum of $`r^2+s^2`$ is at most $`n(t+e)`$. Indeed, expand each divergence in (II) sequentially. In the first expansion condition on all of $V$ and past $W$, then forget future $V$ by convexity since the comparison row uses only the current letter. The second expansion forgets future $W$. Apply Pinsker to the resulting joint-letter comparisons.

Let $`a_1,a_2`$ be TV distances of $p,q$ to the uniform distribution. Multiplication by $D$ scales deviations from uniform by $`-1/3`$. Projection and the triangle inequality give

```math
a_1\le r+a_2/3,\qquad a_2\le s+a_1/3,\qquad a_1^2+a_2^2\le(9/2)(r^2+s^2).
```

Now retain just the separate transition probabilities $`\alpha=Q(V_i\mid C,V_{\lt i})`$ and $`\beta=Q(W_i\mid C,W_{\lt i})`$. Jensen preserves the summed squared-distance bound on averaging to these shorter histories. Because the two losses are additive, the bound holds under **every** coupling with the same separate word margins given $C$.

**Recouple the two words.** Start from $`Q_C`$. At each pair of pasts draw the next $V$ from $`\alpha`$, then a provisional noisy letter from $`D'`$ at this letter. Its law given the pasts is $`m=\alpha D'`$. Couple it maximally to $`\beta`$, using only the pasts and the provisional letter for this adjustment. This preserves both separate transition laws at every joint past, so induction proves the required word margins. Only positive separate prefixes are visited. The edit probability $`u=\mathrm{TV}(m,\beta)`$ has expected sum of squares at most $`9n(e+t)`$ by uniform invariance of $`D'`$, TV contraction, and the squared-distance bound above.

Given the current report letter $v$ and both pasts, write $`c_v`$ for the edit probability and $`K_v`$ for the corrected letter law. The unconditional edit probability at these pasts is $u$. Each provisional letter has probability at least $`1/18`$ in $m$, hence its conditional edit probability is at most $`18u`$, so $`c_v\le18u`$. We have

```math
D_{\rm KL}(K_v\Vert D'_v)\le 2\sum_w\frac{(K_v(w)-D'_v(w))^2}{D'_v(w)}\le72 c_v^2\le1296u c_v .
```

Use $`\ln x\le x-1`$, $`1/\ln2\le2`$ and the fact that each of the positive and negative parts has mass at most $`c_v`$. Averaging over $v$ costs at most $`1296u^2`$. The sequential comparison is against drawing $V$ from its separate law given $C$ and then $W$ through independent $`D'`$ rows. In interleaved order this comparison has exactly the same $`\alpha`$ transitions even given past noisy letters. The chain rule thus gives cost at most $`11664n(e+t)`$.

Finally draw the remaining state and report data using $`Q_{X,Z\mid C,V}`$. The divergence to the reference with $`Q_{X,C,Z}`$ and independent $`D'`$ rows is unchanged. Switching its first marginal to the original one adds at most $`nt`$ by projection, proving (III). This construction is supported on $G$ because its two defining restrictions use separate retained margins. It can change the joint input-observation distribution. Inequality (I) only requires support and absolute continuity. All noisy probabilities are positive and the reveals are preserved.

**Contradiction.** Under $`\Lambda'`$ and the proposal $`K_{D'}`$, symmetry again gives exactly the previous likelihood identity with the original $P$ and $J$. The noisy match probability under $`\Lambda'`$ is $`17/36`$, so the mean per site decreases to $`d-\gamma`$, where $`\gamma=\log(8/5)/72\gt1/144`$. This score law is still product for arbitrary priors. From (I), (III) and the score estimate,

```math
R-t\le b+d-\gamma+\sqrt b,\qquad \gamma\le\eta+t+b+\sqrt b.
```

But $`e\le2^{-30}`$ gives $`b\lt(1/256)^2`$ and the right side is strictly below $`1/144`$. This proves the claimed gap.

## Audit of the Hamming argument and finite checks

The parent's separate restoration works too. Its product transport bound follows from coupling one letter at a time to fixed independent reference rows, then applying Pinsker and Cauchy–Schwarz to conditional divergences. Compare [Marton's finite Hamming inequality, survey page 4](https://isl.stanford.edu/groups/elgamal/abbas_publications/M003.pdf#page=4). At each $C$ the two directions in (II) give the two distances to uniform through contraction by one third, after averaging by Jensen. Thus the mean edit fraction in (7) is at most $`3(\sqrt t+\sqrt e)/2`$ by the triangle inequality through uniform. The changed word is coupled to the selected observation law separately at each $C$. Given the edited word and state-report data, indicators padded at reveals and one bit per changed site recover the provisional word. Conditional entropy can fall by at most $`n(h_2(u)+u)`$ for mean edit fraction $u$. Cross entropy rises by at most $`4nu`$ since the largest likelihood ratio for an edit is $`17/2`$. This validates (8), and the score changes by at most one per edit, giving (9). The stated bounds $`u\le2^{-14}`$ and $`h_2(u)\le16\cdot2^{-14}`$ suffice.

[Python](i20-check-payoff.py) checks the local correction and chi-square estimate on 784 simplex pairs. The three-site control uses ten of 27 inputs, including one of weight one among weights of order a trillion. With the validity payoff and $`L=5/4`$ it has 17 impossible observations, 143 clipped and 56 retained. Eight groups have partial observation support. The restored law preserves both margins exactly across 2,904 positive cells. This tests the operation without assuming a large violation exists. [Lean](i20-check-payoff.lean) checks the local squared loss, edit cost algebra and final contradiction using `propext`, `Classical.choice` and `Quot.sound`. The chain rules, couplings and rate proof are handwritten. Both cited parent Python and Lean checks replayed. This review leaves the optimized clipping threshold open and makes no priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-payoff.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-payoff.lean)
```
