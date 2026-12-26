# One shared NOT with the coins inside

**SHARE · reuse · candidate theorem.** Let an exact size-$`s`$ circuit on $n$ bits use at most two NOTs and compute an increasing Boolean function $F$. A single circuit of size $`O(s+1)`$ with **one NOT in total** computes $F$ with probability at least $`2/3`$ on each input. It uses at most $`2\max(n,4)+2`$ independent fair bits as additional **positive** inputs. The translation is constructive given the source and the monotonicity promise. No matching lower bound is assumed.

The DAG has unrestricted sharing and depth, binary AND and OR, paid unary NOT including on inputs, and free wires and constants. Its size includes all choices and checks. There is one output. Fixing the coin wires gives a deterministic circuit, with no requirement that this restriction be increasing in the data. All computation before the unique NOT and both branches obtained by freezing it are increasing jointly in data and coins.

The [previous external-list obstruction](../neg-share-dyadic/price.md) at `beb89e357aac099794c7f572a173fb3024c848a6` still applies to short coin words. The construction uses many coin words but fits all computations into one small DAG. First build two nested positive coin events of nearly one third and two thirds probability. At two kinds of true inputs, one additional successful word suffices. A positive check supplies it without needing a typical coin word to encode anything.

## Seven data cuts

Number the two NOT inputs in topological order and view them as a binary integer $v$ with the earlier input more significant. Pad missing bits on the left by zero. Put

```math
T=2v+F,\qquad D_j=[T\ge j]\quad (1\le j\le7).
```

These seven bits are positive with total cost $`O(s+1)`$. For a proposed value $i$ freeze the NOT outputs at the complements of its two written bits. Until the first disagreement the frozen inputs are correct. Start with one for a cut at $`2i`$, or with the frozen output for a cut at $`2i+1`$. Sweep backwards, ANDing the running bit with the corresponding frozen input for a proposed one, ORing for a proposed zero. The first disagreement decides the comparison. All freezes are hardwired constants. This uses [Fathi's transcript argument, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). It works even when the second NOT uses the first many times.

## A one-vote correction

Write the number of coin words as $`H=3L+1`$. We construct two events $`U\subseteq B`$ on coins $z$, of sizes $L$ and $`2L`$, and a positive predicate $`W(x,z)`$. All three are computed by AND and OR alone. Require

```math
p(x)=|\{z\notin B: W(x,z)=1\}|,\qquad
p(x)=0\ \Longleftrightarrow\ F(x)=0. \qquad (1)
```

The complement in (1) is only for counting. The actual gates are

```math
\begin{aligned}
A &= D_5\lor(D_1\land(B\lor W)),\\[0pt]
G &= D_6\lor(D_4\land B)\lor(D_2\land U),\\[0pt]
C &= D_7\lor(D_3\land U),\\[0pt]
Y &= C\lor(A\land\neg G).
\end{aligned} \qquad (2)
```

Here $`C\le G\le A`$. In particular the common NOT input $G$ grows along every comparable pair of coin words. Even $W$ never enters the NOT. For fixed data the following table gives the exact set where the circuit outputs one. Write $`W_x`$ for the set selected by $W$ at this input.

| $T$ | $F$ | $G$ | Event $`Y=1`$ | Number of ones |
|---|---|---|---|---|
| 0 | 0 | Empty | Empty | 0 |
| 1 | 1 | Empty | $`B\cup W_x`$ | $`2L+p(x)`$ |
| 2 | 0 | $U$ | $`B\setminus U`$ | $L$ |
| 3 | 1 | $U$ | $`B\cup W_x`$ | $`2L+p(x)`$ |
| 4 | 0 | $B$ | $U$ | $L$ |
| 5 | 1 | $B$ | $`U\cup B^c`$ | $`2L+1`$ |
| 6 | 0 | All | $U$ | $L$ |
| 7 | 1 | All | All | $H$ |

Thus each fixed data input has at least $`2L+1=\lceil2H/3\rceil`$ successes. If the target is zero, every false positive of $W$ lies inside $B$ and is absorbed. If the target is one, it suffices to gain **a single word** outside $B$ at scores one and three. The table also works with $`p(x)`$ much larger than one.

## A linear circuit for all the corrections

Temporarily take $`m=\max(n,4)`$. Use two prefix coins $a,b$ and a word $z$ of $`2m`$ more coins, grouped into pairs $`(z_i^0,z_i^1)`$. Set

```math
M=4^m,\quad H=4M,\quad L=(4M-1)/3,\quad
R=(M+2)/3-3^m,\quad S=(2M+1)/3 .
```

The constants are integers since $`M\equiv1\pmod3`$. We have $`0\le R\le S\le M`$ since $`(3/4)^m\le 1/3`$. Let $`Z`$ be the unsigned binary value of $z$ in a fixed order. Define

```math
\begin{aligned}
J &= \bigvee_{i=1}^m (z_i^0\land z_i^1),\\[0pt]
B &= (a\land b)\lor (a\land[Z\ge R])\lor (b\land J),\\[0pt]
U &= (a\land b)\lor (a\land[Z\ge S]).
\end{aligned} \qquad (3)
```

Both integer comparisons use a linear sweep with positive wires, reading the constant bits as in the earlier comparison. On prefix $00$ both events are empty. On $01$ the set $B$ accepts the $`M-3^m`$ words with a doubled pair, while $U$ is empty. On $10$ there are $`M-R`$ and $`M-S`$ accepted words respectively. On $11$ both accept all $M$. Hence $`|B|=3M-3^m-R=2L`$ and $`|U|=2M-S=L`$, with $`U\subseteq B`$.

Use the coin pairs as a proposed word $y$ and its complement. In the source evaluate both signs of each gate, starting with $`z_i^1,z_i^0`$ for each data input and exchanging the two wires at a NOT. For binary gates use the gate and its De Morgan dual. Call the resulting positive output $`P(z)`$. It equals $`F(y)`$ whenever the pairs are valid with $`y_i=z_i^1`$. Put

```math
W=b\land\bigwedge_{i=1}^m(z_i^0\lor z_i^1)
\land P(z)\land\bigwedge_{i=1}^n(z_i^0\lor x_i). \qquad (4)
```

If $W$ fires outside $B$, the prefix must be $01$, no pair is doubled and every pair is occupied. Thus $`y\le x`$ in the first $n$ positions and $`F(y)=1`$. Here and below $F$ ignores the padding. Since $F$ is increasing, $`F(x)=1`$. Conversely, for every true $x$, choose prefix $01$ and valid pairs encoding $x$ with any fixed padding. This word lies outside $B$ and passes $W$. This proves (1).

The construction costs $`O(s+n+1)`$ gates as written. First restrict attention to the distinct input wires reaching the output to obtain $`O(s+1)`$. In a connected fan-in two ancestor DAG there are at most one more input nodes than binary gates, by counting edges. The source function is independent of the omitted coordinates and remains increasing. No enumeration of the $`4^m`$ possibilities is needed to construct any gate or constant. For smaller coin counts see [the chain construction](chains.md).

## Why the three-block lower bound is consistent

For a fixed tape let $`r=G`$. Then $`r+Y=A+C`$ counts the two odd cuts. At scores $`1,3,5`$ the corresponding NOT probabilities are $`0,L/H,2L/H`$. On moving to $`2,4,6`$ the increases in the numerators are $`L,L,L+1`$. The earlier extraction would require **at least** $`H-2L=L+1`$ for **each failed comparison** on a private block. With (2), the first two yes counts reach the integer threshold precisely because of the additional $W$ words. The positive aggregate comparison that succeeds in extracting one block can cost order $H$ copies of the DAG. It cannot be charged to one frozen copy. The large tape length makes that compatible with a large positive lower bound.

In particular this result does not eliminate a deterministic NOT on increasing outputs. It supplies an implementation in the [random-input model of Morizumi](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=1) at the exact pointwise success requested. The [extension](conversion.md) addresses other NOT budgets and arbitrary external laws.
