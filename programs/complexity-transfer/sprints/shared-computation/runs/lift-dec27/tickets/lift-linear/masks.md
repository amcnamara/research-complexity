# What the easy graph must do after erasing addresses

[Expander obstruction](obstruction.md) · [Proofs with few pieces](pieces.md)

This part works for **any** CNF $F$ of arity at most $k$ on $N$ variables. There are two addresses per variable and all Bob tables. Rows may have multiplicity. Every clause false on the decoded input is allowed, including clauses about auxiliary bits. Let $D(F,A)$ be the minimum number of physical vertices of a binary rectangle DAG on Alice rows $A$, charging sinks once as well. Write $`D_*`$ for the full row cube. All constructions are exact and nonuniform, with arbitrary rectangle descriptions.

Fix a graph of size $s$ on $E$. From this graph alone construct a monotone circuit $R$ on $2N$ bits. A partial address word is a list $Y$ of nonempty subsets of $`\{0,1\}`$, with one bit per allowed address. For $x$ in the cube write $`x^J`$ for the singleton word of $x$ with both choices allowed on $J$. For a uniform cube point $X$ put

```math
p_J=\Pr[R(X^J)=1], \qquad
a_h=\Pr[\exists J,\ |J|\le h,\ R(X^J)=1].
```

The mask in the second event may depend on $X$. We will prove

```math
\begin{aligned}
D_*+1&\le (s+1)\,2^{|J|}\left\lceil (N\ln 2+1)/p_J\right\rceil ,\\[0pt]
D_*+1&\le (s+1)\left(\sum_{j=0}^h\binom Nj 2^j\right)
             \left\lceil (N\ln 2+1)/a_h\right\rceil .
\end{aligned}
\qquad (1)
```

Use a bound when its denominator is positive. In particular, suppose $s$ is polynomial and $`D(F,H)\ge 2^{cN}`$ for a fixed positive $c$ on **any** comparison rows $H$. Then $`D_*\ge D(F,H)`$ by restriction. For any $`0\lt\eta\lt1/2`$ satisfying $`H_2(\eta)+\eta\lt c`$, where $`H_2`$ is binary entropy in bits, (1) requires

```math
a_{\lfloor\eta N\rfloor}\le 2^{-(c-H_2(\eta)-\eta)N+O(\log N)} .
\qquad (2)
```

Indeed the binomial sum without $`2^j`$ is at most $`2^{NH_2(\eta)}`$ by weighting terms with the Bernoulli law of parameter $`\eta`$. The ceiling costs at most a factor two. In particular almost every uniform point must require a **linear** number of erasures even with free choice of positions. Yet $`R(x^\varnothing)=1`$ for every row $x$ of $E$.

## The circuit from a graph

Use a topological order with children earlier. At a vertex $v$ write $`A_v,B_v`$ for its two sets. At a sink labelled by a clause $C$, put $`P_{vi}=\pi_i A_v`$ for each variable of $C$. Set

```math
R_v(Y)=\bigwedge_{i\in S_C} [P_{vi}\cap Y_i\ne\varnothing].
```

Here $`S_C`$ is the variable set. For each column in $`B_v`$ and each address in $`P_{vi}`$, **every** occurrence of variable $i$ in $C$ evaluates false at that address. This follows by taking any witness row for that address in the sink. A different witness is allowed for each coordinate. It also handles repeated variables. An empty clause gives a constant one.

For children $u,w$ use the Boolean function of their two bits given by

```math
R_v(Y)=
\bigwedge_{b\in B_v}
 \left(( [b\in B_u]\land R_u(Y))\lor([b\in B_w]\land R_w(Y))\right).
```

This is a monotone function on **two** bits. It is a constant, a wire, AND or OR, so the possibly large column sets cost at most one gate here. Use the root bit for $R$. Every original row in $`A_v`$ passes $`R_v`$ on singletons, by induction using the covers. An empty rectangle needs no pruning. Including inputs and two constants gives at most $2N+2+(2k+1)s$ vertices with binary gates. No gate is charged again for a second parent.

This is the binary cover conversion in [GAME's comparison](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/separator.md) with an explicit choice of the largest permitted internal row sets for the given columns and child bits. The changes used here are allowing a separate choice at every projected literal and returning to the full table problem after erasures. For the antecedents see [Garg, Göös, Kamath and Sokolov, sections 2 and 8](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3) and [Pitassi and Robere, Definitions 2.9 and 2.11](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf#page=6).

## Returning to the full product

Fix a binary shift $d$, a set $J$ and actual bits $u$ on $J$. Consider all rows $x$ with $`x|_J=u`$ and $`R((x\oplus d)^J)=1`$. This one graph copy handles any subset of those rows with **arbitrary** original tables $b$. Use the row bit $`R_v((x\oplus d)^J)`$ at each node, and the inverse image of $`B_v`$ on columns under

```math
b'_i(j)=
\begin{cases}
 b_i(u_i)& i\in J,\\[0pt]
 b_i(j\oplus d_i)& i\notin J .
\end{cases}
```

The new column map is local once the copy is chosen. The root is full. The internal test guarantees every new cover. At every sink, all addresses allowed in the new word give the actual decoded value under the new table. The sink intersections therefore witness the original label on the actual input. Each vertex costs once in this copy. This argument covers mixtures of constant and nonconstant tables, even at erased coordinates. The old bits of $E$ need never agree on a common completion of the local choices.

A set of density $`p\gt0`$ in the cube covers the cube by at most $`\lceil (N\ln 2+1)/p\rceil`$ translates. The expected number missed by that many independent uniform shifts is at most $`2^N\exp(-(N\ln 2+1))\lt1`$. Fix successful shifts in advance. For a fixed mask use the set counted by $`p_J`$ and split Alice's rows by the first successful shift and the actual bits on $J$. For arbitrary masks use the set counted by $`a_h`$, also naming the first successful mask in a fixed order. Join $L$ nonempty copies by at most $L-1$ binary row splits with all columns. This proves (1). All probability was used to choose finite objects in advance.

## Two tests for proposed shortcuts

**Independent parity checks.** Suppose $E$ projects onto every pattern through order $`K=\lfloor\delta N\rfloor`$. Suppose $R$ accepts whenever each of $L$ systems of affine binary equations has some completion inside the offered sets, separately for each system. Require every row of $E$ to satisfy every system. Allow rank at most $r$ per system. No assumption on the circuitry of a system is needed.

Every nonzero linear combination of the left sides has weight above $K$ by projection. There are at most $`L(2^r-1)`$ such forms. For $`0\lt\delta\le1`$, take $`\lceil(1+\ln L+r\ln 2)/\delta\rceil`$ independent random positions with replacement. The probability of missing a particular support is at most $`\exp(-\delta)`$ per draw. Thus there is a fixed set $J$ of at most this size meeting all the supports. Restricting each equation matrix to $J$ preserves its rank. Its column space is unchanged, and consistency follows from nonempty $E$. Hence every assignment outside $J$ admits a completion in each system. We have $`p_J=1`$. At polynomial $L,s$ and logarithmic $r$, (1) gives a polynomial full graph. Even $`\log L+r=o(N)`$ gives a subexponential one for polynomial $s$.

The independent-completion condition matters. Requiring the same extension for all the equations could leave a linear number of independent restrictions after masking. A test of membership on singleton words alone gives no such implication about $R$ on partial words.

**Few alternations.** Suppose a law on $E$ is uniform through order $`K=\lfloor\delta N\rfloor`$ for fixed $`\delta\gt0`$. For any fixed $J$ the function $`x\mapsto R(x^J)`$ accepts that law with probability one. It is a Boolean function of $N$ independent input positions in the comparison experiment, since each of the two address indicators at a singleton is a literal of one bit. If it has an unbounded fan-in AND/OR circuit with input negations of polynomial size and depth $`o(\log N/\log\log N)`$, then $`p_J\ge1/2`$ for large $N$ by [Harsha and Srinivasan, Corollary 14, version 2](https://arxiv.org/pdf/1604.08121v2#page=8). At constant error the required order is $`(\log N)^{O(d)}=N^{o(1)}`$ for this depth $d$.

This applies in particular when each path has that many gate-type changes after simplifying the mask. Flatten successive gates of one type by connecting to their first different predecessors, keeping each output once and using at most quadratically many wires. At $`J=\varnothing`$ the full size is then polynomial. At $`|J|=o(N)`$ it is subexponential. These are restrictions on a proposed easy graph, independent of any theorem on the formula or the other domain.
