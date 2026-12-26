# Approximate redesign needs information about the program

The [class bound](cover.md) used a common envelope on all data words. Here it suffices to predict the changes at **two random endpoints**, with a constant probability of failure. The description choosing the prediction can be randomized. The tests can change with the block and need only classify the sampled pivots well. We will charge the mutual information in the description in bits.

## Experiment

Fix [same array, blocks and price model](cover.md#setup) and any law on ordered yes/no pairs on the given ballot interval of length $`\ell`$. The following choices, including the description rule, are made for this law.

1. Draw a program $`\Sigma`$ uniformly on $`(\mathcal P^a)^H`$, with independent blocks. Draw a finite description $V$ by any channel given the whole program. It specifies **one** increasing integer $`U_V(X)\in[0,W]`$ on the whole data array. The map depends only on $V$. Public randomness is counted in $V$ and need not reveal any information by itself.
2. Draw $i$ uniformly from the $H$ blocks, independently. Fill earlier blocks high except the actual enable positions of their chosen injections. Leave all later blocks low. Conditional on $`V,\Sigma_{\lt i}`$, draw an **independent** copy of block $`\Sigma_i`$ from its conditional distribution. In each of the $a$ current cells reserve the enable position of this copy and keep it low. Write $`\pi=\Sigma_i`$ for the measured block. If any injection in $`\pi`$ uses its reserved position in any role, record a collision. On collisions we make no accuracy requirement.
3. Otherwise draw $`t'`$ uniformly from zero through $`b-1-p`$ and fill $`t'`$ unused unreserved slots of each cell uniformly and independently. Choose three increasing integer functions $`A,E,B\in[0,L]`$ on the array and a real offset $c_0$. These may depend on all choices so far, even the full program. Include any further randomness in this step. They stay fixed throughout the following experiment. Every upper cut of each of $`A,E,B,U_V`$ must have a positive circuit of size at most $s$.
4. Draw $a$ independent pairs from the given law. At the initial array $`X^-`$ all current words are yes with enables low. In order raise the next enable, then replace its yes word by the no word of its pair. End at $`X^+`$ with all enabled and all no. Call the arrays just before and just after the $k$-th replacement $`Y_k,N_k`$. The earlier blocks remain disabled throughout. Thus $`F_\Sigma`$ takes values one and zero on these two arrays.

Write $`U=U_V`$ within a trial. The loss variables vanish on collisions. Otherwise let
```math
\begin{aligned}
e_1&=\frac1a\sum_{k=1}^a
\big([A(Y_k)\le E(Y_k)]+[A(N_k)\gt E(N_k)]\big),\\[0pt]
e_2&=[U(X^-)\gt (E+B)(X^-)+c_0+a/8]\\[0pt]
&\quad+[U(X^+)\lt (E+B)(X^+)+c_0-a/8],\\[0pt]
e&=\mathbb E(4e_1+e_2).
\end{aligned} \qquad (19)
```
Thus a pointwise approximation within $`a/8`$ suffices for the second test, but only the indicated one-sided errors enter. For an actual order take $`E=r_\Sigma`$, $`A=r_\Sigma+F_\Sigma`$, $`B=0`$. The first loss is then zero. The freedom to use $B$ also handles positive terms added to the negative side as in [the multiplicity argument (9)](cover.md#allow-unrelated-tests). All losses use the original sampled marginals. No algorithm generates an offset on a free input.

## Information inequality

Set
```math
\begin{aligned}
s_*&=(L+1)^3(W+1)(4s+4),\qquad
T=\lceil8(m+1)/\eta^2\rceil,\qquad 0\lt\eta\le1,\\[0pt]
z&=\frac{2ap}{b}+\frac{4\ell W}{aH(b-p)}+4\eta W .
\end{aligned} \qquad (20)
```
If no positive answer on the given interval has price at most $`Ts_*+T(T-1)`$, there is **one** law on pairs for which every experiment above with $`z\lt1`$ satisfies
```math
\frac{I(\Sigma;V)}{H}
\ \ge\ (1-a\eta-e)\log_2(1/z)-1 . \qquad (21)
```

In particular, if for every law the description has $`I(\Sigma;V)=O(H)`$, $`e\le1-\epsilon`$ for some fixed $`\epsilon\gt0`$, $`a\eta=o(1)`$ and $`z=o(1)`$, the exact answer exists eventually. This does not require identifying one description that fits all the laws. The final circuit is deterministic by [rounding (3)](mass.md#a-sufficient-condition-with-losses). Only the tests selected in that rounding are charged. In particular there is no table of all descriptions in the circuit.

## One common comparison of four quantities

Take the hard law supplied by failure of rounding at $`s_*`$ and gap $`\eta`$. Fix everything before the pair draws on a noncollision. At a replacement, every upper set of the product grid for $`(A,E,B,U)`$ is a positive test within $`s_*`$. Use an OR of principal upper sets, each an AND of at most four threshold circuits. Fix the other pairs, apply the hard law on the free pair and then average. Hence the earlier grid law exceeds the later by at most $`\eta`$ on every upper set.

It follows that the two laws have a coupling in which all four quantities increase weakly except on mass at most $`\eta`$. Connect earlier atoms to comparable later atoms by edges of capacity two. Supply earlier masses and demand later masses as in [the flow proof (5)](mass.md#the-precise-obstruction-to-this-recount). In a minimum cut a retained set of earlier atoms forces its upward closure on the later side of the bipartite graph to stay with the source. Total unsent mass is thus at most the largest positive upper-set discrepancy. Couple any leftovers arbitrarily. Separate coordinatewise comparisons would not justify this step.

At each enable use the original coupling, since it increases the array. The intermediate grid marginals agree on the two incident links. Glue the finite couplings by drawing the next grid point conditional on the current one. With probability at least $`1-a\eta`$ the whole grid path is nondecreasing. The expectation of the error indicators in (19) is unchanged by this replacement, since each depends on just one marginal.

On such a path each replacement where both classifications are correct has
```math
E(Y_k)+1\le A(Y_k)\le A(N_k)\le E(N_k).
```
On a mistake the increase of $E$ is still nonnegative. Hence if at most $`a/4`$ individual classification errors occur, the increase of $`E+B`$ is at least $`3a/4`$. If neither endpoint test fails, the increase of $U$ is at least $`a/2`$. These comparisons are statements about the coupled grid points.

For each fixed noncollision setup, put $`D=\mathbb E[U(X^+)-U(X^-)]`$ under the actual pair draws. Use this number to assign the setup a mark of probability
```math
Z=\min(1,2D/a+2\eta W). \qquad (22)
```
It is nonnegative since on the bad mass $`a\eta`$ the drop is at most $W$. The same nonnegativity holds for **any injections**, even those without valid programs. Just sum the $W$ positive threshold comparisons for $U$ at each replacement. No label is required to evaluate that sum. At a collision set $`Z=1`$.

On the good grid paths the contribution to the expected increase is nonnegative, and at least $`a/2`$ under the stated error bounds. Thus $Z$ is at least the probability of simultaneous success, by the correction in (22). Markov's inequality for the number of mistakes and the union bound imply under the actual setup law
```math
\mathbb E Z\ge 1-a\eta-e . \qquad (23)
```
Crucially $Z$ depends only on $`i,V,\Sigma_{\lt i}`$, the reserved copy, the measured block and the additional filling choices. It does not need the rest of $`\Sigma`$, the classifiers, the offset or the sampled pairs.

## Comparison after independent resampling

Change just one conditional law. Keep $`i,V,\Sigma_{\lt i}`$ and the reserved copy as before, but draw the measured block uniformly from $`\mathcal P^a`$ independently of them. Perform the same conditional filling. In this comparison the classifiers need not exist. The mark (22) is still defined.

Fix the prefix, description, block index and reserved copy. For unrestricted independent injections the collision probability is at most $`ap/b`$. Conditioning on every injection being good costs a factor of at most two on the expectation of any nonnegative quantity. Thus the collision contribution is at most $`2ap/b`$. Off collisions, use the same factor two on the nonnegative expression before clipping in (22). For the unrestricted injections conditional on no collision, the data have precisely [the uniform sweep distribution of (15)](cover.md#an-upper-estimate-on-the-same-expectations). If $`D_i`$ is the increase of $U$ from an empty current block to all its unreserved positions high, the mean of $D$ over these injections and $`t'`$ and fills is at most $`\ell D_i/(b-p)`$.

The law of the completed prefix using the reserved copy, conditional on $V$, is exactly the law of the actual prefix through $i$. Therefore summing the expectations of $`D_i`$ over block indices costs at most $W$. This is why the reserve is drawn from the conditional law. Replacing it by a fresh uniform injection can break this telescoping even though that would have the correct unconditional distribution. At a uniform index the expected mark probability in the comparison experiment is at most $z$ in (20).

## The information cost

The relative entropy, in bits, from the actual setup to the comparison setup is
```math
\frac1H\sum_i I(\Sigma_i;V\mid\Sigma_{\lt i})=\frac1H I(\Sigma;V).
```
Indeed the likelihood ratio is just that of the actual conditional probability of the measured block to its uniform probability. The blocks were independent before the description. The reserved choice and all subsequent filling probabilities cancel. The equality follows by multiplying the conditional probabilities along a prefix.

Appending the same conditional Bernoulli mark to both experiments leaves this divergence unchanged. Grouping by the mark can only lower it by convexity of $`x\log_2 x`$. If the two mark probabilities are $u$ and $v$ with $`v\le z\lt1`$, their binary divergence is at least $`u\log_2(1/z)-1`$, since the entropy of one bit is at most one. This and (23) give (21). This use of information concerns only a nonuniform description of the new rank.

## Checks

[Information.lean](Information.lean) verifies the local payment, list progress with errors, the endpoint inequality and a telescoping range bound. Lean 4.19.0 at trust zero reports only subsets of `propext` and `Quot.sound`. [information.py](information.py) compared 1,000 finite couplings against all 168 upper sets of the Boolean four-cube. In 378 cases separate coordinates underestimated the deficiency. It also checked 225 ordered classifier pairs and 120 finite channels, including the relative entropy identity and the binary loss. Replacing the conditional reserve by an independent one broke the endpoint identity on all 120 channels tested. These tests do not verify the general information or circuit argument, which is by hand.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Information.lean")
python3 -B "$dir/information.py"
node graph/github_math.cjs "$dir/information.md"
```
