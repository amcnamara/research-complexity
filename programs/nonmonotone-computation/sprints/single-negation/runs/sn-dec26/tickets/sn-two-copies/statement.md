# Two copies and one ordinary separator

**COMPOSITION · statement for review.** Let $f$ be a nonconstant increasing bit on the full $n$-cube. Write $`S_0(f)`$ for minimum positive size. Circuits are exact nonuniform DAGs. Each binary AND, binary OR and unary NOT costs one, including input negations. Inputs, wires, constants, depth and fan-out are free. Count a shared gate once. A positive circuit uses no NOT.

Suppose $`f(x)\lor f(y)`$ on disjoint blocks has the following representation. Use $m$ labels, positive test banks $P,Q$ and positive circuits $U,V$ on the labels. The banks take $`2n`$ inputs. Every test can mix both blocks. Require $`Q(\bar x,\bar y)\subseteq\overline{P(x,y)}`$. A word denotes the set of its one positions. For $`a,b,d\ge0`$ with $`a+b=m-1-d`$, let

```math
Y(z)=[\exists I\subseteq z,\ |I|\le a,\ U(I)=1],
\qquad
Z(z)=[\exists J\subseteq\bar z,\ |J|\le b,\ V(J)=1].
```

On a true input require $`Y(P(x,y))`$. On a false one require a right witness in $`Q(\bar x,\bar y)`$, hence $`Z(P(x,y))`$. Require every two short accepting supports on opposite sides to intersect, even off the image. Equivalently $`Y(z)Z(z)=0`$ on **all** words. Let $c$ bound the positive gates jointly. The question supplies in addition a circuit of size $s$ with at most one NOT computing $f$ and $`d\le\lceil\log_2 m\rceil`$. The following bound does not need that additional circuit.

## Restrict both axes

Take the largest weight of $`P(w,0)`$ or $`P(0,w)`$ over false $w$ and call it $M$. If $`M\le a`$ or $`M\gt a+d`$, then $`S_0(f)\le 2c`$. Otherwise swap blocks if necessary and fix **any** false $v$ attaining $`M=|P(0,v)|`$. Set

```math
R=P(0,v),\quad S_x=P(x,0),\quad B_x=S_x\setminus R,
\quad j=M-a,\quad t=d-j .
```

Give an ordinary circuit $D$ of $g$ gates on the coordinates outside $R$. It need only satisfy the following tests for $`|B|\le t`$.

* If $`Y(R\cup B)`$, then $`D(B)=1`$.
* If $`Z(R\cup B)`$, then $`D(B)=0`$.

It can be arbitrary elsewhere. In fact the following **weaker tests** suffice. Accept $`B_x`$ for every true $x$ with $`|B_x|\le t`$. Reject every subset of $`B_w`$ of size at most $t$ for every false $w$ with $`|B_w|\lt d`$.

## Claim

With $`L=\lceil\exp(d)(1+d\ln(m+1))\rceil`$, one has

```math
S_0(f)\ \le\ 2c+1+L\,2^d(c+2g+m^2+m+5).
\qquad (1)
```

In particular a polynomial ordinary separator on this restricted domain suffices for the requested polynomial conclusion. In the weaker tests an even smaller promise suffices when the supplied source is used, as detailed in the proof. The strong tests involve two disjoint ordinary verifiers on at most $`t\lceil\log_2(m+1)\rceil`$ data bits with at most $`d\lceil\log_2(m+1)\rceil`$ witness bits per side after encoding the set by a list.

A universal polynomial bound on these separator costs is **not assumed**. The question about all supplied one-NOT sources remains open. The criterion makes no restriction on the positive circuit sought for one copy.
