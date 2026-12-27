# A single small separator for the combined projected tests

The rank obstruction can be made independent of the **extraction algorithm** if only the projected correctness requirements are used. There is one circuit on the original $P$ host bits with the very [same producers](selector.md) and a small continuation for all these tests at once. This also locates an additional hypothesis that a positive transfer would have to use.

Fix any polynomial number $N$ of the equal-profile maps of [the overlap argument](overlap.md), in particular both modes of all $b$ groups. Let $U,V$ be the original host closures. Write $`Q_i`$ for the whole image cube of map $i$, and define

```math
 U_*=\uparrow\left(U\cap\bigcup_i Q_i\right),\qquad
 V_*=\downarrow\left(V\cap\bigcup_i Q_i\right).
```

These are full upward and downward closures of all **host-legal** image points. They include the projected group promises with entirely arbitrary irrelevant blocks. They can be much smaller than $U,V$. We will separate $`U_*,V_*`$ with exactly $k$ unary NOTs and total size

```math
 \mathrm{poly}(P,N)\,(16n+1)^{O(L)}
 =2^{O(g\log g)}=2^{o(v/r)}.                                 \qquad (9)
```

All map choices are public constants of the design. The input does not identify the map or supply a witness. A version using only points in the cubes on the positive side and **all** of $V$ on the negative side works with unequal sizes as well.

## Which answer is needed on a whole cube?

Use the increasing total function $`f_G`$ which is zero precisely on the negative closure for a graph $G$. It has a polynomial unrestricted Boolean circuit. Indeed, each enabled tuple is one linear equation over the binary field on the two table bits per edge, equating the incident selected sum to the charge. Being covered by one column is consistency of **all** these equations. A fixed elimination schedule with conditional pivot selection and XOR updates on polynomially many entries tests consistency in polynomial size. The dual-rail simulation uses AND and OR on the two input signs with polynomial size. In the monotone implementation below even the negative literals will be removed.

In each OR cube $`f_H(\pi_i(x))`$ is exactly the OR of the individual $`f_G`$ values, and in each AND cube it is their AND. Here $x$ can be any tuple of words.

* If the composite value is zero the [covering columns](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md#projection-on-the-guest) give a host cover. For OR test every block, for AND one negative block suffices. These columns cover every enabled tuple, regardless of row consistency.
* Conversely suppose a host column covers the projected word. Express each edge table as offset plus address times slope, adding the incident offsets into the effective demand bit at each vertex. The demand sum stays odd. Every enabled empty tuple forces demand zero. In OR the top root must have demand one. In AND at least one odd root of a unit tree has demand one. Its two singletons force both slopes one. For OR the same argument starts at the top root and propagates down the top tree to **every** unit tree. At ordinary even tree vertices the enabled pairs force all used slopes equal. Subdivision equalities do the same. Hence in every tested block the extra links have slope one and all links of a data label have one common slope for that label.
* For a port whose bit is set, all sites of its tuple path allow the all-one tuple on the used incidences and have demand zero. Adding these equations cancels the path slopes. Thus the corresponding data slopes sum to the singleton charge at the distinguished source vertex. Read the data slopes as the two cells on each source edge. They cover the block. Changing this singleton to the prescribed block charge is the usual correction adding the same bit to both entries along an edge set with the even difference as boundary. Consequently every tested block has $`f_G=0`$.

This proves the equality on the entire cube. In particular any host positive there forces the composite value one even if the preimage was in the gap of its partial group problem.

## Localize a short window before computing its decision

For one increasing block function $f$ of $p=16n$ bits use a positive circuit for its clipped version on integer weights $[a,c]$. It is zero below $a$, one above $c$, and $f$ inside. Intervals missing the cube give a constant. For at most $L$ layers this costs $`(p+1)^{O(L)}`$ gates. For clarity, the [window argument](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget) of [Kardeş, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) works as follows.

Take a two-sign positive circuit for the clipped function $F$. Substitute for the negative literal of coordinate $e$ the increasing function

```math
 H_e=F|_{x_e=0}\ \lor\ [|x_{-e}|\ge c].
```

It lies between the two restrictions of $F$. On inputs with $F=1$ every true negative literal is retained. On inputs with $F=0$ every false negative literal remains false. Thus simultaneous substitution works by positivity. The new function is the corresponding clipped zero restriction with upper endpoint $c-1$. At one layer it is just a threshold. Iterate on at most $p$ children per level. Unrestricted clipped restrictions have polynomial two-sign size including weight tests, so the stated bound follows with uniform constants. No input complement is left as a free signal.

For a bin $j$ from (2), set $a=jL-(W-M)$ and $c=a+L-1$. Denote the clipped block circuit by $`F_{u,[a,c]}`$ for block $u$. With $`m_u`$ the number of bits outside block $u$ in the group, form

```math
 D_u(x)=\bigvee_{t=0}^{m_u}
 \left([|x_{-u}|\ge t]\ \land F_{u,[a-t,c-t]}(x_u)\right).                          \qquad (10)
```

If $`|x|\ge a`$ and $`f_u=1`$, choose $`t=|x_{-u}|`$. This accepts. If $`|x|\le c`$ and $`f_u=0`$, each live term has $`|x_u|\le c-t`$ and rejects. Combine the $`D_u`$ by the indicated OR or AND. The result $`D_{i,j}`$ accepts whenever the composite value is one and the group weight is at least $a$, and rejects whenever the composite value is zero and the weight is at most $c$. These two **one-sided** guarantees are used on different maps. Thresholds in (10) are ordinary binary monotone counts. Only polynomially many gates or copies of the short-window circuit are needed per block, bin and layout. Applying the window construction to the entire group at once would give a larger exponent.

## One shared continuation

Let $`G_i(Z)`$ test $`a_i\le Z`$ by a conjunction of the constant one positions of map $i$. Let $E(Z)$ test that $Z$ lies below **no** $`b_i`$, by AND over $i$ of OR over the positions outside $`b_i`$. With $`\mathrm{flag}_j`$ the actual live flag of the shared selector, output

```math
 E(Z)\ \lor \bigvee_{j=0}^{r-1}\left(\mathrm{flag}_j\ \land \bigvee_i\left(G_i(Z)\land D_{i,j}(x_i(Z))\right)\right).       \qquad (11)
```

For $`Z\in U_*`$ choose a host positive image below it, in map $i$. Then $`G_i=1`$ and $`\pi_i(x_i(Z))`$ is positive since it still dominates this image. If $E=0$, (8) applies and the score is exactly its local count. Its weight meets the lower endpoint in (10), giving acceptance. For $E=1$ the answer is already correct.

For $`Z\in V_*`$ we have $E=0$ and $`T(Z)\le W_0`$. Every live $`G_i`$ implies $`\pi_i(x_i(Z))\le Z`$, so this projection is negative. Its score is at most $T(Z)$, and therefore its group weight is at most the upper endpoint in (10) for the live rank. Every term rejects. This argument never assumes that the positive and negative witnesses use the same drawing or that a name for the drawing is available.

If the positive side is only $`U\cap\bigcup_i Q_i`$, omit $E$. On a positive use its own exact image. On any $`Z\in V`$ every active projection still lies below it. Even when the actual rank is saturated, each projected score is at most $`W_0\lt rL`$. Thus the same rejection proof works for **all negatives**, including those outside the image closures. This version uses (1) alone, allowing different $W,M$ in (10) for different maps under the common bound $`W_0`$.

Both implementations use only binary AND and OR after the shared $k$ NOTs, counting the original gates and each copy once. The shared binary cost of the selector is $`O_\Delta(v^2)`$. Since $`n=\Theta(g^2)`$ and $L=O(g)$, even paying separately for every block and offset gives (9).

## What implication this excludes

Under the [three checked premises](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication), select all blocks from the fixed hard family at order $n$. Each has log monotone cost $`\Omega(g^2)`$. Any fixed polynomial in $P$ and the size in (9) has logarithm $`o(g^2)`$. Hence no implication from **these simultaneous correctness demands alone** can always produce even one such monotone block separator at that polynomial price. This holds even if the derivation uses all internal wires, allows arbitrary redesign and is not based on a single rank comparison. It is a statement about the projected test set. The circuit in (11) has no guarantee on the remaining host promise. In particular, the price (9) is subexponential in the source order and need not be polynomial in $P$.
