# Seven binary tests suffice for four labels

**Claim.** At every supplier budget $`p\ge0`$ and triangular bound $`R\ge1`$,

```math
W(R,1,p)\le W(R,2,p)\le 7W(R,1,p).
```

Consequently the [binary bound at the assigned revision](https://github.com/amcnamara/research-complexity/blob/ff9cd4c134f0126ebac0e2b66bdcd3a82ecc09f2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-fraction/proof.md) implies $`W(R,2,\lfloor\delta R\rfloor)=\Theta_\delta(1)`$ for each fixed $`0\lt\delta\lt1`$. The comparison itself is independent of the proof of the binary bound.

## Model and general comparison

Let $`b\ge1`$ be an integer. Write $L$ for the set of $`K=2^b`$ labels, padding unused labels arbitrarily. On finite alphabets the legal triples form a nonempty set given by $`P(x,z)\land Q(y,z)`$. On these triples the Boolean answer satisfies

```math
f(x,y,z)=D_1(y,z)=D_2(\beta(x,y),z),\qquad \beta(x,y)\in L.
```

The triangular length of $P$ is the greatest length of a list $`(x_i,z_i)`$ with $`P(x_i,z_i)`$ for all $i$ and $`\neg P(x_i,z_j)`$ for $`i\lt j`$. Among tasks with length at most $R$, let $`W(R,b,p)`$ be the supremum of the minimum $q$ for an exact deterministic chain $`D(B(A(x),y),z)`$. The supplier message and observer report have fixed lengths $p$ and $q$ bits, with padding allowed. Public maps and local computation are free. The reader sees just the report and question. This is the [private model](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/endpoint.md).

For all these integer parameters,

```math
\max\{b,W(R,1,p)\}\le W(R,b,p)
\le \left(2^{2^b-1}-1\right)W(R,1,p). \qquad (1)
```

One may embed any binary task by padding the label. For the other lower bound, take one supplier and all questions legal. The observer holds a free $b$-bit word. The reader specifies a position and asks for its bit. Use the word as the separate label. Every two words differ on a common question, forcing distinct reports for every supplier map. The triangular length is one. This also rules out a constant independent of growing $b$.

## One binary task, one supplier map

Suppose a finite nonempty family of tests $`t:L\to\{0,1\}`$, indexed by $T$, suffices in the following sense. For each question the decoder column has a factorization

```math
D_2(l,z)=g_z(t_{j(z)}(l))\quad(l\in L)
```

with $`j(z)\in T`$ and a unary Boolean map $`g_z`$. The choices depend only on $z$ and public descriptions. The [projection argument](https://github.com/amcnamara/research-complexity/blob/f5eb9646ebb56e8d87825124c066cc4cdab93c94/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-triangular/controls.md#why-a-collection-of-binary-comparisons-loses-a-factor) uses coordinate projections as tests. The same argument works for arbitrary predicates on labels.

Make one new task on $`X,Y\times T,Z`$ by keeping $P$ and setting

```math
\begin{aligned}
Q'((y,i),z)&=Q(y,z)\land i=j(z),\\[0pt]
D'_1((y,i),z)&=D_1(y,z),\\[0pt]
\beta'(x,(y,i))&=t_i(\beta(x,y)),\\[0pt]
D'_2(e,z)&=g_z(e).
\end{aligned}
```

Every legal triple lifts by choosing $`i=j(z)`$. Hence the task is nonempty, retains the triangular bound and has the required two separate descriptions with a one-bit label. Indeed the factorization gives equality on every lifted triple. The observer in this auxiliary problem has the index in its input. Its separate encoder does not see $z$.

Apply the binary guarantee **once** to this entire task. Obtain a supplier map $A$ with $p$ bits and maps $`B',D'`$ with report length $`q'\le W(R,1,p)`$. Use that same $A$ in the original task. In a public fixed order send

```math
B(a,y)=\big(B'(a,(y,i))\big)_{i\in T},\qquad
D((m_i)_{i\in T},z)=D'(m_{j(z)},z).
```

On every legal triple the selected coordinate is exactly the report for its legal lift. The observer computes all coordinates without knowing the question. The reader needs neither a supplier header nor a transmitted index. All supplier classes share the same report alphabet and decoder. The price is $`|T|q'`$ bits even if some coordinates are unused. Separate applications of the binary bound could choose incompatible supplier maps.

## Counting the tests

Choose a base label $`l_0`$. Take as tests all nonzero Boolean functions on $L$ vanishing at $`l_0`$. For each $z$ set

```math
s_z=D_2(l_0,z),\qquad t_z(l)=D_2(l,z)\oplus s_z.
```

If $`t_z`$ is nonzero, select it and take $`g_z(e)=e\oplus s_z`$. For a constant column select any fixed test and take $`g_z(e)=s_z`$. Such a test exists because $`K\ge2`$. This proves (1) since the other $`K-1`$ entries are free and we discard the all-zero test. One may keep just the distinct nonzero normalized columns present, with no report at all if every column is constant.

For four labels there are four splits of one against three and three splits into pairs. Seven tests are necessary for a universal library with this **single test per column** requirement. A nonconstant column must equal the selected test or its complement, the only two nonconstant unary postprocessings. All splits occur together by taking one supplier, the observer input equal to its label and all Boolean functions of that label as legal questions. The chain can send the label in two bits there. Thus the test count by itself gives no factor-seven lower bound for arbitrary chains.

## A four-way conflict with exact optimum

Specialize the [endpoint family](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/endpoint.md) to one row and four labels. Take $`X=Z=L=\{0,1,2,3\}`$, $`Y=L\cup\{\ast\}`$, $`P(x,z)=[x\ne z]`$ and $Q$ always true. Set

```math
D_1(y,z)=[y=z],\quad D_2(l,z)=[l=z],\quad
\beta(x,y)=
\begin{cases}
y & y\in L,\\[0pt]
x & y=\ast .
\end{cases}
```

These answers agree on legal inputs. The triangular length is two. A first supplier misses only one question, so at most one later question can occur. The pairs $`(0,1),(1,0)`$ attain the bound.

For $`y=\ast`$ the four required sets of labels are $`L\setminus\{z\}`$. Every three share a label and the four have empty intersection. For distinct labels $h,k$, the questions distinguishing them are $h,k$ themselves. On just those questions the zero answer still admits both other labels. In general, an empty intersection has a witness of size at most $K$ by choosing one question excluding each label. This example attains that size. The reduction bypasses a split on these witnesses.

With $`p\le1`$ some supplier class contains two different suppliers. Their union admits all questions. For the fixed message of that class, the five observer inputs require the zero vector and the four unit vectors. Two different vectors differ on a question legal for a member of the class with either input. Thus five reports are necessary, and sending the observer input takes three bits. With $`p\ge2`$ send $x$, then $`\beta(x,y)`$. Fixing any one supplier leaves four distinct vectors on its three legal questions, so two report bits are optimal. This accounts for every supplier partition, including the budgets $`p=\lfloor2\delta\rfloor`$ in the question.
