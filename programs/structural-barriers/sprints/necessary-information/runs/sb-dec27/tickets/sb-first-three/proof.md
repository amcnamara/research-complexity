# Three bits for every binary hyperplane proposal

**Chain obligation, separate first message.** Yes. In the [ordered-pair task at the specified revision](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md#task), three bits suffice for every fixed balanced color. The protocol even works when the receiver can choose **any** binary hyperplane. Together with the [supervisor's erased-symbol bound](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md) this gives optimal fixed bit length three in the pair task for all sufficiently large powers of two $N$. The number of values needed within those three bits remains a separate question.

## A test that knows no normal at the sender

Let $D,B$ be finite-dimensional binary vector spaces. The sender knows a linear map $`R:D\to B`$. The receiver knows a hyperplane $`H\subset D`$ and any linear map $`W:H\to B`$. Test $`W=R|_H`$. All inputs are fixed before the public coins. Take independent uniform linear functionals $`\lambda_1,\lambda_2`$ on $B$, with zero and repetitions allowed, and write

```math
\pi(b)=(\lambda_1(b),\lambda_2(b)),\qquad
T=\pi R,\qquad
\mathcal L=\{A:D\to\mathbb F_2^2\ \text{linear}\mid A|_H=\pi W\}.
```

The sender can form $T$ without knowing the hyperplane. The receiver can form $`\mathcal L`$. This list has **exactly four distinct maps**. Extend a basis of $H$ by one vector and assign any of four outputs there. Include even extensions taking values outside the image of $`\pi`$. Projecting a list of unprojected extensions and dropping duplicates could give a different count when the functionals are dependent.

A true proposal always has $`T\in\mathcal L`$. For a fixed false proposal take any $`z\in H`$ with $`R(z)+W(z)\ne0`$. Each functional kills this difference with probability $1/2$, independently. In fact for $`r=\dim\mathrm{im}(R|_H+W)`$,

```math
\Pr[T\in\mathcal L]=4^{-r}\le 1/4
\qquad (r\ge1).
```

Each functional has to vanish on all $r$ members of a basis of the image, and any such basis extends to a basis of $B$.

## The eight labels

Independently of the projection, publicly label every binary-pair-valued linear map on $D$. The labels of any set of at most five distinct maps are mutually independent. Use labels zero through seven, with two probabilities **per label**.

| Labels | Probability of each | Minimum occurrences in the list |
|---|---|---|
| Zero through four | $`a=5/64`$ | One |
| Five through seven | $`b=13/64`$ | Two |

The probabilities sum to $`5a+3b=1`$. The sender transmits the label of $T$ as three bits. Count how many of the four list entries have this label. The receiver accepts if the count meets the threshold and an independent public trial succeeds with probability $`31/32`$. All rejection outcomes use the same three-bit message length. There are no other transmissions.

The higher threshold for a common label limits its chance of matching by accident. Condition on the projection. For a **member**, one occurrence is guaranteed and three other entries are independent of its label. The pass probability before the final trial is

```math
P=5a+3b(1-(1-b)^3)=\frac{11603827}{16777216}.
```

For a **nonmember**, all four entries are independent of the transmitted label. The corresponding probability is

```math
Q=5a(1-(1-a)^4)+3b(1-(1-b)^4-4b(1-b)^3)
=\frac{59487183}{268435456}.
```

These expressions are the same for every fixed member location or nonmember map. In particular, neither independence of the four input maps nor a uniform choice of the actual member is needed. As $`P\gt Q`$, the final true and worst false acceptance probabilities satisfy

```math
\begin{aligned}
\Pr[\text{accept}\mid W=R|_H]
 &=\frac{31}{32}P=\frac{359718637}{536870912}\gt\frac23,\\[0pt]
\Pr[\text{accept}\mid W\ne R|_H]
 &\le\frac{31}{32}\left(\frac14P+\frac34Q\right)
 =\frac{11287806211}{34359738368}\lt\frac13 .
\end{aligned}
\qquad (1)
```

Equality in the second bound occurs at rank one. Every estimate is pointwise.

### Public bits

An independent six-bit entry per map is permitted. One can also obtain exactly the law used here with a shorter tape. Write each map as $`m=2\dim D`$ bits using a fixed basis. Evaluate six independent uniform multilinear polynomials of degree at most two on this string over the binary field. Their coefficient bits are public. Map the six-bit result to the eight labels by allocating five of the 64 values to each of the first five labels and thirteen to each of the rest.

On any set of at most five distinct strings the evaluation map for one polynomial is onto. For one designated string, pair up the others, allowing a singleton. For each pair an affine form takes value one at the designated string and zero on the pair, since the two differences from the designated string are distinct nonzero binary vectors and therefore independent. The same holds for a singleton. The product of at most two such forms, reducing squared variables to first powers, isolates the designated string. Use the constant one for an empty product. These evaluation vectors span, and all fibers have equal size by linearity in the coefficients. Thus the required label law uses only

```math
2\dim B+6\left(1+m+\binom m2\right)+5
```

public bits including both functionals and the final trial. The public coloring in the pair task remains arbitrary.

## Returning to the pair task

Keep the entire [input definition and answer (2)](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md#task). For clarity, with $`k=N^2`$, $`J=[N]^2`$, $`F=\mathbb F_2^{10N}`$, use $`D=\mathbb F_2^{[k]\times J}`$ and $`B=F^J`$. Let $`E(A)`$ be all ordered pairs of distinct members of $A$. The supplier has a set $S$ of size $`N/4096`$ and every linear map $R$ whose diagonal tuples $`(R(e_{v,j})_j)_{v\in[k]}`$ have the fixed color $`[j\in E(S)]`$. Here $`e_{v,j}`$ is a coordinate unit. The receiver has $`(u,G,W,V)`$ and the reader index $i$, with $`i\in S\cap G`$ the exact legality condition. Use

```math
H=\left\{z:\sum_{l\notin E(G)}z_{u,l}=0\right\}.
```

This is a hyperplane for **every** $G$, since the repeated label $`(1,1)`$ appears in the sum. For each $`j\in E(G)`$ all $`e_{v,j}`$ belong to $H$. Let $h$ be one if all the proposed diagonal tuples at these labels have color zero, and zero otherwise. The receiver computes $h$ from $W$ alone given the slot and set. On a true restriction $h$ tests that no pair is in both $`E(G)`$ and $`E(S)`$. On legal inputs this says that $i$ is the unique common position.

Send the three bits above as $`\alpha(S,R)`$. Return $`hV_i`$ on acceptance and zero otherwise. This computes $`[W=R|_H]hV_i`$ with the required error. When $`hV_i=0`$ the output is exact. Every false proposal remains legal at every common index. No choice of $G$, proposal, table or reader may depend on the coins. No property of the coloring was used by the test.

### Optimal bit length and scope

The [hour-four lower bound](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md) uses just one two-element set $G$ and every hidden slot. It embeds equality with one erased symbol while keeping every required diagonal fixed. Its averaging argument applies to arbitrary encoders and decoders. In its notation, for $M$ messages the weighted acceptance difference is at least $`5/24`$ and at most $`(\sqrt M-1)/6`$ once the word length and alphabet size are at least 128. Thus $`M\ge6`$. In particular even arbitrary nonlinear two-bit first codes cannot meet the requirement. Together with (1) the optimum is **three fixed bits**. The [independent-normal control](independent.md) covers fewer sets.

The [exact second code and chain bound](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md#the-messages) use the original inputs and answer. The exact sender with both inputs can still send the singleton table bit on a true restriction and zero otherwise. The optimal supplier weight stays $w=N$. The proof of linear chain loss in that record uses a **particular** balanced coloring with an extra comparison of maxima. Replacing just the first separate protocol leaves that claim and its verification status unchanged. Thus the three-bit budget works also for the coloring used there. No chain lower bound for all balanced colors follows.

### Why uniform labels miss the target in this test

For a uniform eight-label table restrict the decision to the occurrence count, with any randomized acceptance rule on that count. For member and nonmember distributions let $`P',Q'`$ be the resulting acceptance probabilities. At each positive count $j$, the nonmember probability mass divided by the member mass is $`1/(2j)`$, from the binomial laws on four fresh labels or one forced and three fresh. At count zero acceptance only raises $`Q'`$. To reach $`P'\ge2/3`$ at minimum $`Q'`$, therefore, accept all counts at least two and use part of count one. Those higher counts have member and nonmember masses $`169/512`$ and $`323/4096`$. Consequently

```math
Q'\ge\frac{323}{4096}+\frac12\left(\frac23-\frac{169}{512}\right)
=\frac{3037}{12288}.
```

For a rank-one false proposal this gives acceptance at least $`1/6+3Q'/4\ge17303/49152\gt1/3`$. One can take a singleton $G$, a table of ones and add any nonzero rank-one discrepancy on $H$ to a true proposal, so the local gate cannot remove this case. This is only a failure of the uniform count rule. The [earlier three-probe calculation](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md#a-simpler-four-bit-upper-bound) limits a different decision rule. The nonuniform eight-label test above works with the same three-bit budget.

[The exact replay](replay.py) enumerates all $`8^5`$ label tuples, including each possible true location. It checks the geometry at binary dimension three and the evaluation rank on sets of at most five four-bit inputs. Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/replay.py` from the checkout root.
