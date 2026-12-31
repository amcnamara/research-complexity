# A quadratic tag and a common set of Walsh rows

**BUILD · author construction.** The proposed [Fourier inequality](../../../../TRANSFER.md) fails. There are full real rectangular matrix spaces, with **all** sign requests served, on which the ratio $`\Delta/(s\log_2(2L))`$ tends to infinity. No expectation over successful requests is involved. The restriction below is on internal Fourier rows of a fixed decoder, independent of the request.

## Control and target

For $b$ disjoint blocks of $h$ signs and $j$ outputs, all pattern indicators times coordinate vectors have $`L=bj2^h`$, activity $bj$ everywhere and $`\Delta=bhj`$. Their rank is $`j(1+b(2^h-1))`$. The constants are shared and the mean-zero parts on distinct blocks are independent. Any nonzero vector function in their span is active with probability at least $`2^{-h}`$. If it depends on a block, its variation on that block is independent of the other values, so every fiber contains a nonzero value. Nonzero constants satisfy the same bound. Thus **any** real spanning list inside this space pays at least rank divided by $`2^h`$ in mean activity, attained by an independent sublist of indicators. Dense changes of basis alone inside this space cannot give an unbounded ratio.

Here is a different span. All logarithms denoted by $`\log_2`$ are binary. For any integer $`n\ge2`$ set

```math
 m=n^2,\quad r=8\lceil\log_2(2n)\rceil,\quad c=4r,\quad
 G=(\mathbb F_2^c)^n\times(\mathbb F_2^c)^n,\quad D=|G|=2^{2nc}.
```

We obtain an integer $`D/2\le j\le D`$, a list of length $`L=D^2`$, exactly $`s=D`$ active vectors at every word, and $`\Delta=mj`$. In particular

```math
 \frac{\Delta}{s\log_2(2L)}
 \ge \frac{n^2}{2(1+4nc)}\longrightarrow\infty. \qquad (1)
```

All additions of binary vectors and the exponents of signs below use arithmetic modulo two. All measurements, convolutions, interpolation and decoding are **real**.

## 1. A real identity on the middle layers

For a binary vector $z$ of length $c$ write $`|z|`$ for its weight. Put $`N=2r`$, and let $`H=\{1,3,\ldots,2r-1\}`$. There are rational weights $`\alpha_b`$ for $`b\in H`$ such that

```math
 \sum_{b\in H}\alpha_b\sum_{|a|=2b}(-1)^{a\cdot z}=1
 \quad\text{whenever}\quad \big||z|-N\big|\lt r. \qquad (2)
```

Indeed the inner sum for weight $w$ is the Krawtchouk value
$`K_{2b}(w)=[v^{2b}](1-v)^w(1+v)^{2N-w}`$. Complementation preserves it. At $`w=N+t`$ for $`0\le t\lt r`$ the generating polynomial is $`(1-v^2)^{N-t}(1-v)^{2t}`$. Hence

```math
 \frac{K_{2b}(N+t)}{(-1)^b\binom Nb}
 =\sum_{\ell=0}^t (-1)^\ell\binom{2t}{2\ell}
 \frac{(b)_{\ell}(N-b)_{t-\ell}}{(N)_t}
 =P_t(b),\qquad 0\le b\le N.
```

Here $`(x)_k=x(x-1)\cdots(x-k+1)`$ and $`(x)_0=1`$. The ratio of falling factorials is $`\binom{N-t}{b-\ell}/\binom Nb`$, including zero for invalid indices. Thus $`P_t`$ is a polynomial of degree at most $t$ with $`P_t(0)=1`$. Interpolating at the $r$ odd nodes gives (2) with

```math
 \alpha_b=\frac{1}{(-1)^b\binom Nb}
 \prod_{\substack{d\in H\\ d\ne b}}\frac{-d}{b-d}. \qquad (3)
```

The choice of these particular nodes matters. Every used $a$ has weight $`2\bmod 4`$, so $`\binom{|a|}{2}`$ is odd.

## 2. Common Fourier rows and a square minor

Index the $m$ rows of a real data matrix by $`i=(p,q)\in[n]^2`$. For such an $i$ and any $a$ define $`t_i(a)\in G`$ by inserting $a$ at position $p$ in the first array and at position $q$ in the second, with zeros elsewhere. Write $`\psi_\omega(h)=(-1)^{\omega\cdot h}`$ for the Walsh characters of $G$. Take the **same** row set for every $i$,

```math
 \Omega=\{(U,V)\in G:\ \big||U_p+V_q|-N\big|\lt r
                 \text{ for every }(p,q)\in[n]^2\},\qquad j=|\Omega|.
```

For a uniform row and a fixed pair, $`U_p+V_q`$ has independent uniform bits. The probability of missing the interval is at most $`2\exp(-c/8)`$. Indeed the sum of $c$ independent signs has moment generating function $`(\cosh t)^c\le\exp(ct^2/2)`$ by the series coefficients. Apply the exponential moment bound with $`t=1/2`$ to both tails at $`c/2`$. By the union bound $`j\ge D(1-2n^2\exp(-c/8))\ge D/2`$. No independence across pairs is used.

Let $P$ have entries $`P_{\omega h}=\psi_\omega(h)`$ on $`\Omega\times G`$. Its rows are orthogonal with squared norm $D$, since a nontrivial character sums to zero by pairing. Fix $`J\subseteq G`$ of size $j$ giving an invertible minor $`P_J`$ on those columns. Equation (2) gives, for every $`\omega\in\Omega`$ and **every** $i$,

```math
 \sum_{b\in H}\alpha_b\sum_{|a|=2b}\psi_\omega(t_i(a))=1 . \qquad (4)
```

We will recover all $j$ coordinates indexed by $J$. There is no requirement to recover discarded columns of an ambient matrix.

## 3. A lookup at each group element

Take the binary $`c\times c`$ matrix $B$ having ones strictly above the diagonal and zeros elsewhere. For $`h=(X,Y)\in G`$ define a tag $`S(h)\in\mathbb F_2^m`$ by $`S(h)_{pq}=X_p^\top B Y_q`$. Its polarization

```math
 A_h(t)=S(h+t)+S(h)+S(t)
```

is linear in $t$ for fixed $h$, by bilinearity. For every shift used in (4) we have $`S(t_i(a))=e_i`$, since $`a^\top Ba=\binom{|a|}{2}\bmod 2=1`$ and all other positions have a zero factor.

For $`W\in\mathbb R^{m\times J}`$ use the following one dictionary. Store for **each** $`h,y\in G`$ the scalar

```math
 M_{h,y}(W)=
 \sum_i\sum_{b\in H}\alpha_b
 \sum_{\substack{|a|=2b\\h+t_i(a)\in J}}
   \psi_y(t_i(a))\,W_{i,h+t_i(a)} . \qquad (5)
```

There are $`D^2`$ labels even counting duplicates, zero forms and unreachable addresses. For a request $`x\in\{-1,1\}^m`$ write $`x_i=(-1)^{z_i}`$ and $`\tau_h=(-1)^{z\cdot S(h)}`$. Select only $`y_h=A_h^\top z`$ at each $h$. Put $`b_h=\tau_h M_{h,y_h}(W)`$. This uses $D$ labels, with the whole list and all multipliers determined before seeing any reading. For every contributing shift $`t=t_i(a)`$,

```math
 \tau_h\psi_{y_h}(t)=(-1)^{z\cdot(S(h+t)+S(t))}=\tau_{h+t}x_i .
```

In the sum for $`(Pb)_\omega`$ change index to $`s=h+t_i(a)`$. For each fixed $i,a$ this is a bijection from the retained $h$ to $J$. Since $`\psi_\omega(h)=\psi_\omega(s)\psi_\omega(t_i(a))`$, (4) yields

```math
 (Pb)_\omega
 =\sum_{s\in J}\psi_\omega(s)\tau_s
   \sum_i x_i W_{i,s}
   \underbrace{\sum_{d\in H}\alpha_d\sum_{|a|=2d}
        \psi_\omega(t_i(a))}_{1}
 =\big(P_J\,\mathrm{diag}(\tau_s:s\in J)\,W^\top x\big)_\omega . \qquad (6)
```

Apply $`P_J^{-1}`$ and undo the signs on $J$. This is a linear decoder for every real datum. In particular it is valid even if the minor is poorly conditioned. Discarding Fourier rows **after** multiplying the answer by the tags would generally lose information on $D$ outputs. Choosing $J$ before defining the data space makes the inverse here exact.

## 4. The actual vector functions

The column for $`(h,y)`$ at $x$ is

```math
 v_{h,y}(x)=\mathbf1_{\{y=A_h^\top z\}}\,
   \tau_h\,\mathrm{diag}(\tau_s:s\in J)\,P_J^{-1}P_{:h}.
```

The selected vector is nonzero since $`P_{:h}`$ is nonzero. Thus the joint activity is exactly $D$. By (5)–(6) the span contains every $`x\mapsto W^\top x`$. These functions form the entire singleton space of dimension $mj$, by orthogonality of the input signs. The rank drop upon deleting singleton components is the kernel dimension of that deletion restricted to the span, proving (1). A change of output basis preserves this count. Arbitrary invertible mixing on the label space preserves the rank drop, though it can change activity. The displayed basis of labels witnesses the upper bound. We make no assumption that all bases are cheap.

## Inputs and status

This builds on the [published tagged parity tables](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/flats.md) and the [opening sign test](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md). The earlier two-direction obstruction allows no inference for the many-term real identity (4). The new step here is to obtain a common set of Walsh rows by real interpolation and use an invertible column minor before undoing the tags. The proof above is a hand derivation. It claims neither independent review nor literature priority. The full integer alphabet requires a separate lift.
