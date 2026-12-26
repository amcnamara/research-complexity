# Successive majority calls with a choice of wiring

**Candidate for COMPOSITION.** Combine the source-dependent choice in [the archived menu argument](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/menu.md) with [COMPOSITION's successive calls](https://github.com/amcnamara/research-complexity/blob/3b496617ddd991b82503a5d5abdfbd9566adda98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/statement.md). A common reduction can inspect a source description for free to choose its wiring from a list. In the model below, even with randomization and successive affine threshold calls, that choice can require $`\Omega(n^{1/8})`$ bits on $n$ inputs. Polynomially many choices cannot suffice. This bound concerns a restriction on branch access. Every example has polynomial positive size when designed separately.

## Resources

Fix a large integer $d$. Write

```math
h=\lfloor d/256\rfloor,\quad m=2^{14}d^7,\quad
\ell=16d^2,\quad n=2dm+h,\quad Q=2^{d/32}.
```

Use $d$ pairs of blocks, $m$ data bits per block. A block is active at weight at least $m/2$. Let $G$ accept if there is a selection of an active block in each pair with an odd number of second blocks. Ignore $h$ additional address bits. This is [the receiving guard](https://github.com/amcnamara/research-complexity/blob/3b496617ddd991b82503a5d5abdfbd9566adda98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/proof.md#1-endpoints-and-the-first-reply-that-drops) with larger blocks for the multiple addresses. The positive formula in [the one-call comparison](ports.md#the-source-and-the-comparison-inherited-from-the-archive) implements the odd-selection rule on the block tests, by induction on its balanced tree. Each block has a polynomial positive majority formula. The entire guard therefore has a polynomial positive formula even after copying.

Use [the same two sign choices](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/menu.md#L24-L42) at each of the $h$ addresses. Here $`X_i\subseteq Y_i`$ have respectively $\ell$ present and $\ell$ missing positions per block. With data $v$, address bits $z$ and sign string $s$, set

```math
b_i^+(v)=G(v)\lor[X_i\subseteq v],\qquad
b_i^-(v)=G(v)\land[v\not\subseteq Y_i],\qquad
f_s(v,z)=\bigvee_i(z_i\land b_i^{s_i}(v)).
```

Supply $`A_s=G\land f_s,\ B_s=G\lor f_s`$ in the one-NOT form $`A_s\lor(B_s\land\neg G)`$. This equals $f_s$ on every input. The address tests use $`O(hn)`$ binary gates beyond one shared $G$, which costs $`O(dm^2+d)`$ by prefix counts. Add two gates to make the branches and three including the NOT to combine. Use a canonical description containing **only** the selected word at each address. This detail ensures that selection on one side does not reveal the other side's hidden words.

An input-independent draw supplies at most $R$ constructions, shared across all these sources. Upon seeing the draw and the whole source, choose **one construction for the entire run**, before the input. Each construction is from [the common access model](https://github.com/amcnamara/research-complexity/blob/3b496617ddd991b82503a5d5abdfbd9566adda98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/statement.md#common-access).

* A site obtains both branch replies on a word computed positively from the signals available then. Positive maps can be arbitrary. The varying source is accessible only through those sites after selection.
* A call takes $r$ ports, returning one bit increasing in every independent port, including unreachable words. Inside are the ports and one free complement of a fixed affine threshold there, positive maps and sites. No nested calls inside. The outer construction can use earlier call outputs in later inputs. There is no monotonicity requirement on the affine test. Genuine raw majority is included.
* Charge one per site and $1+r$ per call, including all internal sites, with total at most $Q$ on each selected draw. We may assume this cap for every offered construction by dropping any too large to select. Free internal processing and a free test strengthen this lower-bound model. For ordinary raw majority implementations all binary gates and the NOT are paid. The comparison includes any implementation with polynomial total sites and port arity summed over calls.
* Require increasing call outputs only for sources selecting the construction. After selection the answer must be correct at each original input with probability at least $2/3$. The random draw, as distinct from the selection, cannot depend on the target.

**Claim.** For all large $d$ it is impossible to have $`R\le 2^{h/128}`$. Conversely the $`2^h`$ sign strings alone suffice on this test family. Choose by signs, query the original data with each singleton address, keep the $B$ reply for plus and the $A$ reply for minus, and mask by the actual address. This positive circuit uses $h$ sites and $`O(h)`$ further gates. Even after copying the source for every site this is polynomial. Thus the necessary bit count for selection on the tests has order $h$.

## Two chosen sources at once

Assume $`R\le 2^{h/128}`$. Sample the $h$ pairs independently. Within each block sample the $\ell$ ones of $X_i$ and the $\ell$ holes of $Y_i$ uniformly and independently, then condition them to be disjoint. At a plus address the marked input uses $X_i$, at minus it uses $Y_i$, with that singleton address. Required answers are respectively one and zero.

Apply [the collision argument](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/menu.md#finding-a-shared-choice) with $h$ signs. In the absence of a collision between two correctly answered opposite signs at one address in the same entry, each entry admits one sign prediction string agreeing with every correct anchor there. Under uniform signs the mean maximum agreement fraction of $R$ fixed strings is at most $`1/2+\sqrt{\ln R/(2h)}\le9/16`$. This follows by bounding the exponential moment of the centered agreement count by $`e^{ht^2/8}`$, summing over strings and optimizing $t$. Correctness gives average agreement at least $2/3$ with the actual answers required, so collision probability exceeds $1/10$.

Fix a draw, then one entry, two ordered strings and one marked address witnessing a collision on probability at least $`(10R\,2^{2h}h)^{-1}\ge 2^{-3h}`$. Orient the marked signs plus below and minus above. Write $J$ for all positions with that orientation. Fix all pairs outside $J$ while preserving the bound.

**Selection filter.** The varying description below uses only the tuple $X$ on $J$, and above only $Y$ on $J$. Thus validity of the chosen entry and correctness at the marked anchor on each side are separate predicates on the two endpoint tuples. Retain the lower endpoints passing their predicate from the start. We only need the analogous upper endpoints at the end. No estimate below conditions the sampling law on joint selection. In particular we never use totality of a call for a source which did not select that entry.

## Ordered comparisons on a product of addresses

Let $`\mu,\nu`$ be the two unconditioned marginal laws on tuples of lower and upper endpoints. Let $\pi$ condition their product on incidence, meaning coordinatewise containment at every address. Its marginals are unchanged by block symmetry. Failure of incidence under the product has probability at most $`2d|J|\ell^2/m\le1/(32d)`$. The collision event retained above has $\pi$-mass at least $`2^{-3h}`$.

On ordered site queries a drop in replies requires a contributing address in $J$. At any other address the two selected tests agree or a minus below is compared to a plus above. In the latter case $`b_i^-\le G\le b_i^+`$. For data $`u\subseteq v`$ queried below and above, respectively, the necessary conditions at some $`i\in J`$ are

```math
\begin{array}{ll}
A\text{ drops}:&G(u)=1,\quad u\subseteq Y_i,\\[0pt]
B\text{ drops}:&G(v)=0,\quad X_i\subseteq v.
\end{array} \qquad (6)
```

This remains true when the marked address differs from the address causing the drop. If $u$ is determined by $X$ and $v$ by $Y$, each specified condition for a fixed $i$ costs at most $`e^{-4d}`$. For example, a high $u$ contains at least $`m/2-\ell`$ new ones in some block beyond $X_i$. The $\ell$ hidden holes must miss them. The other case uses an inactive block. We sum over $J$.

### Interpolating all ports

Adapt [COMPOSITION's sparse interpolation](https://github.com/amcnamara/research-complexity/blob/3b496617ddd991b82503a5d5abdfbd9566adda98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/proof.md#2-sparse-interpolation-for-arbitrary-port-functions) to the whole tuple. It now has at most $`k=32d^4`$ present letters below and as many holes above. Use

```math
\eta=2^{-d/16},\qquad \beta=1/(128d^4),\qquad \lambda=2^{-5d/16}.
```

Before drawing endpoints, process calls in their acyclic order, and their input ports in turn. For a port function on lower tuples use its actual value in the selected construction. Start from the currently retained lower endpoints giving one. While their uncovered $\mu$-mass is at least $\eta$, choose a term as follows. Restrict to containing an additional position whenever its conditional frequency exceeds $\beta$. After $j$ choices the mass is at least $`\eta\beta^j`$ but at most $`(\ell/m)^j`$, by sampling without replacement. Since $`\ell/m=\beta/(8d)`$, this gives $`j\le d/(16\log_2(8d))\lt d/48`$ eventually. The retained mass of this part is at least $\lambda$ since $`1/\beta\le(8d)^4`$. Use the conjunction of the fixed positions and cover all lower ones containing it. Repeat until the uncovered mass is below $\eta$ and discard that remainder.

The OR of these terms is a DNF $D_j$ above the actual port on surviving lower endpoints. If it is one on an upper tuple, a true term has a witness set of lower endpoints of original mass at least $`3\lambda/4`$ inside that tuple, retained before processing the port and giving it value one. Indeed every hole is outside the fixed positions of that term and misses all but a fraction $\beta$ of its part, with $`k\beta=1/4`$. Total lower mass discarded **after** the initial selection filter is at most $`Q\eta`$.

### A single parity test for all addresses

For every address in $J$ simultaneously, restrict each data position independently to a star with probability $1/d$, otherwise to a fair bit. Condition on the number of fixed ones and of fixed zeros in every block lying in $`[m/2-3m/(4d),m/2-m/(4d)]`$. This event has probability above half for large $d$ by Chebyshev and a union bound over at most $`4d^2`$ counts. Draw each lower set from the fixed ones and holes from the fixed zeros, uniformly and independently given the restriction. This gives $\pi$ by symmetry.

Use **the same** $d$ free bits $b$ in every address. In block pair $j$ set the two groups of stars to $`(1-b_j,b_j)`$. The intermediate tuple $Z_b$ lies between $X,Y$ and its guard in **each** address is parity of $b$. Every block is at least $`\Delta=m/(4d)`$ away from the threshold. For fixed $b$, given $`X,Z_b`$ the hidden holes in each block remain uniform subsets of its zeros by permutation symmetry. Dually, given $`Y,Z_b`$ the lower sets are uniform subsets of its ones. This does not condition on the stars.

For one call let $D$ be the vector of its fixed port DNFs. By [Håstad's switching lemma](https://www.math.utoronto.ca/rossman/2429-L6.pdf#page=2), except with probability $`2r4^{-d}`$, all the restricted DNFs have decision trees of depth below $d$. Indeed $`5(d/48)/d\lt1/4`$ and conditioning costs a factor two. Substituting the common bits preserves that depth. [Parity cancellation](ports.md#why-a-single-threshold-fails) forces the fixed affine test on $`D(Z_b)`$ to disagree with parity somewhere.

Write $P(X),U(Y)$ for the actual input vectors at this call. Consider the event that both endpoints pass their selection filters, $`P(X)\le D(X)`$, $`D(Y)\le U(Y)`$, and the call outputs drop. At the intermediate port word both answers must then persist by total monotonicity, separately for the two selected sources. Use [the two comparisons at a mismatch](https://github.com/amcnamara/research-complexity/blob/3b496617ddd991b82503a5d5abdfbd9566adda98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/proof.md#4-one-call-with-no-hypothesis-on-other-calls).

* For parity zero the threshold at the intermediate word is one. Run the lower body there and the upper body at the actual upper ports. Their extra bits are ordered since the lower one is zero. For each fixed $b$ the lower query may now depend on $`X,Z_b`$. In (6), a high $u$ must add at least $\Delta$ ones beyond the intermediate block words of address $i$ in some block, since the guard there is low. The holes miss those ones with probability at most $`\exp(-\ell\Delta/m)=e^{-4d}`$. The upper query still depends only on $Y$.
* For parity one, compare the actual lower body with the intermediate upper body. The upper extra bit is one. For a low $v$ at least $\Delta$ ones of the intermediate word at address $i$ are missing from $v$ in some block. Those positions must miss $X_i$, with the same bound. The lower query depends only on $X$.

A first reversed site inside the call has ordered queries. Bound its necessary conditions at every site, every forward address and every $b$, without conditioning on the mismatch, the selection or which site drops. With $a$ internal sites the probability of this call event is at most $`2r4^{-d}+2^{d+1}|J|a e^{-4d}`$. The shared use of $b$ is why there are only $`2^d`$ assignments in this bound.

## Paying once for all earlier calls

Use [the simultaneous order induction](https://github.com/amcnamara/research-complexity/blob/3b496617ddd991b82503a5d5abdfbd9566adda98/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/proof.md#5-successive-calls-and-reuse). Combine the call events and ordinary outer drops on ordered site queries into one exception set with $\pi$-mass at most

```math
\delta=Q\left(2\cdot4^{-d}+2^{d+1}h e^{-4d}\right).
```

Remove an upper endpoint if its incident exceptional lower endpoints have original $\mu$-mass at least $`\lambda/2`$. This costs at most $`2\delta/\lambda`$ in $\nu$ by averaging over the unconditioned product. For each remaining upper endpoint passing its selection filter, prove order through the construction simultaneously for all incident, currently retained lower endpoints outside the exception set with it. The raw inputs are ordered at the marked address. Ordinary sites preserve order. At a call, the lower port comparisons hold after its discards. For every true upper DNF, the $`3\lambda/4`$ witnesses include a nonexceptional one retained on entry to that call. Order up to the call forces the upper port to be one. The call event would therefore occur if its outputs dropped. Different ports may use different witnesses. No witness needs to survive later calls.

On the retained collision event the final outputs must drop. Its probability is bounded by

```math
Q\eta+2\delta/\lambda+\delta\lt 2^{-3h}
```

for all large $d$, a contradiction. In fact $`Q\eta=2^{-d/32}`$ and $`\delta\le2^{-d}`$ eventually. This proves the claim.

## Scope and checks

This deduction uses the published successive-call argument after the parallel [one-call calculation](ports.md). The added steps are the selection filters, interpolation on a product of forward addresses and a common parity filling with the enlarged block size. The list must be chosen independently of the particular source. Generating arbitrary new wiring from the individual source or using its internal gates directly remains outside this proof. There is no conclusion about a separate review or about priority.

[Addresses.lean](Addresses.lean) checks the forward-address implication for a pair of ordered data and address queries, dependence only on the selected words and the ordered comparison using the complemented bit. Its printed axioms use only subsets of `propext`, `Classical.choice` and `Quot.sound`. [addresses.py](addresses.py) enumerated 6,293 small sign prediction lists and 320 conditional laws. It tested 4,032 witness inequalities for two addresses and checked the parameter inequalities at 85 scales. These are local checks. The probability estimates, selection and simultaneous induction are hand proofs.

```sh
p=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior
python3 -B "$p/addresses.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$OLDPWD/$p/Addresses.lean")
```
