# Removing dense common functions while retaining nonlinear differences

**Candidate normalization.** An edge can carry arbitrary data common to both entries. On the expanding part with light differences we can replace the common data by local functions of the very same tables that determine the differences. The selectors, graph, charges and differences stay fixed. We allow a bounded list of possible source answers at each host vertex after this replacement. The conclusion is sound on the full product. It need not preserve the identities of the defective host vertices.

This supplies the missing input to the [size argument](bound.md). The normalization itself needs only the following conditions.

## Hypotheses

All sums are over $`\mathbb F_2`$. Let $U$ be a finite connected simple source, $H$ a finite simple host. Write $`\tau,\chi`$ for their respective public vertex charges, each of odd total. Alice has arbitrary independent addresses $x$ in $[M]$ on the source edges, $`M\ge3`$. Bob has arbitrary independent binary tables $Y$ with $M$ cells on each edge. Let $`z=Y_x`$ denote the word of addressed bits. A defect means wrong incident parity relative to the public charge. The host reads on edge $h$

```math
B_h(Y)+s_h(x)L_h(Y).
```

The bit $`s_h`$ is arbitrary. The bit $`B_h`$ is arbitrary even given the whole table input. Only $`L_h`$ has to depend on the indicated tables $`S_h\subseteq E(U)`$. At each host vertex $w$ there is a fixed set $`D_w\subseteq V(U)`$ such that if none of its members is defective then the host parity at $w$ is correct, on **every** pair. Empty lists are allowed. The assigned map starts with a single decoded vertex per host vertex. Freezing the exterior of $U$ may remove that vertex.

Put $`P_e=\{h:e\in S_h\}`$. Suppose each $`P_e`$ is a forest. On deleting $`S_h`$ from $U$, designate a component $`V_h`$ of the remaining spanning graph and let $`W_h=V(U)\setminus V_h`$. Assume two further conditions.

1. For each $h$ there is $`r_h\in V_h`$ outside all $`D_w`$ at the endpoints of all edges of $`\bigcup_{e\in S_h}P_e`$.
2. For the enlarged lists
```math
D_w^+=D_w\ \cup\ \bigcup_{h\ni w} W_h
```
there are distinct $r,t$ such that no $`D_w^+`$ contains both.

We will produce $`B'_h`$ depending only on $`S_h`$ such that the pair $`B'_h,B'_h+L_h`$ with the original selector is sound for $`D_w^+`$.

## Why the parity of a row difference is insufficient

For any two Alice rows, the sum of their host defect vectors is a boundary and has even total. When both read the same word with a sole defect at $r$, the sum is supported in the fiber of $r$ and is even there. Subtracting rows therefore gives no odd source of paths. We use row differences only to control **changes** at a single host edge. The final correction instead uses **one** Bob input with two different selected words.

## Locally admissible patterns

Write $`Q_h`$ for the patterns $q$ on $`S_h`$ extending to a source word with sole defect at $`r_h`$. A pattern belongs to $`Q_h`$ exactly when it obeys the summed parity equation of every component of $`U-S_h`$ other than $`V_h`$. In each such equation only the $`S_h`$ edges crossing that component remain. For sufficiency the equation for the last component with the desired defect follows from the odd total. Solve the remaining incident parity equations on a spanning tree of each component from leaves to root. In particular any word whose defect set misses $`W_h`$ restricts to $`Q_h`$. Every vertex can be the sole defect of some word by the same tree argument on $U$.

Fix $h$ for the next two sections. Write $L$ for $`L_h`$ as a function of the local table tuple $`Y|_{S_h}`$, $`s=s_h`$, and $l(q)$ for $L$ on the flat tuple with every cell in table $e$ equal to $`q_e`$.

**One edit.** Let Alice rows $a,b$ read words each with sole defect at $`r_h`$, possibly different words, on a common full table input. Change one cell in a table $`e\in S_h`$, keeping both words unchanged. If $`Y,\widetilde Y`$ are the two full inputs then

```math
(s(a)+s(b))(L(Y)-L(\widetilde Y))=0 . \qquad (1)
```

Indeed add the four host edge words for these rows and inputs. On any edge $f$ the common functions cancel, leaving $`(s_f(a)+s_f(b))(L_f(Y)+L_f(\widetilde Y))`$. Its support lies in $`P_e`$. Every endpoint of that forest is correct in all four evaluations since its list misses $`r_h`$. Thus the sum has even incidence everywhere. A nonempty subforest would have a leaf. The needed conclusion follows at $h$. We used no degree bound on the Boolean functions and no support bound on the common entries.

**One readable pattern.** On a local table tuple $A$ call $`q\in Q_h`$ readable if some row $a$ reads it on $`S_h`$. Then

```math
R_q(A)=s(a)(L(A)+l(q)) \qquad (2)
```

is independent of **all** choices of $a$, including its addresses outside $`S_h`$. To see this, extend $q$ to a word with sole defect at $`r_h`$. Starting with that full flat word, change only local cells until the tuple is $A$. Two witnessing rows both keep the same word at every edit. Sum (1) over the edits. This proves (2) and permits changing the witnesses whenever useful.

## Two readable patterns determine a common local entry

Choose three constant Alice rows with pairwise distinct addresses on every source edge. Let $`c_h`$ be the majority of their selectors at $h$. For any $`q,q'\in Q_h`$ and **every** local tuple $A$ on which both are readable, we claim

```math
R_q(A)+R_{q'}(A)=c_h(l(q)+l(q')). \qquad (3)
```

First consider the graph of such joint tuples, adjacent when they differ in one cell. It is a Cartesian product over tables. A factor where $`q_e=q'_e`$ consists of all binary vectors containing the required bit. It is connected by changing entries toward the constant required vector. A factor where they differ consists of all nonconstant binary vectors. Identify a vector with its set of ones. Every nonempty proper set can shrink to a singleton and any two singletons connect through their union, still proper since $`M\ge3`$. Thus the joint graph is connected. Adjacent tuples admit the same two witnessing local address patterns, since the unchanged cells in the edited table contain each required bit. A bit lost or gained in the edited cell must be present elsewhere if required on both tuples.

For adjacent $`A,\widetilde A`$, keep these local witnesses, and choose the two rows to have distinct addresses on **every exterior edge**. This is allowed by (2). Extend $q,q'$ separately to sole-defect words at $`r_h`$. On exterior edges fill one common table input so the two rows see their respective extensions. Then (1) gives equality of the left side of (3) at $`A,\widetilde A`$. Constancy follows. To evaluate this constant, take the two of the three constant rows with selector $`c_h`$. Their distinct addresses allow the two patterns simultaneously on some local tuple. In (2) the two copies of $`c_h L`$ cancel, proving (3).

Define the local bit

```math
b_h(A)=R_q(A)+c_h l(q)
```

using **any** readable $`q\in Q_h`$, and zero when there is none. Equation (3) makes the definition unambiguous. For every row $x$ reading any admissible $q$ on $A$ this gives

```math
b_h(A)+s_h(x)L_h(A)=(s_h(x)+c_h)l(q). \qquad (4)
```

This is a genuine separate Bob function of $A$. The row used to define it can be found by considering all rows in a fixed public order. Bob does not need to know Alice's actual choice.

**Extra consequence.** Suppose $`q,q'\in Q_h`$ have $`l(q)\ne l(q')`$. Any two rows with selector $`1+c_h`$ agree on some coordinate where $q$ and $q'$ differ. Otherwise one tuple would let them read $q,q'$ respectively. The left sides of (4) would agree and its right sides differ. This supplies the fixed labels used in [the path count](bound.md).

## A single fixed correction restores the charge

Write $`G_h(x,Y)=b_h(Y|_{S_h})+s_h(x)L_h(Y)`$ and let $`\partial`$ denote the host incidence sum. Call a pair good at $w$ when its selected source word has no defect on $`D_w^+`$. We claim $`(\partial G(x,Y))_w`$ has a constant value on all pairs good at $w$.

* Fix a word $z$ good there. Each incident restriction belongs to $`Q_h`$. For any pair reading $z$, (4) gives the same incident $G$ values as on flat $z$ with the same row. At flat $z$ the original host parity at $w$ is correct for **every** row. The difference between original and new edge values on a fixed table input is independent of the row. Hence the new parity there is independent of the row as well.
* Compare two good words $z,z'$. Realize both on one full table input in two different constant rows. The original parity at $w$ is correct for both. The difference between original and new parity is again common, proving equality. These two comparisons prove the claim.

Now realize words with sole defects at $r$ and $t$ in two constant rows on a **single fixed** full table input $`Y^*`$. At each $w$ at least one of these rows is good by condition 2. The good row may depend on $w$. Put

```math
m_h=B_h(Y^*)+b_h(Y^*|_{S_h}),\qquad
B'_h(A)=m_h+b_h(A).
```

At $`Y^*`$ this choice recovers the original entries exactly for both selectors. For each $w$ the corrected parity is therefore $`\chi_w`$ on its good witness. By the constancy just proved, it is $`\chi_w`$ on every good pair. Consequently every defect on every input decodes to a list containing a genuine source defect. The host charge is still the original odd vector. No path routing, additional host edges or charge gates are required for this correction.

This argument uses (1) only between rows with the same remote defect and uses $`Y^*`$ only at the final step. The witnesses for those two uses need not coincide. The distinction allows completely unrestricted common functions.
