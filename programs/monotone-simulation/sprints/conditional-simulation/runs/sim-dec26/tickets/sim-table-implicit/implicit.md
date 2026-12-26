# Combining the masks at a weight jump

**TABLE · sufficient condition.** Assume eventual ordinary size $`n^A`$ for native HALF-CLIQUE. At $`n=\binom v2`$ identify $x$ with the edges present on $v$ labelled vertices. Write $F$ for the increasing bit testing for a clique of size $`k=\lceil v/2\rceil`$. Nontriangular lengths use zero. We count binary AND and OR gates and every unary NOT. Wires, fan-out and constants are free. There is no depth or uniformity requirement. All constructions are exact, with no random choices during evaluation.

Retain a topological prefix of $q$ NOTs of a supplied ordinary circuit. Suppose their entire transcript depends only on weight, changes between weights $`w-1`$ and $w$ in the central third, and has the same value $`\sigma`$ throughout $`I=[w,w+D-1]`$. Freeze the formal signs of these outputs in the signed answer. This gives a De Morgan circuit $H$ such that $`H(x)=F(x)`$ throughout $I$. Neither the prefix nor $H$ with its genuine negative inputs is part of the positive circuit for this interval. No property of the frozen answer at lower weights is assumed.

## Convert the global condition to one count

In [the previous mask construction (7)](https://github.com/amcnamara/research-complexity/blob/1d4fb8bd34925edac5514b802d5d2fcc02e56f0d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-history/merged.md), a mask $T$ forces the positive raw labels of $T$ to zero and supplies just those negative raw literals. Write $`H^*(y,T)`$ for this evaluation on the two independent sets of literals. The history guard at the fixed word is

```math
G(y,\sigma)=\bigwedge_{i=1}^q(g_i(y,\sigma_{\lt i})\lor \sigma_i),
```

where retained output $i$ negates the positive function $`g_i`$ of raw and earlier formal inputs. In fact $`G(y,\sigma)=[|y|\ge w]`$ **on the entire cube**. Positivity gives the forward extension from all weight-$w$ inputs. If a smaller $y$ passed, enlarge it to weight $`w-1`$ and then to weight $w$. All three pass. On the middle input, induct over the gates. For $`\sigma_i=0`$ the factor forces $`g_i=1`$. For $`\sigma_i=1`$ the zero of $`g_i`$ at the larger input persists downwards with preceding bits fixed. This contradicts the jump.

Let $N$ contain every raw label used negatively in $H$, let $`m=|N|`$, and write $`p=x\setminus N`$. Regard a subset $z$ of $N$ as its Boolean vector. For all $x$,

```math
\begin{aligned}
&\bigvee_{T\subseteq N}\left([|x\setminus T|\ge w]\land H^*(x\setminus T,T)\right)\\[0pt]
&\qquad=\bigvee_{z\subseteq x\cap N}
   \left([|p|+|z|\ge w]\land H(p\cup z)\right). \qquad (1)
\end{aligned}
```

For the forward implication take $`z=(x\cap N)\setminus T`$. Restoring the omitted true negative literals can only help. For the reverse take $`T=N\setminus z`$. This is equality for the **union**. Equating the individual summands would be wrong when a missing edge lies outside the proposed mask.

On the interval, any witness on the right gives a true input of weight at least $w$ below $x$, so $`F(x)=1`$. Conversely use $`z=x\cap N`$. At the jump this is the only possible choice. One can even use a relation implying $H$ on the interval that covers just the true inputs at the first weight, provided the compiled branch extends positively. Indeed $`w\ge\binom k2`$ for large $v$. Every true input later in the interval contains a true weight-$w$ input by keeping a clique and filling up to $w$.

## Which dependencies are charged?

Use **one** Boolean variable $`z_e`$ per chosen label $`e\in N`$. The witness consists of $z$ together with any Boolean auxiliary variables. Give a fixed list of local conditions, called factors. For each assignment to a factor's scope its test is a wire computed by a positive circuit of the **other** inputs $p$, possibly a constant. Test all factors jointly and existentially quantify the auxiliaries. Require this relation on $`(p,z)`$ to equal $`H(p\cup z)`$, or use the one-sided, first-weight variant above. Denote the total size of the DAG supplying all factor wires by $P$. It may have arbitrary topology, repeated inputs and unrestricted fan-out. The tests need no on-line access to a negated input.

Make a graph on the choices and auxiliary variables by joining all variables of each scope. Require a supplied tree of bags of size at most $`t+1`$, containing each scope in a bag and having connected nonempty bags of occurrence for each variable. Charge the number $B$ of bags after rooting and binarizing, and the number $L$ of factors. Splitting a high-degree node into copies of its bag costs linearly many extra bags. Place every factor at just one containing bag. This is a decomposition of a **fixed labelled representation before the input**. A different tree discovered after seeing each input gives no such circuit.

Here are concrete ways for the signed answer to supply the relation.

* One can use a bit for the required truth of a gate. Demand the output. When an AND is required, require both predecessors, and when an OR is required, require at least one. An undemanded gate imposes no condition. These scopes have size at most three. At an occurrence of a signed chosen literal demand the correct value of its one $`z_e`$. At a positive subcircuit reading only $p$, test its actual output if required, otherwise use one. This avoids a negative test on a positive subcircuit output. All occurrences of a shared gate use one demand variable. Actual true gates supply a witness, and induction up the DAG proves every demanded gate true.
* A positive component using chosen labels in a set $S$ can be evaluated once per boundary assignment on $S$ by substituting constants. Its output tests cost at most $`2^{|S|}`$ times that component's size, with reuse where evaluations coincide. Put $S$ and its demand bit in a common bag. Alternatively expose its internal interactions by additional variables. An arbitrarily wired positive component with many chosen inputs cannot simply read their original values without further justification.

A supplied factorization may encode a disjunct or a count by auxiliary bits instead of keeping the original gate graph. The required evidence in that case is a common witness and the stated projection property. It is a sufficient test of a representation and need not be efficient to recognize.

## A positive DAG with exact cardinalities

Give every variable to its unique highest bag, called its owner. At node $b$ with bag $`U_b`$, for each assignment $a$ on the bag form $`Q_b(a)`$ by AND of the local tests and $`x_e`$ for each **owned** $`z_e`$ set to one in $a$. No test is required for zero. Write $`c_b(a)`$ for the number of these owned ones. All counts index the wiring.

The message to the parent is indexed by the assignment on the intersection of the two bags and an exact count $j$ between zero and $m$. For a fixed $a$, combine the two child messages at the respective restrictions of $a$, and send

```math
Q_b(a)\land
 \bigvee_{i_1+i_2+c_b(a)=j}
   \big(M_1(a|_{U_b\cap U_1},i_1)\land
        M_2(a|_{U_b\cap U_2},i_2)\big) \qquad (2)
```

to the entry indexed by the restriction of $a$ to the parent intersection and $j$, OR-ing all contributions. An absent child supplies one only at count zero. At the root use the empty intersection. Return

```math
\bigvee_{j=0}^m \left(M_{\mathrm{root}}(\varnothing,j)
                     \land[|p|\ge w-j]\right). \qquad (3)
```

Each message certifies a simultaneous assignment on the subtree, satisfying every assigned factor, respecting the supplied separator and paying only for one-valued choices **owned there**. At a join a variable shared by the children must occur in the parent bag by connectedness. Both assignments therefore agree on it. Shared variables already owned above need no payment below. All other interior choices are disjoint, so the two counts add exactly. Conversely each assignment restricts to a contributing pair. This proves the invariant in both directions. The signals are positive because the count refers to selected bits under permissions, never to an equality test on the observed $x$. The final outside threshold uses the observed bits positively.

A bound on the positive size is

```math
P+2n^2+2(m+1)+
 2^{t+1}\left(L+m+4B(m+1)^2\right). \qquad (4)
```

Indeed use the ordinary prefix recurrence for all outside thresholds, taking a constant for an out-of-range threshold. For each bag word pay the number of local factors and owned labels for $Q$, at most $`(m+1)^2`$ pairs with an AND and an OR each, and at most $`m+1`$ ANDs and as many routing ORs. These are binary gates. Count shared wires once. Thus a polynomial number of polynomial-size descriptions, with $`t\le c\log_2 n`$ for fixed $c$ and one common degree, suffices after charging the sum. Even within each description the number of masks may be exponential in $m$.

This is a positive continuation **on the fixed interval**. If supplied at every sufficiently large native length with a central start and $`D\to\infty`$, it gives a growing saving. At the larger length $`n'=\binom{7v}2`$, use [NATIVE's shifted padding and selector](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md). Use $`K=\lceil n/D(n')\rceil`$ copies to cover the original positive weights, charging the polynomial selector and $`\lceil\log_2 K\rceil`$ NOTs. The prefix that certified the large interval is frozen. A guard for one interval does not justify using its output alone on other weights.
