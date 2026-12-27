# A polynomial obstruction with one exact bit

**Finding for the chain obligation.** The proposed universal bound fails. On one sequence of finite factored tasks the minimum fractional weight is $w$, the optimal separate lengths are $`a=\Theta(\sqrt w)`$ and $b=1$, and

```math
\min_{\text{chains}}\max(p,q)=\Theta(w^{2/3}).
\qquad (1)
```

The [previous family](https://github.com/amcnamara/research-complexity/blob/184f5ea895a9a29d61ac4beb6ad51626dd0818c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/proof.md) cost $`\Theta(\sqrt w\log_2 w)`$ in this regime. The change is to mark a **tuple** of sets. One test recognizes a marked tuple. Each of its sets can nevertheless be queried separately. The proof lets the observer use all the sets together to interpret each query.

## Contract and construction

Use finite nonempty alphabets and a Boolean answer defined exactly on $`P(x,z)\land Q(y,z)`$. The separate decoders have forms $`D_1(\alpha(x),y,z)`$ and $`D_2(\beta(x,y),z)`$. A chain has form $`D(B(A(x),y),z)`$. Local work and public maps are free. Only the displayed arguments and a public random tape are available. Charge fixed binary lengths $a,b,p,q$ for $`\alpha,\beta,A,B`$, respectively. Each legal triple is fixed before the tape. The first separate decoder and the chain each have error at most $1/3$ on every such triple. The second separate decoder is exact.

Let $m$ grow through powers of two. For sufficiently large $m$ put

```math
K=2^m,\qquad t=K^3,\qquad s=t/m,\qquad n=K^5,\qquad [n]=\{1,\ldots,n\}.
```

In particular $s$ is integral. We use $K$ columns, each with its own copy of $`[n]`$.

* The supplier holds $`x=(S,G^1,\ldots,G^t)`$. Each $`S_j\subseteq[n]`$ has size $s$. Each mark $`G^u=(G^u_1,\ldots,G^u_K)`$ is a tuple of subsets of $`[n]`$ with $`|G^u_j\cap S_j|=1`$ in every column. The marks may repeat.
* The observer holds $`y=(G,j,V)`$ with an arbitrary tuple of subsets $G$, a column $`j\in[K]`$ and a table $`V\in\{0,1\}^n`$.
* The reader holds $`z=(j',i)\in[K]\times[n]`$. Use

```math
P(x,z)=[i\in S_{j'}],\qquad
Q(y,z)=[j=j'][i\in G_j],\qquad
f(x,y,z)=[G\in\{G^1,\ldots,G^t\}]\,V_i.
\qquad (2)
```

The singleton condition defines the supplier alphabet. Every unmarked tuple is allowed at every legal reader position, including when there are several such positions. Its answer there is zero.

**Weight.** The $Kn$ rectangles indexed by reader positions cover $P$. For the reverse bound, draw independent uniform $s$-sets $`S_j`$, choose any permissible marks and draw a uniform column and then a uniform member of its selected set. A rectangle contained in $P$ with $v$ reader positions must have all $v$ selected on every supplier input in the rectangle. By sampling without replacement within each column and independence across columns, its mass for $`v\ge1`$ is at most

```math
\frac{v}{Ks}\left(\frac{s}{n}\right)^v \le \frac1{Kn}
```

since $`v\le 2^{v-1}`$ and $`s/n\le 1/2`$. Average the fractional cover inequalities against this law. Both minimum weights, fractional and integral, equal $`w=Kn=K^6=t^2`$.

**Separate messages.** A public random function maps each possible tuple independently and uniformly into $`[4t]`$. Send the $4t$-bit indicator of occupied buckets among the marks. The first decoder returns $`V_i`$ on a bucket hit and zero otherwise. Marked tuples always pass. Each fixed unmarked tuple passes with probability at most $1/4$. For the exact second message, send zero if unmarked, otherwise send the table bit at the unique member of $`S_j\cap G_j`$. The reader returns this bit. Varying the table at a fixed marked query forces at least one bit.

For the first lower bound fix $S$ and a selected element in each column. Make $2t$ distinct candidate tuples from these singletons by adding a different unselected element in column one to each. There are enough since $`n-s\ge2t`$. Pair the tuples and encode $t$ independent fair bits by marking one tuple per pair. Test the second of each pair with column one, its fixed selected element and an all-ones table. The first code permits random access to each bit. Given the message and independent public tape, the joint conditional entropy is at most $`tH_2(1/3)`$ by subadditivity and the binary error bound, with $`H_2`$ binary entropy in bits. Thus $`a\ge t(1-H_2(1/3))`$.

**Chain upper bound.** Send the indicator and all $K$ sorted selected sets, using $`4t+Ks\log_2 n=4t+5Kt`$ bits. On a bucket hit with a unique intersection in the queried column the observer sends its bit. Otherwise send zero. This gives $q=1$ and pointwise error at most $1/4$.

## Chain lower bound

We show that for sufficiently large $m$, no chain can satisfy both

```math
p\le 2^{-264}Kt,\qquad q\le Kt.
\qquad (3)
```

The small constant simplifies the probability bounds. Since $`Kt=w^{2/3}`$, this proves (1) and rules out $`O((a+\sqrt w)\log_2(2w))`$ even using the exhibited first length.

### From reports to lists

Draw independent uniform $s$-sets as above. Conditional on $S$, draw $t$ independent marked rows. For each row, independently in each column $j$, draw a uniform target $`I_j\in S_j`$ and an independent uniform background $`Z_j`$ of size $`\ell=n/2`$ in $`[n]\setminus S_j`$. The observed component is $`G_j=Z_j\cup\{I_j\}`$. Draw a uniform row, a uniform column $j$ and an independent uniform table. Give the observer this row, column and table, and the reader $`(j,I_j)`$. All these triples are legal.

By pointwise correctness fix one tape with mean success at least $2/3$ on the test. Write $`M=A(x)`$. For a possible message $u$, tuple $G$ and column $j$, define

```math
g_i=\mathbb E_V\big[2[D(B(u,G,j,V),(j,i))=V_i]-1\big],\qquad
L_{u,j}(G)=\{i\in G_j:g_i\ge1/6\}.
```

For these fixed parameters $`\sum_i g_i^2\le 2q\ln 2`$ by the [squared-bias estimate](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean). Indeed the signed agreements for a fixed report are independent fair signs. Their sum weighted by $`g_i`$ has exponential moment at one at most $`\exp(\sum_i g_i^2/2)`$. For the actual report, bound the exponential by the sum over all $`2^q`$ reports and use Jensen. The actual weighted score has mean $`\sum_i g_i^2`$, giving the estimate.

Hence $`|L_{u,j}(G)|\le 72q\le C:=72Kt`$. Call a column a hit if its target belongs to its list. The signed mean is at least $1/3$, at most one on hits and at most $1/6$ off hits. Thus

```math
\Pr[I_j\in L_{M,j}(G)]\ge1/5.
\qquad (4)
```

These are analytical lists. The bound charges the entire report and gives the observer full use of the tuple. Only one requested bit is tested at a time.

### How a fresh row controls the original marks

Fix any such list maps. Write $`r=K/16`$ and call a row successful for a message when at least $r$ columns hit. For fixed $S,u$, let $`\rho(S,u)`$ be the success probability on one **fresh** row drawn from the row law given $S$. The key estimate, proved below, holds for any random variable $M$ with at most $`2^p`$ values, drawn conditionally on $S$ before that fresh row,

```math
\mathbb E_{S,M}\rho(S,M)\le 2^{-K/4}.
\qquad (5)
```

Apply (5) to the actual conditional law of $M$ given $S$, averaging out the original marks. By Markov, the probability that $`\rho(S,M)\gt 2^{-K/8}`$ is at most $`2^{-K/8}`$.

For each fixed $S$ and each fixed $u$ with $`\rho(S,u)\le 2^{-K/8}`$, the original rows are independent trials **before conditioning on any choice of message**. For this $u$, the probability at least $`t/16`$ rows succeed is at most $`2^t2^{-Kt/128}`$ by enumerating subsets. Union over every possible message. This costs a factor $`2^p`$ and permits the supplier to choose its actual message after inspecting all the marks.

Outside the two exceptions, fewer than a sixteenth of the rows succeed, and each remaining row hits fewer than a sixteenth of its columns. The probability in (4) is therefore at most

```math
\frac18+2^{-K/8}+2^{p+t-Kt/128}\lt\frac15
\qquad (6)
```

for large $K$ under (3). This proves the contradiction subject to (5). Replacing the queried mark by a fresh row while retaining its message without this argument would be unjustified.

## Proof of the fresh row estimate

Fix a subset $`J\subseteq[K]`$ of size $r$. We bound the probability of hits in all its columns. Write $R$ for the fresh targets and backgrounds outside $J$. Use $Z$ and $i$ for the vectors of backgrounds and target values inside $J$. In this section the row is fresh, independent of $M$ conditional on $S$.

Given $`M=u,R`$, let $`\mu`$ be the conditional law of $S$. Define for any tuple $Y$ on $J$

```math
W(Y)=\sum_{S:\ \forall j\in J,\ S_j\cap Y_j=\varnothing}\mu(S),\qquad
B_v=\binom{n-s}{v}.
```

Given also $Z$, the posterior $`\nu`$ on $S$ is $`\mu`$ restricted to the selections avoiding $Z$, divided by $`W(Z)`$. Each such selection has the same background likelihood $`B_\ell^{-r}`$. Consequently the joint probability of backgrounds $Z$ and target values $i$ given $`u,R`$ equals

```math
\frac{W(Z)}{B_\ell^r s^r}\,
\nu[\forall j\in J,\ i_j\in S_j].
\qquad (7)
```

In general $`\nu`$ has dependent columns. Both of the following tests will be needed.

### Heavy positions and the cost of earlier targets

Order $J$ increasingly. Put $`\tau=K^{-3/2}`$. For each $j$, form a set $`H_j`$ of symbols whose membership probability in $`S_j`$ exceeds $`\tau`$ under **either** of these laws.

1. Use $`\nu`$ itself.
2. Use $`\nu`$ conditioned also on $`i_k\in S_k`$ for all earlier $`k\in J`$.

A test with zero conditioning probability contributes the empty set. Each law has total membership probability $s$ in that column. Hence $`|H_j|\le 2s/\tau`$. A target in $`H_j`$ is heavy. The second test depends on preceding targets, so the heavy events need not be independent.

Set $`\lambda=2^{256}`$, $`\epsilon=1/\lambda`$ and $`h=r/16`$. We first show that, except with probability at most $`2^{-14r}`$, simultaneously for **every** possible $u$ and target vector $i$,

```math
\sum_{j\in J}|S_j\cap H_j|\le \epsilon rs.
\qquad (8)
```

For this step condition on $R,Z$ **alone**. The selected sets inside $J$ are then independent uniform $s$-subsets of the respective complements of $`Z_j`$. Indeed the outside data use independent columns, and each permissible background has the same likelihood given its selection. For fixed $u$ and hypothetical $i$ the sets $`H_j`$ are now fixed, even though defined using posteriors. Expose each selection in random order. Any prescribed $v$ slots lie in their respective heavy sets with probability at most $`(4s/(\tau n))^v`$ by sampling without replacement. Enumerate slot subsets, messages and hypothetical vectors. The failure probability in (8) is at most

```math
2^{p+rs} n^r \left(\frac{4s}{\tau n}\right)^{\epsilon rs}
\le 2^{p+rs+5mr-\epsilon mrs/4}\le 2^{-14r}.
\qquad (9)
```

Here $`4s/(\tau n)=4/(m\sqrt K)\le K^{-1/4}`$, $`p\le\epsilon mrs/16`$, $`5m\le s`$ and we can take $`\epsilon m\ge256`$. The cutoff is only for the asymptotic claim.

Now condition on $`S,M,R,Z`$ satisfying (8). Reveal the actual fresh targets in order. Each remains uniform in $`S_j`$ at its turn. Its heavy indicator $`X_j`$ has conditional mean $`b_j=|S_j\cap H_j|/s`$ given the preceding targets. The pathwise sum of these means is at most $`\epsilon r`$. The product

```math
\lambda^{\sum_{j\in J} X_j}
\exp\left(-(\lambda-1)\sum_{j\in J} b_j\right)
```

has expectation at most one. Each successive factor has conditional expectation $`(1+(\lambda-1)b_j)\exp(-(\lambda-1)b_j)\le1`$. Thus on the good conditioning the probability of at least $h$ heavy targets is at most $`e^r\lambda^{-h}\le 2^{-14r}`$. Together with (9), this accounts for all cases with at least $h$ heavy targets.

### Charging simultaneous hits in the remaining columns

Return to conditioning just on $`M=u,R`$ with positive probability. Fix the exact set $`D\subseteq J`$ of heavy target columns, $`d=|D|\lt h`$. We sum (7) over pairs $`(Z,i)`$ with that classification and hits in all of $J$. Work with positive summands. Enlarge only the other columns,

```math
Y_j=\begin{cases}
Z_j & j\in D,\\[0pt]
Z_j\cup\{i_j\} & j\in J\setminus D.
\end{cases}
```

The second test and the probability chain rule bound the last factor in (7) by $`\tau^{r-d}`$. Each light step has conditional membership probability at most $`\tau`$, even given earlier memberships. The first test and the union bound give

```math
W(Y)\ge(1-r\tau)W(Z)\ge W(Z)/2.
\qquad (10)
```

Indeed the posterior probability of losing a selection upon enlargement is at most the sum of the light marginal probabilities. This explains why a test of conditional probabilities alone would not justify (10).

For a fixed $Y$ there are at most $`n^d C^{r-d}`$ contributing pairs. First specify the $d$ exceptional symbols. This determines the **whole** observed tuple $G$. The exceptional components are obtained by inserting their specified symbols, the other components inside $J$ already equal $`Y_j`$, and $R$ supplies the rest. Each remaining symbol belongs to its now fixed list of size at most $C$. Removing those symbols recovers the original backgrounds uniquely.

Sum $`W(Y)`$ over all tuples of the indicated sizes. For each selection separately the number of avoiding tuples is $`B_\ell^d B_{\ell+1}^{r-d}`$, so this is also the weighted sum. Hence (7) summed for this $D$ is at most

```math
2\left(\frac ns\right)^d
\left(\frac{C\tau}{s}\frac{B_{\ell+1}}{B_\ell}\right)^{r-d}
\le 2K^{3d-(r-d)/4}
\le 2K^{-3r/64}.
\qquad (11)
```

We used $`B_{\ell+1}/B_\ell=(n-s-\ell)/(\ell+1)\le1`$, $`n/s=mK^2\le K^3`$ and $`C\tau/s=72m/\sqrt K\le K^{-1/4}`$ for large $m$. This estimate holds under every positive conditioning $`u,R`$. Averaging introduces no message count. Summing over at most $`2^r`$ exceptional sets gives at most $`2^{-14r}`$ for large $m$.

Together the three bounds for (8) failing, many heavy targets with (8), and simultaneous hits with few heavy targets give $`3\cdot 2^{-14r}`$ per fixed $J$. Every successful fresh row has such a witness $J$. There are at most $`\binom Kr\le (16e)^r\lt 2^{6r}`$ choices. The result is at most $`2^{-4r}=2^{-K/4}`$, proving (5).

## Verification boundary

Run `sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-distinguish/verify.sh` from the checkout root. The [script](verify.sh) uses Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. With `--trust=0` and warnings as errors all printed declarations use only `propext`, `Classical.choice` and `Quot.sound`.

* [Tail.lean](Tail.lean) proves the adaptive tail bound with a pathwise budget. Take the slot alphabet to be $`[s]`$ with an enumeration of each selected set, and use the heavy predicate at the next column given the earlier slot indices.
* [Batch.lean](Batch.lean) proves the multiplicity bound and the summed charge before normalization. The type of columns there indexes $J$. The lists have the outside data fixed. Supply the two pointwise inequalities from the posterior tests and the set of all output tuples of the required sizes.
* The script rechecks the [pinned energy proof](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean) and [list lemmas](https://github.com/amcnamara/research-complexity/blob/184f5ea895a9a29d61ac4beb6ad51626dd0818c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/Lists.lean). The capacity bound applies at each fixed message, observed tuple and queried column, with the reader decoder restricted to that column. The averaging in (4) over varying reader columns is given above.

The model, constructions, probability laws, conditioning, union bounds, normalization, arithmetic and assembly are hand proofs. This is a structural counterexample for the stated order. Independent review and priority remain open.
