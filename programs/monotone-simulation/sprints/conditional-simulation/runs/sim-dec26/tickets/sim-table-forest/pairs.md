# Keep the weight fixed during the comparison

The following variation of [the threshold law](law.md) also permits the proof to omit any previous negative answers. It tests a separate cost inside the proof, after giving away the weight of every block in a fixed partition into pairs. A pair here consists of two **positions** in the price set, with no assumption on their graph endpoints.

## A balanced second law

Use the same $`V,N,w,g,q,F,M`$ and choose $`\alpha`$ still smaller if necessary. Take three disjoint uniform classes $`A,C,R`$ in $F$ each of size $`B=\lfloor4\alpha M\rfloor`$ and let $`a=\lfloor B/2\rfloor`$. Use the same threshold layout with data $A$, ignored positions $C$ and additional spare positions $R$. With $`3B`$ input positions the layout is still linear in $B$ and fits by the choice of $`\alpha`$. Fix $`w-2a`$ ones outside them. For all $`X\subseteq A`$, $`Z\subseteq C`$, $`D\subseteq R`$,

```math
|Y(X,Z,D)|=w-2a+|X|+|Z|+|D|,\qquad
\mathrm{HC}(Y(X,Z,D))=[|X|\ge a].
\qquad (10)
```

Draw $X$ and $Z$ independently and uniformly at size $a$ and take $`D=\varnothing`$. This is again **one** low true graph law before the circuit, price set, pairing or read rule. The first history bound also works here. In (7) simply give the rule $Z$ in addition, using the same two uniform marginals for $A$ and $R$.

Fix $`E\subseteq F`$ of size $m$ and pair off its positions arbitrarily in advance, leaving at most one singleton. An active pair contains one member of $A$ and one of $C$, exactly one of which is high. The orientation bit is one when the data position is high. Let $l$ count active pairs and $`r=|R\cap E|`$.

It is useful to generate the law by conditioning. Give each forest position an independent role with probabilities $`B/M`$ for each of the three classes and the remaining probability for none. On the first two roles use independent fair bits. Require the three role counts to be $B$ and both high counts to be $a$. The probability of this conditioning is at least $`1/J`$ with

```math
J=(M+1)^3(B+1)^2 .
\qquad (11)
```

Indeed fix the three counts successively, at each step taking a binomial variable at its integer mean. Given these counts each high count is fixed at a mode too. Conditioned on the counts the resulting law is exactly as in (10).

In the unconditioned experiment the expected $r$ is at least $`3\alpha m`$ eventually. Each pair is active independently with probability $`(B/M)^2`$. Thus $`\mathbb E l\ge 3\alpha^2 m`$ for large $m$. A half-mean tail gives

```math
\Pr[r\lt\alpha m\ \text{or}\ l\lt\alpha^2 m]
 \le 2\exp(-\alpha^2 m/4)
\qquad (12)
```

before conditioning. Expose the roles, all values outside active pairs and the active pair identities. This reveals the number of ones in **every** pair. The orientations remain independent fair bits in this experiment. One can use the layout corresponding to the exposed roles when the role counts fit and omit the other cases. The conditioning on the two high counts must be postponed.

## A whole cube of constant weight

Assume the good event in (12) and $`g\le\alpha m/4`$. For any low proof with $`b=|T\cap E|\le\alpha m/16`$ choose **any**

```math
 D\subseteq(R\cap E)\setminus T,\qquad |D|=g .
\qquad (13)
```

Fix all positions except the orientations left under consideration. For each setting of the remaining orientations there are two choices of supplied rails.

1. **Upper.** Use genuine rails with $D$ high.
2. **Partial.** Keep both rails zero on $D$ and use the genuine values elsewhere.

In both cases the original low proof survives on the actual orientations. For each remaining active pair currently oriented one, swap the one to its ignored partner. The upper word is now a **false graph at exactly** $q$ since it lost one high data position without changing weight. The partial rails are dominated coordinatewise by these genuine upper rails. The circuit therefore rejects in both experiments after **each** such swap. The whole orientation cube has constant positive weight in each experiment. Every pair count on each rail is constant along the cube. Even a computation of the entire vector of these counts would not mark the pivotal swaps.

This argument uses the genuine low and genuine upper promises only. The partial experiment also removes any reliance on exceptional acceptance just above the upper layer in (5). These two tests will allow constant subcircuits to be collapsed separately in each experiment.

## Adaptive prefixes

A fixed rule can inspect the exposed information, including all pair counts, and observe positions in any order depending on past replies. Delete repeat visits to a pair and visits outside the active pairs, and append any untouched active pairs in fixed order. Each first visit to a new active pair reveals a fair orientation. At every fixed prefix length $j$, conditional on the actual prefix history, the $`l-j`$ remaining orientations are still independent fair bits **before** the count conditioning. The first raw position seen in each new pair is also fair since its identity within the pair is chosen before the orientation is seen.

Consequently, except with unconditioned probability at most $`\exp(-l/16)`$ given the exposed information, any prefix touching at least half the active pairs has read at least $`l/8`$ zeros on these first visits. Apply Hoeffding at a downward deviation of one quarter per bit to the first $`\lceil l/2\rceil`$ visits. For this estimate a rule obtains an orientation by a single raw position read. A direct orientation observation that avoids this accounting can instead be counted as one touched pair. The next bound works at every prefix regardless of its negative read count, including the empty prefix.

[Cost of the computation on the remaining orientations](depth.md)
