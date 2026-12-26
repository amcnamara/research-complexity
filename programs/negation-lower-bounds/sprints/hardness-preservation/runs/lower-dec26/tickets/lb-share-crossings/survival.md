# A named graph pivot must survive many more tree zeros

The construction in [the trade](trade.md) loses each pivot as soon as **any** further tree zero is added. Here is a quantitative test that rules this out using only another part of the sparse ranks. The graph need not have any symmetry for this test. It controls a *specified* graph position, even when the candidate can read every edge label.

**Candidate necessity.** Suppose one increasing rule on the active bits matches K3 on both values of all named pins through **total zero weight** $100w$. Equivalently we may use the padded data to this weight with the suffix ignored, by triangular inversion. There is a common bias $`q=\Theta(1/w)`$ such that the following holds for **every** graph bit $e$. Draw all other bits independently at zero probability $q$, conditioned on $e$ being pivotal. Choose a uniform order of the not yet zero tree bits in a prescribed set $S$. Turn the first $L$ of them to zeros. Count lack of room as failure.

* With $S$ the whole tree, $e$ survives with probability at least one half for $`L=\lfloor c\sqrt w/(jm)\rfloor`$.
* With $S$ all the leaf bits, one can take $`L=\lfloor c\sqrt w/m\rfloor`$.
* Fix $`0\lt\epsilon\lt1/2`$. For **any** set of $s$ leaf bits with $`w^{1+\epsilon}\le s\le w^{2-\epsilon}`$, the probability tends uniformly to one for $`L=\lfloor c_\epsilon\sqrt{(s/w)\ln w}\rfloor`$.

The positive constants may be taken sufficiently small. The graph pattern at the two endpoints is identical, with $e$ pivotal at each. By order this forces the **same pivot** throughout the entire tree subcube on those $L$ positions. With the two classes this holds simultaneously for all permutations within each class of the given pair of neighboring graph counts. One can take the entire subcube within total weight $100w$. This does not require the rows to agree at other graph counts.

The [earlier interval argument](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/intervals.md) required a single graph count for its constant-cutoff conclusion. Here we follow a random pivotal pair from its current tree word and charge only the loss of the pivot, in one direction.

## 1. Probabilities controlled by the sparse data

Write $a$ for the rejection probability of a single branch in K3, $`D_q=2a(1-a)`$, and $C$ for graph rejection probability, all at zero probability $q$. Use [equations (14)–(16) of the interval argument](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/intervals.md#1-a-sharper-bias-for-the-graph-ballot). In particular at some $`1/(8w)\le q\le16/w`$ the derivative $`C'(q)`$ is at least a positive constant times $`w^{3/2}`$. This uses the drop of the expected clique number across its target, variance at most $w$, and the derivative lower bound from pairs of universal vertices when their mutual edge is supplied. Let $G_S$ be the sum of pivotal probabilities in $S$ for the candidate. For each $e$ at this same bias we have
```math
\Pr_q(e\text{ pivotal})\ge c_0 D_q/\sqrt w,\qquad
G_T=O(jmwD_q),\qquad G_S=O(msD_q/w)\quad (S\text{ in leaves}).\qquad (16)
```
Here $T$ denotes all tree bits. For K3 the first probability is $`D_q C'(q)/Q`$ by edge transitivity. The other two are the cited estimates. Each pivotal probability is a difference of the two raw pins mixed with the binomial law. At any bias at most $`32/w`$ the active total has mean at most $48w$, since $`r+Q\le1.5w^2`$. Its probability of exceeding $`100w-1`$ is exponentially small in $w$ by the binomial tail bound, also when pinning one position. Thus (16) transfers with only exponentially small errors absorbed. We used $`D_q\ge\exp(-o(w))`$ from a fixed minimum branch failure and $`a=o(1)`$.

Put $`\mu=sq`$ for $`s=|S|`$ in any of the three assertions. In each case $`\mu\ge c_1 w^\epsilon`$ for some fixed positive exponent. For
```math
p=q(1+\sqrt{\ln w/\mu})
```
the probability of rejection with $e$ set to missing and all remaining variables at bias $p$ is $`O(D_q)`$. Indeed the K3 probability is at most $`a(p)^2+2a(p)`$, and the tree bound $`x a'(x)/a(x)=O(jm)`$ on this interval gives $`a(p)/a(q)=1+o(1)`$. Use the same sparse pin comparison at $p$.

Conditioned on the specified pivot, the number $h$ of zeros already in $S$ exceeds $`\mu+10\sqrt{\mu\ln w}`$ with probability $o(1)$. To check this, first relax the pivot event to rejection with $e$ missing. Tilt only the $s$ positions from $q$ to $p$. Above the cutoff the likelihood ratio of new law to old is at least $`w^8`$ eventually. Its log is
```math
h\ln(p/q)+(s-h)\ln((1-p)/(1-q)).
```
It increases with $h$. At the cutoff its value is $`(10-1/2+o(1))\ln w`$ by Taylor expansion, using $`\mu\gg\ln w`$ and $`q=o(1)`$. Raising the other biases too can only increase rejection. Divide by the first bound of (16). This uses the raw pin for **this** edge, without averaging the edge labels.

## 2. Charge a lost pivot

Generate the zeros in $S$ by a uniform random ordering independent of a rank $`h\sim\mathrm{Bin}(s,q)`$. Given all outside bits except $e$ and the ordering, let $`f(k)`$ be the decision at the first $k$ positions with $e$ **present as an edge** (zero indicator off). This is nondecreasing. Starting from a pivot, if it ceases to be pivotal after $L$ additions then
```math
f(h+L)-f(h)=1.
```
The other graph endpoint already rejects and stays rejecting. Put $`\pi_h=\Pr(\mathrm{Bin}(s,q)=h)`$ and $`\pi'_k=\Pr(\mathrm{Bin}(s-1,q)=k)`$. Differentiating just the bias in $S$, or choosing the next position uniformly, gives
```math
\mathbb E\sum_{k=0}^{s-1}\pi'_k(f(k+1)-f(k))
=\frac1s\sum_{i\in S}\Pr_q(i\text{ pivotal}\mid e\text{ present})
\le\frac{G_S}{s(1-q)} .\qquad (17)
```

Take $`h\le\mu+10\sqrt{\mu\ln w}`$ and $`0\le i\lt L`$, so there is room for the additions. Uniformly there,
```math
\pi_h\le K\pi'_{h+i},\qquad
K=2\exp\left(O\left(L\sqrt{\ln w/\mu}+L^2/\mu\right)\right).
```
Indeed $`\pi_h/\pi'_h=s(1-q)/(s-h)\le2`$. The log of the ratio $`\pi'_k/\pi'_{k+1}=(k+1)(1-q)/((s-1-k)q)`$ has positive part at most $`O((\sqrt{\mu\ln w}+L+1)/\mu)`$ up to the last rank used, by subtracting the denominator from the numerator and using $`\ln x\le x-1`$.

Telescope over the $L$ additions and apply (17) for each shift. The finite inequality is in [Survival.lean](Survival.lean). Including the discarded tail, the conditional probability of a lost pivot is at most
```math
o(1)+\frac{KL\sqrt w}{c_0 D_q}\frac{G_S}{s(1-q)}. \qquad (18)
```
For all tree bits or all leaves $`\mu=\Theta(w)`$ and $`K=O(1)`$ at the stated lengths, since $`m\gg\sqrt{\ln w}`$. The second term is $`O(c)`$. For the specified smaller leaf sets choose $`c_\epsilon`$ small enough that $`K\le w^{\epsilon/4}`$. Then the second term is at most $`O(m w^{-\epsilon/4}\sqrt{\ln w})=o(1)`$. This proves the assertions. The initial active total exceeds $90w$ with exponentially small probability before conditioning, so the additions of $`o(w)`$ positions can also stay within the sparse range.

## Consequence for the extension

Even if allowed arbitrary changes on the two graph counts, a design in which the tree words with a given graph pivot form an antichain for each adjacent pair fails by total weight $100w$. With [the two-half construction](halves.md), both ordered versions have the complete graph pivotal profile at every sufficiently large length. They therefore miss actual K3 pin counts at some total weight **strictly above** $`\lfloor .501w\rfloor`$ and at most $100w$. Altering only constant graph sections cannot fix this. The fixed pair in the argument can be different from the first crossing. No assertion forces the rare first crossings themselves to be long.
