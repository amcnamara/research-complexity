# How much of a NOT budget can two exterior chains spend?

Consider exact total Boolean functions with one output. Count binary AND, OR and unary NOT gates in a DAG. Inputs, constants, the output wire and fan-out are free. Depth is unrestricted. There is no randomness or promise. Polynomial size below is nonuniform, with the effect of constructing the circuits stated separately.

**Result.** A prefix and suffix with $K$ falls in total spend exactly $K$ available transcript values for the padding defined below. The NOT cost comes from rounding **after** that addition. At an exceptional length $N=2^p-1$, even the strongest such padding around an $m$-bit core $f$ leaves at least

```math
C=\left\lceil\frac{m+f(0^m)-f(1^m)}2\right\rceil
```

values out of the $2^{p-1}$ allowed by $p-1$ NOTs. This bound applies to the charge from chains outside any embedded $m$-cube and is attained whenever $m\lt N$. It counts available values, so zero means infeasibility. Arbitrary behavior elsewhere in a larger circuit can impose additional constraints.

**Ignored padding** has zero cost. Ignoring fresh bits in one direction and setting them to constants in the other preserve the feasible pairs of upper bounds on size and NOT count, exactly. Changing the benchmark $F(n)=\lceil\log_2(n+1)\rceil$ can still change the saving relative to it.

## Three different measurements

Write $d(f)$ for maximum falls along a chain, where a fall is $1\to0$. A chain can be extended to both corners and refined to unit steps without losing a fall. A record with $R$ slots is an integer $u$ in $[0,R-1]$ such that $S=2u+f$ is nondecreasing in the coordinatewise order. Equivalently, $u$ is nondecreasing and rises strictly at each fall. Require **one** such $u$ for all the monotone cuts $[S\ge j]$, with a separate size bound $s$ on each. These are Fathi's representations of width at most $R-1$. Here and below $R$ is positive.

1. At unrestricted size the least number of slots is $1+d(f)$. Every fall forces a rise. Conversely, take $u(x)=d_x$, the maximum falls from zero to $x$, and implement each monotone cut by its true minterms. This says nothing about polynomial size.
2. From a size-$s$ circuit with $q$ NOTs take their **inputs** in topological order as the binary number $u$, most significant first. The first differing input on comparable points can only rise. Equal words make the output monotone there. Every score cut has monotone size at most $s$, even for a word $v$ absent from the circuit. Freeze each NOT output to the complement of the corresponding bit of $v$. Starting with the frozen answer for the cut at $2v+1$ or one for the cut at $2v$, sweep the frozen NOT inputs backwards. Take OR at a zero bit and AND at a one bit. The first disagreement decides, and agreements pass the decision through. This replaces the $q$ NOTs by at most $q$ gates. Numeric words allow $2^q$ slots. Compressing to the lexicographic indices of **attained** words gives Fathi's transcript rank and a subset of the same cuts, but may require a list of attained words.
3. Conversely, given the cuts for $R$ slots, use $q=\lceil\log_2 R\rceil$ actual NOTs, with at most $O(R(s+1))$ gates in total. Bisect $[0,2^q)$ by prefix. At each depth OR all midpoint tests $[S\ge 2j]$ gated by their interval flags. Complement that single wire once and form the two child flags for each active parent by AND. Split tests beyond the range are zero. OR the leaf flags gated by the corresponding odd cuts. The sole active flag follows $u$, so the NOT inputs encode $u$ itself. There are fewer than $2R$ leaves for $R\gt1$. For $R=1$ use just the odd cut. In particular feasibility costs exactly $\lceil\log_2(1+d(f))\rceil$ NOTs.

These arguments use [Markov's criterion](https://doi.org/10.1145/320941.320945) and the constructions of [Fathi, Lemma 7, Proposition 11 and §23](https://zenodo.org/records/25582128). The distinction between the various choices of $u$ matters even for optimal circuits.

## Exact padding law

Take $m$ data bits $x$, $t=a+b$ fresh bits $z$ and $N=m+t$. Let $l=f(0^m)$ and $h=f(1^m)$. Choose a prefix of $a$ fixed output bits and a suffix of $b$ fixed output bits. Put

* $A$ equal to the falls in the prefix followed by $l$,
* $B$ equal to the falls in $h$ followed by the suffix,
* $K=A+B$.

An empty side contributes zero. Use either of the following total functions $G$.

* At control weights $0,\ldots,a-1$ output the prefix in order, at weight $a$ output $f(x)$, and at weights $a+1,\ldots,t$ output the suffix.
* At total weights $0,\ldots,a-1$ output the prefix, on $[a,a+m]$ output $f(x)$, and at weights $a+m+1,\ldots,N$ output the suffix.

**Claim.** For both functions,

```math
d(G)=d(f)+K,\qquad
I(G)-I(f)=
\lceil\log_2(1+d(f)+K)\rceil-\lceil\log_2(1+d(f))\rceil ,
```

where $I$ minimizes NOTs over all sizes. For every $R$, cuts for $G$ with $R$ slots and size $s$ yield cuts for $f$ with $R-K$ slots of size at most $s$. If $R\le K$ the premise is impossible. Conversely cuts for $f$ with $R-K$ slots of size $s$ give cuts for $G$ with $R$ slots of size at most $s+O((N+1)^2)$.

**Restriction.** Fix $z$ to a particular weight-$a$ string. From the bottom of the large cube reach the bottom of this face by setting just those $a$ bits. From its top reach the large top by setting the remaining $b$ bits. Thus every record on the face lies between $A$ and $R-1-B$. Subtract $A$ on the whole face. Each new cut is a restriction of the old cut with threshold increased by $2A$. This proof allows all the other off-face values to be arbitrary. A chain maximizing falls on the face gives the lower bound on $d(G)$.

**Extension.** Write $r=R-K$ and fix a core record $u$ with $r$ slots. On prefix levels assign the number of falls so far, starting at zero. On the central region assign $A+u(x)$. On suffix levels start from $A+r-1$ at bit $h$ and add the suffix falls so far, including the transition out of $h$. For the scores, the prefix ends no higher than $2A+l$, the middle stays in $[2A+l,2(A+r-1)+h]$, and the suffix starts no lower than the right endpoint. All three parts are nondecreasing. This controls every interleaving, even on a chain that skips some of the core's data changes.

Each cut at or below $2A+l$ or strictly above $2(A+r-1)+h$ is constant or an ordinary weight threshold. This includes equality at the lower endpoint because the prefix might already reach that score. For $2A+l\lt j\le 2(A+r-1)+h$, let $D$ be the core cut at $j-2A$, $w$ the chosen weight and $c$ the last central weight. The cut is

```math
[w\ge c+1]\ \lor\ \bigl([w\ge a]\land D(x)\bigr).
```

All weight thresholds together cost $O((N+1)^2)$ monotone gates by accumulating counts one bit at a time. The extension proves the upper bound on $d(G)$ by using $r=1+d(f)$. It also works with unused slots. For a whole circuit the thresholds can be shared, giving size $O((N+1)^2+R(s+1))$ by bisection.

**Efficient interpretation.** With $R=2^q$ polynomial in $N$, a polynomial-size $q$-NOT implementation of $G$ exists exactly when $f$ admits polynomial-size common score cuts within $2^q-K$ slots. Equivalently the core can use at most $\lceil\log_2(2^q-K)\rceil$ NOTs **with numeric transcript below** $2^q-K$. A bare gate bound suffices if the residual is a power of two. The conversions on numerical records take polynomial time in $N,R$ and supplied sizes. This avoids enumerating attained words. For a core circuit with a supplied list of $L$ attained words, $L+K$ slots suffice by compression, and any padded circuit with $J$ attained words yields core cuts within $J-K$ slots. This is an exact shift up to polynomial overhead, with no assertion of an identical size exponent. For family comparisons in the original variable assume $N$ polynomial in $m+1$.

## Sharp limit at the exceptional length

Suppose $N=2M-1$ with $M=2^{p-1}$. Even for an arbitrary strictly order-preserving embedding, the images of the two corners differ by at least $m$ in weight, by following a maximal core chain. The lengths $a,b$ of chains below and above those corners sum to at most $N-m$. An increasing path of $a$ edges ending at $l$ has at most $\lfloor(a+1-l)/2\rfloor$ falls. A path of $b$ edges starting at $h$ has at most $\lfloor(b+h)/2\rfloor$. Indeed twice the falls is the number of bit changes plus the initial bit minus the last. Hence

```math
K\le\left\lfloor\frac{N-m+1-l+h}{2}\right\rfloor=M-C .
```

For $t=N-m\ge1$ take $a=1-l$, $b=t-a$, alternate from one through $l$ on the left and from $h$ on the right. The first bound is integral before rounding, so both bounds sum to the claimed maximum. Either padding above realizes it. A general embedding only gives the arithmetic limit. Transporting size also requires inexpensive monotone substitution, which is free for the face used here.

For example if $m=2^j-1$ and $p\gt j\ge1$, **suffix alone** has even length and can add exactly $2^{p-1}-2^{j-1}$ falls from either $h$. Thus the padded budget of $p-1$ NOTs is equivalent at polynomial cost to the original budget of $j-1$, even for an arbitrary nonmonotone core. This equivalence also holds at unrestricted size. Maximizing over both ends can spend one more slot when $l=0,h=1$. Starting with a zero and alternating is therefore different from appending ignored bits.

## Evidence and scope

[Exterior.lean](Exterior.lean) checks the ordered-walk arithmetic. `tally` charges falls to rank increments, `crop` subtracts a common offset while preserving scores up to translation, `exteriorBound` proves the limit and `alternate` and `sharp` attain the walk counts. The two walks in `sharp` are abstract with arbitrary intervening span. Their realization on a cube, the circuit constructions and their size accounting are hand arguments. From the repository root run `(cd lean && lean ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain/Exterior.lean)`. Lean 4.19.0 reported only `propext` and `Quot.sound` for `alternate` and `sharp`, plus `Classical.choice` for the other three declarations.

**Comparison.** [Kardeş v1, §6, Lemma 6.2](https://arxiv.org/pdf/2612.00464v1#page=11) exhausts the record before a monotone tail. [Fathi v1, Theorem 67](https://zenodo.org/records/25582128) already extends above a face with a chosen number of falls to constrain independent choices. His Theorem 55 instead charges two sets of falls that cannot coexist on one chain. Here both charges can be concatenated around a complete arbitrary core. The two-way cut transfer, optimized split and surviving numerical record cap concern an individual circuit with no independence condition. These are deductions from existing methods. Priority is open.
