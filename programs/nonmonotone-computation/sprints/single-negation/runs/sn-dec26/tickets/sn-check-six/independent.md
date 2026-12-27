# Simultaneous two-bit replacements at every pivot

I derived the following check from the assigned statement before opening the source proof. The first argument uses the continuation alone. The second uses monotonicity of the **same** vector between different settings of four fresh inputs.

## Model

Let $`G,H`$ be positive circuits and $`f(x)=H(x,\neg G(x))`$ increasing on the whole cube. Write $`A(x)=H(x,0)`$, $`D(x)=H(x,1)`$ and $`W=\{x:A(x)=0,D(x)=1\}`$. Then $`A\le f\le D`$. At a pivot $`x\in W`$ the guard $G$ equals $`1-f`$. At any word the answer is $A$ if the guard is one and $D$ otherwise.

A vector of positive outputs is evaluated at the original input. For each tested edge we simultaneously replace its two coordinates by the complements of their outputs, leaving every other coordinate unchanged. The complements used in the test are part of the specification. We count all physical binary AND and OR gates in the vector once jointly. Constants, raw inputs, depth, wires and reuse are free. The one NOT belongs to the source.

## A sufficient test at one edge

Use sets for bit supports. For any set of positions $J$ put

```math
a_J(x)=A(x\cup J),\qquad d_J(x)=D(x\setminus J).
```

Write $`a_i,d_i,a_{ij},d_{ij}`$ for singletons and pairs. Each expression uses one positively wired copy of the continuation with the NOT output fixed. It costs at most $h$ binary gates, including all internal gates it uses, even those shared with the guard.

At a pivot we have

```math
x_i=1\ \Longrightarrow\ a_i=0,\qquad
x_i=0\ \Longrightarrow\ d_i=1,\qquad a_i\le d_i.
```

It suffices that all active vertices satisfy $`a_i\le T_i\le d_i`$ at every pivot, and that on every edge the following two implications hold there.

```math
\begin{aligned}
 x_i=x_j=0,\quad a_{ij}=1 &\ \Longrightarrow\ T_i\lor T_j=1,\\[0pt]
 x_i=x_j=1,\quad d_{ij}=0 &\ \Longrightarrow\ T_i\land T_j=0.
\end{aligned}
\qquad (1)
```

To see this, let $y$ be the updated word and suppose the guard rises from zero to one. The original answer is one. At $`x\cup y`$ the guard and the answer are both one, so $`A(x\cup y)=1`$. If there were no rises of raw bits this would contradict $`A(x)=0`$. A single rise at $i$ would give $`a_i=1`$ and $`T_i=0`$. Two rises violate the first line of (1).

If the guard falls from one to zero, the original answer is zero. At $`x\cap y`$ the guard and the answer are zero, so $`D(x\cap y)=0`$. No falls contradict $`D(x)=1`$, one fall gives $`d_i=0,T_i=1`$ at the falling coordinate, and two falls violate the second line. This argument includes a rise and fall on different endpoints. There is no assumption of comparability between $x$ and $y$.

## Every simple graph with at most five edges

If edge $`ij`$ is assigned to endpoint $i$, use

```math
T_i=d_i\land a_{ij}. \qquad (2)
```

The singleton inequalities follow from $`a_i\le a_{ij}`$ and $`a_i\le d_i`$. On two zeros $`d_i=1`$. On two ones $`a_{ij}=A(x)=0`$. Thus (2) supplies both edge implications by itself. An unassigned vertex can use $`a_i`$.

Assign each leaf its unique remaining edge and remove that edge, repeating while possible. Disregard isolates at each step. The remaining graph has minimum degree at least two if nonempty. Its vertex count is then at most its edge count, at most five. If these counts are equal every vertex has degree two, and cycling around each component assigns one edge per vertex. If the vertex count is smaller, simplicity leaves only four vertices with five edges. A simple graph on at most three vertices cannot have more edges than vertices. This last possibility uses up the entire original edge budget. Removed vertices keep their earlier assignments. All rules together cost at most $`m(2h+1)`$ in the cases dealt with by (2), where $m$ counts originally nonisolated vertices. The empty graph costs zero.

### Four vertices with five edges

Name the two degree-three vertices $`u,v`$ and the two nonadjacent vertices $`b,c`$. Use

```math
\begin{aligned}
 T_u &= d_u\land a_{uv},\\[0pt]
 T_v &= d_v\land(a_v\lor x_u),\\[0pt]
 T_i &= d_i\land\left(a_{iu}\lor(a_{iv}\land d_{iu})\right)
                  &&(i\in\{b,c\}).
\end{aligned}
\qquad (3)
```

Each singleton inequality holds. In particular, $`a_{iu}\ge a_i`$ supplies the lower bound at a tip. Formula (2) handles the central edge. For $`iu`$ on two zeros the term $`a_{iu}`$ suffices. On two ones that term is zero, and $`d_{iu}=0`$ also kills the second term.

For $`iv`$ on two zeros with $`a_{iv}=1`$, if $`x_u=1`$ then $`T_v=1`$. Otherwise $`d_{iu}=D(x)=1`$ gives $`T_i=1`$. On two ones, $`x_u=0`$ gives $`T_v=0`$, while $`x_u=1`$ forces $`a_{iu}=a_{iv}=0`$. This checks both edges incident to each tip with the same center outputs.

Even charging separate copies at every occurrence, the costs of the two centers and each tip are at most $`2h+1,2h+2,4h+3`$, respectively. Their sum $`12h+9`$ is at most $`4(4h+3)`$. Thus in all cases the joint minimum is at most $`m(4h+3)`$. The rules are positive on the entire input cube. The graph determines them once, before any outside positions are fixed.

## Four fresh inputs

Set $`K=[|t|\ge3]`$ and $`L=[|t|\ge1]`$ on the four new positions. For the assigned guard and continuation,

```math
\widehat G=K\lor(G\land L),\qquad
\widehat H(x,t,z)=A\lor K\lor(D\land L\land z).
```

Substitution of the complemented guard gives the following table.

| Fresh weight | Guard | Lower cofactor | Upper cofactor | Answer |
| --- | --- | --- | --- | --- |
| $0$ | $0$ | $A$ | $A$ | $A$ |
| $`1,2`$ | $G$ | $A$ | $D$ | $f$ |
| $`3,4`$ | $1$ | $1$ | $1$ | $1$ |

Equivalently the answer is $`A\lor K\lor(L\land f)`$, increasing on the full product. The new pivots are exactly $`W\times\{t:|t|\in\{1,2\}\}`$.

In one copy of the original binary network fix the old NOT output to zero, keeping the whole guard and obtaining $A$. In a second copy fix it to one for $D$. This works even for arbitrary overlaps, with at most $`2B`$ physical binary gates. Split the four bits into two pairs. Compute their two ORs $`p,q`$ and two ANDs $`r,s`$, in corresponding order. Then $`L=p\lor q`$ and $`K=(r\land q)\lor(p\land s)`$ take four more gates. These eight gates are shared. Add two gates for the new guard, one unary NOT on it, and four binary gates for the continuation. Total binary size is at most $`2B+14`$.

## Recovering the old answer on the old pivots

Let $P$ be the least positive size agreeing with $f$ on $W$, and $`Q_6`$ the least joint size for the six fresh pairs at all new pivots. These minima allow arbitrary redesign.

For the upper bound on $`Q_6`$, route a single circuit attaining $P$ to every output. On a true original pivot the fresh replacements are zeros and can only decrease the guarded word, whose guard is already zero. On a false original pivot the replacements are ones and the guard is already one. This proves $`Q_6\le P`$ with all other bits free.

For the other direction fix an arbitrary valid vector. Form a table with the diagonal unused, where $`e_i`$ is the singleton fresh word at $i$.

```math
M_{ij}(x)=T_j(x,e_i)\quad(i\ne j).
```

* On a true pivot $G=0$. If row $i$ has zeros at two other columns $`j,k`$, replacing that pair raises the fresh weight from one to three. The guard would rise. Thus each row has at least two ones.
* On a false pivot $G=1$. If $`M_{ij}=M_{ji}=1`$, both outputs are one at the common fresh doubleton $`e_i\cup e_j`$ by monotonicity. Replacing that pair yields the empty word and lowers the guard. Hence at most one direction of each unordered pair is one. The table has at most six ones, whereas two per row require eight.

Take the AND of the four row majorities. This gives a positive circuit agreeing with $f$ on $W$. Four restricted copies of the entire vector suffice, sharing within each row. The three-bit majority $`(a\land b)\lor(c\land(a\lor b))`$ costs four gates. Three further ANDs give

```math
Q_6\le P\le 4Q_6+4\cdot4+3=4Q_6+19. \qquad (4)
```

Empty pivot sets give zero for both minima. No outside word was selected as a promise. The extraction used the vector on distinct settings of the fresh inputs and leaves every data bit as a free input. The comparison is independent of any hardness hypothesis.
