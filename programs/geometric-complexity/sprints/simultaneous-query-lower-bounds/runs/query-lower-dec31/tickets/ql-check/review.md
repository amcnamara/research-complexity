# Independent check of shared linear readings on signs

**All four statements are confirmed.** This review of `ql-transfer` covers only [TRANSFER.md, lines 7–28](https://github.com/amcnamara/research-complexity/blob/08fb2772a08f448efcea1af6ab6fe8ecd769cd3e/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md#L7-L28) at `08fb2772a08f448efcea1af6ab6fe8ecd769cd3e`. The frozen test preceded the source citation and wider reading. There was no prior exposure to the proof. The pinned file matched `origin/main` at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699` by ancestry and byte digest. Its SHA-256 was `82d78fb637439311da45df72725a423ad13f09d1ddd477d33b18039f178a2b9f`.

The data are real matrices. One fixed bank stores scalar linear functionals. A request selects one set of distinct labels and one linear decoder for the whole output, independently of the data. Every answer must be exact. Only the number of labels read is charged. Means below are uniform over sign words.

## 1. Dimension and realization from functions — confirmed

Take $`L\ge1`$ vector functions $`v_i:\{-1,1\}^m\to\mathbb R^j`$. Stack their value tables as columns of $A$ and let $s$ be the expected number of nonzero vectors at a request. Write $H$ for the evaluation map $`H(W)(x)=W^\top x`$ and define $C$ by $`(Cf)_{rb}=\mathbb E_x[x_r f_b(x)]`$. Since the average of $`x_r x_k`$ is one for equal indices and zero otherwise, $CH=I$. Thus $H$ is injective, $HC$ is the singleton projection and $`Q=I-HC`$ retains everything else, including the constant. Hence $R=QA$ and $`\Delta=\mathrm{rank}(A)-\mathrm{rank}(R)`$.

Here is an independent calculation in value coordinates. Put $`V=\mathrm{im}\,A`$ and $`\mathcal H=\mathrm{im}\,H`$. We have $`V+\mathcal H=QV\oplus\mathcal H`$. Indeed $`v=Qv+HCv`$, and $`Qv=v-HCv`$ gives the reverse inclusion. The sum is direct because $C$ vanishes on $QV$ and is injective on $`\mathcal H`$. Adjoining the $mj$ columns $`x_r e_b`$ to $A$ therefore gives

```math
\begin{aligned}
 \mathrm{rank}[A\mid H]&=\mathrm{rank}(R)+mj,\\[0pt]
 \dim(V\cap\mathcal H)&=\mathrm{rank}(A)+mj-\mathrm{rank}[A\mid H]=\Delta.
\end{aligned}
```

Take $`E=H^{-1}(V)`$. Evaluation identifies $E$ with the intersection. For each member of a basis of $E$, choose one coefficient vector expressing its entire table in the columns of $A$. Extend these choices linearly to $`M:E\to\mathbb R^L`$. This works even for dependent columns or the zero space. All $L$ readings are fixed before the request. Since $`AM(W)=H(W)`$, reading just $`S_x=\{i:v_i(x)\ne0\}`$ gives

```math
 W^\top x=\sum_{i\in S_x} M(W)_i\,v_i(x).
```

The mean of $`\lvert S_x\rvert`$ is $s$. Unused readings may be omitted.

## 2. Functions from a scheme — confirmed

Now fix any $d$-dimensional subspace $E$ with readings $`M:E\to\mathbb R^L`$ and mean list size $t$. Let $`D_x:\mathbb R^{S_x}\to\mathbb R^j`$ be the decoder on the selected entries. Define $`v_i(x)=D_x(e_i|_{S_x})`$. This is zero outside $`S_x`$. Repeated uses of the same scalar are already combined in that vector. For every $`W\in E`$, linearity gives $`H(W)=\sum_i M(W)_i v_i`$ as an identity of tables, with the same coefficients for all requests. Hence $`H(E)\subseteq V\cap\mathcal H`$ and $`\Delta\ge\dim E=d`$. Pointwise support containment gives $`s\le\mathbb E_x\lvert S_x\rvert=t`$. The dimension comparison allows the span to contain additional linear tables.

## 3. Grid implication — confirmed

For integer $`u\ge2`$, minimize the worst list size on $`\{0,\ldots,u^4-1\}^u`$ over banks of at most $`u^3`$ readings on all real $`u\times u`$ matrices. Call this minimum $T(u)$. The coordinate readings give a feasible bank of size $`u^2\le u^3`$. The attainable worst costs are nonnegative integers, so a minimizing scheme exists. Fix one such bank. For each sign word $x$, the two coordinatewise requests $`a=(1+x)/2`$ and $`b=(1-x)/2`$ belong to the grid. Read $`S_a\cup S_b`$ once. The difference of the two decoded vectors equals $`W^\top(a-b)=W^\top x`$ for every matrix. Even before cancellations the union has size at most $`2T(u)`$. Part 2 therefore gives $`s\le2T(u)`$ with the original $`L\le u^3`$. The full matrix space forces $`\Delta\ge u^2`$ and $`\dim\mathcal H=u^2`$ forces equality.

## 4. Exact sign count — confirmed

Set $`h=\lfloor\log_2 u\rfloor\ge1`$ and $`q=\lceil u/h\rceil=1+\lfloor(u-1)/h\rfloor`$. Choose exactly $q$ consecutive blocks of width $h$ except possibly the last. This choice matters for the exact count. For each block $B$, pattern $`\sigma\in\{-1,1\}^B`$ and output $b$, take $`v_{B,\sigma,b}(x)=\mathbf 1_{\{x|_B=\sigma\}}e_b`$. The number of labels is $`L=u\sum_B 2^{|B|}\le uq2^h\le u^3`$ since $`q\le u`$ and $`2^h\le u`$. Exactly one pattern per block and output matches every request, so the count is $uq$ even with a short last block. For $`r\in B`$, the sum $`\sum_\sigma \sigma_r v_{B,\sigma,b}(x)=x_r e_b`$ supplies each linear basis table. Thus $`\Delta=u^2`$. This example concerns signs alone.

## Independent tests and formal scope

[Exact arithmetic](check.py) implements the frozen checks. The small tables use rational elimination both on residuals and on the augmented value matrix.

- On two signs $x,y$ put $`g=-(1+xy)/2`$ and use $`v=(x+g,0)`$, $`w=(g,y)`$, their sum and zero. The singleton projection has rank two. The rank drop and direct intersection both give one. Using fixed coefficients $`z,-z,0,0`$ realizes the diagonal line $`\mathrm{diag}(z,-z)`$ with mean access $`7/4`$ against activity $`11/4`$.
- On that line the reverse test reads $`z,z,2z`$ at three labels. Two uses of the last cancel. The other vectors $`(2x,y)`$ and $`(-x,-2y)`$ give $`\Delta=2`$ and $`s=2`$ for $`d=1`$ and $`t=3`$.
- For $u=2$, two separate fixed banks served all 256 grid requests on all four matrix units. The four sign differences covered disjoint lists and overlapping lists with a cancelled label. Each rank drop was four. The test makes no optimality assumption.
- At orders $`2,4,5,8`$, all sign words gave respectively $`4,8,15,24`$ active labels from $`8,32,50,160`$ stored labels. The test recovered the required response on every matrix unit.

[Lean](SignReadings.lean) defines the sign cube, evaluation and uniform singleton coefficients. `dimension` uses rank-nullity on the restricted residual map. `realize` proves a single linear choice of readings. `recover` starts with decoders on the actual selected entries and proves support containment. `grid` works for any valid bank and worst cap, keeping its length. `blocks` proves existence, storage, rank drop and pointwise count using natural division and `Nat.log`. The finite averaging, specialization to an optimum and interpretation of the integer ceiling are given above. All five `#print axioms` checks report only `propext`, `Classical.choice` and `Quot.sound`.

Run from the checkout root with Lean 4.19.0 and `LEAN_PATH` set to the absolute build directories of Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its dependencies.

```sh
ticket=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-check
python3 -B "$ticket/check.py"
(cd lean && lean --trust=0 -j2 "../$ticket/SignReadings.lean")
```

**Dependencies and boundary.** The argument uses elementary real linear algebra and uniform sign averaging. No external research premise is required. This checks correctness of the sole historical source. Priority is unassessed. The `faces` register entry remains open. The review gives no verdict on amplification, a lower bound, or subsequent parent work.
