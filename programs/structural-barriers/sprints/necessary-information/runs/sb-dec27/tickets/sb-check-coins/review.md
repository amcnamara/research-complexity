# Pointwise public coins on the table family

**CHECK of `sb-chain`, 27 December 2026 UTC.** The [pinned statement](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md) and [result](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-chain.json) are at `eae10f8adb525e4a6c5db91cc6b6092ec32c4153`. This verdict covers only the two inequalities in (1).

* **Lower bound confirmed.** The entropy floor holds. An independent proof below gives $`\frac{bh}{54\ln 2}2^{-3p/t}`$ for the exponential term, which implies the stated bound with $`128\ln 2`$ in the denominator. Uniform average success suffices.
* **Upper bound confirmed.** The block code uses at most $`9b\max\{1,h2^{-3p/t}\}`$ report bits with pointwise success at least $2/3$. A variant below works even with a fixed finite number of fair public bits.

I had checked the deterministic opening and seen a checkpoint and report excerpt mentioning one third of the positions, squared biases, posterior entropy, the exponent, rounding and formal work. I froze the test before opening the public-coin proof or code. This was an informed review. The competing explanation was that choosing a first message after seeing the entire word might combine many weak predictions with a few certain ones to beat the proposed exponent. My test charges both adaptive choices by counting their possible messages.

## Experiment and access

Let $`h\ge2`$ and $`b\ge1`$ be integers, $t=bh$, and $`[n]=\{1,\ldots,n\}`$. Fix a legal input consisting of $`x\in[h]^t`$, $`u\in[t]`$, an unrestricted $`h\times b`$ bit table $V$, and $`(u',i,j)=(u,x_u,j)`$ with $`j\in[b]`$. With independent public randomness $R$, one common triple of maps sends $`A_R(x)`$ in $p$ bits and $`B_R(A_R(x),u,V)`$ in $q$ bits. The reader applies $`D_R`$ to the second message and its triple. Lengths are fixed nonnegative integers with padding. Computation and descriptions are free. There is no other communication. Write $`q_*(p)`$ for the minimum $q$ that recovers $`V_i[j]`$ with probability at least $2/3$ on each legal input.

Sample $`X,U,V,J`$ independently and uniformly, then impose the two equalities. Average the pointwise guarantee over this experiment. Since the input and message sets are finite, only finitely many triples of maps occur. Some seed has success at least $2/3$ **on average**. Fix it for the converse. In particular we never assume this seed works on each input or each first message.

## Two applications of the same finite inequality

For a finite nonempty set $L$, suppose $`\mathbb E\exp f_\ell(Z)\le e^c`$ for each $`\ell\in L`$. Any selector $`a(Z)\in L`$ satisfies

```math
\mathbb E f_{a(Z)}(Z)
\le \ln\mathbb E\exp f_{a(Z)}(Z)
\le \ln\sum_{\ell\in L}\mathbb E\exp f_\ell(Z)
\le \ln |L|+c.
```

**Report.** Fix an arbitrary first message $m$ and position $u$. For each table bit define signed agreement to be $+1$ for a hit and $-1$ for a miss. Let $`r_{ij}(w,V)`$ be this sign for prediction $`D(w,u,i,j)`$. Set

```math
a_{ij}=\mathbb E_V r_{ij}(B(m,u,V),V),\qquad
g(m,u,i)=\frac1b\sum_j a_{ij},\qquad S=\sum_{i,j}a_{ij}^2 .
```

Extend any unused inputs arbitrarily. For fixed report $w$, the signs are independent fair signs because all predictions are fixed and the table is uniform. The score $`f_w=\sum_{i,j}a_{ij}r_{ij}(w,V)`$ therefore has exponential moment $`\prod_{i,j}\cosh(a_{ij})\le e^{S/2}`$. Choosing the report by $`B(m,u,V)`$ gives expected score exactly $S$. Applying the inequality with $`2^q`$ choices yields $`S\le q\ln 2+S/2`$. Squaring each row mean and averaging gives, for an independent uniform symbol $I$,

```math
\mathbb E_I g(m,u,I)^2\le \frac{S}{bh}\le\delta,\qquad
\delta=\frac{2q\ln 2}{bh}.
```

**Supplier.** For $`s\ge0`$ and $`z\le1`$ we have

```math
e^{sz}\le\frac32+\frac32e^s z^2.
```

For $`z\le0`$ this follows from $`e^{sz}\le1`$. For $`0\le z\le1`$ the terms from degree two onward sum to at most $`z^2 e^s`$. The tangent to the exponential at $`\ln 2`$ gives $`e^{s/2}\ge s+2-2\ln 2\ge s`$, hence $`sz\le (1+e^s z^2)/2`$.

Set $`d=p\ln 2/t`$, $`s=3(d+\ln 3)`$ and $`C=(3/2)(1+e^s\delta)`$. For each **fixed** $m$, independence of the coordinates gives

```math
\mathbb E_X\exp\left(s\sum_u g(m,u,X_u)\right)
=\prod_u\mathbb E_I\exp(sg(m,u,I))\le C^t .
```

The actual first message $`A(X)`$ may depend on all coordinates. Its expected total score is $`\mathbb E_X\sum_u g(A(X),u,X_u)=t(2\Pr[\mathrm{hit}]-1)\ge t/3`$ by the fixed seed guarantee. The finite inequality for $`2^p`$ choices gives

```math
p\ln 2+t\ln 3=\frac{st}{3}\le p\ln 2+t\ln C .
```

Thus $`C\ge3`$ and $`\delta\ge e^{-s}=2^{-3p/t}/27`$. This proves the claimed exponential bound with room to spare, including when $p=0$. No independence of the symbols conditional on the first message was used.

**One word.** Average over $`X,U`$ and all table entries outside word $`X_U`$ to find a fixed setting with success at least $2/3$ over the uniform remaining word and bit position. For each possible report score the number of correct bits times $`\ln 2`$. Each fixed prediction word gives exponential moment $`(3/2)^b`$. The same inequality with $`2^q`$ choices gives

```math
q\ln 2\ge b\left(\frac23\ln 2-\ln(3/2)\right)
=b\ln 2\left(1-H_2(1/3)\right),
```

where $`H_2`$ is binary entropy in bits.

## Checks on the pinned argument

**Conditional index.** In the parent's notation $`M=A_R(X)`$, $`C=(R,M,U)`$ and $`I=X_U`$. Under $P$ these are the actual variables. Under $Q$ only $I$ is replaced by a fresh uniform symbol. In nats,

```math
D(P\Vert Q)=\frac1t\sum_u\mathsf I(X_u;M\mid R)
\le \frac1t\mathsf I(X;M\mid R)\le d.
```

The first inequality uses independence before conditioning on $M$ and subadditivity of conditional entropy afterwards. At fixed $C$ the entire table is still uniform independently of $I$. Each prediction and its error flag determine the corresponding bit. Thus that bit contributes at least $`(\ln 2)(1-H_2((1-a_{ij})/2))\ge a_{ij}^2/2`$ in mutual information with the report. As a function of the bias $a$, the information estimate vanishes with its first derivative at zero and has second derivative $`1/(1-a^2)\ge1`$ in the interior. Continuity covers the endpoints. Independence of the bits bounds the sum by $`q\ln 2`$. Averaging the one-word version uses the actual errors under $P$ and uniform $J$. Their mean is at most $1/3$, so concavity and monotonicity up to $1/2$ give the stated floor.

The parent's $g$ averages absolute biases. Its mean under $P$ is at least $1/3$, while $`\mathbb E_Q g^2\le\delta`$. Even a symbol ruled out by $M$ has a defined decoder and may contribute to the latter bound. For $`s_0=3(d+\ln 4)`$, discarding the nonnegative terms outside the support of $P$ before Jensen gives

```math
\ln\mathbb E_Q e^{s_0 g}\ge s_0\mathbb E_P g-D(P\Vert Q)\ge\ln 4 .
```

The chord bound on $`e^{s_0g/2}`$ gives $`e^{s_0g}\le2+2e^{s_0}g^2`$, forcing $`\delta\ge e^{-s_0}`$. This recovers the source constant. Replacing the actual success law by $Q$ at the outset would lose the reason to pay for $p$.

**Block code.** For $`m=\lceil t/3\rceil`$ a uniform cyclic shift covers each fixed position with probability $m/t$. An all-zero report and a fresh fair guess elsewhere give success $`1/2+m/(2t)`$. Taking the largest integer $`K\le h`$ with $`K^m\le 2^p`$ fits the first message, including $K=1$. The observer sends the selected block in order, padding the report to $`b\lceil h/K\rceil`$ bits. For uneven consecutive blocks, $i$ determines the block start from the public partition, so the reader knows the offset without receiving its label. At $K=h$ the length is $b$. Otherwise $`K\ge2^{p/m}/2`$ and $`3p/t-p/m\le 2(\log_2 h)/t\le2`$. The resulting length is at most $`b(1+8h2^{-3p/t})`$, as required.

## Independent finite fair-bit construction

An exact uniform shift is a valid public random variable. To check the rounding even under a fixed bit budget for the coins, use zero-based indices and instead take $`m=\lfloor t/3\rfloor+1`$. Draw an integer uniformly from $`\{0,\ldots,N-1\}`$ for a power of two $`N\ge3tm`$. Reduce it modulo $t$ and serve the $m$ consecutive positions starting there, cyclically. Every position has coverage at least

```math
\frac{m\lfloor N/t\rfloor}{N}\ge \frac mt-\frac mN
\ge\frac13 ,
```

since $`3m-t\ge1`$. Guess with a separate fair public bit on unserved positions and transmit a zero report there.

Put $`\ell=\lceil\log_2 h\rceil`$, $`k=\min\{\ell,\lfloor p/m\rfloor\}`$ and $`K=2^k`$. The supplier sends the low $k$ bits of the symbol at each served position in cyclic order, padded to $p$ bits. On a served position the observer sends all table words with the specified residue modulo $K$, in increasing index order, padded to $`q=b\lceil h/K\rceil`$ bits. The reader looks at bit $j$ in slot $`\lfloor i/K\rfloor`$. Legality ensures the correct residue. This includes $k=0$ and yields pointwise success at least $2/3$.

When $`K\ge h`$ the length is $b$. Otherwise $`p/m\lt\ell`$ and

```math
\frac{3p}{t}-k=\frac{3m-t}{t}\frac pm+\left(\frac pm-k\right)
\lt \frac{3\ell}{t}+1\le3.
```

Indeed $`3\ell\le 2^\ell+2\le 2h`$ by checking $`\ell=1,2`$ and then comparing increments. The same factor nine follows. The extra served position when three divides $t$ absorbs the small sampling bias.

## Reproduction and coverage

[Choice.lean](Choice.lean) proves `TableChoice.energy`, `TableChoice.table` and `TableChoice.oneWord`. The table theorem takes the three deterministic maps and their uniform signed success hypothesis. With message alphabets of sizes $`2^p,2^q`$ it gives $`bh\le54q\ln(2)\exp(3p\ln(2)/t)`$. The one-word theorem assumes the analogous average hit count on a uniform word. The probability reduction, slice selection, substitution of dimensions, entropy identity and protocols are hand arguments. I also replayed the pinned `ChainBias.exp_score` and `ChainBias.change_measure`. The latter assumes the divergence and moment hypotheses. All five declarations report only `propext`, `Classical.choice` and `Quot.sound`.

[finite.py](finite.py) enumerates every supplier map at $`h=t=2,b=1`$ for $`p=0,1,2`$. For each position it tries each possible reader shared across first messages, then chooses the best report independently for every observer input. The uniform success maxima at $q=1$ are $`3/4,7/8,1`$ respectively. At $q=0$ all three equal $1/2$. These bound pointwise success by averaging. For each optimum the script also checks every legal input with all 32 public choices of a position swap, one symbol flip per position and two table mask bits. Moving the queried index and table together and removing the mask gives the same success on every input. In particular $`q_*(0)=1`$ for this smallest table even though the block construction sends two bits.

The independent fair-bit construction passed 14,694 exact length and coverage checks around thresholds for $`2\le h\le128`$ and $`b\in\{1,2,3,5,11\}`$. For $`(h,b)\in\{(2,1),(3,1),(4,1),(5,1),(2,2),(3,2)\}`$ I checked 488,160 served bit cases after grouping words by the first message and legal symbol. The unserved branch contributes exactly one correct guess per pair of fair outcomes. The pinned script separately reproduced 64, 1,944, 81,920 and 6,144 legal cases for its four shapes, two uniform relabeling checks and 90 aligned budgets.

Run from the repository root with the pinned Lean 4.19.0 and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` plus dependencies. The commands use the local build location.

```sh
base=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
pin=eae10f8adb525e4a6c5db91cc6b6092ec32c4153
python3 -B "$base/sb-check-coins/finite.py"
git show "$pin:$base/sb-chain/check.py" | python3 -B -
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain="$(cat lean/lean-toolchain)"
"$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true "$base/sb-check-coins/Choice.lean"
git show "$pin:$base/sb-chain/Bias.lean" | "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -DwarningAsError=true --stdin
```

## Attribution and decision

The one-word floor is the familiar random access bound, compare [Nayak, Theorem 2.3, v3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2). [Chakrabarti and Kondapally, RANDOM 2011, Definition 1 and Theorem 2](https://www.cs.dartmouth.edu/~ac/Pubs/random11augidx.pdf#page=5) give an exponential tradeoff for augmented index verification. They measure conditional information on an easy distribution, require sufficiently small constant error on the uniform distribution and leave the exponent coefficient unspecified. Their theorem alone does not identify the coefficient three here. [Chen, Papadimitriou and Peng, Theorem 3.1](https://arxiv.org/pdf/2204.10830v1#page=14) use a dependent line and set promise. [Sundaresan, ITCS 2025, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=3) bounds total bits for a common-bit promise. None is needed in the proof.

I compared the program record, historical and semantic searches, primary statements and citation leads for asymmetric index, information cost and random access. The local S2AG CS v2 snapshot of 10 November 2026 covers citing years from 2020. Crossref to arXiv dates to July 2026 and arXiv updates to 25 December. Both identifiers for Nayak gave 70 S2AG citations and no outgoing references. The RANDOM DOI gave one citation and no references. The ITCS DOI was unresolved locally, so I used the proceedings directly. Historical search freshness, older citations and aliases limit coverage. **Priority remains open.**

Retain the public-coin curve for this fixed order. It places the transition to $`q=O(b)`$ at $`p=(t/3)\log_2 h+O(t)`$. The coefficient describes the log cost up to an additive constant and gives no exact consecutive-budget ratio. A transfer to a different order would have to charge any early information about the index. Giving it to the observer outright permits a single word at $p=0$. This review makes no determination about the deterministic parent, general factored tasks or unrestricted decision problems.
