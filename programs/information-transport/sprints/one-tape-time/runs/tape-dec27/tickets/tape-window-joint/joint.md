# What a single description of the records buys

**Windows obligation.** One entropy code for all the records is legitimate. With that code the largest universally valid input credit, after correcting for dependence, is the entropy of the word together with its ownership partition. For a fixed choice of one marked run per word this is at most one catalogue. Thus comparing the resulting product to the full catalogue alone gives **zero** lower bound on the joint record entropy, even before converting bits to steps. This statement allows independent local substitutions. It does not bound proofs using additional restrictions on the products or the machine.

## Experiment and replay premise

Fix a length $N$ and a nonempty finite catalogue $`Y\subseteq\{0,1\}^N`$, with $`h=\log|Y|`$. Logs are base two. Fix the machine and an arbitrary probability law on finitely many marked accepting executions with words in $Y$. Write $X$ for the word and $`\mu`$ for its law. One may sample seeds, pick witnesses, restrict to a fast event of positive probability, or select one path per distinct word. These choices generally give different laws. Every splice used for the catalogue bound must land in $Y$. This requires soundness on the hybrids, even if acceptance of the sampled words has been verified separately.

Use a fixed finite list of slots, allowing empty ones. Let $`R=(R_i)_i`$ be their joint record, $`\Pi=(J_i)_i`$ an indexed partition of the input positions, $`V_i=X|_{J_i}`$ in position order, and $`A=(X,\Pi)`$. Require $`J_i`$ to be recoverable from $`R_i`$. Include any outside coordinates as a slot, recording their values if frozen. Choose ownership before multiplying counts. Two copies of an overlapping coordinate cannot be varied independently.

For every observed $r$ take

```math
S_i(r_i)=\{v:\Pr[V_i=v,R_i=r_i]\gt0\},\qquad
\mathcal B_r=\left\{y\in\{0,1\}^N:y|_{J_i(r_i)}\in S_i(r_i)\ \forall i\right\}.
```

Each donor only has to match its **own** record. Assume that, relative to one reference for $r$, every independent choice from these sets can be replayed with an accepting path. For instance, the reference can supply the layout, with donors agreeing on port fields including the current symbol at a stall, and on cell contents across changes of owner. Those agreements require a replay proof. A central decoder can restore all records from one message, but does not by itself supply locally matching donors. Equality of a joint record imposed on each donor can shrink the sets.

The disjoint cover gives a bijection from the product to $`\mathcal B_r`$. Thus $`M_r=|\mathcal B_r|=\prod_i|S_i(r_i)|`$ and replay gives $`\mathcal B_r\subseteq Y`$. Hybrids need not be sampled, fast, or equally likely in the experiment. Multiplicities of paths, seeds and donors do not count as additional words.

## Exact charges

Write $`B=\mathbb E\log M_R`$. Draw $Z$ by sampling the observed $R$, then sampling the slot tuples independently and uniformly from the indicated sets. Denote the uniform law on a box by $`U_r`$. Write $`D_{\rm KL}`$ for relative entropy in bits. Then

```math
\begin{aligned}
H(R)+B
 &= H(A)+H(R\mid A)+\mathbb E_R D_{\rm KL}(\mathcal L(X\mid R)\Vert U_R)\\[0pt]
 &= H(Z)+H(R\mid Z). \qquad (1)
\end{aligned}
```

Indeed $R$ fixes the partition, so $`H(A\mid R)=H(X\mid R)=H(V\mid R)`$ for $`V=(V_i)_i`$. The divergence is the expected log box size less this entropy. Also $`H(Z\mid R)=B`$. Apply the chain rule twice. In particular the observed samples can have residual correlations even when all substitutions are valid. With $`\mathrm{TC}(V\mid R)=\sum_i H(V_i\mid R)-H(V\mid R)`$, the divergence term in (1) is exactly

```math
\mathrm{TC}(V\mid R)+\sum_i I(V_i;R\mid R_i)
 +\sum_i\left(\mathbb E\log |S_i(R_i)|-H(V_i\mid R_i)\right). \qquad (2)
```

This follows by adding and subtracting the two sums of conditional entropies. All three terms are nonnegative. In the lower bound $`H(A)\le H(R)+B`$ one may even replace $B$ by $`\sum_i H(V_i\mid R_i)`$. Only the last slack in (2) disappears. If paying bits on average, a lossless prefix code of the full observed record costs at least $`H(R)`$ and less than $`H(R)+1`$ by using lengths rounded up from the surprises. The distribution or codebook must be common to the descriptions being compared. This is an accounting allowance, with no charge here for executing a decoder on tape.

A second consequence concerns overlap. Put $`q(y)=|\{r:y\in\mathcal B_r\}|`$, using distinct observed **records**. Then

```math
H(A)\le H(R)+B\le \log\sum_r M_r
 =\log\sum_{y\in Y}q(y)\le h+\log\max_{y\in Y}q(y). \qquad (3)
```

The middle inequality counts the support of $`(Z,R)`$. Equation (1) gives the exact ambiguity $`H(R\mid Z)`$ when decoding the record from a uniform-within-box hybrid. If the machine and choice of marks are deterministic and replay always returns the same record, boxes are disjoint. With the full uniform catalogue sampled, these boxes are then precisely the fibres and $`H(R)+B=h`$. A deterministic machine alone does not imply stability of marks chosen by inspecting the completed run.

## Sharp payload correction

Fix the law of $A$. For a proposed numerical input credit $D$ depending only on this law and a fixed prior, the least signed correction $C$ making

```math
D\le H(R)+B+C \qquad (4)
```

hold for **all** systems of records satisfying the premises is $`C=D-H(A)`$. Sufficiency follows from (1). Necessity follows by taking $`R_i=(J_i,V_i)`$, which puts every local set at size one and makes $R$ equivalent to $A$. The reference path itself witnesses replay. This is sharp among abstract records, also with conditional entropies in place of log sizes. A restriction to prescribed physical interfaces may exclude this witness. A nonnegative surcharge costs $`\max(0,C)`$. For a specific record system, the two slacks on the first line of (1) can reduce the needed correction.

For fixed ownership and $`D=\sum_i H(V_i)`$ this gives the total correlation $`\mathrm{TC}(V)`$. A single price with zero correction therefore works universally for mutually independent projections. Conditioning on the observed message need not preserve their independence. The difference between the sum of the separate record entropies and the joint entropy measures record redundancy. It gives no substitute for measuring payload dependence.

With variable ownership there are three different natural experiments.

* **Fresh projections.** For a fixed partition $`\pi`$, form the slot entropies on a new draw from $`\mu`$, and only then average over the observed partition law. Write $`\mathrm{TC}_\mu(\pi)`$ for their sum less $`H_\mu(X)`$. Then $`D_f=\mathbb E_\pi\sum_i H_\mu(X|_{J_i(\pi)})`$ has correction $`\mathbb E_\pi\mathrm{TC}_\mu(\pi)-H(\Pi\mid X)`$. Here the vertical restriction bar on $X$ denotes projection. Replacing each entropy by fixed-set min-entropy only lowers the credit.
* **Selected projections.** For $`D_s=\sum_i H(V_i\mid J_i)`$ the correction is

```math
D_s-H(A)=\mathrm{TC}(V\mid\Pi)+\sum_i I(V_i;\Pi\mid J_i)-H(\Pi). \qquad (5)
```

Indeed $`H(A)=H(\Pi)+H(V\mid\Pi)`$. Raw tuple entropy $`\sum_i H(V_i)`$ adds $`\sum_i I(V_i;J_i)`$ to (5). Crediting tagged tuples adds $`\sum_i H(J_i)`$ to (5).

* **Price a selected tuple by its fresh probability.** Write $`\mu_J`$ for the marginal on a fixed set $J$, and $`u`$ for the law of $A$. The credit $`D_\times=\mathbb E\sum_i-\log\mu_{J_i}(V_i)`$ gives

```math
\begin{aligned}
D_\times-H(A)
 &=\mathbb E\log\frac{u(X,\Pi)}{\prod_i\mu_{J_i}(V_i)}\\[0pt]
 &= D_s-H(A)+\sum_i\mathbb E_{J_i}
 D_{\rm KL}(\mathcal L(V_i\mid J_i)\Vert\mu_{J_i}). \qquad (6)
\end{aligned}
```

The second equality expands each cross entropy. Adaptive selection can create a bias absent from the fresh experiment. For a product law on individual bits the denominator reconstructs $`\mu(X)`$ for every run, so (6) reduces to $`-H(\Pi\mid X)`$. Disjoint adaptive ownership alone cannot manufacture extra surprise from this source.

## Rare events, paths and support

Let $`w(r)\gt0`$ sum to at most one on observed records, $`\ell(r)=-\log w(r)`$ and $`p(a,r)=\Pr[A=a,R=r]`$. For every $r$, at most $`M_r`$ tagged words have positive $`p(a,r)`$, since $r$ fixes the partition. Each satisfies $`p(a,r)/u(a)\le1`$. Summing over these pairs and using Markov gives

```math
\mathbb E\frac{w(R)}{M_R u(A)}\le1,\qquad
\Pr[-\log u(A)\gt\ell(R)+\log M_R+t]\le2^{-t}. \qquad (7)
```

There is no union bound over the marks of one input here. For a prior $`\nu`$ and a selection event of probability $`f\gt0`$ under that prior and its path kernel, let $`\mu`$ now be the law conditional on selection. If crediting $`\sum_i-\log\nu_{J_i}(V_i)`$ on the selected run, add to the description side of (7) the pointwise correction

```math
\log\frac{u(X,\Pi)}{\prod_i\nu_{J_i}(V_i)}
=\log\frac{\nu(X)}{\prod_i\nu_{J_i}(V_i)}
 +\log\frac{\mu(X)}{\nu(X)}+\log\Pr[\Pi\mid X]. \qquad (8)
```

Here the last probability is evaluated at the observed pair. The middle term is at most $`\log(1/f)`$ **once**, by Bayes' rule. This is a tail bound under the selected law, for a single declared joint coding rule. Selecting among several coding rules after seeing a run requires accounting for the selector or proving a common weight bound. A claim about every accepting path of some word needs, for example, a selector taking a fast path whenever one exists. A rare fast guess under a random seed law alone cannot exclude that path.

## Consequence for time

Take one marked accepting path per word in any nonempty sampled support, deterministic marks included. This is allowed even if the machine guessed its witness. Thus $`H(A)=H(X)\le h`$. Inserting only $`B\le h`$ in (4), with its sharp nonnegative universal surcharge, gives

```math
H(R)\ge L,\qquad L=D-h-\max\{0,D-H(A)\}\le0.
```

In particular, replacing separate debits by an entropy code on the observed vector while keeping all separate credits can fail by much more than a constant per description. If the marks are randomized and $`H(A)\gt h`$, the extra randomness $`H(\Pi\mid X)`$ is in the record itself, with no implication that the machine performed any operation to generate it.

There are stronger premises. For example each conditional word law lives on its box, so nonnegativity of divergence from $`\mu`$ conditioned on the box gives

```math
H(R)\ge I(X;R)\ge \mathbb E[-\log\mu(\mathcal B_R)] .
```

For the uniform full catalogue this keeps the actual $`h-B`$. A uniform bound on the maximum mass of an admissible box, as in [the motion criterion](../tape-reuse/motion.md) at `597c14ed1efc2016ca3a85d33b982768adb7ea3b`, can therefore matter. That criterion fixes a global record. Here the box uses donors matching only their own components. A forced loss of mass, a forced positive slack in (1), or a requirement on deterministic transitions needs a separate argument. The [earlier sweep ceiling](../tape-window/ceiling.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` priced individual changes. The cancellation proved here concerns exactly the universal joint correction and one full catalogue. It gives no upper bound on the running time of a decider.

## Origins and verification

The fixed-partition algebra is standard. See Watanabe, [Information Theoretical Analysis of Multivariate Correlation](https://doi.org/10.1147/rd.41.0066), and Ver Steeg and Galstyan, [Correlation Explanation, §2, equations 1 and 2](https://proceedings.neurips.cc/paper_files/paper/2014/file/ef654f4d2a51041519181e2e74921d04-Paper.pdf#page=2). In particular with the same message in every slot the change in total correlation is the sum of the individual mutual informations less the joint mutual information. The historical [posterior calculation](../../../../../../../../metrics/information-dec20b/j20-check-posterior.md) at `baa388b9d50d62de313a773d10e9d52d89ac322d` also treats a fixed-payload information deficit. The application here distinguishes fresh, selected and prior-priced tuples with separate local records and an explicit independent product.

[Joint.lean](Joint.lean) verifies (7)'s moment for an arbitrary finite joint law with positive marginals on its support, the corresponding mean description bound, and the two entropy inequalities in (3) through the log sum of box sizes. The proofs use natural logs, equivalent by scaling. The fibre cardinality bound is a hypothesis. Replay, the identities and the probability interpretation above are mathematical arguments outside Lean. Checked with Lean 4.19.0 and the checkout toolchain, trust level zero and warnings as errors. The axiom reports on `JointWindow.kraft` and `JointWindow.sandwich` list `propext`, `Classical.choice` and `Quot.sound` only. Use the matching mathlib build on `LEAN_PATH` and run `lean -t 0 -DwarningAsError=true PATH/Joint.lean` from `lean/`.
