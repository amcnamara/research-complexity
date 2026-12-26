# How much does a shared comparison cost after local replies?

**Claim.** At the published EVEN exposure parameters, after **any** valid polynomial point history in the two-rank bands there are completions for which a single comparator costs a factor of order $`2^p`$ more than the most expensive separate cut. This is the largest order possible at the prices below. There is also a cheap common completion on the very same observations. The gap holds for ranks alone, and for full answers on an easy EVEN host. This distinguishes tests of a candidate rank from tests of the output under redesign.

## The point history

Use the [adaptive control](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/progress.md) and [mixed queries](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/mixed.md). Let $N$ count edges, $`L=\lfloor\log_2 N\rfloor`$, $`c\ge1`$ a fixed integer and

```math
p=L-\lfloor\log_2 L\rfloor-c,\quad B=2^p,\quad
w=2^{c+3}(L+1),\quad j(x)=\lfloor |x|/w\rfloor .
```

All $N$ below are sufficiently large. There are two ranks per band, $2j$ and $2j+1$, with $`2(\lfloor N/w\rfloor+1)\le B`$. Fix any history of at most $T$ points with specified low or high labels, with no high point below any low point in the same band. Let $d$ be a fixed integer at least three, with $`T\le N^{d-2}`$, and put $`s=N^d`$. One can choose $d$ large enough also to dominate the published request price $`16(T+1)(N+1)^2 2^w`$ for a given polynomial exposure cap.

In band $j$ let $`U_j`$ be the upward closure of exposed high points there, $`D_j`$ the downward closure of exposed low points. All choices

```math
R(x)=2j(x)+I_{j(x)}(x),\qquad
I_j=U_j\lor\big(\neg D_j\land P_j\big)
\qquad (1)
```

with positive $`P_j`$ respect the history and are nondecreasing. The two closures are disjoint, and $`\neg D_j`$ is positive by taking, for each low point, the OR of the bits outside its support and then AND over these points. The two tests across all bands cost $O(NT+N)$. No NOT is needed. The published strategy retains every extending completion, including for the negative tuple replies and extremal witnesses. Thus (1) preserves all those replies, with the supplied target values kept fixed. This observation uses the scope of that strategy. It excludes requests inspecting the gate list or an unexposed property of the eventual rank.

## A sharp ratio at a prescribed rank

Use only central bands entirely inside weights $`[N/3,2N/3]`$. Their number is $`\Theta_c(N/\log N)=\Theta_c(B)`$. Split off two disjoint groups of $`\lfloor N/8\rfloor`$ coordinates, called labels and selectors. On the first group fix $s$ distinct sets $A$ each of size $d+1$. There are enough since $d$ is fixed. Independently for every central band and every $A$, choose a selector $`i_j(A)`$ and take

```math
P_j(x)=\bigvee_A\left(x_{i_j(A)}\land\bigwedge_{a\in A}x_a\right).
```

Elsewhere take zero. These choices give different ranks even after the point history. To read an entry, set precisely $A$ high in the first group and just the candidate selector high in the second. Use the remaining coordinates to reach one fixed weight in that band. There are $`2^{\Omega(N)}`$ fillings, since the required fraction is bounded away from zero and one. Each exposed point rules out at most $`\sum_{k=0}^{w-1}\binom Nk=N^{O(\log N)}`$ fillings by same-band comparability. Even their union misses a filling. On it (1) discloses that entry's equality with the proposed selector, since all labels have the same size. The choice of filling can be made independently of the tables.

Each even score cut, a threshold of $R$, has size $`O_d(s)`$. At $2j$ use the weight threshold at $jw$. At $2j+1$ use the weight threshold at $(j+1)w$ OR the conjunction of the threshold at $jw$ and $`I_j`$. Positive prefix counting costs $`O(N^2)`$ by keeping all weight thresholds and updating with one AND and OR per entry. For any fixed increasing answer with positive size $O(s)$ the odd cuts also cost $O(s)$ each, by testing rank strictly above, or equal or above together with the answer.

There are $`2^{\Omega_c(Bs\log N)}`$ distinguishable ranks. On $`N+O(p)`$ inputs, circuits with at most $g$ binary gates have at most

```math
2^{O((g+1)\log(N+p+g))}
```

descriptions, by ordering gates and naming both predecessors, operation and output. This count allows arbitrary sharing and depth. The order is unchanged if NOTs are allowed within the same total cost, or if complementary address bits are free on a promise. The even cuts recover the rank. Setting $`g=\delta Bs`$ for a sufficiently small fixed $`\delta\gt0`$ therefore leaves a rank requiring $`\Omega_{c,d}(Bs)`$ gates in **one** comparison circuit. By the [address lemma](address.md) the same order is necessary for a circuit realizing that rank in its $p$ NOT inputs, even ignoring its final answer. We use the binary transcript with gaps.

Conversely all $O(B)$ separately implemented cuts plus address selection cost $`O_d(Bs)`$. For one actual signed circuit keep those cuts and use the [prefix decoder](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/progress.md#keeping-exact-ranks), spending $O(B)$ more gates and $p$ NOTs. It forms both child flags at each node using the single shared comparison and its complement at that depth. Thus the maximum separate price is also $`\Omega(s)`$ for the expensive choice, and the factor is sharp. All costs count physical gates once.

## Why this is a test of the witness

* For the **same history**, taking all $`P_j=0`$ gives a joint circuit of size $`O(N^2+NT+B(p+1))`$ for every even cut together, including address selection. Share the weight table and all high-point filters. For a positive answer, add its cost once. On any EVEN host the positive OR of upper cones of observed yes points agrees at every observed point and costs $O(NT+1)$. Its behavior elsewhere may be wrong.
* For a whole-cube control use the cycle on $N$ edges when $N$ is even and a cycle on $N-1$ edges with a disjoint single edge when $N$ is odd. EVEN asks that every component, including isolated vertices, have even order. In a broken cycle the components are paths, so even order of all components is equivalent to a perfect matching. The unbroken even cycle has one too. Every such matching is one of the two alternating sets of cycle edges, together with the separate edge if present. OR the two ANDs in linear size. Thus the gap and the cheap alternative above both hold with **correct answers everywhere**. This case tests redesign. Hard yes-versus-no separation queries above linear price are vacuous here.
* On the [large allocation](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/result.md) both conclusions apply to the even cuts and to the extension on exposed answers. The cheap odd cuts for the actual full target are missing. K3 likewise has no assumed cheap positive answer. No local exposure strategy for K3 is inferred from the span argument for EVEN.

The history leaves enough room to change the joint price by a polynomial factor. A proof excluding a particular completion, even one meeting all the individual budgets, needs a further argument excluding **every** cheap choice for the required output.

[Finite control](bands.py) with `python3 -B bands.py` in this directory checks 4,440 rank assignments on the eight-cycle with three weights per band, a scaled combinatorial example. At 1,109 histories a free filling exists for each label and selector. All four tables remain distinct there and at one additional history. The code checks cover edges of the cube and both descriptions of EVEN. The counting and large-length estimates are by hand.
