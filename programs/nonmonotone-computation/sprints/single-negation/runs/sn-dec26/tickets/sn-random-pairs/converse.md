# What an improvement on eight ninths buys

This converse allows **every** law on positive vectors. Only one supplied guard is ever tested. Different test inputs need no simultaneous success.

## Same success parameter in both directions

Fix an increasing bit $`f(x)=H(x,\neg G(x))`$ with positive $H,G$ and $B$ joint binary gates, including the guard. Use [the same costs and pivots](construction.md#when-does-a-pair-need-protection). Set

```math
0\le\varepsilon\le\frac19,\qquad
p=1-\varepsilon,\qquad
q=\frac{1-6\varepsilon}{1-3\varepsilon}.
\qquad (5)
```

These parameters invert [equation (1)](construction.md). Let $`P_q`$ be the minimum cost of a positive law predicting $f$ with probability at least $q$ at each data pivot. As for deterministic replacement, the positive law for $f$ on the full cube costs between $`P_q`$ and $`P_q+h`$, since feeding one shared prediction into $H$ is always correct off the pivotal set.

Use the [four-tag construction, (11)–(12)](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/boundary.md#a-direct-price-comparison). For four fresh tag inputs $t$ put $`K=[|t|\ge 3]`$, $`L=[|t|\ge 1]`$ and define

```math
\begin{aligned}
G'(x,t)&=K\lor(G(x)\land L),\\[0pt]
H'(x,t,z)&=A(x)\lor K\lor(D(x)\land L\land z),\\[0pt]
H'(x,t,\neg G'(x,t))&=A(x)\lor K\lor(f(x)\land L).
\end{aligned}
\qquad (6)
```

The last identity proves total monotonicity. Pivots are precisely the original data pivots with tag weight one or two. There the guard is $G(x)$ and the answer is $f(x)$. There are $`n+4`$ inputs and at most $`2B+14`$ binary gates plus one NOT. Retain the guard cone once and freeze the remaining source gates twice. Eight gates suffice for both thresholds using the AND and OR on each half, and six combine signals. The new continuation size $`h'`$ is at most $`2h+12`$.

Let $`Q_p`$ be the minimum joint vector price at success $p$ on all six pairs of tags with arbitrary data and tag pins. With either **mean** on both sides or **maximum** on both sides,

```math
Q_p\le P_q+20h'+92,\qquad P_q\le 28Q_p+371.
\qquad (7)
```

The first inequality uses (1) on (6) with the original predictor ignoring the tags. For the second, take any law meeting the tests. The rest of the argument uses its actual draws, regardless of their correlation across inputs or the number of distinct circuits. These prices can be taken over finite supports for existence questions. For fixed input length there are finitely many Boolean tables, and pooling each at its cheapest positive realization preserves all tests.

## A score with a sharp error budget

Fix an original data pivot $x$. For one draw of the whole vector $T$ define a four-row array of twelve bits and two counts

```math
\begin{aligned}
b_{ki}&=T_i(x,\{k\})\quad(i\ne k),\\[0pt]
s&=\sum_{k}\sum_{\{i,j\}\subseteq R\setminus\{k\}}(b_{ki}\lor b_{kj}),\\[0pt]
r&=\sum_{\{i,k\}\subseteq R}b_{ki}b_{ik}.
\end{aligned}
\qquad (8)
```

Here $R$ denotes the tag positions and both inner pair sums count unordered distinct pairs. In a row with $d$ ones the number of successful ORs is $`0,2,3,3`$ for $`d=0,1,2,3`$, respectively, and is at most $`d+1`$. The total number of ones is at most $`6+r`$, since every unordered pair contributes at most one plus its product. Therefore

```math
s\le 10+r .
\qquad (9)
```

* On a **low** pivot $`G(x)=0`$, a missing OR in (8) means both endpoints would be inserted at singleton tag $`\{k\}`$. Then $K$ fires. The corresponding pair test failed, so $`\mathbb E[12-s]\le12\varepsilon`$.
* On a **high** pivot $`G(x)=1`$, every product in $r$ equal to one forces both signals to be one at the tag pair $`\{i,k\}`$ by positivity. Testing that pair removes both tags and kills $L$. Each such test can fail with probability at most $`\varepsilon`$, so $`\mathbb E[r]\le6\varepsilon`$.

We may sum these marginal bounds because the same law applies at all sites. Thus $`\mathbb E[s]`$ is at least $`12-12\varepsilon`$ at a low pivot and at most $`10+6\varepsilon`$ at a high pivot. Both endpoints are $`32/3`$ at $`\varepsilon=1/9`$. A random choice of one of the twelve ORs already gives an expectation gap of $`3(p-8/9)/2`$ above the endpoint.

## Preserving the exact parameter

Use one shared draw of $T$ at the four singleton settings. Choose uniformly between the positive tests $`[s\ge11]`$ and $`[s\ge12]`$. Conditional acceptance is $`a=\max(0,(s-10)/2)`$. Then $`1-a\le(12-s)/2`$ and $`a\le r/2`$ by (9). Average acceptance is at least $`1-6\varepsilon`$ on low pivots and at most $`3\varepsilon`$ on high pivots. Give this trial weight one and constant one weight $`3\varepsilon`$, normalizing by the sum. Correctness at every pivot is now at least

```math
t_0=\frac{1-3\varepsilon}{1+3\varepsilon},\qquad
q=\frac{3t_0-1}{2t_0}.
\qquad (10)
```

Take the majority of seven independent trials. By monotonicity in the seven correctness probabilities, its success is at least that of seven independent bits with common correctness $`t_0`$. To verify the latter reaches $q$, write $`v=2t_0-1\in[0,1]`$. Twice the binomial majority probability minus one equals

```math
\frac{v}{16}(35-35v^2+21v^4-5v^6).
```

The target $`2q-1`$ is $`2v/(1+v)`$. After factoring, the required nonnegativity follows from

```math
\begin{aligned}
&(1+v)(35-35v^2+21v^4-5v^6)-32\\[0pt]
&\quad=(1-v)(3+38v+3v^2-32v^3-11v^4+10v^5+5v^6)\ge0 .
\end{aligned}
```

Indeed $`38v\ge 32v^3+6v^4`$ and $`3+3v^2\ge6v^4`$.

A trial uses four copies of the same vector with tag constants and twelve ORs. To count zero or at most one failure, start with the first bit and constant one as two flags. For each next bit $b$ update the flags to $`u\land b`$ and $`u\lor(w\land b)`$ from their old values $u,w$. This costs at most 33 more gates. The threshold choice uses the designated flag directly. The seven-way majority uses at most $`2\cdot7\cdot4=56`$ gates by updating all positive thresholds through four as the bits arrive. Thus seven trials use at most $`28Q_p+7\cdot45+56`$ gates with a maximum cap. For means apply linearity to the same count, charging even trials that could be skipped. This proves (7).
