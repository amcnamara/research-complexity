# What a compiler needs beyond the two frozen outputs

**SIGN · middle · barrier for an interface.** Even preserving the weak pointwise advantage of the **law**, with no requirement to preserve individual draws or probabilities, can cost logarithmically many complemented inputs at a common pair of branch oracles. This happens for a majority guard and simple increasing targets. The following bounds allow arbitrary adaptive positive processing and polynomially many calls **in mean**. They also quantify how much source-dependent wiring can buy back the loss.

We use [BAND's address comparison](../neg-band-readonce/menus.md) at `a21397785651eaa9907c38ac3f40d869965dd6b7` and [its information argument](../neg-band-readonce/information.md) at `8e350070483e5710f0df200b93b665b742ed1ecb`. Its positive wiring assumption excludes the literal drops here. A direct charge of one entropy record per possible literal hit could already exceed the entire useful information at our advantage. Instead the decoder **sees** the literal hits, so we charge them against the error. The ordered pairs are close enough to make these hits rare and still hide the opposite endpoint from polynomially many positive probes.

## Model and conclusion

A compiler can inspect the entire source law, then sample a wiring $Z$ before the input. The wiring sees the input, its selected complemented raw positions $T$, and both frozen-branch replies at each site. Query words and the answer are positive functions of the supplied rails and earlier replies, with unrestricted sharing. A site can change the whole word, including any selectors. No internal branch gates are exposed. The guard itself and all source-independent positive processing can be free in the lower bound. Put $`Q=\mathbb E[\#\text{sites}]`$ and $`b=\mathbb E|T|`$, bounded per source. A common law chooses the same distribution of wirings for every source with the given guard and cap. We also allow the distribution to depend arbitrarily on the source and measure the information in the resulting wiring, excluding the oracles.

Use a power of two $N$, $`K=N^3`$, $`\ell=\log_2 K`$ and $`n=N+2\ell`$. The test sources below cost $`O(n^4)`$ gates, uniformly in all parameters. Give them pointwise signed advantage $`c\log_2(n)/n`$ by mixing the deterministic one-NOT computation with a fair bit, using the deterministic computation with that probability. The compiler is given access to the nonconstant draw at every site. The weights and constant draws are public. Fix **any** desired output margin $`\eta=c'\log_2(n)/n`$ for fixed $`c'\gt0`$. Fix the call bound $`Q\le n^a`$ with $`a\ge0`$ and take a fixed integer $`r\gt a+10`$.

* A common wiring law requires $`b=\Omega_a(\eta N)=\Omega(\log n)`$. The order suffices on the tests.
* With $`b=o(\log n)`$, even an arbitrary randomized compiler must reveal at least $`(1-o(1))K\eta^2/(2\ln 2)`$ bits about the supplied description in the experiment below. This is sharp to leading order. It also prices the log cardinality of a finite menu with source-dependent **randomized** selection.
* If the compiler instead chooses **one fixed entry per source**, each entry itself being a randomized law, the log cardinality must be $`(1-o(1))K`$ at the same literal budget. The $K$ bits suffice.

The two lower bounds on information concern instructions beyond the oracle replies. Positive circuits tailored to each target are easy. No lower bound on their unrestricted size follows.

## Sources and ordered tests

Let $`G(w)=[|w|\ge N/2]`$ on the data bits. Write $D$ for a double selector pair and $`e_i`$ for the conjunction of the prescribed choices in all pairs for address $i$. As in [the selector example](votes.md#a-sharp-example-with-different-guards), at $`D=0`$ at most one address holds, and the address persists under increases that keep $`D=0`$.

Take $K$ independent uniform ordered pairs $`X_i\subseteq Y_i`$ of weights $`N/2-r,N/2+r`$. Call the tuple $E$. Independently take uniform roles $`R\in\{0,1\}^K`$. The source description $S$ includes the roles and **only** $`X_i`$ for role one or $`Y_i`$ for role zero. For each role vector define the following functions using the same pairs.

```math
\begin{aligned}
g_i^1(w)&=G(w)\lor[X_i\subseteq w],&
g_i^0(w)&=G(w)\land[w\not\subseteq Y_i],\\[0pt]
F_R&=D\lor\bigvee_i(e_i\land g_i^{R_i}),&
A_R&=G\land F_R,\quad B_R=G\lor F_R.
\end{aligned}
\qquad (14)
```

The one-NOT source $`A_R\lor(B_R\land\neg G)`$ returns the total increasing $`F_R`$. Direct counting and sharing give $`O(N^2+K(N+\ell))`$ size including both branches and the NOT. In particular no complexity of computing this source is hidden in the oracle definition. On test $i$ use the exact selector and the **visible** endpoint of that address. The answer is $`R_i`$. The opposite endpoints are used only in the proof. Every choice of pairs and roles must work pointwise.

Conditioning on the visible endpoint at an address leaves a uniform set of $`2r`$ changes among $`N/2+r`$ possible positions. Put

```math
\rho=\frac{2r}{N/2+r},\qquad p=KQ\rho^r,\qquad g=b\rho .
\qquad (15)
```

Given $X$, a fixed high query contained in $Y$ must guess at least $r$ specified changes. Given $Y$, a fixed low query containing $X$ must guess at least $r$ changes in reverse. In either case the probability is at most $`\rho^r`$ by sampling without replacement. A fixed literal position hits the changed set with probability at most $`\rho`$. These estimates apply after conditioning on $S$ and $Z$, since the compiler does not see any hidden endpoint. In particular, for each $i$,

```math
\Pr[T\cap(Y_i\setminus X_i)\ne\varnothing]\le g.
\qquad (16)
```

The two local tests at the same address have identical selectors, so their literal comparisons involve only the changed data bits.

## Separating query marks from literal errors

For the chosen deterministic wiring run the $K$ visible tests on its actual source. Mark address $j$ if **any** run has a site selecting $j$ with no double and satisfying one of the following.

* For role one its data query is high and contained in $`Y_j`$.
* For role zero its data query is low and contains $`X_j`$.

Write $M$ for the record with the role at a marked address and a blank elsewhere. Conditioned on $S,Z$ all the queries in these runs are fixed, including those depending on the local replies. Union over sites and runs and average back. Each address is marked with probability at most $p$, even for a random number of sites fixed by the wiring. There is no conditioning on being the first failed comparison. With binary entropy $`H_2`$ and $`p\le1/2`$ this gives

```math
H(M)\le K(H_2(p)+p).
\qquad (17)
```

Fix $E,Z,M$ and an address $i$ with no literal hit. All role vectors with this record whose answer on test $i$ is correct must have the same role there. To see this, compare a correct role one below with a correct role zero above. Raw inputs and supplied complementary rails are ordered. Thus a drop requires a first dropping reply with ordered queries, say $`u\subseteq v`$. Either reply drop requires $F$ of the lower source to accept $u$ and that of the upper to reject $v$. Neither query can have a double. Both must select the same address $j$. Equal roles there are impossible by monotonicity, and reversed roles by $`g_j^0\le G\le g_j^1`$. Thus the lower role there is one and the upper zero.

A drop on $A$ forces the lower query high and the upper data inside $`Y_j`$, marking $j$ below. A drop on $B$ forces the upper query low and the lower data to contain $`X_j`$, marking $j$ above. Both contradict equal records with differing roles. This comparison permits $`j\ne i`$.

**Direct common-law test.** Even a single address with no selectors suffices when no source-dependent information is allowed. Couple the same wiring on the two sources, one with endpoint $`X`$ and one with endpoint $`Y`$. A drop is necessary with probability at least $`\eta`$. Now the literal set is independent of both endpoints, so each complemented position hits with probability $`2r/N`$. A first query drop has one of the two necessary events above. Averaging over the pair gives

```math
\eta\le \frac{2rb}{N}+2Q\rho^r.
```

The identical argument works at one address of (14) with all other roles equal, because the first drop must then select that address. The single-address sources need only $`O(N^2)`$ gates. In particular the logarithmic lower bound for common access needs neither selectors nor entropy.

**Decode** that common value if it exists, using any default when no role vector is correct. If there is a literal hit, identifiable from $E,Z$ alone, use an independent fair bit. On the no-hit event the decoder is right whenever the original computation is right. On the hit event it loses at most half that event's probability relative to the computation. Thus the error per bit is at most $`(1-\eta+g)/2`$. No description of the hit locations is charged to $M$.

For $`g\le\eta`$ the error indicators, together with the decoder's independent coins, recover $R$ from $E,Z,M$. By subadditivity and the chain rule in bits,

```math
I(S;Z)=I(E,R;Z)\ge I(R;Z\mid E)
\ge K\left(1-H_2\left(\frac{1-\eta+g}{2}\right)-H_2(p)-p\right).
\qquad (18)
```

Indeed $`H(R\mid E)=K`$, $S$ is determined by $E,R$, and $Z$ depends on these only through $S$. The independent coins leave the conditional entropy unchanged. The law may have arbitrarily large finite support. No cap on the size of a single draw is used.

Here $`p=O(N^{a+3-r})`$ and $`H_2(p)+p=o(\eta^2)`$. For a common law the left side vanishes, so $`g\ge(1-o(1))\eta`$ by the binary entropy expansion about one half. If $`g\gt\eta`$ this conclusion already holds. For $`b=o(\log n)`$ one has $`g=o(\eta)`$, giving the claimed leading term in (18).

## Fixed selection of a randomized entry

Let $W$ denote the one entry selected from the description, fixing a whole distribution before evaluating it. For each source and tuple of pairs form a new record $`M'`$ indicating the role at $j$ only if its probability of a query mark over that entry's coins is at least $`\eta/(4K)`$. By (15) and Markov's inequality each address is recorded with probability at most $`p'=4Kp/\eta=o(1)`$, so $`H(M')=o(K)`$ by the argument of (17).

For fixed $E,W$ the hit probability at $i$ is known. When this probability is less than $`\eta/2`$, any two role vectors having the same $`M'`$ and selecting this entry must agree at $i$. Otherwise couple the same wiring on both tests. The two acceptance probabilities differ in the required direction by at least $`\eta`$. A drop requires a literal hit or, as above, a mark in one of the two runs at an address where roles differ. Every differing address has blank record on both sides. By a union bound the probability of a drop is strictly below

```math
\frac{\eta}{2}+2K\frac{\eta}{4K}=\eta,
```

a contradiction. The expected number of addresses with hit probability at least $`\eta/2`$ is at most $`2Kg/\eta=o(K)`$ by (16). Their locations are known to the decoder. Only those bits remain to specify, so $`H(R\mid E,W,M')=o(K)`$. It follows that $`I(S;W)\ge K-o(K)`$. In particular this lower-bounds the log cardinality of the menu. This argument avoids amplifying to a deterministic solution, which would multiply the charge for complemented positions.

## Matching upper bounds on these tests

**Common law.** With probability $`\eta`$ call the branches once and supply $`\neg G`$ by dual counting on all $N$ complemented inputs, otherwise use a fair bit. The resulting signed margin is $`\eta`$ at mean charge $`\eta N`$ and polynomial mean size. This upper bound uses the accessible exact draw in the test law.

**Source-dependent instructions.** With a proposed vector $u$ of decoded roles use one site at the input and output

```math
D\lor A_R\lor\left(B_R\land\bigvee_{i:u_i=1}e_i\right).
\qquad (19)
```

There is no need for literals. With no valid address and no double the answer is zero. At a valid address only its own role matters, since $B_R$ is correct for role one and $A_R$ for role zero. Supplying the exact roles suffices for the fixed-entry bound. For mutual information flip each role independently with probability $`\epsilon=(1-\eta)/2`$. Then (19) is correct with probability at least $`1-\epsilon`$ on every input and $`I(S;u)=K(1-H_2(\epsilon))`$. This is the required leading term, with the role decoder and the positive branches all of polynomial size.

**Finite menu with randomized selection.** The information lower bound still applies since $M_0$ entries can reveal at most $`\log_2 M_0`$ bits if all further randomness is independent of the source given the entry. The same holds when the decoder also has source-independent public coins used for selection, by adjoining them before conditioning. Here is the covering argument to check its precision as the margin vanishes. It adapts [Ambainis, Nayak, Ta-Shma and Vazirani, Theorem 5.2](https://people.eecs.berkeley.edu/~vazirani/pubs/qc.pdf#page=10) and [BAND's fixed-error application](../neg-band-readonce/information.md).

Put $`\xi=\eta^2`$ and $`d=\lfloor K(\epsilon-2\xi)\rfloor`$. A Hamming ball of radius $d$ contains at least $`2^{KH_2(d/K)}/(K+1)`$ strings by considering the modal binomial term at parameter $`d/K`$. A union bound on independent uniform centers thus gives a covering with log cardinality at most

```math
K(1-H_2(d/K))+O(\log K)
=(1+o(1))K\eta^2/(2\ln 2).
```

Indeed $`1-2d/K=\eta+O(\eta^2+1/K)`$ and $`\log K=o(K\eta^2)`$. Choose a covering center for each string. Before encoding, permute positions uniformly and add a uniform binary shift. The transformed string is independent of the permutation. Undoing both transformations on the selected center gives error at most $`d/K`$ at each original position. By Hoeffding and a union bound over $`K2^K`$ string-position pairs, a fixed list of $`O(K/\xi^2)`$ such transformations, sampled uniformly at compilation, suffices for error at most $`\epsilon`$ at every position of every string. The additional index costs $`O(\log n)`$ bits. Each menu item uses the positive wiring (19) with its decoded vector fixed. This is a nonuniform menu count, with no claim of a polynomial algorithm for finding a center.

The common-law obstruction prices a specific interface even when the answers on different source draws may be redesigned jointly. The internal gates in (14) already include $`F_R`$ itself. Reading that wire directly evades the comparison. The information bound quantifies this distinction without asserting any lower bound on the size of an arbitrary positive simulation.
