# An intact adjustment forces a common hard restriction

**PREFIX · candidate for [update](../../../../../../OBLIGATIONS.md).** Preserving the adjustment rows prevents the large saving used in the [earlier positive suppliers](../tape2-prefix-donors/roots.md). There is a single partial Boolean function on $a+8$ inputs shared by the original, a proposed negative and **all** its proposed references. Even its cheapest arbitrary completion costs $`S-O_\mu(n^{\log_2 3})`$. This holds with adversarial changes to the first half, the masked field, all earlier copies of the payload and every other unprotected prefix location within the radius. The literal suffix and the intact adjustment matter.

## Model and source

Use [the exact guards](../tape2-prefix-guards/guards.md) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf` and [the level machine](../tape2-prefix-donors/levels.md) at `c81485025e7d302848af8f2509e1f9b1c797097d`. All logs are binary. Fix rational $`0\lt\mu\lt1/8`$ and real $`0\lt\epsilon\lt1/2`$. For all sufficiently large $n$ put

```math
\begin{aligned}
N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad B=SL,\quad
k=\lfloor L/16\rfloor,\quad K=2^k,\quad t=2k,\\[0pt]
R&=32K^4,\quad D=N/R,\quad
m=\lfloor(1-\epsilon)B\rfloor,\quad a=\lceil\log m\rceil,\quad P_0=2^a,\quad W=RP_0/2,\\[0pt]
q&=2^{\lfloor(\log(\epsilon B/8))/2\rfloor},\quad
d=n-a-4k-6,\quad h=d-7,\quad c=S-t-3 .
\end{aligned}
```

Full MCSP has gate limit $S$, binary AND and OR, unary NOT, free primary inputs, fan-out and choice of output. Constants may be free or cost one. All functions used as hard restrictions or extensions are nonconstant, so propagation gives the same minimum under either convention. Write $C$ for minimum gates, taking a minimum over all completions on partial data.

The full table is in increasing address order on

```math
 (z,Z,y,X,D_1,D_2,r_1,r_2,p)
 \quad\text{of widths}\quad (1,d,1,4k,1,1,1,1,a).
```

For a seed $U$ of $`q^2`$ bits, payload $u$ of length $m$ and experiment bit $`\beta`$, take exactly the prescribed predecessor $`G(Z,y,r_1,r_2,p)`$ of size $c$. This includes the lexicographic search, restarts and unfinished literal convention. Its first-half copy is unmasked. In the second half use the conjunction $`X_A`$ of $t$ selected bits, one two-bit bundle from each of $k$ pairs. At the cut after $`N-W-m`$ letters, the matching suffixes are

```math
 s_T = u\ \Vert\ \mathrm{table}(E_\beta(p)\land X_T),\qquad T\subseteq A ,
```

where $`E_\beta`$ is one except for final bit $`\beta`$. Their $K$ indices specify the subset of requesting pairs. The ordinary guarded word is YES on every such suffix.

Fix any constant $b\gt0$. Consider any list of at most $K+1$ words using these suffixes whose prefixes each differ in at most $bRB$ places from the same original and preserve the adjustment exactly in both halves. No computational assumption on choosing the list is made. Include the candidate on just one suffix when forming the list. The projection will work on **all** its matching suffixes. The references need not be positive for the recovery argument.

## A common clean location

Write $Z$ in parts of widths $2,h,5$. Let $`\mathcal Z`$ consist of the addresses $`01\,e\,11111`$ where the $h$-bit word $e$ has exactly $`\lfloor h/16\rfloor`$ zeros. At such an address inspect the first $`q^2`$ letters of the $p$ word at

```math
 z=1,\qquad X=\mathbf1,\qquad D_1=D_2=r_1=r_2=1,\qquad y=0 .
```

A single bit change can spoil at most one location. There are more possibilities than $`(K+1)bRB`$, since with $`H_2`$ binary entropy,

```math
\log|\mathcal Z|=(H_2(1/16)+o(1))h,\quad
h=(1-5\mu/4+o(1))n,\quad
\log((K+1)bRB)=(21\mu/16+o(1))n .
```

Indeed $`H_2(1/16)\gt1/4`$ and $`(1-5/32)/4\gt21/128`$. Choose **one** clean $`Z^*=01\,e\,11111`$ for the whole list. Almost all these choices work. No data from the suffix beyond the literal payload is needed. This selection is a proof device and supplies no information to the machine.

## A projection with no new gates

Use input bits $l,b_2,j,r,p$ of widths $1,1,5,1,a$. Project to the stated table by setting

```math
 z=1,\quad X=\mathbf1,\quad D_1=D_2=1,\quad y=0,\quad
 Z=(l,b_2,e\lor l,j),\quad r_1=b_2,\quad r_2=r .
\qquad (1)
```

Here the middle part means a **constant one** for each one of $e$, and another copy of the input $l$ for each zero. Each position is wired directly. Identify $b_2$ with the second address bit at the two indicated uses. This allows arbitrary sharing with no gates.

Impose only the following constraints on a function of those $a+8$ inputs. Call this partial table $H_e$.

| Inputs | Required values |
|---|---|
| $`l=0,b_2=1,j=11111,r=1,p\lt q^2`$ | The intact batch at $`Z^*`$ |
| $`l=1,b_2=0`$, all $j,r,p$ | The last 32 leading-10 adjustment rows at $`r_1=0,r_2=r`$ |
| $`l=b_2=r=1,j=11111,P_0-m\le p\lt P_0`$ | The literal payload $u$ |

The three arrays are disjoint. Their total length is $`q^2+64P_0+m`$. The last line really is on the suffix. No copy elsewhere is assumed. Every full word on the list projects to a completion, including a negative word. Applying just the core part of (1) to $G$ gives a completion too. Put

```math
 s_e=C(H_e),\qquad \Delta_e=c-s_e,\qquad \kappa=\log_2 3 .
```

Then, for **every** $`e`$ under consideration and every source row,

```math
 0\le\Delta_e\le O_\mu(n^\kappa).
\qquad (2)
```

## Recovering the whole prescribed core from any completion

Use one copy of an arbitrary completion. In the field, $`y=0`$ and the leading bit of $Z$ is zero. Let $x$ be the low $`\log q`$ bits of $p$. The required seed index is $`(x,P_w(x))`$, where the other bits of $`(Z,p)`$ form coefficients starting at degree zero. On the intact batch, the index at low argument $x$ and constant coefficient $s$ is $`(x,s\oplus c^*_x)`$. The offset $`c^*_x`$ is obtained by the same polynomial evaluation at $`Z^*`$ with all the higher bits of $p$ and the constant coefficient zero. Use the first line of the table with $`s=P_w(x)\oplus c^*_x`$, passing the original $x$. This reads exactly the required bit even for a constant or multiply represented seed.

For the last 32 adjustment rows with $`r_1=0`$ use the second line. For earlier rows use the [initial segment rule](../tape2-prefix-guards/control.md#which-words-are-positive) at the guarded pin. There $`r_1=0`$ gives zero or $`r_2`$ conjoined with the test of an initial string of ones in the free $Z$ bits. For all adjustment rows $`r_1=1`$ gives one. The actual choice of the rule is hardwired in the reconstruction circuit. For the terminal padded payload take the third line on the last $m$ addresses and produce zero on the padding. The marker, the experiment and all inactive rows take simple address tests. Select the lookup **inputs** by the disjoint address cases, and ignore its output where none is used. This uses the circuit once, without relying on any unspecified values.

Except for field arithmetic this costs $O(n)$ gates. The degree is bounded in terms of $`\mu`$ since $`\log q=(\mu/2+o(1))n`$. For clarity, a binary polynomial product on $w_0$ bits takes $`O(w_0^\kappa)`$ gates. Pad to a power of two, split each polynomial into low and high parts, multiply the two lows, the two highs and the sums of the two parts. XOR gives the cross term and the shifted result at linear additional cost. This gives three half-size products. XOR has a constant gate implementation in the prescribed basis.

Reduction by the fixed monic modulus of degree $`w_0`$ has the same bound. For product $P$ of degree at most $`2w_0-2`$, write $`P=MQ+R_0`$ with $`\deg R_0\lt w_0`$. Reverse $P,M,Q$ at degrees $`2w_0-1,w_0,w_0-1`$ respectively, padding high zeros. The reversed remainder contribution is divisible by $`x^{w_0}`$. Modulo this power multiply the reversed $P$ by the precomputed truncated reciprocal of the reversed $M$, whose constant is one. This produces the padded reversed quotient. Reverse back and use one more product and XOR for the remainder. The reciprocal bits are fixed circuit constants. This proves (2) by Horner evaluation since otherwise $G$ would cost less than $c$.

## The loss bound on one circuit

Take a trimmed circuit of size $`S'`$ for any word on the list. Let $v_e$ be the number of ones of $e$ and $f$ the number of **essential** spare inputs among the $t$ unselected bits and the two $D$ bits. Except on original seed mass $`2^{-\Omega(B)}`$, simultaneously for both experiments, every payload, selection, list and clean choice, the following inputs set to constants in (1) are essential.

* Each selected bit and $z$ is needed on the intact $`r_1=1`$ adjustment. With $z=1$ all selected bits must be one there. With a missing bit, changing $z$ changes the value.
* The input $y$ is essential by comparing the same adjustment with the many corresponding zero rows at $y=1$. Even if only $y=0$ adjustment rows were protected, the edit radius cannot remove all those witnesses.
* Every middle bit of $Z$ is essential. Toggling such a bit in the field adds $`a x^j`$ for some nonzero field element $a$ and fixed exponent $j$ to the second index. For each nonzero $x$ this is a nontrivial translation, partitioning the seed column into $q/2$ disjoint pairs. Equality on all pairs for every nonzero $x$ costs probability at most $`2^{-(q-1)q/2}`$. Otherwise at every row there is a differing pair across that toggle, since varying the constant coefficient visits the required index. Even one fixed live copy per pair of $Z$ rows gives more disjoint witnesses than the radius. Take a union over at most $n$ bits. This also proves essentiality on the original $G$.

Thus at least

```math
 m_e=t+2+v_e+f,\qquad v_e=h-\lfloor h/16\rfloor
\qquad (3)
```

gates disappear just by propagation of constants. To see it, count the gates receiving constant pins after propagation. If $g$ receive at least one and $j$ receive two, the $g+j$ constant pins include at least one from each essential fixed input and at least one from each of the $j$ gates. No such gate can be the output, since the projected table has nonconstant prescribed data. Hence $`g\ge m_e`$. If a circuit is untrimmed, first discard unused gates and specialize irrelevant inputs to the required values. Equivalently count only the essential inputs in the pin argument.

For **any** circuit of size at most $S$ the total number of gates deletable while preserving the projected answers on the three arrays is at most $`S-s_e=t+3+\Delta_e`$. In particular the remaining allowance after (3) is

```math
 \Delta_e+1-v_e-f .
\qquad (4)
```

This applies also to merging equal traces on the specified inputs and then pruning unused gates. The count is on the total removed after cancellations. No assumption on fan-out is made. Every listed word, of either label, satisfies

```math
 C(\mathrm{word})\ \ge\ s_e+m_e
 = S-1-\Delta_e+v_e+f .
\qquad (5)
```

The original $G$ itself shows $`\Delta_e\ge v_e+1`$ on the same good seeds, by fixing the indicated middle bits and $y$ in the core projection. Thus the available room in (4) cannot be estimated just by assuming $`\Delta_e=0`$.

In particular **every** genuine supplier, even a completely recoded one, has minimum cost $`S-O_\mu(n^\kappa)`$ or higher. The weaker lower bound $`s_e`$ holds unconditionally without the seed exception. The previous construction freed a fixed positive fraction of $S$ by replacing reserved data. The entire interval of such prices is excluded even for a single reference at the first level.
