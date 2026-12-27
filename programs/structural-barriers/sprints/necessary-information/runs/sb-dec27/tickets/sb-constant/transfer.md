# Comparing a supplier's best message under two array laws

The supplier may choose a message after seeing the entire array. A comparison of individual views need not survive that choice. We bound the expected **maximum** success over the message menu. This gives a reference experiment with an array independent of the selection.

## A balanced coloring

Take a sufficiently large integer $N$. Set $`k=N^2`$, $`X=\mathbb F_2^{10N}`$, $`L=|X|=2^{10N}`$ and $`\epsilon=2^{-2N}`$. There is a balanced map $`c:X^k\to\{0,1\}`$ with the following property. For every nonempty menu $`\mathcal M`$ of at most $`2^N`$ messages and every family of Boolean functions $`b_{u,m}`$ of all tuple entries **except** entry $u$, put

```math
F(t)=\max_{m\in\mathcal M}\frac1k\sum_{u=1}^k b_{u,m}(t_{-u}).
```

Under uniform $`t\in X^k`$ we have

```math
\left|\mathbb E[F(t)\mid c(t)=1]-\mathbb E[F(t)\mid c(t)=0]\right|
\le\epsilon.
\qquad (1)
```

Pair the $`L^k`$ tuples arbitrarily. Within each pair assign the two colors in an independent fair order. For fixed $F$ the difference in (1) averages $`L^k/2`$ independent signed differences, each of magnitude at most one. Its two-sided tail above $`\epsilon`$ is at most $`2\exp(-\epsilon^2 L^k/4)`$. Indeed the exponential moment of one difference at parameter $a$ is bounded by $`\cosh a\le e^{a^2/2}`$, so apply the exponential bound to each sign with $`a=\epsilon`$. Pad shorter menus by duplicating a message. There are at most

```math
2^{k\,2^N L^{k-1}}
```

families on a fixed padded menu. The product with the tail bound tends to zero because $`\epsilon^2 L=2^{6N}`$ dominates $`k\,2^N`$. Fix one such coloring publicly. The maximum need not miss any entry. Only its individual summands have the missing-coordinate restriction. The count is uniform even over tests designed with knowledge of the coloring.

## Restricted linear maps

Write $`J=2^{[N]}`$ for all subset labels, $`[k]=\{1,\ldots,k\}`$ for the slots. A full array has entries $`R_{j,v,i}\in X`$ for $`j,i\in J`$, $`v\in[k]`$. Column $j$ has diagonal tuple $`D_j=(R_{j,v,j})_{v\in[k]}`$. Regard $R$ as a linear map over the binary field. For each slot $u$ and label $G$ define the observer's view by

```math
\begin{aligned}
R(z)_j&=\sum_{v\in[k],\,i\in J}z_{v,i}R_{j,v,i},
\qquad z\in\mathbb F_2^{[k]\times J},\\[0pt]
H_{u,G}&=\left\{z:\sum_{i\ne G}z_{u,i}=0\right\},\qquad
W_{u,G}(R)=R|_{H_{u,G}}.
\end{aligned}
\qquad (2)
```

This view reveals $`D_G`$, since every unit vector at $`(v,G)`$ belongs to the hyperplane.

For any prescribed bits $`\eta\in\{0,1\}^J`$ let $`R^\eta`$ be uniform on arrays satisfying $`c(D_j)=\eta_j`$ for all $j$. The columns are independent, the diagonals are uniform in their color classes, and all other entries are independent uniform blocks apart from the displayed constraints. Write $`R^+`$ for the law with every bit one.

## Transfer lemma

Fix $`\eta`$ and a distribution $`\nu`$ on labels supported on $`\{G:\eta_G=1\}`$. For each slot $u$, message $`m\in\mathcal M`$ and label $G$ allow an arbitrary Boolean test $`T_{u,m,G}`$ of the view in (2). Keep these tests fixed across the two laws. Define

```math
\mu_m(R)=\frac1k\sum_{u=1}^k
\mathbb E_{G\sim\nu}\,T_{u,m,G}(W_{u,G}(R)).
```

Then for $`1\le|\mathcal M|\le2^N`$,

```math
\begin{aligned}
\mathbb E\max_m\mu_m(R^\eta)
&\le \mathbb E\max_m\mu_m(R^+)+\delta_N,\\[0pt]
\delta_N&=2^{-N}+N^{-1/4}+\exp(N\ln2-2N^{3/2})=o(1).
\end{aligned}
\qquad (3)
```

**Sample first.** Draw one independent $`G_u\sim\nu`$ per slot, independently of the array. Denote the vector by $`\mathbf G`$ and the empirical score by

```math
F_{\mathbf G}(R)=\max_m \frac1k \sum_{u=1}^k
T_{u,m,G_u}(W_{u,G_u}(R)).
```

For each $R$ the maximum population mean is at most $`\mathbb E_{\mathbf G} F_{\mathbf G}(R)`$. This inequality permits the maximizing message to use even the sampled labels for this upper bound.

**Change one color at a time.** Fix the vector $`\mathbf G`$. Any column $j$ whose required color changes on the way to the all-ones law satisfies $`j\ne G_u`$ for every $u$. Freeze all columns except $j$. A convenient bijection writes the full array as a pair $`(R^0,t)`$, with $`t=D_j`$ and diagonal $j$ of $`R^0`$ zero. To obtain $`R^0`$, subtract $`t_v`$ in column $j$ at every slot $v$ and every row label $`i\ne G_v`$. Inverting gives

```math
R_{j,v,i}=R^0_{j,v,i}+[i\ne G_v]\,t_v.
\qquad (4)
```

This leaves all other columns unchanged. For each fixed $t$ the free off-diagonal entries are translated bijectively. Thus the residual array has the same law under both color choices and is independent of $t$. Given the residual array, $t$ is uniform in the prescribed color class.

In the test for slot $u$, the contribution of $`t_u`$ to column $j$ in (2) is $`(\sum_{i\ne G_u}z_{u,i})t_u=0`$ for every vector in the observed hyperplane. Hence that test is a function of $`t_{-u}`$ alone at fixed residual array and message. The residual array in (4) uses **all** sampled labels at once. Applying (1) bounds the change in the expected empirical maximum by $`\epsilon`$ after averaging the residual array. Summing over at most $`2^N`$ column changes costs $`2^N\epsilon=2^{-N}`$. This argument only compares an expectation. A joint simulation of all the views could reveal the entire array.

**Return to population means.** Under the reference law condition on $`R^+`$. For a fixed $m$ the empirical score before maximizing averages $k$ independent indicators with mean average $`\mu_m(R^+)`$. For completeness a Bernoulli variable of mean $r$ has centered log moment $`\log(1-r+re^a)-ar`$. Its value and slope vanish at zero and its second derivative is at most $1/4$, so the log moment is at most $`a^2/8`$. Taking $`a=4\tau`$ and summing the tail bound over messages, the probability that some score exceeds its population mean by $`\tau=N^{-1/4}`$ is at most

```math
2^N\exp(-2k\tau^2)=\exp(N\ln2-2N^{3/2}).
```

All scores are in $`[0,1]`$. Adding the tolerance and the exceptional probability bounds the expected excess over the maximum population mean. This proves (3). The proof did not enlarge the actual message menu when transferring its maximum.

## Verification boundary

[View.lean](View.lean) checks the bijection $`\texttt{splitDiag}`$, preservation of other columns $`\texttt{other}`$ and invariance of the whole restricted map when only the omitted slot varies $`\texttt{invisible}`$. The algebra holds over any field and vector space. The counting, conditioning, comparison of expectations and concentration above are hand proofs.
