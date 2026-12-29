# A hidden chain with local predecessor tests

Fix the [source and endpoint conventions](../../../../../../CONTROL.md) of `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. A query names either map, one arbitrary vertex and one output coordinate. The response is that one bit. A deterministic tree may use previous responses in all three choices. A nonadaptive test fixes its entire list first. Both require exact worst-case correctness on the promised inputs. Computation between probes is free, there is no printed access and no advice depends on the instance.

We construct locality-three maps on $m=6n+4$ bits. Every instance has one path, from the zero vertex to a sink whose colour is the parity of a hidden chain length. All other vertices are isolated. Two ingredients matter for probes. One row can change from inactive to active without changing any earlier reply, and no output of another row needs to identify this change. The path length itself is public and fixed.

## Parameters

Let $n\ge 4$, $T=n+2$ and $L=T+n$. There are four blocks of coordinates.

| Block | Indices | Role |
|---|---|---|
| $c$ | $1$ through $L$ | Unary clock |
| $z$ | $1$ through $L$ | Clock checks |
| $x$ | $1$ through $n$ | Hidden rows |
| $y$ | $1$ through $n$ | Prefix parities |

Put $`y_n`$ at the first coordinate. Fix the rest of the layout publicly. Use $`c_0=1`$, $`c_{L+1}=0`$, $`y_0=0`$ as constants and $`x_0=c_2`$ as an alias for the seed. No additional coordinates are used.

Take a list of $s$ active row indices $`p_1,\ldots,p_s`$ and $s$ unused indices $`a_1,\ldots,a_s`$ in $`[n]=\{1,\ldots,n\}`$, all $2s$ distinct. Set $`p_0=0`$. Assign times and auxiliary times with

```math
2=u_0\lt u_1\lt\cdots\lt u_s\le T,\qquad 1\le d_j\lt u_j\quad(1\le j\le s).
```

The auxiliary times may repeat. Row $`p_j`$ activates at $`u_j`$. Its true parent is $`p_{j-1}`$. The inactive index $`a_j`$ disguises the parent on probes, and $`d_j`$ plays the analogous role for time. An empty chain is allowed.

## Maps

Use juxtaposition for AND, $\oplus$ for XOR and brackets for a Boolean indicator. All symbols on the right refer to the single probe vertex. For the clock, checks and parity use

```math
\begin{aligned}
S(c)_i &= c_{i-1}, & P(c)_i &= c_{i+1},\\[0pt]
S(z)_i &= c_i(\neg c_{i-1})(\neg z_i), & P(z)_i &= z_i,\\[0pt]
S(y)_i &= c_{T+i-1}(x_i\oplus y_{i-1}), & P(y)_i &= c_{T+i+1}y_i.
\end{aligned}
```

For inactive rows set $`S(x)_i=0`$ and $`P(x)_i=x_i`$. For $`i=p_j`$ put

```math
\begin{aligned}
S(x)_i &=(x_{p_{j-1}}\oplus x_{a_j})c_{u_j-1},\\[0pt]
P(x)_i &= x_i[c_{d_j+1}=c_{u_j+1}].
\end{aligned}
```

Every formula has at most three distinct inputs. Possible coincidences with $`c_2`$ can only reduce that count. For an explicit encoding use the binary length header, sorted essential names and zero fill of [bit-access](../bit-access/access.md#what-a-query-sees) at `17772ebda14ba30a4e0bccdc0f7b4d987c61187a`, with two arity bits, three name slots and eight table bits per row. With $`w=\lceil\log_2 m\rceil`$ and $`\ell=\lfloor\log_2 m\rfloor+1`$, charge all $`N=2\ell+1+2m(2+3w+8)`$ bits. These do not enter any oracle response as syntax.

## All mutual edges

Write $`v_t`$ for the following state at $0\le t\le L$.

* The first $t$ clocks are one, the rest zero, all checks zero.
* Each active $`x_{p_j}`$ is $`[t\ge u_j]`$. Every inactive row is zero.
* $`y_i`$ is zero until $`t\ge T+i`$, then the parity of the active rows among $1$ through $i$.

A vertex $v$ has an outgoing edge precisely if $P(S(v))=v$. The clock requires $`c_L=0`$. Each check equation requires $`z_i=0`$ and forbids $`c_i=1,c_{i-1}=0`$. Thus the clock is a prefix of some length $`t\lt L`$. This use of a complemented guard is the fixed-point device of [Liao, Sotiraki and Zampetakis, v1, Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=11).

Inactive data must vanish. Proceed in chain order, beginning with $`x_0=[t\ge2]`$. For row $`i=p_j`$ define $`E_j(t)=[t\lt d_j\ \lor\ t\ge u_j]`$. On a prefix clock the successor sees the activation threshold one step ahead. The predecessor applied at its output sees $`E_j(t)`$. Hence

```math
\begin{aligned}
S(x)_i &= [t\ge u_{j-1}][t+1\ge u_j]=[t+1\ge u_j],\\[0pt]
P(S(v))_{x_i} &= [t+1\ge u_j] E_j(t)=[t\ge u_j].
\end{aligned}
```

The first simplification uses $`u_{j-1}\lt u_j`$. The second uses $`d_j\lt u_j`$ and removes the newly born bit at the single step $`t=u_j-1`$. This proves the induction for the current and next state without querying any child name in the predecessor.

Finally the equation on $`y_i`$ is $`y_i=[t\ge T+i](x_i\oplus y_{i-1})`$. All data have stabilized by $T$, so induction in index order gives exactly the claimed prefix parities. The successor writes the next such prefix. All equations hold conversely on $`v_t`$ for $`t\lt L`$. This accounts for every edge, exactly $`v_t\to v_{t+1}`$. We have $`v_0=0^m`$, $`P(v_0)=v_0`$, $`S(v_0)=v_1\ne v_0`$ and $`P(v_1)=v_0`$. The sole other endpoint is $`v_L`$ and $`y_n=s\bmod 2`$ there.

## What a past probe can exclude

Only probes of $`S(x)_i`$ and $`P(x)_i`$ depend on the hidden parameters of row $i$. In particular a parity query reads the supplied data bits, even if those bits violate every gate equation. For each row $i$ and transcript define two signatures, retaining the indicated probe order.

1. $`A_i(p)`$ collects the supplied $`x_p`$ on each successor probe to this row, including the convention for the seed.
2. $`B_i(u)`$ collects the supplied $`c_{u+1}`$ on each predecessor probe to this row.

Each has at most $`2^{q_i}`$ distinct values if the row has had $`q_i`$ probes. Switching an inactive row $i$ to the next active row with parent $p$, unused index $a$, auxiliary time $d$ and activation time $u$ preserves **every** prior response provided

```math
A_i(p)=A_i(a),\qquad B_i(d)=B_i(u).
```

The first equality makes all its old successor responses zero. The second makes every old predecessor response equal to the supplied $`x_i`$. These statements hold pointwise on arbitrary inconsistent inputs and also apply to a transcript produced adaptively.

## An independent fixed-list lower bound

Any nonadaptive list deciding the colour needs at least $`n\lceil\log_2(n-1)\rceil`$ probes. Otherwise a row $i$ has fewer than $`\lceil\log_2(n-1)\rceil`$ probes. Among the $n-1$ times $`4,\ldots,n+2`$, take two $`d\lt u`$ with equal $`B_i`$. Likewise choose distinct $p,a$ outside $i$ with equal $`A_i`$. There are $n-1$ candidates.

Use $p$ as the first row at time three, with auxiliary time one and any unused index outside $`\{i,p,a\}`$. In one instance stop there. In the other append $i$ with unused index $a$ and times $d,u$. These choices satisfy both strict inequalities. Every list response agrees but the required colours differ. Fixing the list first is essential here, since the first row was chosen after the tests to the second were known.
