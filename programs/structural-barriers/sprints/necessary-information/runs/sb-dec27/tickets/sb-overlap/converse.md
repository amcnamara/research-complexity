# An extra cost for choosing which bit to learn first

[Prediction](prediction.md) · [Finite control](control.md) · [Parent bound](../sb-groups/converse.md)

## Claim

Let $`m=3n`$. For $n$ arbitrary triples of physical bits $`(a,b,c)`$, the late questions are individual coordinates of $`(a,a\oplus b,b\oplus c)`$ in any group. Each adaptive physical read is independently correct with probability $3/4$. Work and random coins are free. The reader receives only public randomness and a single report of length at most

```math
q=\lfloor m(R+\eta)\rfloor,\qquad R=1-H_2(1/3),\qquad 0\lt\eta\le 1/20
```

bits including control, where $`H_2`$ is binary entropy in bits. Require error at most $1/3$ on each input and question fixed before randomness. Let $`T_n(\eta)`$ minimize the maximum reads over all paths. For the limiting cost per physical bit $`t(\eta)=\lim_{n\to\infty}T_n(\eta)/m`$,

```math
\frac{14}{9}\ \lt\ \frac{128}{81}
\ \le\ \liminf_{\eta\downarrow0}\frac{t(\eta)}{\log_3(1/\eta)}
\ \le\ \limsup_{\eta\downarrow0}\frac{t(\eta)}{\log_3(1/\eta)}
\ \le\ \frac{46}{27}.
\qquad (1)
```

Existence at fixed slack and the upper bound are from the [parent construction](../sb-groups/construction.md). We prove the new lower bound. We charge evidence on a bit outside a maximum disjoint family when the observer has already committed to learning that bit. The family depends on the true reconstruction errors. The commitment precedes seeing those errors.

## The two orders of exposure

Take a uniform physical word $X$ and any feasible finite tree with maximum reads $T$. Let $W$ contain the algorithmic random tapes, including reader coins for all hypothetical questions. With bounded reads and finite domains one can draw a finite mixture of deterministic trees and reader tables. Observation noise stays separate. The actual report $B$ and $W$ determine all hypothetical answers and hence an inverse physical reconstruction $`\widehat X`$. Write $`E_i`$ for the three answer errors in group $i$, $`D_i=|E_i|`$ for their Hamming weight, and $Q$ for three independent Bernoulli errors with parameter $1/3$. Use nats below and put $`\gamma=(\eta+1/m)\ln2`$.

Compare the actual law $P$ to a reference law $`P^\circ`$. In the reference, draw $`(W,B)`$ from their actual marginal and generate $X$ by adding independent errors with law $Q$ in **answer** coordinates to the decoded word, then inverting the transform. Generate the same observation experiment given $X,W$, ignoring $B$ when running the tree. The simulated report need not equal the sampled $B$.

In either exposure below, generate enough observation randomness conditional on $X$ to determine the actual report from these variables and $W$. The density ratio on actual samples is $`2^{-m}/(P(B\mid W)\prod_i Q(E_i))`$. The observation kernels cancel and the actual report is deterministic given the experiment. Thus

```math
\begin{aligned}
D_{\mathrm{KL}}(P\Vert P^\circ)
&=H_P(B\mid W)-m\ln 2+\mathbb E_P\sum_i[-\ln Q(E_i)]\\[0pt]
&\le (q+1-m)\ln 2 + m H_2(1/3)\ln2
\le m\gamma .
\end{aligned}
\qquad (2)
```

Indeed, fewer than $`2^{q+1}`$ binary strings are available even allowing shorter reports, each additional error costs $`\ln 2`$ in cross entropy, and the pointwise promises imply $`\sum_i\mathbb E_P D_i\le m/3`$. We will use the chain rule in two different orders on experiments having this same bound. The two uses impose simultaneous constraints on the actual tree.

Let $I$ be a uniform independent group index and omit this index from local variables. By projecting to the error word, using subadditivity of entropy against the product reference and convexity,

```math
D_{\mathrm{KL}}(P_E\Vert Q)\le 3\gamma.
\qquad (3)
```

Write $`(u,v,w)`$ for the physical reconstruction errors in this group and put $`s=(u\oplus w,v)`$. Then

```math
E=(w\oplus s_1,\ w\oplus s_1\oplus s_2,\ w\oplus s_2),\qquad
27 Q(E)=f_w(s)=h_w+\Delta_w\mathbf 1_{\{s=00\}},
```

where $`(h_0,h_1)=(2,4)`$ and $`(\Delta_0,\Delta_1)=(6,-3)`$. The [four rows](control.md) determine the packing $`\mathcal F(s)`$. Always include the singleton $c$. At $`s=00`$ include both singletons $a,b$. At $10$ include only $a$ in addition to $c$, at $01$ only $b$, and at $11$ include the joint block $`\{a,b\}`$. Each selected flip changes loss. All three singletons are possible only at $00$. Thus these families are maximum and by (3) and Pinsker's inequality,

```math
K=\mathbb E_P|\mathcal F(s)|=2+P(s=00)=7/3+O(\sqrt{\gamma}).
\qquad (4)
```

## First exposure, the cost already counted

Here the observations consist just of the actual transcript $Z$ including $W$. Under $P$, conditional on $Z$, the physical bits are independent. Each path likelihood factors by physical position because the next action is fixed by the past. The report adds no information at this point. Let $`\ell_j`$ be the terminal absolute log odds at physical position $j$ of group $I$. It is $`\ln 3`$ times the absolute difference of the two reply counts.

Under $`P^\circ`$ conditional on $Z,B$, the physical posterior is reweighted from the actual one by $`\prod_i 2^{-D_i}`$ and normalized. Hence the conditional divergence in (2) after exposing $Z,B$ is a sum over groups. In a group it is $`\ln\mathbb E[2^{-D}\mid Z,I]+(\ln 2)\mathbb E[D\mid Z,I]`$ with actual conditional expectations. This dominates a constant times the conditional variance of $D$. Indeed for $`U=2^{-D/2}`$ the gap, suppressing conditioning, satisfies

```math
\ln\mathbb E U^2-2\mathbb E\ln U
\ge -\ln\frac{(\mathbb E U)^2}{\mathbb E U^2}
\ge \mathrm{Var}(U)
\ge 2^{-3}(\sqrt2-1)^2 \mathrm{Var}(D).
```

Use Jensen, $`-\ln x\ge1-x`$, $`U\le1`$ and the minimum spacing of consecutive values in the independent-copy variance formula. Thus $`\mathbb E_P\mathrm{Var}(D\mid Z,I)=O(\gamma)`$.

Put $`L_S=\sum_{j\in S}\ell_j`$. For each physical block $S$, flipping its bits sends error $e$ to $`e'`$ by a permutation. Given $Z,I$, the probability $`\pi(e')`$ is at least $`\pi(e)\exp(-L_S)`$ by the product posterior. For a change of loss, the squared loss difference is at least one. With $z$ the conditional mean loss,

```math
\pi(e)\exp(-L_S)\le
2\pi(e)(|e|-z)^2 + 2\pi(e')(|e'|-z)^2.
```

Sum first over the errors selecting $S$ and then over the seven nonempty blocks, as in the [parent inequalities (4) and (5)](../sb-groups/converse.md#what-a-change-of-several-bits-costs). For a fixed constant $C$,

```math
\mathbb E_P\sum_{S\in\mathcal F(s)} \exp(-L_S)\le C\gamma,\qquad
\mathbb E_P\sum_{S\in\mathcal F(s)} L_S
\ge K\ln\frac{K}{C\gamma}.
\qquad (5)
```

The second inequality is Jensen on the measure of total mass $K$ that counts each selected block once. To improve it we need a contribution on a coordinate outside these blocks.

## Second exposure, the first bit to reach a threshold

Fix an integer $`d\ge1`$. For every $a,b$ location, pre-generate the whole reply stream up to the first time its absolute vote gap reaches $d$, whether used or not. Call this the pilot. It is finite almost surely, since any block of $2d$ consecutive correct replies forces a hit if still running. Generate independent **noise signs** for all remaining possible reads. Expose to an analyst $W$, every physical $c$, all the pilot reply paths and those remaining noise signs, including the signs for the $c$ reads. The analyst can now run the tree up to the first pilot endpoint reached by the tree. At such a hit in a new group do the following.

1. Record the group and which of $a,b$ first hit the threshold there.
2. Reveal **both** true physical bits of this group to the analyst. Resume the tree, feeding it only replies that it actually requests. For the other bit its unused pilot replies still come first.
3. After the tree stops, append groups with neither hit in index order, recording $a$ first by convention and revealing the pair.

The extra information is solely a way of ordering the chain rule. Neither the tree nor the reader gets it. This produces exactly the original joint law on the input, tapes and actual path. In particular, actions can interleave groups arbitrarily. At each of the $n$ pair reveals, the next group and first-bit label are determined by the initial exposure and earlier reveals without using the separately sampled $B$.

At the reveal of group $I$, let $H$ be this information just before revealing the pair, including the selected group and label, excluding the separately supplied report. Let $`x=(a,b)`$ be the pair and $o$ the two pilot majorities. Under $P$, **without conditioning on the report**, the remaining pairs are conditionally independent with the pilot posteriors. This holds initially since the true bits were independent and each stopped path has likelihood ratio $`3^d`$ toward its majority. It persists by induction because the next index and label are predictable. Thus

```math
P(x\mid H)=r_o(x)=(1-\delta)^{2-|x\oplus o|}\delta^{|x\oplus o|},
\qquad \delta=\frac{1}{1+3^d}.
\qquad (6)
```

Formally one can pick a uniform reveal rank independent of all data and let $I$ be the group there. For each full sample the reveal schedule is a permutation, so this gives exactly a uniform group independent of the sample. Include the rank in $H$.

Under $`P^\circ`$, **also conditioning on the report**, the remaining pairs are again independent across groups. Their priors given $`W,B`$ factor across groups, all $c$ bits are exposed, and choices before the reveal depend only on the exposed data. Set $`J=(\widehat a\oplus w,\widehat b)`$, so $`s=x\oplus J`$. The pair conditional law is

```math
q_{H,B}(x)=\frac{r_o(x)f_w(x\oplus J)}{Z_{H,B}},
\qquad Z_{H,B}=\sum_y r_o(y)f_w(y\oplus J)\in[1,8].
\qquad (7)
```

Define $`\widetilde P`$ on $`(H,B,x)`$ by keeping the **actual** marginal of $`(H,B)`$ and using (7) for $x$. By first exposing $B$ and all initial data in (2), and then the $n$ pairs in their adaptive order, the conditional divergences of the reveals sum to at most $`m\gamma`$ in expectation. Dropping the nonnegative initial term and averaging over rank gives

```math
D_{\mathrm{KL}}(P_{H,B,x}\Vert\widetilde P)
=\mathbb E_P D_{\mathrm{KL}}(P_{x\mid H,B}\Vert q_{H,B})
\le 3\gamma .
\qquad (8)
```

This step avoids charging the global discrepancy once per group. Conditioning (6) directly on $B$ would be invalid.

## The two one-flip neighbors

Set $`e(H)=01`$ if $a$ is first and $10$ if $b$ is first. Let $`F=\{s=e(H)\}`$. On $F$ the other bit has a required singleton in (5) and the recorded first bit is outside the packing. Define $`k_w=\Delta_w/h_w`$, so $`k_0=3`$ and $`k_1=-3/4`$. The negative sign matters because the exceptional corner is *less* likely for one value of $w$.

Under (6) both neighbors of $o$ have probability $`p_1=\delta(1-\delta)`$. Let $`p_0=(1-\delta)^2`$. For either $`e\in\{01,10\}`$ the following identity holds pointwise given $`H,B`$ even if $e$ was chosen using $H$.

```math
\begin{aligned}
q_{H,B}(o\oplus e)-q_{H,B}(o\oplus 01)
&=\frac{p_1\Delta_w}{Z_{H,B}}
   \big(\mathbf 1_{\{o\oplus J=e\}}-\mathbf 1_{\{o\oplus J=01\}}\big)\\[0pt]
&=\frac{p_1}{p_0}k_w q_{H,B}(o)
   \big(\mathbf 1_{\{o\oplus J=e\}}-\mathbf 1_{\{o\oplus J=01\}}\big).
\end{aligned}
\qquad (9)
```

Indeed the flat parts cancel. When the indicators differ, $`o\oplus J`$ is nonzero, so the weight at $o$ is $`h_w`$.

For $`e=e(H)`$ or the fixed $01$ write $`A_e=\{x=o\oplus e\}`$. By (6), $`P(A_e)=p_1`$, and by (7), $`\widetilde P(A_e)\le8p_1`$. Thus (8) gives

```math
|\widetilde P(A_e)-p_1|\le(1+\sqrt 8)\sqrt{3\gamma p_1}.
\qquad (10)
```

To see this, project to the event and use $`(\sqrt p-\sqrt q)^2\le D_{\mathrm{KL}}(\mathrm{Ber}(p)\Vert\mathrm{Ber}(q))`$, which follows by applying $`-\ln u\ge 1-u`$ to square roots of $`q/p`$ and $`(1-q)/(1-p)`$ inside the divergence. Multiply by $`\sqrt p+\sqrt q`$. Keeping the factor $`\sqrt{p_1}`$ permits thresholds near the full scale.

Average (9) over the actual marginal of $`(H,B)`$ and multiply by $`p_0/p_1`$. By (10),

```math
\left|\mathbb E_{\widetilde P} k_w\mathbf 1_{\{x=o\}}
\big(\mathbf 1_F-\mathbf 1_{\{s=01\}}\big)\right|
=O(\sqrt{\gamma/p_1}).
```

Replacing $`\widetilde P`$ by $P$ costs $`O(\sqrt\gamma)`$ by (8) and boundedness. Removing the restriction $`x=o`$ costs $`O(\delta)`$ by (6). By (3), the signed mass at fixed $01$ differs by $`O(\sqrt\gamma)`$ from $`3(2/27)-(3/4)(4/27)=1/9`$. Since $`k_w\le3`$,

```math
P(F)\ge\frac1{27}-O\!\left(\delta+\sqrt{\gamma/p_1}\right).
\qquad (11)
```

No independence of the eventual reconstruction from the first-bit choice was used. The [finite coupling](control.md#a-coupling-that-tries-to-hide-the-wrong-choices) shows how much that independence could overcharge.

## Charging the extra reads

If neither bit hits, on $F$ the required singleton in the pair has log odds below $`d\ln 3`$. By (5),

```math
P(F,\ \text{neither hits})\le C\gamma 3^d.
\qquad (12)
```

A hit can be followed by adverse replies. Return to the original tree filtration with the true input and tapes fixed, revealing noise only as used. At any location $j$ of the pair, let $`V_j`$ be the running vote difference signed toward truth. A scheduled read adds one with probability $3/4$ and subtracts one otherwise. With $`G_j`$ the event of ever hitting absolute gap $d$ on the actual path, the chance of a first hit in the wrong direction is at most $`\delta`$. The event is contained in the corresponding error on the whole pilot, whose probability for either truth is $`\delta`$ by symmetry and (6).

From a correct hit, $`3^{d-V_j}`$ has conditional mean one at termination. It starts at one and each future read of this bit multiplies it by a factor of mean $`(3/4)/3+(1/4)3=1`$. Other actions leave it unchanged and the horizon is bounded. The terminal shortfall $`(d\ln 3-\ell_j)_+`$ is bounded by this variable on such paths since $`\ell_j\ge V_j\ln 3`$ and $`y_+\le\exp(y)`$. Hence

```math
\mathbb E_P[\mathbf 1_{G_j}(d\ln 3-\ell_j)_+]\le 1+\delta d\ln 3.
\qquad (13)
```

These bounds are unconditional on the future error. Apply them to both positions to cover any selected first hit. On $F$ with a hit, the first bit contributes log odds disjoint from every block in (5). Equations (5) and (11)–(13) give

```math
\mathbb E_P\sum_{j\in\{a,b,c\}}\ell_j
\ge K\ln\frac{K}{C\gamma}
+d\ln 3\left(\frac1{27}-O\!\left(\delta+\sqrt{\gamma/p_1}+\gamma 3^d\right)\right)-O(1).
\qquad (14)
```

Finally, with $`N_j`$ the number of reads there, summing the signed drift over the padded tree gives $`\mathbb E_P V_j=\mathbb E_P N_j/2`$ at termination. Given the original transcript and $I$, the mean terminal signed vote times $`\ln 3`$ is $`\ell_j-2\ell_j/(1+\exp(\ell_j))\ge\ell_j-2`$. Therefore

```math
\frac Tm\ge \frac13\mathbb E_P\sum_j N_j
\ge\frac{2}{3\ln 3}\left(\mathbb E_P\sum_j\ell_j-6\right).
\qquad (15)
```

Fix $`0\lt\alpha\lt1`$ and take $`d=\lfloor\alpha\log_3(1/\eta)\rfloor`$ for sufficiently small slack. First let $n$ tend to infinity at fixed slack, so $`\gamma\to\eta\ln 2`$. Then as slack tends to zero, $`\delta`$ and $`p_1`$ have order $`\eta^\alpha`$, and all three errors inside the parentheses of (14) vanish. By (4), (14) and (15) the lower limit of the normalized cost is at least $`(2/3)(7/3+\alpha/27)`$. Taking the supremum over such $`\alpha`$ gives $128/81$. This proves (1).

The proof uses expected reads only as a lower bound on the maximum. It preserves arbitrary scheduling, the shared report and the order of limits. It leaves open how much of the remaining interval between $128/81$ and $46/27$ is attainable.
