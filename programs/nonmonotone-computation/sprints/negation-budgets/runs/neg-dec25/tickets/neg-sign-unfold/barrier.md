# A barrier to unfolding a guard through positive branch queries

**SIGN · reuse · candidate.** For every nonconstant increasing outer function $H$ with a polynomial positive DAG we construct a polynomial positive DAG guard $G$. For this family the following are equivalent.

* There is a common lift of the type below with polynomially many ports and branch queries and a polynomial positive formula at its single NOT.
* $H$ has polynomial positive formula size.

Necessity only uses a small set of simple test sources. The lifted positive branches and the substitution can have unlimited positive processing between queries. In particular [undirected connectivity](#the-shared-guard-and-a-control) gives a counterexample to **every common lift in this model**. The argument makes no assumption on how a positive circuit for the lifted output would subsequently be found. The proof does not apply to a lift chosen after inspecting each branch circuit separately.

## Model

Use one total Boolean output. A positive gate is a binary AND or OR, constants and input wires are free, and fan-out and depth are unrestricted. A formula counts every occurrence in a tree. With one charged shared NOT of an increasing guard $G$, freezing the wire at all uses gives positive branches $`A\le B`$. The source output is

```math
F=A\lor(B\land\neg G).
```

Require $F$ increasing on the entire independent input cube. The gate charge for a source includes $G$, the NOT and all its consumers.

Fix $G$ and a common source size cap. The following data are the same for all admissible branch pairs under that cap.

1. There is a positive encoding of the source inputs into $p$ independent ports, including any raw inputs needed. On return, substitute those positive DAGs simultaneously into a positive circuit for the lifted output. The encoder itself can call the supplied branches.
2. There is a positive formula $W$ on the ports. This formula uses port variables and constants only. It is the input to the **only** NOT. Other uses of its uncomplemented value are allowed.
3. Freeze this lifted NOT to get two positive computations $`D_0,D_1`$ on the ports. When $`W(z)=i`$ the lifted output is $`D_{1-i}(z)`$. Every lifted output must be increasing on **all** port words. On the encoding it must agree with the original output. No equality of the two guards on the encoding is assumed.

Each of the three positive computations (encoding and two frozen computations) may have up to $Q$ calls, in acyclic order. A call asks $A$ or $B$ on an entire word obtained positively from the input and earlier replies. We can also give each call both replies. Every positive computation between calls can depend arbitrarily on $G$. Branch access is by these replies only. The wiring, including $W$, is fixed before the particular pair is supplied. Even nonuniform choices of that wiring are covered. In the lower bound we can allow the three computations separately, without demanding that the two frozen computations could arise from one circuit, or that their values are ordered.

A real polynomial-size transformation in this model has polynomial $Q$ since positive circuits for calls can be copied and shared. For the impossibility direction we charge just $Q$, $p$ and the size of $W$, giving the other positive gates away. For sufficiency all gates will be paid.

## Constructing the guard

Write $d$ for the number of outer variables. Take $`k=d\ge2`$, $`M=dk^2`$, $`q=4M^2`$, and $`N=Mq=4d^9`$. In every cell of $q$ distinct bits put the threshold $`\tau`$ at $`q/2`$. There is a separate square array of cells for each outer variable. Use

```math
G(x)=H(g_1(x),\ldots,g_d(x)),\qquad
g_e(x)=\bigvee_{r=1}^k\bigwedge_{j=1}^k \tau(x_{e,r,j}).
\qquad (4)
```

All $N$ inputs are independent. A positive DAG uses $`O(Mq^2+M)`$ gates by prefix counting and aggregation, plus the positive DAG of $H$. If $H$ uses all variables essentially, so does $G$, by fixing all other factors at the appropriate neutral values.

Use the [ordered words](ports.md#sampling-and-statement) $`X=X(a')\subseteq Y=Y(b')`$. Every cell of $X$ has one present position and every cell of $Y$ has one absent position. Thus $`G(X)=0`$, $`G(Y)=1`$. For any such $X$ and $Y$ take two different tests

```math
f_X(w)=[X\subseteq w],\qquad f_Y(w)=[w\not\subseteq Y].
```

Use the legal pair $`A_f=G\land f`$, $`B_f=G\lor f`$ in each test. The switched output is exactly $f$. Each source needs at most the cost of $G$ plus $`N+4`$ gates, paying for the one shared NOT and the switch. In particular the tests themselves have small positive formulas. One cap covers every choice of the words.

## What an ordered comparison costs

Run a common positive computation on ordered inputs using the $X$ test below and $Y$ test above. If the outputs are not ordered there is a first call with an answer one below and zero above. Before this call the replies and hence the query words are ordered. Denote these words by $`u\subseteq v`$. A drop on $A$ forces $`G(u)=1`$ and $`u\subseteq Y`$. A drop on $B$ forces $`G(v)=0`$ and $`X\subseteq v`$. Indeed in either case $`X\subseteq u\subseteq v\subseteq Y`$.

Use the two elementary estimates below with

```math
\theta=\frac{q}{2(q-1)}\le\frac23 .
```

* If a query $u$ is fixed and the omissions in a set of cells are independent uniform letters outside the corresponding singletons of $X$, each threshold-true cell there has probability at most $`\theta`$ of fitting in $Y$. Thus a full true row in those cells costs at most $`\theta^k`$.
* If a query $v$ is fixed and the singletons in a set of cells are independent uniform letters outside the corresponding omissions of $Y$, each threshold-false cell there has probability at most $`\theta`$ of containing its singleton. A false array has a false cell in every row. Choosing one such cell per row gives the same $`\theta^k`$ bound.

The relevant array and cells can be chosen from the fixed query. No union over all rows or arrays is needed. Take probabilities of the necessary conditions at each site without conditioning on whether earlier sites dropped. In particular, a lower query during encoding is fixed given $X$ alone, including all its earlier local replies. An upper query is fixed given $Y$ alone. Under the uniform ordered law each opposite word has exactly the independent conditional letters required. A true $G$ has a true array, and a false $G$ a false array. Therefore with $L$ the encoding in the $X$ test at $X$, and $U$ the encoding in the $Y$ test at $Y$, we have

```math
\Pr[L(a')\not\le U(b')]\le 2Q\theta^k .
\qquad (5)
```

This is the source of the small order error allowed in [the interpolation lemma](ports.md). If the encoder simply computes raw inputs and gate values of $G$, there is no order error.

## Turning the lifted formula into a formula for the outer function

Take the seed $`(a,b)`$ and resampling for any fixed $t$ as in [the lemma](ports.md). The lower and upper maps of letters used in (5) are defined separately on all possible words of their respective types. We obtain

```math
L(a')\le P_{a,b}(t)\le U(b')
\qquad (6)
```

except with the probability in (2). Write $`z=P_{a,b}(t)`$. On (6), monotonicity of each lifted output and its specified diagonal value imply that **at this same port word** the $X$ test accepts and the $Y$ test rejects. The two comparisons below use more than this common evaluation.

**If $`H(t)=1`$ and $`W(z)=0`$**, the guard is also zero at $`L(a')`$. Compare $`D_1`$ at $`L(a')`$ in the $X$ test and at $z$ in the $Y$ test. These answers drop. For a drop on $A$ the lower query is fixed by $X$, so the estimate given $X$ applies to all cells. For a drop on $B$ the upper query $v$ is fixed given the seed and $Y$. Its guard value is zero. Since $`H(t)=1`$, some **active** array of $v$ must be false, by monotonicity of $H$. In that array the singletons of $X$ are still independent uniform choices outside the omissions given the seed and $Y$. Thus the probability cost is again at most $`\theta^k`$ at that site.

**If $`H(t)=0`$ and $`W(z)=1`$**, the guard is also one at $`U(b')`$. Compare $`D_0`$ at $z$ in the $X$ test and at $`U(b')`$ in the $Y$ test. Now a drop on $B$ uses the unconditional upper-side estimate given $Y$. For a drop on $A$ the lower query $u$ is fixed given the seed and $X$. Since $`G(u)=1`$ but $`H(t)=0`$, some **inactive** array must be true. Its omissions in $Y$ are independent uniform choices outside the singletons given the seed and $X$. This gives the same bound.

The cases deliberately keep one endpoint at its actual encoding. Neither estimate conditions on (6), a wrong value of $W$, or the first drop. These events imply one of the listed necessary conditions, to which we apply the unconditional union bound. [Order.lean](Order.lean) verifies the endpoint argument and the two implications from local reply order.

Suppose $p,Q$ are polynomial in $N$. Take $`\lambda=\theta^{k/2}`$, $`\gamma=2Q\theta^k`$, and $w$ a fixed integer large enough that $`p(2M/q)^w=o(1)`$. This is possible because $`2M/q=1/(2M)`$. Then $V$ and $`q^w`$ are polynomial and, for **every** $t$,

```math
\Pr_{a,b}[W(P_{a,b}(t))\ne H(t)]
\le 2Q\theta^k+\gamma/\lambda+p(2M/q)^w+2pVq^w\lambda=o(1).
\qquad (7)
```

The left side uses only the seed. On the right we were free to analyze it jointly with the extra resampling. This produces a law of positive formulas on $d$ inputs with at most $`O((1+wV)T)`$ leaves per draw when $W$ has $T$ leaves. Pay for a fresh copy at each occurrence of a port.

For large $d$ the error is at most $`1/6`$. Combine independent formulas by ternary majority. Each round takes error $r$ to at most $`3r^2`$. After $`\lceil\log_2(d+1)\rceil`$ rounds the error is below $`2^{-d}`$. One choice of all samples is correct on all inputs by a union bound. The formula $`(a\land b)\lor((a\lor b)\land c)`$ uses each of the first two children twice, with the same draw on both copies. The cost factor is at most five per round. This proves

```math
\mathrm{Formula}_+(H)\le d^{O(1)}T .
\qquad (8)
```

The exponent depends on the polynomial bounds for the ports and calls. In fact the argument permits $`Q\le (3/2)^{k/3}`$ for polynomial $p$, since $`Q\theta^{k/2}=o(1)`$. Thus even giving the encoder and lifted branches this many adaptive calls does not buy polynomial $T$ on the hard family.

## The shared guard and a control

Take $H$ to be undirected connectivity between specified vertices on $v$ vertices and $`d=\binom v2`$ independent edge bits. Starting with adjacency and the identity, square the Boolean reachability matrix $`\lceil\log_2 v\rceil`$ times. Each squaring costs $`O(v^3)`$ gates with shared entries. The guard (4) is a polynomial positive DAG. By [Karchmer and Wigderson](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/KW88/KW88.pdf#page=1) every positive formula for $H$ has $`v^{\Omega(\log v)}`$ leaves. Consequently with the above bounds on $p,Q$, the guard at the lifted NOT must have

```math
T\ge N^{\Omega(\log N)}.
```

All edges are essential as each can lie on a simple path between the specified vertices. The obstruction is unconditional and applies even with positive ports for **every** reused gate. It charges no particular way of unfolding the input DAG.

For the converse, if $H$ has a polynomial positive formula, substitute a fresh formula for each array at every occurrence. By [Valiant's majority construction](https://doi.org/10.1016/0196-6774(84)90016-6) the threshold in (4) has a polynomial positive formula. Here is a short size argument. Add a constant one to make the input count odd. Uniformly sampling a literal now has advantage at least $`1/(2(q+1))`$ for the correct answer. A ternary majority of independent samples takes advantage $b$ to $`3b/2-2b^3`$. Until $`b\ge1/3`$ the factor is at least $`23/18`$. Then apply the error-squaring argument for $q$ inputs. This takes $`O(\log q)`$ levels in all and hence polynomial formula size. With $`T_H`$ leaves for $H$, the guard formula costs $`T_H k^2 q^{O(1)}`$. Take the identity encoding, evaluate the two positive branches once each and pay one NOT and two combining gates. There are no unpriced operations.

For a concrete shared control on $`d=2j+1`$ outer bits, start at $`h_0=x_1`$ and use

```math
h_i=(h_{i-1}\land x_{2i})\lor(h_{i-1}\land x_{2i+1}),\qquad 1\le i\le j .
```

The DAG costs $`3j`$ gates. Literal tree expansion has $`2^j`$ copies of $`x_1`$ but $`h_j=x_1\land\bigwedge_{i=1}^j (x_{2i}\lor x_{2i+1})`$. Thus (4) admits the common lift here. An exponential expansion of one supplied DAG would not by itself have proved the negative result.

## Boundary on the conclusion

The comparison permits arbitrary positive redesign **after** the lift. It precludes obtaining that route by a common positive branch interface. It says nothing against an encoder or a lift chosen by inspecting internal branch gates, nor does it show that any tested output requires large positive DAGs. In fact a designer seeing the test descriptions could output the small positive test itself, with a redundant NOT. [Further consequences](proof.md) distinguish low and high reconstructions and give a sufficient condition for a different lift.
