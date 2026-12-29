# A single common path can lose the required rank

## Failure of the all-lanes certificate

Use [the exact central promise](cost.md#exact-central-promise-and-fixed-closures) with $`n=2M`$, the scales $`s,S`$ of [the grouped change](section.md#setting), and $`r=16S`$. Put $`t_0=d+1\ge4`$, with $d$ the width of an auxiliary list. The test below also works for any $d$ with $`t_0 r=o(P)`$. We construct one matrix and mark and a family of prefixes with two fixed endpoint equation spaces. Both endpoints are onto already on the prefix, without any auxiliary columns. Fix any distribution on paths **before** the mask after knowing this matrix and these endpoints. In the tested class

* the full system at each stage has the same number of equations as the prefix rank, retains the common early equations and changes its row space by at most $`r/8`$ dimensions per step,
* all lanes pass through this one sequence of systems and require that a list of at most $d$ auxiliary columns can fill the image at **each** system.

Then some one mask has probability at least
```math
                              2^{-t_0^2}/16                             \qquad (19)
```
of failing that requirement. Every auxiliary list of the stated width fails at the bad system, even chosen after the mask. The same prefix serves both signs and every layer. The probability in (19) is inverse polynomial for $`d=O(\sqrt{\log n})`$. The obstruction applies to the certificate even with arbitrary gates for passing its values between successive stages.

## A small family of graph spaces

Write $`X,Y`$ for binary spaces of dimension $r$, and $`k=t_0+3`$. Use $`N_0=8rk`$ tag coordinates. There exist fixed binary $`U,V`$ of shapes $`r\times N_0`$ and $`N_0\times r`$ such that for uniform $x$ of length $`N_0`$, the map
```math
                         G=U\,\mathrm{diag}(x)V
```
has independent uniform values on any list of at most $k$ independent directions. This is the limited-independence device in [the moving image example](../l3-changing-measurements/matrix.md) at `8a9dc9a8640ded5b7ea15bd6c9baeedee938bb0d`. For completeness test $k$ directions and any nonzero output functional on their tuple. Draw each column of $U$ and corresponding row of $V$ independently uniformly. At one coordinate of $x$ the functional's coefficient is a nonzero bilinear form in this column and row, hence one with probability at least $`1/4`$. Failure to yield a surjective linear map for some tuple thus costs at most $`2^{2rk}(3/4)^{8rk}\lt1`$. Shorter tuples extend to length $k$.

We use only graphs of invertible $G$. Even after requiring that $G$ agree with a specified injective map on a $`t_0`$-space $`D_0`$, it is invertible with probability at least $`1/4`$ for large $r$. The event specified has probability $`2^{-rt_0}`$. Conditional on it, the induced map from $`X/D_0`$ to $`Y/GD_0`$ still has independent uniform values on any three independent directions. For a square map in dimension $`m_0=r-t_0`$, write $`N_j`$ for the number of $j$-spaces in its kernel. We have
```math
              [\ker=0]\ \ge\ 1-N_1+2N_2-8N_3 .
```
Indeed for kernel dimension $`h\ge1`$ the right side is $`-(2^h-2)(2^h-4)(2^h-8)/21`$ after multiplying out the subspace counts, and at $`h=0`$ it equals one. To check the factor, with $`x'=2^h`$ use $`N_1=x'-1`$, $`N_2=(x'-1)(x'-2)/6`$, $`N_3=(x'-1)(x'-2)(x'-4)/168`$. Taking expectations gives
```math
    1-(1-2^{-m_0})+
    \tfrac13(1-2^{-m_0})(1-2^{1-m_0})
    -\tfrac1{21}(1-2^{-m_0})(1-2^{1-m_0})(1-2^{2-m_0}),
```
which tends to $`2/7`$. The unconditioned invertibility probability has the same lower bound by taking no constraints. This proves the asserted conditional estimates without sampling uniformly from all square matrices.

## The common bad system

After subtracting the common early rows, the endpoints are the coordinate projections on $X$ and $Y$. Test them on $`\{(v,Gv):v\in X\}`$. At a fixed path stage let $T$ be the remaining $r$ equations restricted to $`X\oplus Y`$, possibly with deficient rank. The rank on $X$ decreases from $r$ to zero along the path, in changes of magnitude at most $`r/8`$. Take the first stage where it is at most $`r/2`$. There it exceeds $`3r/8`$ or equals that value. If the total restricted rank is below $`r-d`$ we already have the claimed deficiency. Otherwise the restriction on $Y$ has rank at least $`r/2-d`$.

Extend the restricted row space arbitrarily to dimension $r$ on $`X\oplus Y`$. Its kernel $K$ has dimension $r$. The projections of $K$ to the two factors each have rank at least $`3r/8`$ eventually, since their dimensions equal the ranks of the extended equations on the opposite factors. At least $`\tfrac12 2^{t_0(r-t_0)}`$ subspaces of $K$ of dimension $`t_0`$ project injectively to both factors. Indeed take $`t_0`$ independent uniform draws in $K$, allowing repetition. By the nonzero combination bound the probability either projected tuple is linearly dependent is below $`2^{1+t_0-3r/8}`$. Divide the remaining tuple count by at most $`2^{t_0^2}`$ ordered bases per subspace.

Each such subspace $D$ is the graph of an injective map on a specified $`D_0`$. Conditional on the graph of $G$ containing $D$, the chance of any additional intersection with $K$ is at most $`2^{-t_0}`$. There are fewer than $`2^{r-t_0}`$ nonzero cosets of $D$ in $K$. A representative whose first component is in $`D_0`$ cannot belong to the graph. Otherwise its second component matches with probability $`2^{-r}`$, by one more independent test. Membership is constant on a coset given the conditioning. Hence with conditional probability at least $`1/4-2^{-t_0}\ge1/8`$, $G$ is invertible and the intersection is exactly $D$. These events for different $D$ are disjoint. Summing yields at least (19), which remains a lower bound after conditioning on invertibility. Each such intersection costs at least $`t_0`$ ranks of the **original** equations. No bounded auxiliary list can restore all the right sides.

Averaging over the random path and then fixing one invertible graph proves (19) for the given distribution. The argument allows arbitrary correlations among all rows, pivots and order choices as long as the entire path precedes the hidden mask. For independent identically distributed repetitions and selection of any wholly successful copy, the same mask has probability at least $`(2^{-t_0^2}/16)^j`$ of losing every one of $j$ copies. To certify failure below $`2^{-\gamma s/u^2}`$ therefore requires $`j\ge\gamma s/(u^2(t_0^2+4))`$. When $`d=O(\sqrt u)`$, independent full-price copies would cost an additional factor $`\Omega(s/u^3)`$. This does not charge shared gates or require unrelated path laws to have one common bad graph.

## Realize the test on actual masks

Take $`K_0=M-N_0-2r-1-g`$ always enabled top units. The bottom dimension $`m-K_0=N_0+2r+1+3g`$ fits the $`N_0`$ tags, $`X,Y`$, two separate directions $`f,f'`$ and $`g-1`$ independent layer units. For each tag use the two options $`e_i`$ and $`e_i+U_i`$ with $`U_i`$ in $Y$, enabling exactly the option selected by $`x_i`$. Include $r$ enabled columns $`e_j^X+\sum_i V_{ij}e_i`$. This ends the prefix. Its rank is $`K_0+N_0+r`$. After imposing zero top and tag equations its supported image is exactly the graph of $G$ in $`X\oplus Y`$. All other bottom components vanish. The endpoints keep every top and tag equation, with the $r$ remaining tests projecting respectively to $X$ and $Y$. Top and tag equations are onto independently of those tests. Thus after retaining these common rows each stage has exactly the restricted rank test above, even if some remaining equations use unused coordinates. The early length is the prefix rank minus $`16S`$.

Now enable all $r$ units of $Y$ **after** this prefix, and one of $`f,f'`$. Give the mark bottom vector $f$. Add $g$ permanent zero-bottom positions and at layer $`M+\Delta`$ enable the first $`\Delta`$ layer units, $`0\le\Delta\lt g`$. After eliminating the top units, the enabled tags, graph and $Y$ span all tag and graph coordinates. Thus the full weight is $`K_0+N_0+2r+1+g+\Delta=M+\Delta`$ and the nullity is exactly $g$. The answer depends only on the choice of $f$ versus $`f'`$, on every layer.

As in [the completion lemma](../l3-covered-bases/matrix.md#complete-the-augmented-matrix-before-any-proposed-choices) at `a165a50863f60819da71c8a6f452720e378cfd31`, take uniform top parts on all nonunit prescribed columns, including the mark and the columns called units at the bottom. Fill to $`2M`$ ordinary columns with independent fully uniform disabled positions. Their count is $`M-N_0-g`$ and $`K_0\ge M-P`$ eventually. Since $`N_0+r=o(P)`$, the completion estimates give full row rank, both strict distance bounds and every required subset rank simultaneously. Fix this completion before any paths. The two actual lifts use the same mask on the whole prefix and can differ by just the suffix choice on each sign. The test is on equation paths retaining the indicated early coordinates of this representation. It does not constrain a different projection of the original problem.

## What has failed

In the simplest case one random common square projection has the familiar deficiency tail of order $`2^{-t_0^2}`$. See [Fulman and Goldstein, introduction, equation (1)](https://arxiv.org/pdf/1211.0504#page=1) for the random rectangle law. The argument above forces a comparable tail at a stage of **any** such common path even between perfect endpoints.

This does not show an erroneous answer, an exponentially small success probability of the decision or a physical lower bound for general implementations. On the tested restriction a single permission for $f$ is already a correct decision. The [grouped change](bridge.md#change-the-cores-in-groups-of-rows) escapes the all-lanes requirement by retaining fewer common equations and crossing independently at the level of full systems. A certificate allowing a choice between unrelated paths after the mask without charging for the choices is outside the bound.
