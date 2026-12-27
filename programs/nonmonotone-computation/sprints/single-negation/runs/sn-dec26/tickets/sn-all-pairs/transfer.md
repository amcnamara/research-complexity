# One law for all raw pairs

Consider a total increasing bit $`f(x)=H(x,\neg G(x))`$ on $n$ raw inputs, with positive $H,G$ and $B$ binary gates counted jointly. Count one further unary NOT. Let $h$ be the positive continuation size with the NOT output treated as a leaf. Use unrestricted nonuniform binary AND/OR DAGs with free constants, raw inputs, wires and fan-out. A law chooses an entire positive vector independently of the input and the tested pair. Every physical gate in that vector is charged once. The required probability is marginal at **each** pivot and pair, with all other coordinates pinned arbitrarily.

For $`r\ge2`$ define

```math
g_r=\frac{\lfloor r^2/4\rfloor}{r(r-1)},\qquad
b_r=\frac12+g_r=
\begin{cases}
3/4+1/(4(r-1))&r\text{ even},\\[0pt]
3/4+1/(4r)&r\text{ odd}.
\end{cases}
\qquad (1)
```

We give a maximum-cost bound at $`b_n`$ for the original source and a mean-cost transfer just above $`b_d`$ on a new instance with $`2d-1`$ added inputs. Both gains are of order the inverse number of inputs. For fewer than two inputs there is no pair test.

## From independent choices to balanced choices

Identify words with sets of coordinates. Write $`A(x)=H(x,0)`$, $`D(x)=H(x,1)`$ and $`W=\{x:A(x)=0,\ D(x)=1\}`$. At pivots $`x\in W`$, comparable words of $W$ agree on $G$ because $`G=\neg f`$ there and both $G$ and $f$ are increasing.

Use the [individual replies](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/colors.md). Split the $n$ positions into two parts $U,V$ and set

```math
T_i(x)=A(x\cup\{i\})\quad(i\in U),\qquad
T_i(x)=D(x\setminus\{i\})\quad(i\in V).
\qquad (2)
```

At a pivot, replacing a bit by the indicator of a zero signal can only insert it in $U$ and only delete it in $V$. An individual insertion leaves $`A=0`$ and an individual deletion leaves $`D=1`$. If at most one change of each kind occurs, the intersection and union of the original word with its image are comparable pivots enclosing the image. The guard is unchanged by positivity.

At a fixed pivot and pair, double insertion is possible only with both bits absent, double deletion only with both present. At most one of these two risks applies. Independent fair choices of parts give failure probability at most $`1/4`$. Instead choose a uniform partition with sizes $`\lfloor n/2\rfloor,\lceil n/2\rceil`$ and randomize which side is called $U$ by a fair swap. The probability that the pair lies wholly in the risky part is

```math
\frac{\binom{\lfloor n/2\rfloor}{2}+\binom{\lceil n/2\rceil}{2}}
{2\binom n2}=1-b_n .
```

This proves success at least $`b_n`$, with at most $`nh\le nB`$ gates on every draw. Each reply uses at most one frozen copy of the continuation. No enumeration of outside labels enters this circuit.

**Control for this rule alone.** For $`n\ge12`$ take two disjoint six-element blocks, with threshold-three indicators $a,b$ on them. Put $`K=[|x|\ge7], L=[|x|\ge5]`$, and use

```math
G=K\lor(b\land L),\qquad
H=K\lor(a\land b)\lor((a\lor b)\land L\land z).
```

The answer is $`K\lor(a\land b)\lor(a\land L)`$, increasing. For each pair choose a five-set avoiding it, with four elements from the first block and any fifth. This is a low pivot. Either singleton insertion still has $`A=0`$ but the two together activate $K$. Conversely take the pair and four further elements of the second block. This is a high pivot of weight six. Either singleton deletion leaves $`D=1`$ but the two together kill $L$ and hence $G$.

Thus every pair has a test failing whenever both positions are in $U$ and one failing whenever both are in $V$. At each fixed partition the average failure over these $`2\binom n2`$ tests is minimized by balanced part sizes, hence at least $`1-b_n`$. Averaging over partitions gives the same worst-test lower bound. This only limits (2). Broadcasting the displayed positive answer is a cheap perfect redesign.

## A transfer against arbitrary laws

For any original data source add $`m=2d-1`$ tag inputs $t$ with $`d\ge2`$. Take $`K=[|t|\ge d+1]`$, $`L=[|t|\ge d-1]`$ and use the [single guard construction](https://github.com/amcnamara/research-complexity/blob/68d862fbb9f14c33482534bfa714cb8c1caa25df/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-random-pairs/converse.md#same-success-parameter-in-both-directions) with these thresholds.

```math
\begin{aligned}
G'(x,t)&=K\lor(G(x)\land L),\\[0pt]
H'(x,t,z)&=A(x)\lor K\lor(D(x)\land L\land z),\\[0pt]
H'(x,t,\neg G'(x,t))&=A(x)\lor K\lor(f(x)\land L).
\end{aligned}
\qquad (3)
```

The total identity follows by splitting on $K,L$ and proves monotonicity of the answer. Pivots are exactly data pivots with tag weight $`d-1`$ or $d$. At them $`G'=G(x)`$. The input count is $`N=n+m`$, and the binary count is at most $`2B+m(m+1)+6`$ plus one separate unary NOT. Keep the original guard cone and freeze the remaining gates twice. Compute all prefix thresholds with at most two gates per positive rank in each prefix by updating each rank from that rank and the preceding one. Six gates suffice for the combinations in (3).

Let any input-independent law of mean joint price $u$ succeed with probability at least $p$ on each pivot and pair. Only a subset of the required tests will be used. Independently choose a uniform inclusion

```math
X\subset Y=X\cup\{i\},\qquad |X|=d-1,\quad |Y|=d .
```

This is an edge of a bipartite graph regular of degree $d$ on both sides. Output the single positive signal $`T_i(x,X)`$ of the chosen vector, with the tag constants $X$ plugged in. The choice of signal and all constants is made before seeing the data. This costs at most $u$ in mean and respects any maximum cap.

**Low data pivot.** Fix $X$ and in one draw let $z$ count the zero signals on its $d$ absent positions. Any two zeros tested together insert both bits, activating $K$ at weight $`d+1`$. Thus $`\mathbb E[z(z-1)]\le(1-p)d(d-1)`$ by summing the ordered pairs' failure probabilities.

**High data pivot.** Fix $Y$ and instead let $z$ count the one signals on its $d$ present positions. Any two ones together delete both bits, killing $L$ at weight $`d-2`$. The same inequality follows. Moreover $`T_i(x,X)\le T_i(x,Y)`$ by positivity of the same circuit in every tag input. Thus the sampled signal's false positive probability is at most the expected fraction of ones at $Y$.

In either count, use $`z(d-z)\le\lfloor d^2/4\rfloor`$. Therefore

```math
(d-1)\mathbb E z\le \mathbb E[z(z-1)]+\lfloor d^2/4\rfloor,\qquad
\mathbb E[z/d]\le 1-p+g_d .
\qquad (4)
```

Conditioning on either endpoint leaves the changed position uniform over its incident edges. Thus on every data pivot the sampled positive bit predicts $`f(x)=\neg G(x)`$ with success at least $`p-g_d=1/2+p-b_d`$. This argument does not require a good draw simultaneously on many tests. It uses the exact guard of (3), the supplied law's marginal guarantees and positivity, allowing any redesign of the vector.

## Exact extraction at vanishing excess

More generally let $`\gamma\gt0`$ be any guaranteed advantage over $`1/2`$ in such a positive prediction on every original pivot. Take

```math
J=\left\lceil\frac{n+1}{\gamma^2}\right\rceil,\qquad
S_0(f)\le h+2Ju+D(J),\qquad
D(J)=2^k k(k+1)/2,\quad k=\lceil\log_2 J\rceil .
\qquad (5)
```

Indeed sample $J$ independent predictions. By [Hoeffding's inequality, Theorem 1](https://doi.org/10.1080/01621459.1963.10500830) and a union bound, the probability that at least half are wrong anywhere on the pivotal set is at most $`2^n\exp(-2J\gamma^2)\lt1/2`$. By Markov's inequality the probability of cost above $`2Ju`$ is at most half, also valid for zero mean. Fix a list avoiding both events. Sort its bits with a [positive bitonic network](https://github.com/amcnamara/research-complexity/blob/68d862fbb9f14c33482534bfa714cb8c1caa25df/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-random-pairs/support.md#inverse-polynomial-excess-with-no-support-restriction) of cost $`D(J)`$, padding with zeros and reading the rank for majority of the original list. Feed that bit once into the continuation with free fan-out. Off the pivot set either bit works. With maximum price $V$ the term $`2Ju`$ may be replaced by $`JV`$.

In particular, fix **any** $`c\gt1/2`$. Suppose all sufficiently long $N$-input sources admit polynomial mean price in their full size and input length with success at least $`3/4+c/N`$. Choose $d$ with

```math
d-1\ge \frac{n+1}{2(c-1/2)}
```

by rounding up and increasing by a fixed constant if needed. Since $`N=2(d-1)+n+1`$, we have $`N/(4(d-1))\le 1/2+(c-1/2)/2`$. The prediction advantage in (4) is at least $`(c-1/2)/(2N)`$. All parameters of (3) and (5) are polynomial in $`n+B+1`$. The argument therefore gives a single polynomial bound for exact last-NOT deletion. A fixed success above $`3/4`$ certainly suffices. For fixed excess one can even choose $d$ constant with $`b_d`$ strictly below the proposed success.

Conversely an exact positive circuit computing the answer supplies a perfect vector on **every** pair by broadcasting it everywhere. At a low pivot this permits only deletions and at a high pivot only insertions. Hence the universal fixed-excess question, with either polynomial mean or polynomial maximum, is equivalent to polynomial exact deletion. The transfer gives no unconditional lower bound. The construction (2) attains an inverse-length excess with leading constant $`1/4`$. The open interval of constants between the constructive and transfer bounds is not resolved by (4).
