# Counting common labels at the failed product

Here the one guard is $`G=[|x|\ge K]`$ on all $n$ inputs, $`1\le K\le n`$. Work with the [missing bit (2)](masks.md) and the fixed exterior support $T$. A repeated label inside one child and a shared label between the two children have different effects. One can pay for the latter by combining **guaranteed** overlap with tests for a bounded amount of extra overlap. This gives a positive circuit even in examples where both the published [deletion recursion (7)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md) and [nonnegative proof prices (10)–(11)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/weights.md) at `9401024dc145c8eca7328190b2ed31e306896355` have growing parameters.

## A sufficient test

Choose a fixed prepaid set $`Z\supseteq T`$. Outside it, choose disjoint blocks $`F_i`$ and integers $`\rho_i\in[0,d]`$ such that **every** pair of proofs at the children has at least $`\rho_i`$ common labels in $`F_i`$. Put $`\rho=\sum_i\rho_i`$. Uncovered labels can be placed in singleton blocks of bound zero. Assume at least one proof on each side. Denote their respective supports by $`P,Q`$ and their numbers of leaf occurrences outside $Z$ by $`p,q`$. At most $`|Z|`$ distinct labels have been prepaid. Thus

```math
|T\cup P\cup Q|\le |Z|+p+q-\rho-e,\quad
e=\sum_i \left(|P\cap Q\cap F_i|-\rho_i\right). \qquad (7)
```

For a budget $`t\ge0`$, search for an enabled pair with

```math
|Z|+p+q-\rho-\min(e,t)\lt K. \qquad (8)
```

This yields a lower approximation to (2). It is exact if every required true input of (2) admits such a pair. In particular the following suffice on one enabled low pair per required input.

* Every label repeated **within** a child lies in $Z$, and $`Z\subseteq T\cup P\cup Q`$.
* $`|Z|+p+q\le K-1+\rho+t`$.

Indeed (7) is then an equality, and (8) follows according as the excess is at most $t$ or larger. For an upper bound on the total function, only inputs where the final positive context needs the true bit have to be covered. One may OR the tests for a menu of prepaid sets and block bounds, charging each copy and the final OR. This handles arbitrary sharing. For example, a bounded number of distinct labels repeated internally can be tried by enumerating them in addition to $T$.

**Circuit price.** Under (8) one has $`p+q\le K-1-|Z|+\rho+t\le 2n+t`$. To witness $j$ units of excess, $`0\le j\le t`$, choose nonnegative integers $`j_i`$ summing to $j$. In each block with $`j_i\gt0`$ exhibit $`\rho_i+j_i`$ distinct labels used by **both** proofs. For $`j=0`$ exhibit nothing. The full list $U$ has size at most $`u=t(d+1)`$. It determines the claimed excess by counting separately in each represented block. Conversely if $`e\ge j`$ such a list exists by taking the requested number of extra hits from the blocks that have them. Enumerate sets of at most $u$ labels. The empty list is included. Ignore any list claiming a nonpositive increment in a represented block or a total over $t$.

For each child, require a single enabled proof with at most the specified occurrence budget and containing $U$. At a gate keep one bit for each budget and each subset of $U$ still required. A leaf checks its truth, charge and coverage. An OR uses the same question in each child. An AND ORs the pairs of replies over budget splits and partitions of the required subset. A required label appearing twice need only be assigned to one side. Conversely every pair of witnesses for a split is enabled on the same input and supplies the entire subset. This proves the recurrence even when a gate is read twice. Combine the two complete replies under (8) with the certified excess $j$, trying all budget pairs. One bound for the added binary cost is

```math
O\!\left((B+1)(2n+t+1)^2\,3^u
         \sum_{\ell=0}^{\min(u,n)}\binom n\ell\right). \qquad (9)
```

There are at most $`3^u`$ choices of subset and ordered partition together. Charge also the [remaining shared tables](masks.md#the-missing-column) and the zero cofactor. For fixed $`d,t`$ and a polynomial menu the bound is polynomial in the full $`B,w`$, with $`n\le B+1`$ after discarding unused inputs. The total $`\rho`$ can grow linearly. Verification of the block hypothesis and finding a good menu are separate from the size claim.

## One missed grid with a majority guard

Use $`w=2k\ge4`$ and $`r\ge1`$. There are five vectors $`a,b,c,p,q`$ of length $w$, a tag $s$, $r$ private two-by-two boards and $`w+r-1`$ filler bits with conjunction $F$. Let

```math
n=6w+5r,\qquad K=2w+3r+1.
```

For $`r=2w-2`$ this is majority with ties accepted. Use the following producers.

* Left chooses a $k$-set $S$, taking $`a_i`$ on $S$ and $`b_i`$ elsewhere. Right chooses a $k$-set $U$, taking $`c_i`$ on $U$ and $`a_i`$ elsewhere. Implement both by [the prefix recurrence](pools.md#source).
* Let $L$ conjoin the left choice with one full row from each board. Let $R$ conjoin the right choice with one full column from each of the same boards. Each board contributes three distinct labels, one used twice. Use a binary OR of the two row products and likewise for columns.
* Take one product $`V=LR`$. Form the main branch $Vs$ and the probe branches $`L(Fp_i a_i)`$ and $`R(Fq_i c_i)`$, with parentheses as shown. Let $D$ be their OR.

On a main proof the size of the support is $`K-|S\setminus U|`$. The marker lists overlap precisely on $`S\setminus U`$. On the two probe types the respective sizes are $`K-[i\in S]`$ and $`K-[i\in U]`$. Thus the default language accepts main inequality and the indicated membership probes. Define

```math
\begin{aligned}
C={}&s\bigvee_i b_i c_i
  \lor\bigvee_i p_i\left[\sum_{j\ne i}b_j\ge k\right]
  \lor\bigvee_i q_i\left[\sum_{j\ne i}a_j\ge k\right],\\[0pt]
H(z)={}&D\land(z\lor(G\land C)),\qquad f=H(\neg G).
\end{aligned} \qquad (10)
```

On a main support $C$ tests $`U\setminus S\ne\varnothing`$, equivalent to the required inequality. The left probe tests that all $k$ markers of type $b$ are outside position $i$, the right probe that all $k$ markers of type $a$ are outside $i$. The tags exclude the other terms. Thus $C$ is correct on every proof support. When $`G=0,D=1`$, every enabled proof has low support, so $`C=1`$ by positivity. At high words the output is $DC$ directly. This proves the equality $`f=DC`$ and increasingness on the whole cube. Both constant substitutions fail on main supports, respectively off and on the diagonal.

Folding the frozen high cofactor gives exactly the indicated $D$. The prime columns at each of $`L,R`$ are the $w$ membership probes and each has $`\binom wk`$ prime rows. Probes give every literal and each main context excludes one $k$-set. The prefix argument of [the pool example](pools.md#source) applies with a single raw marker per choice. Board choices are irrelevant to acceptance in every context where they occur, so their rows agree and conjoining them passes the grid test. The same holds for each fixed probe factor and the tag. The only missed query is inequality at $V$, forced for width $w$ by the two large child row counts.

The entire source costs $`O((w+r)^2)`$ binary gates, including $`O(nK)`$ for $G$. The two prefix recurrences and all omitted-site thresholds use $`O(w^2)`$ gates by sharing prefix and suffix counts and trying the $`k+1`$ possible splits at each site. The boards, tags, probe factors and fillers use $`O(w+r)`$ more. The unrestricted rewrite $DC$ costs $`O(w^2+r)`$. For a repair of the exact bit at $V$, set $`Z=T=\{s\}`$. The boards give $r$ disjoint guarantees of one each. All remaining blocks are singletons with guarantee zero. The two internal costs are each $`w+2r`$, with no internal repetitions. Thus $`|Z|+p+q-\rho=K`$ in the notation of (7). One extra common label suffices, so $`d=t=1`$ works in (9). This example uses the board geometry of [the earlier mixed-table family](../cr-common-wire/family.md) at `d0df0b59d09178c47b79b656cfde1475f31d56b6` with a different choice relation and a failed product.

## Two costs for this same supplied producer

**Nonnegative prices.** Fix $`S,U`$ differing by one exchange. At each board independently take the row and column through either the upper left or the lower right corner. The $`2^r`$ resulting main supports $P$ have size $`K-1`$. Each has a unique enabled proof in this syntax. Indeed the $k$ markers of type $b$ fix the left complement, the $k$ of type $c$ fix the right set and the three cells of a board fix its row and column. Only the main tag is present. These words are low minterms of $f$ and have $`A=0`$.

For a nonnegative vector $`\lambda`$, test (11) of [the price control](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/weights.md) compares the total occurrence price with the minimum price of a $K$-set. Comparing just to $`P\cup\{j\}`$ for each absent label $j$ forces every repeated label to have price strictly below $`\lambda_j`$. Two different choices of the corners have a repeated label absent in the other word in **both** directions, on a board where they differ. A single vector would force both strict inequalities between these two prices. Thus at least $`2^r`$ vectors are needed, including for the prepaid-set special case. This uses the published comparison argument on a producer with one forced miss. Equation (7) credits overlap separately and evades that argument.

**Deletion depth.** Take a main diagonal support and fill all four cells on every board. The markers and tag are unchanged, so $`C=0,D=1`$ and the weight is $`K+r`$. Every subset that still satisfies $D$ is high, by increasingness and the low-branch identity. In the game of [restriction (7)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md), after one deletion from each of $`j\lt r`$ distinct boards, a proposed high subset may omit at most $`r-j`$ of the current labels. Some cell on an untouched board must occur. Delete it and $D$ survives since three cells still give a row and a column. This forces at least $`r+1`$ rounds. Conversely choosing the whole current word whenever $D$ survives decreases the weight by one per round, so $`r+1`$ rounds suffice.

These costs concern two specified arguments on the given producer. Neither bounds the minimum after redesign. [Checks](overlap.py) enumerate table profiles and proof supports for $`(w,r)=(4,1),(4,2),(6,1)`$ and test the mutually incompatible repeated labels on $64$ and $1024$ low majority witnesses at $`(4,6),(6,10)`$.
