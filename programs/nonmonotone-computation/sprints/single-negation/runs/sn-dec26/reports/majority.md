# Testing several majority encodings together

**Supervisor calculation for [saving](../../../../../OBLIGATIONS.md).** An encoding that works only on its prescribed inputs can fail the test below. For a family of total encodings, it is enough to cover a fraction of every remaining set of maximal false words. If a positive circuit at the stated price is impossible, one set of false words challenges **all** the encodings at once.

This is a sufficient test for the COMPOSITION question. The existence of a family passing it is open. The recursion specializes [the earlier deletion test (7)](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md). The added step tests the false inputs of the original function after forcing the guard low, allowing different encodings to handle different inputs.

## Setup and price

Let $f(x)=H(x,\neg G(x))$ be increasing on the full $n$-cube with positive $H,G$. Write $A(x)=H(x,0)$ and charge $a_0$ binary gates for $A$. We use exact nonuniform circuits with binary AND and OR, paid unary NOT including at inputs, free inputs, constants and fan-out, and no depth restriction.

An encoding consists of a positive map $E$ and an increasing bit $h$ on $m\ge 1$ independent inputs. Require

```math
f(x)=h(E(x,G(x))),\qquad
h(v)=
\begin{cases}
b(v)& |v|\lt t,\\[0pt]
a(v)& |v|\ge t ,
\end{cases}
\qquad 1\le t\le m .
```

Here $a\le b$ are positive, obtained by freezing the NOT output of a threshold-guarded circuit to zero and one. Raw majority uses $t=\lceil m/2\rceil$. The original cost of the representation includes the entire threshold and guard. For the positive reconstruction let $e$ charge all outputs of $v(x)=E(x,0)$ jointly and let $u$ bound the cost of each cofactor. All parameters except $f,H,G$ can vary between encodings.

Fix a nonnegative integer $d$. Say an encoding **covers** a false word $x$ when

```math
b(v(x))=0 \quad\text{or}\quad |v(x)|\le t+d .
```

Suppose every nonempty subset of the maximal false words has some encoding covering at least a fraction $\delta$ of the subset, for fixed $0\lt\delta\le1$. Suppose each allowed encoding satisfies

```math
e+u+1+\big(u+1+m(m+1)\big)(m+1)^{d+1}\le L.
```

Then the exact positive size obeys

```math
S_0(f)\le a_0+\left\lceil\frac{n+1}{\delta}\right\rceil(L+1).
\qquad (1)
```

Thus polynomial costs and arity, fixed $d$ and inverse polynomial coverage suffice. No algorithm for selecting encodings is assumed.

## Proof

Put $Q_0=b$. For a word $v$ let $v^{-i}$ set bit $i$ to zero. Use only positive operations in

```math
Q_{j+1}(v)= b(v)\land
\left[\sum_{i=1}^{m} Q_j(v^{-i})\ge m-t+1\right],
\qquad P(v)=a(v)\lor Q_{d+1}(v).
```

Every true word of $h$ at weight below $t$ has at least $m-t+1$ empty positions. Clearing any one of these returns the same word, so all the $Q_j$ accept by induction. Above or at $t$ a true word passes $a$. Hence $P\ge h$.

On a false word of $h$ of weight below $t$, $b$ already vanishes. At weight $t+j$, for $j\ge0$, each deletion of a present bit gives a false word by monotonicity. By induction those children have zero value in $Q_j$. There are at most $m-t$ other children. Thus $Q_{j+1}$ rejects. Since the sequence starts at $b$ and the update is monotone in its child answers, it is nonincreasing. Also $a\le h$. It follows that $P$ rejects every false word of weight at most $t+d$ and every word rejected by $b$.

At most $1+m+\cdots+m^{d+1}\le(m+1)^{d+1}$ calls occur. A call costs at most $u$ for the wired cofactor, $m(m+1)$ for all prefix thresholds by the take-or-skip recurrence, and one AND. The positive encoding, $a$ and the last OR give the displayed bound $L$.

Now $v(x)\le E(x,G(x))$ gives $h(v(x))\le f(x)$. Equality holds whenever $G(x)=0$. Therefore $P(v(x))$ accepts every true input missed by $A$ and rejects every covered false input. Starting with all maximal false words, repeatedly cover a $\delta$ fraction of those remaining. After $k=\lceil(n+1)/\delta\rceil$ steps the residual count is at most $2^n\exp(-k\delta)\lt1$. AND the selected answers and OR with $A$. Each selected answer is increasing, so rejection on all maximal false words suffices. This costs at most $k$ gates for the final combinations. An empty false set needs only a constant.

**Contrapositive.** A violation of (1) gives one nonempty set of maximal zeros on which every allowed encoding has $b(v)=1$ and $`|v|\gt t+d`$ on a fraction greater than $1-\delta$. Those words are necessarily pivotal for the encoded bit, since $a(v)=0$. The exceptional words can depend on the encoding.

## Checks and limits

* For $f=x_1\land x_2$, take $A=0$ and $G=0$, with $H(x,z)=f(x)\land z$. Use $m=5,t=3,d=0$. Put $a(v)=v_1$ and let $b$ also accept when at least three of the last four bits are one. Thus $h(v)=v_1$. Encode $f$ in the first wire and repeat $x_i$ on the other four. The two single tests return $x_1$ and $x_2$. Each misses a different maximal zero and their conjunction is exact. This is a check of coverage, with an easy original circuit.
* Dropping monotonicity outside the code breaks the bound on $h(v(x))$. Take $G(x,y)=y$, $H(x,y,z)=x\lor(y\land z)$, and $E(x,y,r)=(x,y,r)$. Use $h(x,y,r)=x\lor(y\land\neg[x+y+r\ge2])$. On $r=y$ both computations give $x$. Off the code $h(0,1,0)=1$ while $h(0,1,1)=0$. The false word $(0,1)$ passes the local positive answer despite the weight condition.
* [Replay](majority.py) checks both examples and every ordered pair of positive cofactor tables yielding an increasing output under raw majority through four inputs. For $0\le d\le m-t$ it verifies 168,074 point and depth cases. At four inputs, one fewer round leaves respectively 7,308, 1,812 and 30 false acceptances on the boundary weights. These counts test this construction only. They give no lower bound under redesign.

Run `python3 -B majority.py` in this directory. The price and covering arguments are hand proofs. Independent review and priority are open.
