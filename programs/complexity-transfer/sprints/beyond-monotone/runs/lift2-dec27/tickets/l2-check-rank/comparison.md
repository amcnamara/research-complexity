# Checking the fair-bit case of the comparison

I used [Sheshadri v2, Theorem 8(2)](https://arxiv.org/pdf/2608.07611v2#page=12) in the [gate argument](compression.md). I then checked the case needed here directly. This is a specialization of his polynomial proof, including its two cancellations. The following way to check both norm estimates uses a single operator and its transpose. I used the PDF with SHA-256 `62cea946dbb731e32a72452f09ceb608855982ab0581ddb22f4a631ddbb7c8f8`. I make no claim about the other marginals or the rest of the paper.

Let $`G,F`$ be monotone DNFs of width at most $`b\ge1`$, and $`E=\{G=1,F=0\}`$. Let $\nu$ have fair $`202b`$-wise independent indicators, and $\pi$ be product measure of density $`1/128`$, on the same finite set of coordinates. Put $`D=100b`$, $`m=101b`$, $`d=99b`$.

## One norm estimate

Suppose $`\phi_S`$ for $`|S|\le m`$ are orthonormal random variables on a probability space. A set $`U=U(x)`$ of size at most $b$ may depend on the sample. For each $S$ let $`h_S(J)=\sum_{T\subseteq J} a_{S,T}`$ on subsets of $S$ of size at most $b$, where $`|a_{S,T}|\le M`$. Define

```math
 (Hv)(x)=\sum_{|S|\le m}v_S\phi_S(x)h_S(S\cap U(x)).
```

Then $`\|Hv\|_2^2\le 2^{m+b}M^2\sum_S v_S^2`$. Indeed, sum first over $`T\subseteq U(x)`$. Cauchy–Schwarz costs at most $`2^b`$. Enlarge the sum of squares to all $T$ of size at most $b$. Each inner sum $`\sum_{S\supseteq T} v_S a_{S,T}\phi_S`$ now has fixed coefficients. Take expectations by orthonormality and count at most $`2^m`$ possible $T$ per $S$. By duality the same squared norm bound holds from the probability space to coefficient space for $`(H^*f)_S=\mathbb E[f\phi_S h_S(S\cap U)]`$.

## From the dependent law to a polynomial

For $`x\sim\nu`$, take $`\xi_i=2x_i-1`$. The products $`\xi_S=\prod_{i\in S}\xi_i`$ up to degree $m$ are orthonormal since $`2m=202b`$. Set $`f=1_E`$, $`\delta=\mathbb E_\nu f`$. On $E$ choose one satisfied term $`C=C(x)`$ of $G$, and elsewhere set it to the empty set. Take $`U=C`$, $`\phi_S=\xi_S`$ and

```math
 h_S(J)=127^{|J|}\mathbf 1_{\{|S|-|J|\le D\}} .
```

Inverting the subset sum by inclusion and exclusion gives $`|a_{S,T}|\le\sum_{J\subseteq T}127^{|J|}=128^{|T|}`$. Thus $`v=H^*f`$ has $`\sum_S v_S^2\le 2^{116b}\delta`$. Its empty coefficient is $\delta$.

For $`y\sim\pi`$, put $`z_i=1`$ at included coordinates and $`z_i=-1/127`$ otherwise. These independent variables have mean zero and variance $`1/127`$. The product $`z_S`$ uses the coordinates of $S$. Write $`P=\sum_S v_S z_S`$. Orthogonality gives $`\mathbb E_\pi P=\delta`$ and $`\mathbb E_\pi P^2\le 2^{116b}\delta`$.

## Where the polynomial contributes

Fix $`x\in E`$ in the defining average.

* If $`G(y)=0`$, pick $`i\in C(x)`$ absent from $y$. Toggling $i$ in $S$ preserves the cutoff $`|S\setminus C|\le D`$. Within the cutoff the degree bound $m$ is automatic, and the factor for adding $i$ is $`127\xi_i z_i=-1`$. Thus $`P(y)=0`$.
* If $`F(y)=1`$, choose a term $`W=W(y)`$ of $F$ present in $y$. Some $`i\in W`$ is absent from $x$, hence outside $C$. For $`|S\setminus W|\le d`$, the degree is at most $`d+b=D`$ so the cutoff always passes. Toggling $i$ preserves this range and contributes the factor $`\xi_i z_i=-1`$. Only $`|S\setminus W|\gt d`$ remains.

Use $`W=\varnothing`$ when $`F(y)=0`$. Bound this last remainder even for adaptive $W$ by applying the same norm estimate on $\pi$ with $`U=W`$, $`\phi_S=127^{|S|/2}z_S`$, $`h_S(J)=\mathbf 1_{\{|S|-|J|\gt d\}}`$. Here $`M=2^b`$ by inclusion and exclusion. The input coefficients are $`127^{-|S|/2}v_S`$ for $`|S|\gt d`$ and zero otherwise. Consequently

```math
 \mathbb E_\pi[1_{E^c}P^2]
 \le 2^{104b}127^{-99b}\sum_S v_S^2
 \le 2^{-490b}2^{116b}\delta .
```

For $`\delta\gt0`$, split the mean of $P$ over $E$ and its complement. Cauchy–Schwarz, followed by squaring and dividing by $\delta$, gives

```math
 \nu(E)\le 2^{116b+1}\big(\pi(E)+2^{-490b}\big)
 \le 2^{118b+1}\pi(E)+2^{-370b}.
```

Zero mass is immediate. With $`b=2w`$ this checks the external comparison used here, including the case where many terms at the same gate contribute to the event. No conditioning on a selected term in the dependent law was used.
