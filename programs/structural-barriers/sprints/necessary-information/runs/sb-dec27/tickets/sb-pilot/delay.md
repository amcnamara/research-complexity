# How long must the choice stay open?

[Contract and read charge (2)](pilots.md) · [A separate test of feedback](feedback.md)

## A necessary delay for any strict saving

Consider the actual capped experiment on independent fair input. Use $`k\to\infty`$, $`k=o(L)`$ and put

```math
h=\lfloor L-2k-\sqrt L\rfloor .
```

In each group stop the preliminary third-bit stream when the absolute vote gap first reaches $h$. Call the **first** of these two requests the group's contact.

* A read of $c$ after that stream has stopped.
* Local pair read number $`k+1`$.

Count a group at most once and only on a request actually made. Take the decision time in each group to be just before pair read number $`k+1`$, or termination if absent. One may use an earlier observable stopping time when the actual high label is determined by then. For each group $i$ let $`N_i`$ count distinct **other** contacts strictly after its contact and before its decision. Put zero if its contact is absent or after the decision. Let $N$ refer to a uniformly sampled group. This definition involves no analytical marks or hypothetical reconstructions.

Suppose $`\rho\le46/27-\epsilon+o(1)`$ for a constant $`\epsilon\gt0`$. For example, set

```math
R=\frac{6\ln2}{\epsilon^2}\left(\frac{80}{9}\right)^2,\qquad
m=\left\lfloor\frac{\epsilon}{2R\eta}\right\rfloor .
```

Then

```math
\boxed{P(N\ge m)\ \ge\ \epsilon/2-o(1).}
\qquad (10)
```

In particular a positive fraction of groups must take $c$ through a gap $`(1-o(1))L`$ and read it again before deciding. They must remain undecided in the stated sense across at least a constant times $`1/\eta`$ other contacts. This tests history dependence even when the order sign stays private throughout.

A schedule with $`\eta N\to0`$ in probability has lower coefficient $46/27$. This subsumes bounded delay, growing delays of order $`o(1/\eta)`$ and any policy that only rarely takes its third bit that far before the decision. It also applies if the mean number of groups already contacted and awaiting a decision, sampled just before each contact and summed over contacts divided by $n$, is $`o(1/\eta)`$. Indeed that sum is exactly the mean of $`N_i`$ on the path. A protocol may still read all third bits early across arbitrarily large blocks. This possibility prevents using the delay conclusion alone to settle the question.

## A second marking experiment

Start again from the unconditioned observation law. Use the sign simulation of the first $k$ replies per pair member from [the first experiment](pilots.md#hide-a-random-subset-from-the-pilot). For $c$ use the sign at the first absolute gap $h$ and the path conditional on that sign. The path likelihood ratio is exactly $`3^h`$ in favor of that sign. Thus conditional on the sign the path distribution is independent of the truth. The walk stops almost surely since each block of $2h$ replies has probability bounded away from zero at fixed $h$ of being all correct. Pre-generate the stopped path even if the tree uses only part of it.

Let $`O=(o,o_c)`$ denote these three signs, $`X=(x,c)`$ the local physical truth, and use $Y$ for the reconstruction as before. Write

```math
\delta=(1+3^k)^{-1},\qquad
\delta_h=(1+3^h)^{-1},\qquad
p=P(X=O)=(1-\delta)^2(1-\delta_h).
```

For any $`0\lt r\le r_0=8\delta^2\delta_h`$, mark groups independently with probability $r$. Use independent uniform signs for all three bits in a marked group. On unmarked groups subtract $`r/8`$ from each atom of the ordinary sign law given the truth and divide by $`1-r`$. The minimum mass is $`r_0/8`$, and the resulting experiment has the original law. In particular one can use $`r=R\eta`$ for every fixed $`R\gt0`$ at small enough slack since

```math
r_0\ge 3^{-2k-h}\ge\eta\,3^{\sqrt L}.
```

Give the analyst the tapes, all marks, all signs, the independent randomness simulating their paths, all further correctness signs and the complete unmarked truths. Reveal a marked triple at its contact, before giving the observer the reply. Append untouched marked groups in index order at termination. The next index is known before revealing the triple. Under $P$ the next triple is uniform. Under the reference given also $B$ it is the inverse transform of the reconstructed answers with independent errors of probability $1/3$. These conditional laws hold even with adaptive interleaving. Equation (1) applies with the same $`n\gamma`$ because the kernels are shared. Here $`\mathbb E_*`$ again means expectation normalized by $`nr`$ over marks, now in this second experiment.

## What can be predicted at the contact?

Let $G$ be any sign recorded by this analyst at the group's reveal, without access to its truth or the report. It can depend on the preliminary signs and every previously revealed triple. Use the following functions, where $`D(y)=(y_a\oplus y_c,y_b)`$ and $y$ denotes any physical triple.

```math
\begin{aligned}
t_O(y)&=\tau(o\oplus D(y)\oplus(o_c,0)),\qquad z_O(y)=\chi_{o_c\oplus y_c},\\[0pt]
U_O(X,Y)&=8\mathbf 1_{\{X=O\}}t_O(Y),\\[0pt]
R_O(X)&=(8-\tfrac89 z_O(X))t_O(X).
\end{aligned}
```

Given $Y$ under the backward channel,

```math
\mathbb E^\circ U_O(X,Y)
=(\tfrac89-\tfrac8{27}z_O(Y))t_O(Y)
=\mathbb E^\circ R_O(X).
\qquad (11)
```

These expectations fix the history and signs. For the first equality, whenever $`t_O(Y)\ne0`$ the backward mass at $O$ is $2/27$ or $4/27$ according to the third error. For the second, $`t_O`$ uses two characters of answer weight two and $`z_Ot_O`$ uses characters of weight one. Their multipliers are $1/9$ and $1/3$. In other words (11) inverts just the two characters needed here. Also $`R_O`$ has uniform mean zero and vanishes at $O$. Thus $`|U_O-R_O|\le80/9`$, using the disjoint supports.

Under $P$ without the report, $`\mathbb E_* G R_O(X)=0`$. Under the reference with the report, the next conditional mean of $`G(U_O-R_O)`$ is zero. The chain rule and Pinsker at the successive reveals, just as in (4), give

```math
\left|\mathbb E_* G U_O(X,Y)\right|
\le\frac{80}{9}\sqrt{2\gamma/r}.
\qquad (12)
```

This is a bound on a predictor **before** the contact reveal. It uses a single report, even if the whole report is chosen well after the contacts.

## Simulate until the decision

At a mark's reveal, predict the sign by substituting $O$ for that group's truth. Replay the tree until its decision or the first new marked contact in another group, returning an arbitrary sign in the latter case if still undecided. Already recorded decisions need no replay. All earlier truths that can be needed are available and further preliminary replies are pre-generated. In particular no new marked truth is needed just to identify the next contact. The simulation may depart from the real path on a false substitution, which does not matter on $`X=O`$.

Write $E$ for the event that another marked contact intervenes in the interval counted by $N$. Given that the chosen index is marked and $`X=O`$, the joint experiment affecting the path, including all **other** marks, has the ordinary law conditional on $`X=O`$. This follows from the constant conditional probability of that mark on agreement and because the tree does not see it. On agreement $`t_O(Y)=\tau(s)`$. The replay agrees with $F$ unless $E$ occurs. Since the marked agreement probability is $1/8$, the triangle inequality gives

```math
|A|\le 2(1-p)+\left|\mathbb E_* G U_O(X,Y)\right|
+2P(E\mid X=O).
\qquad (13)
```

For any positive integer $m$, the unconditional probability of an intervening mark in the first $m$ contacts of the interval is at most $`rm`$. To justify this with adaptive contacts, fix the sampled group and another index $j$. Whether $j$ is one of these contacts is decided before using its first reply beyond the preliminary data. One can determine this event with all other randomness, $`O_j`$ and its simulation seeds, without $`X_j`$ or its mark. Under the actual uniform-input experiment $`O_j`$ is uniform whether or not marked. Therefore the probability of membership and marking equals $r$ times that of membership. Sum over $j$. This argument uses the first request beyond a stream, never a test on its reply. It allows any dependence of later requests on earlier replies.

Consequently

```math
|A|\le 2(1-p)+\frac{80}{9}\sqrt{2\gamma/r}
+\frac2p\big(P(N\ge m)+rm\big).
\qquad (14)
```

For $`r=R\eta`$ and $m$ as in (10), the middle term tends to $`\epsilon`$ and $`2rm\le\epsilon`$. As $`p\to1`$, (2) and (14) prove (10). The limits take $n$ to infinity first. In particular there is no assertion that a positive fraction of a fixed finite block must be marked as slack vanishes.
