# Two controls for the change of family

## Where the dense scalar estimate changes

Let $R$ denote the inverse of the **largest** normalized allowance in [equation (B)](alphabet.md). Thus $`\chi_K\ge R`$ is exactly the real-valued scalar estimate obtained from (1) by replacing every summand's allowance by the maximum. In $N$ independent trials of success probability $1/m$, (B) is the probability of at least $d$ successes **and** successes on the first $w$ trials. These events are nested. Hence the largest allowance always occurs at width one for this family and

```math
R=\frac{m}{\Pr[\mathrm{Bin}(N-1,1/m)\ge d-1]} .
```

Other restrictions on the counts can give stronger estimates.

On the dense prefix family take primes $p$, field $`\mathbb F_p`$, and the **actual** width $d$. The parent's [matching moments](../ge-lift/endpoints.md) at [this revision](https://github.com/amcnamara/research-complexity/commit/f7ab8a78912dbadd3921825716f27799f513d98a) give $`d\ge p`$. Together with (A), $`d=p+O(\log p)`$. For constant $c$ the following transition occurs.

```math
\begin{aligned}
m=cp+O(1),\quad 0\lt c\lt6 &\quad\Longrightarrow\quad R=(1+o(1))m,\\[0pt]
m=6p+\alpha\sqrt p+o(\sqrt p) &\quad\Longrightarrow\quad
 R/m\longrightarrow 1/(1-\Phi(\alpha/6)),\\[0pt]
m=cp+O(1),\quad c\gt6 &\quad\Longrightarrow\quad
 \ln R=p\big(\ln(c/6)-1+6/c\big)+O(\log p).
\end{aligned}
\qquad (G)
```

Here $`\Phi`$ is the standard normal distribution function and $`\alpha`$ is any fixed real. In (B) put $`n=N-w`$ and $`r=d-w`$. For all three widths, $`n=6p^2+O(p)`$ and $`r=p+O(\log p)`$. Below the transition the mean exceeds $r$ by a linear margin and the variance is $O(p)$. At the displayed transition the mean is $`p-\alpha\sqrt p/6+o(\sqrt p)`$ and the variance is $`(1+o(1))p`$. The binomial central limit theorem applies since the variance diverges. Thus for these two lines the tail has the same positive limit at every width, and the existing width-one labels dominate.

Above the transition the ratio of successive point masses at and above $r$ is at most $`(n-r)/((r+1)(m-1))\to6/c\lt1`$. So the tail is within a constant factor of the mass at $r$. By $`r^2/n=O(1)`$ and Stirling's formula its natural logarithm is

```math
\begin{aligned}
\ln\binom nr-r\ln m+(n-r)\ln(1-1/m)
&=r\ln(n/m)-\ln(r!)-n/m+O(1)\\[0pt]
&=p\big(1+\ln(6/c)-6/c\big)+O(\log p).
\end{aligned}
```

The factors $`m^{-w}`$ change this logarithm by only $O(\log p)$. This proves (G). For example $m=6p$ gives $`R\sim 12p`$. The logarithm of this estimate is still small. This calculation locates a limitation of the rank test. It gives no cheap protocol for the dense family.

## Exact cost in characteristic two on the sparse graph

For the two sparse lifts in [equation (F)](protocols.md), including the original logical answer labels, there is a sharp split in **summand count** for each field $K$.

```math
\chi_K(S)=
\begin{cases}
\Theta(L) & 2=0\ \text{in }K,\\[0pt]
2^{\Theta(L)} & 2\ne0\ \text{in }K.
\end{cases}
\qquad (H)
```

Indeed the second line follows from (C), (D) and the ordinary protocol upper bound. In characteristic two the sum over vertices of the local identities in the first step of (A) is

```math
\sum_{v\in V(G)}\left(1-\sum_{e\ni v}x_e\right)
=|V(G)|-2\sum_e x_e=1 .
```

A vertex of degree $D$ uses at most two nonzero patterns on its first update, five per later update and the final failure. Hence at most $`10|E(G)|`$ terms in total suffice before the lift. Splitting their logical addresses gives at most $`10|E(G)|m^3`$ rank-one terms with $`m=2^{66}`$ in either row. This explicit construction uses linearly many terms for fixed $m$, with logarithmic bit indices in a sparse description. All nonzero coefficients are one in the prime subfield. The same label-cover argument as for (F) gives at least $`d_{\mathbb F_3}/3`$ terms **over any field**, because nonzero supports have to cover every input. This proves (H).

This is a different coefficient comparison from the dense parent. In particular the sparse family already obstructs real partitions. It does not retain the dense example's simultaneous eventual upper bounds in all fixed fields.
