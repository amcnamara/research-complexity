# CHECK · The fixed-column polynomial gate

**Verdict.** Confirmed for the `chain` obligation. For all sufficiently large $m$ and **every** prime field in the question there is one public matrix $T$ that works for all encoders. Uniformly for those choices,

```math
w=N,\qquad a\le 3072(2m+1),\qquad b_{\min}=1,\qquad
\min_{\mathrm{chains}}\max(p,q)=\Theta(N).
```

The first length is an upper bound. The difficulty is that a certificate which is easy to verify might also locate the query once combined with a short supplier message. Below I bound what it can reveal, then use a pair of adjacent subsets to test both messages without a list decoder.

**Scope.** I checked the [fixed-column corollary](https://github.com/amcnamara/research-complexity/blob/0c1a93ff02f50cc33eb645ee9c194b615bd6ce85/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/comparison.md#corollary-with-a-logarithmic-first-message) of `sb-sublinear`, including the needed parts of the [construction](https://github.com/amcnamara/research-complexity/blob/0c1a93ff02f50cc33eb645ee9c194b615bd6ce85/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/proof.md) and [simulation](https://github.com/amcnamara/research-complexity/blob/0c1a93ff02f50cc33eb645ee9c194b615bd6ce85/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/simulation.md). I read all eight default files by `git show` at `0c1a93ff02f50cc33eb645ee9c194b615bd6ce85` and checked the pinned hashes. The other column regime, comparison examples and any separately linked claims are outside this verdict.

**Prior exposure.** I previously reviewed the deterministic opening, public coins, fractional cover, allocation, weighted, total-query, permutation and marked tuple statements in this run. I had seen related program material, leads and searches. Context compaction left a summary of the earlier work. I froze the test and exposure from this assignment before receiving its source. This is an informed check. My adverse tests included extra surviving linear functionals, exceptional observer inputs and leakage after conditioning on the first message. The alternative arguments below were developed after the pin.

## What the two codes pay

Use $`d=2^m`$, $h=1024$, $N=hd$, $s=N/4096$ and $`d^2\lt L=|F|\lt 2d^2`$. Write $`u*v=[u][Jv]`$ in the indicated homogeneous coefficient order with reversal $J$. The supplier knows $`(S,R)`$, the observer knows $`(G,Y,W,V)`$ and the reader knows $i$. Only $`i\in S\cap G`$ is required. The gate multiplies $`V_i`$ by the indicators of $`W=\Phi`$ and $`\iota(W)=1`$, where

```math
\Phi=\sum_{j=1}^h\big(S_j*G_j+(T^{\mathsf T}R_j)*Y_j-R_j*(TY_j)\big).
```

All messages include control in fixed lengths. Public maps and local computation are free. Success for the first code and chain is pointwise at least $2/3$ over independent public coins drawn after fixing a legal triple. The second code is exact.

* **Weight.** Use one incident rectangle for each position. For the reverse inequality fix $R$, draw a uniform set of size $s$ and then a uniform member. The mass of any complete rectangle with $v$ reader positions, $`1\le v\le s`$, is at most $`(v/s)(s/N)^v\le 1/N`$ by sampling without replacement and $`v\le 2^{v-1}`$. All other rectangles have zero mass. Integrate the covering constraints to obtain $`1\le w/N`$.
* **Exact bit.** The middle coefficient of a reversed product is the dot product. The mask contributes $`R_j^{\mathsf T}TY_j-R_j^{\mathsf T}TY_j=0`$ there. Since $`s\lt L`$, the true middle coefficient determines the ordinary intersection count. When both tests pass send the unique common position's bit, otherwise zero. Two valid inputs differing just in that bit at the same query exclude zero bits.
* **First code and chain.** At a common uniform point $`(u,1)`$ from $`d^2`$ distinct choices, send the evaluations of $`[S_j]`$, $`[T^{\mathsf T}R_j]`$ and $`[R_j]`$ for all $j$. The receiver can evaluate the reversed factors locally and compare with $W$ while checking its middle coefficient exactly. A false equality leaves a nonzero univariate polynomial of degree at most $`2d-2`$ by homogeneity, even when $W$ is zero. Thus error is at most $`(2d-2)/d^2\lt1/3`$. Charge $`3h\lceil\log_2 L\rceil`$ bits. The separate receiver reads the requested bit on acceptance and returns zero otherwise. In the chain the observer sends the whole table on acceptance and a zero table otherwise. This gives $`p=a=O(\log_2 w)`$ and $q=N$.

## Why one matrix suffices

Let $`V_t`$ here denote the space of binary forms of degree $t$, distinct from the input table. For a functional $`\xi`$ on $`V_{2d-2}`$ put $`(H_\xi)_{ab}=\xi_{d-1+a-b}`$ in the dual monomial coordinates. Then $`H_\iota=I`$, $`H_\xi J`$ is symmetric Hankel, and evaluating the certificate gives

```math
\xi(\Phi)=\sum_j\big(S_j^{\mathsf T}H_\xi G_j+R_j^{\mathsf T} C_\xi Y_j\big),\qquad
C_\xi=TH_\xi-H_\xi T.
\qquad (1)
```

For nonzero homogeneous $D$ of degree $`e\lt d`$ set $`U_D=(D V_{d-1-e})^\perp`$ and $`K_D=(D V_{2d-2-e})^\perp`$. Both have dimension $e$ by injectivity of multiplication. The image of $`H_\xi`$ is contained in $`U_D`$ exactly when $`\xi\in K_D`$, since the products of the remaining factors span the required space. For $`D'=\mathrm{lcm}(D,E)`$ of degree below $d$, intersecting the spaces of multiples gives $`U_D+U_E=U_{D'}`$ and $`K_D+K_E=K_{D'}`$.

For rank $`k\lt d`$ of $`H_\xi`$, choose a least-degree nonzero $E$ with $`\xi\in K_E`$ using the left kernel in degree $`d-1`$. If $D$ is another relation of degree at most $`d-1`$, its multiples and those of $E$ in degree $`2d-2`$ span the multiples of their gcd. Dimension subtraction gives equality because their lcm has degree at most $`2d-2`$. Minimality forces $`E\mid D`$. Thus the left kernel consists of multiples of $E$, so $`\deg E=k`$, the column space is $`U_E`$ and the row space is $`J U_E`$. This includes rank zero and factors at infinity.

Choose $T$ uniformly among all matrices. Two estimates suffice.

1. For every $D$ of degree $`e\le d/8`$, require that $`u\in U_D`$ and $`Tu\in U_D`$ force $u=0$. Require the same for $`T^{\mathsf T}`$ on $`J U_D`$. For either condition there are fewer than $`L^e`$ nonzero vectors to check per form, with failure probability $`L^{e-d}`$ per vector. The total is bounded by $`2\sum_{e\le d/8}L^{3e+1-d}=o(1)`$. In particular $`B_D=U_D+TU_D`$ has dimension $2e$.
2. Suppose $`H=H_\xi`$ satisfies $`\mathrm{rank}(H-\lambda I)\gt d/32`$ for every scalar. Greedily select $`t=d/64`$ independent pairs $`(v,Hv)`$, meaning all $2t$ vectors are independent. After $`j\lt t`$ pairs with span $U$, exclude $U$ and the preimages of $U$ under all $`H-\lambda I`$. The number excluded is at most $`L^{2j}+L\cdot L^{d+2j-d/32-1}\lt L^d`$. For fixed pairs the $t$ commutator values are independent uniform vectors by revealing $T$ on these inputs. If their rank is at most $`t/2`$, some $`t/2`$ of them span all. Even summed over all functionals the failure probability is at most $`L^{2d-1}2^t L^{-(d-t/2)t/2}=o(1)`$.

Fix one successful $T$ before any message map. In the second case $`\mathrm{rank}\,C_\xi\ge d/128`$. In the other case apply the classification to $`H'=H_\xi-\lambda I`$ of rank $`k\le d/32`$, obtaining $E$. Then

```math
\mathrm{im}\, C_\xi=B_E.
\qquad (2)
```

Indeed a functional $f$ killing the commutator satisfies $`T^*(H')^* f=(H')^* T^* f`$ on the dual. Both $`(H')^* f`$ and its image under $`T^*`$ lie in the row space. The first condition gives $`(H')^* f=0`$, then $`(H')^* T^* f=0`$. Thus $f$ kills both summands of $`B_E`$, and the converse follows by subtraction. This proves (2) by duality and excludes any other universally unmasked direction modulo $`\iota`$. For particular $Y$ this conclusion could fail completely, for example at $Y=0$.

## Simulating after arbitrary first messages

For the lower bound take $`p\le N`$ since larger messages already suffice for the lower estimate. Fix the public tape and extend any maps on impossible inputs arbitrarily. Let $`M=A(S,R)`$ be arbitrary, and let $R,Y$ be independent uniform arrays independent of the sets. For every fixed $S,G$ with one common position I will compare the true experiment $`W=\Phi`$ with the following one. The sender, knowing only $S$, samples $R$ and sends an augmented message $U$ including $M$. Given only $U,G$ and the fixed count one, the receiver draws $`Y,W`$. The extra bits and private draws serve only in the lower-bound experiment.

### A single maximization per leaf

Fix $S$ and one message class of arrays. Write $`H_0=L^{hd}`$, $`P=2^{p+12}`$ and $`c_D=L^{he}`$. In the current remainder of size $`n\ge H_0/P`$, maximize

```math
c_D |A|,\qquad
A=\{R\text{ in the remainder with a specified value on }B_D\}.
```

The maximum is over all nonzero forms of degree at most $`d/8`$ and all values of the pairings of all columns on a public basis of $`B_D`$. A constant form allows the entire remainder. Dimension gives $`c_D^2|A|\le H_0`$, so

```math
n\le c_D |A|,\qquad c_D\le P,\qquad
e\le e_*=\frac{p+12}{h\log_2 L}\le d/1024
\qquad (3)
```

for sufficiently large $m$, uniformly even for $p=N$. For any extension $`D'=DF'`$ by degree $`1\le r\le d/32`$, still below the cutoff, maximality bounds the fraction of $A$ with **any** specified value on $`B_{D'}`$ by $`c_D/c_{D'}=L^{-hr}`$. This handles a first map that singles out a large projection without assuming any independent columns on the leaf.

Remove just $A$, then maximize again until the remainder is below threshold. Use fixed tie rules. Summing the discarded mass over messages costs at most $`2^p/P=2^{-12}`$. This alternative to the pinned restriction procedure gives its two needed bounds in one step. The pinned procedure also preserves $`|A|\ge H_0/(P c_D)`$ at each restriction since it retains more than $`L^{-hr}`$ of the current set. The same cap restores the degree bound in (3) after each extension.

### The slice determined by the message

Send a flag and, on a leaf, $e$, the coefficients of $D$, and each column's pairings of $S$ on $`U_D`$ and $R$ on $`B_D`$. With padding the total length including $M$ is

```math
p'=p+1+\lceil\log_2(d+1)\rceil+
\big(1+(1+3h)\lfloor e_*\rfloor\big)\lceil\log_2 L\rceil
\le 5p+O(\log_2 d).
\qquad (4)
```

The coefficient of $`p+12`$ in the extra field cost is bounded by $`(3+1/h)(1+1/\log_2 L)`$. There is no leaf index. Draw a fresh uniform $Y$. For $`\xi\in K_D`$ the first term of (1) uses only $`U_D`$ and the second only $`B_D`$. Thus the receiver knows the values of the true certificate on

```math
\mathcal K=K_D\oplus F\iota.
```

The sum is direct because the identity matrix has rank $d$. Return a uniform form on this affine slice, using one for the central value. The slice exists for every such assignment by linear independence of a basis of tests. On the discarded mass use any form with middle coefficient one. This prescription continues to make sense on the artificial inputs used below where the actual count would differ.

### Error at a fixed column count

Condition on the leaf for analysis. Here $R$ is uniform on the leaf, and $Y$ stays uniform and independent because leaf membership depends only on $S,R$. For each $Y$, translate the affine slice to its direction space. Its characters are indexed by cosets of $`\mathcal K`$ in the dual of the form space, using a primitive root of unity of order $L$ denoted by $`\omega`$. Let $`\rho_Y`$ be the density of the true certificate relative to uniform on the slice. By orthogonality, the uniform mean of $`(\rho_Y-1)^2`$ is

```math
\sum_{[\xi]\ne0}\left|\mathbb E_{R\in A}\,\omega^{\xi(\Phi)}\right|^2.
```

Translation affects only phase. Expanding a square with independent $`R,R'\in A`$ and averaging over $Y$ leaves exactly the probability that every column difference annihilates $`\mathrm{im}\,C_\xi`$. Indeed the nonconstant linear phases average to zero by (1). This also checks the pinned collision normalization. Representatives of the same coset give the same event.

* If a representative has the small shifted rank of (2), write $`D'=\mathrm{lcm}(D,E)=DF'`$ and $`r=\deg F'`$. Here $`r\le d/32`$. If $r=0$, then $`\xi-\lambda\iota\in K_E\subseteq K_D`$, impossible for a nonzero coset. The pairings on $`B_D`$ already agree and $`B_D+B_E=B_{D'}`$. For fixed $R'$ the required probability is at most $`L^{-hr}`$ by maximality. Since $`\xi-\lambda\iota\in K_E\subseteq K_{D'}`$, each such coset has a representative in $`K_{D'}`$. There are at most $`L^{r+1}`$ choices of $F'$ of degree $r$, and at most $`L^r`$ cosets per choice. In fact the image of $`K_{D'}`$ modulo $`\mathcal K`$ has dimension $r$ by the direct sum and the inclusion of $`K_D`$.
* Otherwise the event for fixed $R'$ imposes at least $`hd/128`$ independent equations in the ambient array space. By (3) the leaf fraction is at most $`P^2 L^{-hd/128}`$.

The mean squared density error over $Y$ and the simulated point is therefore at most

```math
\begin{aligned}
\Delta &=
\sum_{r=1}^{d/32}L^{2r+1-hr}+L^{2d-1}P^2 L^{-hd/128}\\[0pt]
&\le \frac{L^{-1021}}{1-L^{-1022}}+2^{2(p+12)}L^{-6d-1}=o(1).
\end{aligned}
\qquad (5)
```

Here $h=1024$, $`p\le1024d`$ and $`L\gt d^2`$. Both terms vanish uniformly. Cauchy–Schwarz bounds the change of a test taking values in $`[0,1]`$ on the leaf by $`\sqrt\Delta`$. Leaves with the same transmitted data use the same simulated distribution given $G$. Mixing back and charging the discarded mass gives error $`\varepsilon=2^{-12}+\sqrt\Delta\le1/24`$ eventually. This holds for tests of $`(M,Y,W)`$ chosen separately for each fixed pair $`S,G`$. The encoder has no access to $G$, the test or the target.

## Independent lower bound using two adjacent sets

Here is a different distribution and converse for the communication step. Reserve $s$ marked positions and $s$ private alternatives, one per mark. Encode a word $`X\in\{0,1\}^s`$ by choosing the mark for a one and its alternative for a zero. This always gives an allowed $`S(X)`$. Identify the marks with $`[s]`$.

Pick a uniform subset of the marks and an independent uniform coordinate $i$. The two endpoints of the resulting cube edge are $E$ with $i$ removed and $`D=E\cup\{i\}`$ with it added. Let $`G=[s]\setminus E`$ contain only marks. Make $X$ fair and independent on $E$, set $`X_i=1`$ and set the other bits to zero. The unique common position is $i$. Draw independent uniform $`R,Y,V`$ and take $`W=\Phi`$. These choices all precede the public coins. Fix a tape achieving mean success at least $2/3$ on this legal distribution. The simulation test at fixed $S,G$ averages correctness on $`V_i`$ over the independent table. In particular $i$ is known to the test, never supplied to the simulator.

**Bit estimate.** For independent fair bits $`X_j`$ and an arbitrary randomized encoding $Z$ of $k$ bits, put $`b_j(Z)=2\Pr[X_j=1\mid Z]-1`$. With entropy in bits,

```math
\sum_j \mathbb E b_j(Z)^2
\le 2\ln(2)\sum_j I(X_j;Z)
\le 2\ln(2)\,k.
\qquad (6)
```

The first inequality follows since $`1-H_2((1+t)/2)`$ vanishes with its derivative at zero and has second derivative $`1/((1-t^2)\ln 2)`$ in the interior, with endpoints by continuity. The second follows from independence, conditional entropy subadditivity and $`I(X;Z)\le H(Z)`$. The same proof conditions on any side information independent of the fair bits.

At each vertex $`A\subseteq[s]`$ use the law of $X$ fair on $A$, zero elsewhere. Generate $U$ by (4) from $`S(X)`$ with fresh sender randomness. Assign one number $`c(A,i)`$ per coordinate.

* For $`i\in A`$ use the total variation distance between the laws of $U$ conditional on $`X_i=1`$ and $`X_i=0`$. By Bayes this equals $`\mathbb E|b_i(U)|`$. Jensen and (6) bound the sum of squares over these coordinates by $`2\ln(2)p'`$.
* For $`i\notin A`$ let the simulator use $`G=[s]\setminus A`$ and count one. Run the observer on the result with a fresh uniform table. Set $`c(A,i)`$ to the probability of predicting $`V_i`$ minus $1/2$. No correctness assumption applies here. For fixed $A$ this experiment has a common report distribution for **all** these readers. Conditional on everything preceding the table, each absolute advantage is bounded by half the mean absolute posterior bias of that table bit given the report. Applying (6) to the report of $q$ bits and averaging by Jensen bounds the sum of these squares by $`(\ln 2)q/2`$.

Write $`r(E,i)`$ for the real planted success on the edge. The simulated mean success is within $`\varepsilon`$ on average over the edge's inputs. Compare to setting $`X_i=0`$ while keeping $G$ and feeding the same count one to the simulator. This only changes the distribution of $U$ at the receiver. The distance between the two message laws is exactly the first charge at $D$, since the other free bits are precisely those of $E$. The new success against the table equals $`1/2+c(E,i)`$. Hence

```math
r(E,i)\le \tfrac12+\varepsilon+c(D,i)+c(E,i).
```

Each uniform vertex and coordinate gives the same edge as flipping that coordinate. Thus the two charges together have expectation twice the mean of $`c(A,i)`$ at a uniform vertex and coordinate. Squaring after averaging and using the vertex bounds yields

```math
\frac{s}{64}\le s(1/6-\varepsilon)^2
\le 4\ln(2)\big(2p'+q/2\big).
\qquad (7)
```

Since $`s=N/4096`$ and (4) charges the entire augmented message, this forces $`\max(p,q)=\Omega(N)`$ uniformly. No simultaneous guarantee over readers, success on an illegal input or disclosure of a first message to the reader was used.

**Cross-check of the pinned route.** Its list argument is consistent with this result. At fixed observer context (6) bounds the sum of squared signed prediction biases by $`2q\ln 2`$. Threshold $1/6$ gives at most $72q$ entries and mean signed bias at least $1/3$ forces hit probability at least $1/5$. The simulated receiver can enumerate the table distribution. For the background $Z$ of size $`\ell=N/2`$, the selection conditional on $Z$ alone is uniform on its complement. At most $4s$ positions can have conditional inclusion probability above $1/4$ given $Z$ and a message. Any fixed $`s/16`$ slots in a random ordering of the selection all hit that set with probability at most $`(8s/N)^{s/16}`$ for each fixed message label, before conditioning on that label. A union bound over slot subsets and messages for the heavy positions costs $`2^{p'}(e_{\mathrm{nat}}/32)^{s/16}`$ with $`e_{\mathrm{nat}}=\exp(1)`$, negligible for $`p'=o(N)`$. The distinguished member remains uniform in the selection even given the background and message. On light positions conditional inclusion odds are at most $1/3$ and deleting the hit from the proposed observer set recovers its background uniquely. Summing avoidance probabilities gives the binomial ratio $`(N-s-\ell)/(\ell+1)\le1`$ for $`\ell=N/2`$. The resulting upper bound $`1/16+72q/(3s)+o(1)`$ contradicts $`1/5-\varepsilon`$ if both lengths are sublinear.

## Verification and boundaries

The three new Lean checks are [Image.lean](Image.lean) for (2) from row transversality, [Leaves.lean](Leaves.lean) for the full finite removal induction from a fiber cap and a trivial cell, and [Cube.lean](Cube.lean) for averaging both endpoints given the local bounds. In the partition theorem instantiate `H` with $`H_0`$, `P` with $P$ and each weight with $`c_D`$. In `twoEnds` use mean floor $2/3$, allowance $`1/2+\varepsilon`$ and vertex budget $`(\ln 2)(2p'+q/2)`$. All three and the two pinned declarations reported only `propext`, `Classical.choice` and `Quot.sound` with zero trust and warnings as errors. The polynomial classification, existence probabilities, instantiations, simulation, entropy estimates and protocol reasoning remain hand arguments.

The [independent replay](audit.py) uses $d=8$, $L=67$ for the geometry. With zero, one and eight basis columns of $Y$, mask ranks were respectively zero, eight and fourteen. A scalar matrix erased the entire mask. Fixing the form $Z$ and testing all $68$ linear extensions, including a repeated factor, gave $4488$ nonzero cosets across the extension spaces. Over the normalized representatives there were $67$ matrices of rank one and $4489$ of rank two. In every case adding the known projection to the commutator image gave the full extension. At cube dimension three the program tested all $`3^8=6561`$ first-bit channels with probabilities in $`\{0,1/2,1\}`$ and a specified weighted majority report. The largest local square sum was $5/4$ and the best mean success for this rule was $11/12$. These checks exercise identities at small sizes.

The pinned Python replay reproduced the three normalized collisions $`139/32,139/32,233/98`$, the gate test on $`2{,}044{,}416`$ legal entries per fixed auxiliary pair and the stated list margin $`2491/20480`$. I ran the two pinned Lean units directly. The parent shell script additionally reads three Lean sources outside the pin, so I excluded those dependencies. To replay from the repository root with the specified Mathlib build, run

```sh
set -eo pipefail
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain=$(cat lean/lean-toolchain)
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
"$HOME/.elan/bin/lean" +"$toolchain" --version
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-gate
parent=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear
pin=0c1a93ff02f50cc33eb645ee9c194b615bd6ce85
git show "$pin:$parent/replay.py" | python3 -B -
for unit in Rank Collision; do
    git show "$pin:$parent/$unit.lean" | "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true --stdin
done
python3 -B "$here/audit.py"
for unit in Image Leaves Cube; do
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$here/$unit.lean"
done
```

## Prior work and decision

These comparisons concern attribution only. The proof above is independent of them.

* [Aaronson and Wigderson, Theorem 7.4](https://www.scottaaronson.com/papers/alg.pdf#page=37) use polynomial verification in an inner product protocol with a paid witness. Here the proposed polynomial belongs to the observer input and false certificates have specified outputs. [Elkies, Proposition 1 and Corollary 2](https://nyjm.albany.edu/j/2002/8-5p.pdf#page=6) cover the minimum relation and Hankel rank. Neither step alone controls disclosure after an arbitrary message.
* [Nayak, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093#page=2) gives an entropy bound for random access encodings with a common recovery guarantee. Equation (6) is the elementary classical varying-bias calculation. [Sundaresan, ITCS 2025](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=1) has a common indexed bit promised across strings. For two strings, fixing the last index still couples the inputs through that bit. Here legality at the last index is a product.
* [Du, Mitzenmacher, Woodruff and Yang, Theorem 3.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) separate numbers of players on a different partial domain. Their [Theorem 5.7](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=15) uses a product input law. Our distribution correlates the inputs through the common mark and the polynomial. Factored legality does not supply that hypothesis.

I searched the program, history and public semantic indexes for polynomial certificates, Hankel recurrences, three-party one-way communication and random access codes, and compared primary texts after the freeze. The academic graph covered S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv snapshot 316 with updates through 25 December, and the July 2026 Crossref mapping. S2AG counts in the order (incoming, outgoing) were $`(2,0)`$ for the Du preprint and conference identifiers, $`(0,0)`$ for the journal, $`(70,0)`$ for Nayak under both identifiers, $`(4,32)`$ for the Sundaresan preprint, and $`(85,0)`$ and $`(13,0)`$ for the Aaronson–Wigderson conference and journal identifiers. The Sundaresan publication DOI and Elkies preprint had no local S2AG match. Searches included web checks and sampled citations. Editions and citation coverage remain incomplete. Priority is open.

**Decision.** The example rules out a uniform sublinear conversion even with a logarithmic first code and an exact second bit. The distinct remaining budget question is whether a bounded first length independent of $w$ suffices for such a conversion. No unrestricted access-order or complexity-class consequence follows.
