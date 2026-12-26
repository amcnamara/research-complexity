# A lower bound for common reductions to majority

I prove the [statement](statement.md) below. The proof lets the code depend on the earlier answers and lets each lifted output depend on the target via both branches. Off the code no decoding rule, guard identity, or prescribed value is imposed. **Total monotonicity** there is the step that allows an intermediate input to be tested from either end.

The strategy is to compare two targets. Their raw inputs are ordered, while their required answers are reversed. Ordinary branch replies almost never reverse the order at ordered queries. To show the same for a lifted call, I put a whole cube of intermediate words between its two inputs. A reversal would usually force the lifted threshold to compute parity on this cube. To handle arbitrary encoders I first interpolate their port values by narrow DNFs. These DNFs are for the proof only.

## 1. Endpoints and the first reply that drops

Use $`d,m,n,\ell,Q,G`$ and the two target types from the statement. A positive prefix table computes all thresholds in a block by
$`T(i,j)=T(i-1,j)\lor(x_i\land T(i-1,j-1))`$, with the zero threshold true and impossible positions false. This costs at most $`2m^2`$ gates per block. Keep two wires for attainable even and odd parity of a selection so far, starting with one and zero. Each new pair $`(a,b)`$ sends $`(e,o)`$ to $`((e\land a)\lor(o\land b),(o\land a)\lor(e\land b))`$. At six gates per pair this gives $`4dm^2+6d`$ for $G$. Add at most $n$ gates for $h$, two for the branches, the NOT and two output gates. This fits the claimed bound and allows the guard and both branches to read the same inputs.

Write $`T=\overline Y`$, a set of holes, and let $`\mu,\nu`$ be the independent uniform blockwise laws of $`X,Y`$ before conditioning. Each of $X$ and $T$ has $`k=2d\ell=32d^3`$ elements. By a union bound

```math
\Pr_{\mu\times\nu}[X\not\subseteq Y]\le 2d\ell^2/m=1/(32d).
\qquad (1)
```

Call an ordered pair incident and denote the conditioned law by $\pi$. Each marginal remains uniform by permutation symmetry inside blocks. Conditional on $X$, the holes are independent uniform $\ell$-subsets outside $X$ in each block, and dually given $Y$.

Always compare the lower run with target $`[X\subseteq w]`$ to the upper run with target $`[w\not\subseteq Y]`$. A drop is a bit equal to one on the left and zero on the right. At a site on ordered queries $`u\subseteq v`$, a drop implies one of

```math
\begin{array}{ll}
A\text{ drops} & G(u)=1,\quad u\subseteq Y,\\[0pt]
B\text{ drops} & G(v)=0,\quad X\subseteq v .
\end{array}\qquad (2)
```

Indeed an accepting lower $A$ forces both guards high, so the upper target rejects $v$. A rejecting upper $B$ forces both guards low, so the lower target accepts $u$. This is the [two-target observation for branch access](https://github.com/amcnamara/research-complexity/blob/544c9f0d8f6b05f3f2542536c04be9aace81605b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/calls.md#the-first-drop).

For any query $`u=u(X)`$ and $`v=v(Y)`$, the chance under $\pi$ of either specified event in (2) is at most $`\exp(-4d)`$ each. If $`G(u)=1`$, some block has at least $`m/2-\ell`$ ones outside $X$. All must avoid the $\ell$ holes. If $`G(v)=0`$, some block has at least $`m/2-\ell`$ zeros inside $Y$ since all blocks active would permit odd parity. All must avoid $X$. In each case uniform sampling without replacement misses $a$ forbidden positions in a universe of size at most $m$ with probability at most $`\exp(-\ell a/m)`$. These bounds apply without conditioning on the queries being ordered. In particular they bound a drop **with** ordered queries at an ordinary outer site, irrespective of earlier activity.

## 2. Sparse interpolation for arbitrary port functions

Port values need not be increasing as functions of $X$ or $Y$, since changing an endpoint also changes its target. The following construction uses only the lower values $`p(X)`$ of an arbitrary Boolean port and a current set $R$ of retained lower endpoints. Work with the original measure $\mu$, without renormalizing. Set

```math
\eta=2^{-d/16},\quad \lambda=2^{-d/4},\quad \beta=1/(4k),\quad
\ell/m=1/(1024d^4)=\beta/(8d) .
```

There exists a positive DNF $D$ of width less than $`d/48`$ and a subset $`R'\subseteq R`$ losing less than $\eta$ measure, with

```math
\begin{aligned}
&p(X)\le D(X) \quad (X\in R'),\\[0pt]
&D(Y)=1\quad\Longrightarrow\quad
\mu\{X\in R:p(X)=1,\ X\subseteq Y\}\ge 3\lambda/4
\quad\text{for every upper endpoint }Y .
\end{aligned}\qquad (3)
```

Here and below the empty conjunction is one and an empty DNF is zero.

**Construction.** While the uncovered members of $R$ with $`p(X)=1`$ have measure at least $\eta$, start with that family and an empty set $S$. If any position outside $S$ occurs with conditional frequency greater than $\beta$, add it to $S$ and restrict the family to sets containing it. After $j$ additions its measure is at least $`\eta\beta^j`$, and strictly greater for $`j\gt0`$. But it is at most $`(\ell/m)^j`$ by sampling within each block without replacement. Hence $`j\lt d/(16\log_2(8d))\le d/48`$ for positive $j$. The final measure of the restricted family is at least $`\eta\beta^j\ge\lambda`$, since $`1/\beta=128d^3\le(8d)^3`$. At stopping, add the term $`[S\subseteq w]`$ to $D$ and cover every lower word containing $S$. Repeat on the uncovered family, which strictly shrinks. Discard from $R$ only the final uncovered ones.

For any $Y$ satisfying a term, its $k$ holes avoid $S$. Each hole occurs with frequency at most $\beta$ in that term's final restricted family. At least a fraction $`1-k\beta=3/4`$ of this family lies inside $Y$. This proves (3). The difference between $\eta$ and $\lambda$ pays for conditioning on the core $S$.

## 3. A random cube between the endpoints

Independently at every raw position choose a star with probability $`p=1/d`$, or fix the position to a fair bit otherwise. Call the restriction $\rho$. Let $H$ be the event that in **each** block both the number of fixed ones and the number of fixed zeros lie in

```math
[m/2-3m/(4d),\,m/2-m/(4d)].
```

Each count is a sum of $m$ independent indicators with mean $`m/2-m/(2d)`$. The probability of $H$ exceeds $`1/2`$ for large $d$ by Chebyshev and a union bound over $4d$ counts.

Condition on $H$. In each block take the $\ell$ positions of $X$ uniformly from the fixed ones and the $\ell$ holes of $Y$ uniformly from the fixed zeros, independently given $\rho$. The resulting pair has law $\pi$ by blockwise permutation symmetry, which acts transitively on incident pairs.

For $`b\in\{0,1\}^d`$, fill the stars of pair $i$ with $`(1-b_i,b_i)`$, using that pair of values in its two blocks. This gives $`Z_b`$ with

```math
X\subseteq Z_b\subseteq Y,\qquad
G(Z_b)=b_1\oplus\cdots\oplus b_d .
\qquad (4)
```

Every block stays at least $`\Delta=m/(4d)`$ positions from the majority cutoff. If $`G(Z_b)=0`$, any word with guard one adds at least $\Delta$ new ones outside $`Z_b`$ in some block. If $`G(Z_b)=1`$, any word with guard zero misses at least $\Delta$ of its ones in some block. Indeed otherwise all block threshold bits would change only in the opposite direction to the required guard change.

For each **fixed** $b$, conditional on $`Z_b,X`$, the holes of $Y$ in each block form a uniform $\ell$-subset of the zeros of $`Z_b`$. Permuting those zeros within the block preserves $`Z_b,X`$ and the law. Dually given $`Z_b,Y`$, the ones of $X$ are uniform among the ones of $`Z_b`$ in each block. The conditioning here does **not** reveal the stars. Thus the following queries have the same small probabilities as in (2).

* When $`G(Z_b)=0`$, allow $`u=u(X,Z_b)`$ and $`v=v(Y)`$. For $`G(u)=1`$ the $\Delta$ new positions in a chosen block must avoid all holes for $`u\subseteq Y`$. This costs probability at most $`\exp(-\ell\Delta/m)=\exp(-4d)`$. Use the original marginal estimate for $v$.
* When $`G(Z_b)=1`$, allow $`u=u(X)`$ and $`v=v(Y,Z_b)`$. For $`G(v)=0`$ the $\Delta$ missing positions in a chosen block must avoid $X$ for $`X\subseteq v`$, with the same probability bound. Use the original marginal estimate for $u$.

### Why every interpolated threshold makes a mistake

Fix a positive DNF of width $`w\lt d/48`$ before the restriction. Before conditioning on $H$, the probability its canonical decision tree after restriction has depth at least $d$ is at most

```math
\left(8wp/(1-p)\right)^d \le 4^{-d}\qquad (d\ge3).
\qquad (5)
```

Here is the counting argument for the [Håstad switching lemma, in the encoding form](https://users.cs.duke.edu/~reif/courses/complectures/Beame/SwitchingLemmaPrimer.pdf#page=4). Order the terms and their distinct variables. Take the first term not falsified. Stop if none exists or that term is satisfied. Otherwise query all its free variables in order and repeat. On depth at least $d$ choose a fixed first long path and its first $d$ queries. Change their stars to ones in the restriction. For each changed position record the index inside its term, the path answer and a bit ending its group of queries, ending also after query $d$. There are at most $`(4w)^d`$ records. To decode, take the first nonfalsified term in the changed restriction, read off the positions of its group and restore their path answers before proceeding. Earlier terms remain falsified by original fixed bits or earlier path answers. The intended term has no new false literal, including in the last partially queried group. Thus the positions are recovered and can all be returned to stars. The ratio of original to changed probability is $`(2p/(1-p))^d`$. This proves (5), including constant DNFs directly. Compare the [fixed-star encoding in Cslib Frontier](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/DecisionTree/Switching.html).

For a **fixed** list $D$ of $r$ DNFs as in (3), the chance under the conditioned law that any tree fails is at most $`2r4^{-d}`$. Otherwise every $`D_j(Z_b)`$ is a real polynomial in $b$ of degree strictly below $d$. Sum the path indicators of the accepting leaves and substitute the star values in (4). No affine threshold $C$ of these values can equal $`G(Z_b)`$ for every $b$. Indeed the affine score minus threshold has zero signed sum with signs positive on odd parity, negative on even, since each monomial misses a bit. If it classified parity, the signed sum would be positive, with strictness on even words even when ties are accepted.

## 4. One call, with no hypothesis on other calls

For this call write $`P(X),R(Y)`$ for its actual input vectors in the two runs, and $`L_X,L^Y`$ for its two total functions. Fix a vector $D$ of DNFs as above independently of the random pair and restriction. Consider the following bad event on endpoint pairs alone.

```math
P(X)\le D(X),\qquad D(Y)\le R(Y),\qquad
L_X(P(X))=1,\qquad L^Y(R(Y))=0 .
\qquad (6)
```

If this event holds, then $`P(X)\le D(Z_b)\le R(Y)`$ for every $b$. By total monotonicity, $`L_X(D(Z_b))=1`$ and $`L^Y(D(Z_b))=0`$. This uses two possibly different total extensions and only the two displayed endpoint answers. It does not require any specific answer on any other codeword.

Except on the tree failure event, there is a $b$ where the threshold $`C(D(Z_b))`$ differs from $`G(Z_b)`$. At such a $b$ compare **two runs of the call body**.

| Guard on the intermediate word | Lower call input | Upper call input | Reason the extra bits are ordered |
|---|---|---|---|
| $0$ | $`D(Z_b)`$ | $`R(Y)`$ | Lower extra bit is zero |
| $1$ | $`P(X)`$ | $`D(Z_b)`$ | Upper extra bit is one |

All initial wires of the body are ordered. Its outputs drop. At the first dropping internal site the queries must be ordered, so (2) applies. With $b$ fixed, these queries have exactly the dependencies permitted in Section 3. In particular, giving $`D(Z_b)`$ to one side reveals no further information about the restriction. For a body with $a$ sites, a union bound over sites and **all** $`2^d`$ choices of $b$ gives

```math
\Pr_\pi[(6)]\le 2r4^{-d}+2^{d+1}a\exp(-4d).
\qquad (7)
```

No conditioning on being the first dropping site or on the selected $b$ was used. Test the specified events in (2) at every candidate location. The endpoint vectors can depend on the target and earlier calls in arbitrary ways, provided each run uses only its own endpoint.

## 5. Successive calls and reuse

Fix the entire construction. Compute the following descriptions for the proof, **before drawing any endpoints**.

1. Start with all lower endpoints retained. In outer topological order, just before each call apply (3) to each input port in turn, using its actual lower value as a function of $X$. Keep the DNF for that port and update the retained lower set. Previously discarded endpoints stay discarded. The total $\mu$-loss is at most $`Q\eta`$. A witness for a term of a current port survived all calls strictly before this one.
2. Let $E$ be the union of (6) for every call with its fixed interpolants, and of the events of a drop with ordered queries at ordinary outer sites. By (2) and (7),

```math
\pi(E)\le Q(2\cdot 4^{-d}+2^{d+1}\exp(-4d))=:\delta .
\qquad (8)
```

3. Discard an upper endpoint $Y$ if the $\mu$-mass of $X$ incident to it with $`(X,Y)\in E`$ is at least $`\lambda/2`$. The $\nu$-mass discarded is at most $`2\delta/\lambda`$ by (1) and averaging. This is one global deletion, with no iteration of an error bound through the depth.

Fix a surviving $Y$. Induct through the outer computation **simultaneously for all** $X$ still retained at that stage, incident to $Y$ and outside $E$ with it. All wires so far are ordered between the two runs. This holds initially. Positive processing preserves it and ordinary sites preserve it by the exclusion of $E$.

At a call the lower port bounds hold after its discards. For the upper bound on a port with $`D_j(Y)=1`$, (3) supplies lower endpoints of mass at least $`3\lambda/4`$ inside $Y$, retained just before that port's filtering and giving it value one. Less than $`\lambda/2`$ mass is lost to $E$ for this $Y$. Pick any remaining witness. It was retained going into this call, so the induction hypothesis for the already computed input wires forces the corresponding upper value to be one. This witness need not survive later filtering and can differ by port. Thus $`D(Y)\le R(Y)`$. Both comparisons in (6) now hold for every currently retained incident pair outside $E$ with this $Y$. Its call output cannot drop. This proves the induction even for successive encodings using earlier calls.

The probability of a final drop under $\pi$ is therefore at most

```math
Q\eta+2\delta/\lambda+\delta=o(1)
\qquad\left(Q=2^{d/32},\ \eta=2^{-d/16},\ \lambda=2^{-d/4}\right).
\qquad (9)
```

The required answers always drop. For a distribution of constructions, use the same draw on the two inputs. Pointwise success $`1/2+\epsilon`$ forces a drop with probability at least $`2\epsilon`$ on each pair. Averaging contradicts (9).

**Size consequence.** The interface needs more than $`2^{d/32}=2^{\Omega(n^{1/7})}`$ units in this worst case. The supplied source size is polynomial in $n$. If only the number of sites and calls is counted, the proof requires their combined count **plus all input arities** to be large. For a circuit implementing a genuine majority on $r$ bits, $`r-1`$ binary gates are needed already by essentiality and fan-in, so polynomially many polynomial-size majority targets cannot hide these arities. No lower bound on unrestricted positive size follows. Once the varying $h$ is read from its source gates it needs no call at all.
