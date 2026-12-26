# Hiding source coordinates from several shorter words

Fix positive integers $`r,t`$ and a constant $`\sigma\gt0`$. Let $`m=\Theta(k^2)`$ with $`k\to\infty`$. For each $`j\in[t]`$ let $`G_j`$ be a vector of at most $`m-\sigma k`$ increasing Boolean functions on the same $m$ bits. Assume **each function** depends on at most $r$ bits. The union of their supports can be all $m$ bits, with unlimited reuse. Fix a product background $R$ of density $`u\in[u_0,1-u_0]`$ for a fixed $`0\lt u_0\lt1/2`$.

There are disjoint lists $`H_j`$ of source coordinates, each of size $`h_0=\lfloor\sigma k/(4t)\rfloor`$, and for each listed $`x\in H_j`$ an assignment $`E_x`$ on a set $`D_x`$ of bounded size excluding $x$, with the following properties.

* On the entire subcube determined by $`E_x`$, the **whole vector** $`G_j`$ is independent of bit $x$.
* For some constants $`b,\delta\gt0`$ there is probability at least $`\delta`$ that every list has at least $`b h_0`$ assignments satisfied by $R$.

The sets $`D_x`$ need not be disjoint. They may meet the lists. All constants are uniform for the stated density range and input parameters, and the lists may depend on the functions and the density.

## Counting pivotal steps under pins

Suppose that $C$ input positions are already fixed, with any assignment, where $`C\le\sigma k/4`$. Consider one vector on the remaining coordinates. Add all free bits in uniform random order, starting at zero on the free bits. Give each position the expected number of output coordinates that change at its step. These are sums of pivotal probabilities as in the Shapley–Shubik index. Every increasing Boolean output changes at most once, so the sum of the charges is at most $`m-\sigma k`$. At least

```math
(m-C)-(m-\sigma k)=\sigma k-C \qquad (1)
```

free positions have charge strictly below one. For each such position $x$, some order changes **none** of the outputs at its step.

In the restricted vector, every output essentially depending on $x$ charges it at least $`1/r!`$. Indeed, take an assignment witnessing that dependence and put its ones before $x$ and its other zeros after $x$ in the relative order of the at most $r$ essential arguments. Some relative permutation realizes that order. Hence fewer than $`r!`$ outputs depend on $x$. Fix the other essential arguments of these outputs as they were just before the step with no change. This takes at most

```math
M=r\cdot r!
```

additional positions, excludes $x$, and makes the vector independent of $x$ regardless of all other bits. Together with the original pins this is an assignment of the desired form. We used both the upper bound on the **number** of outputs and a lower bound on the charge from each essential incidence. Counting total input occurrences alone gives neither conclusion.

## Simultaneous lists despite shared arguments

Choose the lists in order. Suppose $A$ is the event that all previous lists have at least the required fraction of satisfied assignments and $`\Pr[A]\ge a\gt0`$. Initially $A$ is certain. Set

```math
v=u_0^M,\qquad b=v/4 .
```

We may choose auxiliary pins for the current list. They start empty, and we only condition on a cylinder $`C_0`$ of pins with $`\Pr[A\mid C_0]\ge a`$. The number of pins will be bounded by a constant, so (1) allows a fresh list of size $`h_0`$ avoiding previous lists and the pins, at every sufficiently large length. For each chosen position take the certificate just proved. Write $`J_x`$ for the event that its **additional** at most $M$ bits match, so $`\Pr[J_x\mid C_0]\ge v`$. The full event of matching $`E_x`$ is $`C_0\cap J_x`$.

If the mean over this list of $`\Pr[J_x\mid A,C_0]`$ is at least $`v/2`$, the probability conditional on $`A,C_0`$ that at least fraction $b$ of it matches is at least $`v/4`$, by bounding the fraction by one. Keep the list and the certificates including the auxiliary pins. The enlarged event has unconditional probability at least $`\Pr[C_0]a v/4`$.

Otherwise choose $x$ with $`\Pr[J_x\mid A,C_0]\lt v/2`$. On the atom $`J_x`$ the conditional probability of $A$ is less than half its value on $`C_0`$, by Bayes' rule. Since this atom has conditional mass at least $v$, there is **another** assignment of the same additional bits on which the conditional probability of $A$ is at least

```math
(1+v/2)\Pr[A\mid C_0]. \qquad (2)
```

To see this, average over all assignments of those bits. The first atom loses at least $`v/2`$ times the old mean in the weighted sum, which must be made up on the remaining atoms. Append the new assignment to the pins, discard the tentative current list and repeat.

There can be at most $`\lceil\log(1/a)/\log(1+v/2)\rceil`$ such increases. At most $M$ bits are fixed per increase, so $`\Pr[C_0]`$ remains bounded below by a positive constant. This proves the induction with a possibly smaller constant $a$ for the next list. After $t$ steps we have the claimed $`\delta`$ and a fixed bound on every $`|D_x|`$. The pins in this argument describe parts of the certificates. The eventual background is sampled from the original product law.

This handles, for example, many outputs controlled by the same source bit. Asking for one independently chosen masking pattern per leaf could impose incompatible values on that bit. Here all the required *fractions* coexist on the same background with positive probability.
