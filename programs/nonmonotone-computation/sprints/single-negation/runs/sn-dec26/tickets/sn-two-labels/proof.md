# Completing a right proof with at most two new labels

**Candidate theorem.** Use the [one-miss model](../../../../SPRINT.md#opening-independent-review). Let $B$ count all binary gates, including the guard. A source with at most one NOT computes a single increasing Boolean output $f$ exactly on all words. Fix consistent choices of prime tables of width at most $`w\ge1`$. If there is a missed prime at an AND, orient its children and write $`K(p,q)`$ for membership of the ordered pair of child proofs. Write $`s(p)`$ for the set of distinct raw labels in a proof. Assume

```math
K(p,q)=1\ \Longrightarrow\ |s(q)\setminus s(p)|\le 2. \qquad (1)
```

Count only the $n$ distinct raw variables used in the output cone. Put # Completing a right proof with at most two new labels

**Candidate theorem.** Use the [one-miss model](../../../../SPRINT.md#opening-independent-review). Let $B$ count all binary gates, including the guard. A source with at most one NOT computes a single increasing Boolean output $f$ exactly on all words. Fix consistent choices of prime tables of width at most $`w\ge1`$. If there is a missed prime at an AND, orient its children and write $`K(p,q)`$ for membership of the ordered pair of child proofs. Write $`s(p)`$ for the set of distinct raw labels in a proof. Assume

```math
K(p,q)=1\ \Longrightarrow\ |s(q)\setminus s(p)|\le 2. \qquad (1)
```

Count only the $n$ distinct raw variables used in the output cone. Put d=1+n+\binom{n}{2}`$ and $`a=\min(n,w)`$. Then

```math
S_0(f)\ \le\ B+1+B(w^2+w^3)+w(ad+2)
       \ =\ O\big((B+w+1)^4\big). \qquad (2)
```

The source may have unused inputs. We have $`n\le B+1`$ by counting wires in the connected cone, since a unary gate adds one edge and one vertex. The answer is nonuniform, with binary AND and OR, free inputs, constants and fan-out, and arbitrary depth. No proof needs to be enumerated by the new circuit. There is no assumption on a rejected pair, on multiplicities or on labels supplied from outside the gate.

## A fixed family on many inputs

Let $`\mathcal F`$ be **any** family of subsets of $`[n]`$. Given the set $X$ of present labels, we want to detect whether some member is contained in $X$. Require completeness only when

```math
|S\setminus X|\le 2\qquad\text{for every }S\in\mathcal F. \qquad (3)
```

There is a subfamily of at most $d$ members that works simultaneously for all such inputs. Testing containment of its members also gives soundness on every other input.

To see this, use the field of two elements. Give each $S$ the row $`v(S)`$ with coordinates $`[J\subseteq S]`$ for all sets $J$ of at most two labels, including the empty set. Select rows of the family forming a basis of its span. For fixed $X$ pair each row with $`v([n]\setminus X)`$. Writing $`h=|S\setminus X|`$ gives

```math
\langle v(S),v([n]\setminus X)\rangle
= 1+h+\binom h2 \pmod 2
= [S\subseteq X]\qquad\text{when }h\le 2. \qquad (4)
```

The three integer sums are $`1,2,4`$. If some row has nonzero evaluation, at least one selected row does, by linearity. On (3) every selected row with nonzero evaluation is a genuine witness. Conversely the selected rows themselves belong to the family. The empty family selects nothing. The empty support gives an empty conjunction, equal to one.

The only hardware is an OR of conjunctions of **present input bits** for the selected supports. Arithmetic, complements, row selection and even verification of the promise disappear from the circuit. This is an instance of the polynomial evaluation method of [Wahlström, Section 3, Lemma 3](https://arxiv.org/pdf/2306.03605#page=12). Here a degree-two test is correct on a different restricted set of words for each family. We will derive that restriction from the same positive bit that enables the family.

## Applying the family test to an actual prime

Write $`f(x)=H(x,\neg G(x))`$, with positive $H,G$, and $`D=H(x,1)`$, $`A=H(x,0)`$. Keep the proof syntax when fixing the NOT output. In $D$ an OR proof takes one tagged child, an AND proof both ordered children. Proofs end at raw variables and ones. Zero has none. A proof is enabled on $X$ if its support is contained in $X$. A complete proof is accepted if the guard is zero on its support.

At each physical gate and leaf take the matrix of subproofs versus all output proof contexts with one hole there. Other occurrences have independently filled proofs. An entry records acceptance after filling the hole. Deduplicate as sets of ones. A nonempty row or column is prime if it is no union of strictly smaller members of the same type. Every member is a union of contained primes by finite descent. The chosen type is common to all consumers. A row gate requires row children.

Fix a prime query at a column AND with two column children $L,R$ that fails the test of being a union of products of prime child columns. With any representative context of exterior support $T$ it asks for

```math
m(X)=[\exists p,q:\ s(p)\cup s(q)\subseteq X,\ K(p,q)=1],
\qquad
K(p,q)=[G(T\cup s(p)\cup s(q))=0]. \qquad (5)
```

This query does not test whether $`T\subseteq X`$. Denote the left prime columns by $`U_i`$ and the right ones by $`V_j`$. Their computed bits $`l_i(X),r_j(X)`$ report existence of an enabled proof in the corresponding column. For each $i$ take the family of right proofs

```math
Q_i=\{q:\ \forall p\in U_i,\ K(p,q)=1\},
\qquad
\mathcal F_i=\{s(q):q\in Q_i\}. \qquad (6)
```

Two facts supply exactly the quantifiers needed for (3).

1. Every accepted pair occurs in some $`U_i\times Q_i`$. Indeed $`K(\,\cdot\,,q)`$ is an actual left column obtained by fixing the exterior and $q$. A prime in its decomposition contains $p$ and lies entirely in this column.
2. If $`l_i(X)=1`$, fix any one enabled $`p\in U_i`$. Every $`q\in Q_i`$ pairs with **this same** $p$. Thus $`|s(q)\setminus X|\le |s(q)\setminus s(p)|\le2`$ simultaneously for the entire family. When $`l_i(X)=0`$ the answer of this family's test is immaterial.

Select at most $d$ supports in each family as in (4), and one actual proof in $`Q_i`$ per selected support. Let $`C_i`$ be this list of proofs. The replacement bit is

```math
\bigvee_i \left(l_i(X)\land\bigvee_{q\in C_i} t_q(X)\right),
\qquad t_q(X)=\bigwedge_{u\in s(q)} x_u . \qquad (7)
```

By fact 1 an enabled accepted pair activates some left prime and supplies a contained support in its family. By fact 2 and (4) some retained term fires. Conversely, if (7) fires the enabled left proof and the retained right proof pair successfully by (6). The answer is exactly (5) on the **full** cube.

**A cheaper alternative for long terms.** Each $`t_q`$ in (7) can instead use

```math
t_q(X)=\bigwedge_{j:\ q\in V_j} r_j(X). \qquad (8)
```

An enabled $q$ turns on all these bits. Conversely fix an enabled $`p\in U_i`$ when (7) fires. Since $`K(p,q)=1`$, the actual right column $`K(p,\,\cdot\,)`$ contains $q$. Some prime in its decomposition contains $q$, hence its bit in (8) is on. That prime supplies an enabled $`q'`$ with $`K(p,q')=1`$. The witnesses for the other bits may differ. This argument works if the two child gates coincide or one occurs inside the other. The chosen witnesses are enabled on the same raw word and form a valid pair of proof trees.

Use the shorter test for each term. Computing a disjunction of $`c\le d`$ tests needs at most $`ac`$ gates when $`a\ge1`$, including the internal conjunctions. If $`a=0`$ use constants. Including the outer conjunctions and disjunction costs at most $`w(ad+2)`$ in total.

## The whole circuit

Here are the remaining costs, following the [mixed table induction](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#building-the-tables-once) and the [exterior identity through (3)](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#model-and-the-positive-part). Compute all bits once per physical node in topological order.

* Row bits mark prime rows whose union equals the union of enabled rows. A marked representative need not itself be enabled. Column bits have the semantics used in (6). Either table answers any actual context by one OR of at most $w$ bits. For rows use the representatives accepting the context, for columns a decomposition of its column. Leaves use their own values for nonempty primes.
* For a row OR or AND, lift each marked tagged representative or ordered pair of marked representatives to the parent. Contribute it to a fixed prime decomposition of the resulting row. Equality of row unions is preserved. For an OR restrict the context along the tag. For an AND first fix the right proof to replace enabled left proofs by marked representatives, then fix each actual left representative to do the same on the right. These are actual child contexts at both steps. This costs at most $`2w^2`$ gates at an OR, or $`w^2`$ conjunctions plus at most $`w^3`$ gates to collect contributions at an AND.
* For a column OR query the two extended contexts and combine the answers. At a column AND with a row child, for each marked row representative query the opposite child with this proof fixed, conjoin with its mark and disjoin the alternatives. The same row union argument applies. Across all parent primes these rules cost at most $`2w^2`$ and $`w^2(w-1)+2w^2`$ gates respectively.
* With two column children at an AND, compute at most $`w^2`$ products of their bits. For each passing prime, disjoin its products, with at most $`w^3`$ gates across all these primes. For the exception use (7) once. Every use of this prime receives that same bit, even through repeated exterior occurrences.

The root has only the empty context and needs at most one bit. Let $J$ be its answer. If an enabled accepted proof exists, $f$ holds on its support because $G$ vanishes there. Monotonicity gives $`J\le f`$ on every word. When $G$ is low, positivity of $G$ makes every enabled proof pass. When $G$ is high the low cofactor gives the answer. Thus $`f=A\lor J`$, costing at most another $`B+1`$ gates including the low cofactor. This proves (2), also with no miss by omitting the repair. An already positive source can simply be kept.

The same positive circuit works after tying any disjoint input pairs by wiring. With zero guard, each resulting default matrix is all ones or empty and needs at most one rectangle. This uses only the [positive-to-redesign direction](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md) and incurs no lift cost. The [general lift price](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-lift-price/result.md) concerns the broader one-miss class.

## Extensions and the first missing implication

**Any fixed budget.** For at most $k$ added labels in (1), replace $d$ by $`d_k=\sum_{j=0}^k\binom nj`$. The analogue of (4) sums all subsets of the missing labels, giving $`2^h`$ modulo two for $`0\le h\le k`$. Even with several missed primes one may choose a side separately at each and apply the argument in topological order. With $M$ such queries replace the last term in (2) by $`Mw(ad_k+2)`$. We have $`M\le Bw`$. No copying of previously repaired subcircuits is required.

**A weaker condition on minimal words.** For a single query consider the inclusion-minimal unions $`W=s(p)\cup s(q)`$ of accepted pairs. It suffices that for each such $W$ some $i$ has an active left prime and a completed family member on $W$, and that for this pair # Completing a right proof with at most two new labels

**Candidate theorem.** Use the [one-miss model](../../../../SPRINT.md#opening-independent-review). Let $B$ count all binary gates, including the guard. A source with at most one NOT computes a single increasing Boolean output $f$ exactly on all words. Fix consistent choices of prime tables of width at most $`w\ge1`$. If there is a missed prime at an AND, orient its children and write $`K(p,q)`$ for membership of the ordered pair of child proofs. Write $`s(p)`$ for the set of distinct raw labels in a proof. Assume

```math
K(p,q)=1\ \Longrightarrow\ |s(q)\setminus s(p)|\le 2. \qquad (1)
```

Count only the $n$ distinct raw variables used in the output cone. Put # Completing a right proof with at most two new labels

**Candidate theorem.** Use the [one-miss model](../../../../SPRINT.md#opening-independent-review). Let $B$ count all binary gates, including the guard. A source with at most one NOT computes a single increasing Boolean output $f$ exactly on all words. Fix consistent choices of prime tables of width at most $`w\ge1`$. If there is a missed prime at an AND, orient its children and write $`K(p,q)`$ for membership of the ordered pair of child proofs. Write $`s(p)`$ for the set of distinct raw labels in a proof. Assume

```math
K(p,q)=1\ \Longrightarrow\ |s(q)\setminus s(p)|\le 2. \qquad (1)
```

Count only the $n$ distinct raw variables used in the output cone. Put $`d=1+n+\binom n2`$ and $`a=\min(n,w)`$. Then

```math
S_0(f)\ \le\ B+1+B(w^2+w^3)+w(ad+2)
       \ =\ O\big((B+w+1)^4\big). \qquad (2)
```

The source may have unused inputs. We have $`n\le B+1`$ by counting wires in the connected cone, since a unary gate adds one edge and one vertex. The answer is nonuniform, with binary AND and OR, free inputs, constants and fan-out, and arbitrary depth. No proof needs to be enumerated by the new circuit. There is no assumption on a rejected pair, on multiplicities or on labels supplied from outside the gate.

## A fixed family on many inputs

Let $`\mathcal F`$ be **any** family of subsets of $`[n]`$. Given the set $X$ of present labels, we want to detect whether some member is contained in $X$. Require completeness only when

```math
|S\setminus X|\le 2\qquad\text{for every }S\in\mathcal F. \qquad (3)
```

There is a subfamily of at most $d$ members that works simultaneously for all such inputs. Testing containment of its members also gives soundness on every other input.

To see this, use the field of two elements. Give each $S$ the row $`v(S)`$ with coordinates $`[J\subseteq S]`$ for all sets $J$ of at most two labels, including the empty set. Select rows of the family forming a basis of its span. For fixed $X$ pair each row with $`v([n]\setminus X)`$. Writing $`h=|S\setminus X|`$ gives

```math
\langle v(S),v([n]\setminus X)\rangle
= 1+h+\binom h2 \pmod 2
= [S\subseteq X]\qquad\text{when }h\le 2. \qquad (4)
```

The three integer sums are $`1,2,4`$. If some row has nonzero evaluation, at least one selected row does, by linearity. On (3) every selected row with nonzero evaluation is a genuine witness. Conversely the selected rows themselves belong to the family. The empty family selects nothing. The empty support gives an empty conjunction, equal to one.

The only hardware is an OR of conjunctions of **present input bits** for the selected supports. Arithmetic, complements, row selection and even verification of the promise disappear from the circuit. This is an instance of the polynomial evaluation method of [Wahlström, Section 3, Lemma 3](https://arxiv.org/pdf/2306.03605#page=12). Here a degree-two test is correct on a different restricted set of words for each family. We will derive that restriction from the same positive bit that enables the family.

## Applying the family test to an actual prime

Write $`f(x)=H(x,\neg G(x))`$, with positive $H,G$, and $`D=H(x,1)`$, $`A=H(x,0)`$. Keep the proof syntax when fixing the NOT output. In $D$ an OR proof takes one tagged child, an AND proof both ordered children. Proofs end at raw variables and ones. Zero has none. A proof is enabled on $X$ if its support is contained in $X$. A complete proof is accepted if the guard is zero on its support.

At each physical gate and leaf take the matrix of subproofs versus all output proof contexts with one hole there. Other occurrences have independently filled proofs. An entry records acceptance after filling the hole. Deduplicate as sets of ones. A nonempty row or column is prime if it is no union of strictly smaller members of the same type. Every member is a union of contained primes by finite descent. The chosen type is common to all consumers. A row gate requires row children.

Fix a prime query at a column AND with two column children $L,R$ that fails the test of being a union of products of prime child columns. With any representative context of exterior support $T$ it asks for

```math
m(X)=[\exists p,q:\ s(p)\cup s(q)\subseteq X,\ K(p,q)=1],
\qquad
K(p,q)=[G(T\cup s(p)\cup s(q))=0]. \qquad (5)
```

This query does not test whether $`T\subseteq X`$. Denote the left prime columns by $`U_i`$ and the right ones by $`V_j`$. Their computed bits $`l_i(X),r_j(X)`$ report existence of an enabled proof in the corresponding column. For each $i$ take the family of right proofs

```math
Q_i=\{q:\ \forall p\in U_i,\ K(p,q)=1\},
\qquad
\mathcal F_i=\{s(q):q\in Q_i\}. \qquad (6)
```

Two facts supply exactly the quantifiers needed for (3).

1. Every accepted pair occurs in some $`U_i\times Q_i`$. Indeed $`K(\,\cdot\,,q)`$ is an actual left column obtained by fixing the exterior and $q$. A prime in its decomposition contains $p$ and lies entirely in this column.
2. If $`l_i(X)=1`$, fix any one enabled $`p\in U_i`$. Every $`q\in Q_i`$ pairs with **this same** $p$. Thus $`|s(q)\setminus X|\le |s(q)\setminus s(p)|\le2`$ simultaneously for the entire family. When $`l_i(X)=0`$ the answer of this family's test is immaterial.

Select at most $d$ supports in each family as in (4), and one actual proof in $`Q_i`$ per selected support. Let $`C_i`$ be this list of proofs. The replacement bit is

```math
\bigvee_i \left(l_i(X)\land\bigvee_{q\in C_i} t_q(X)\right),
\qquad t_q(X)=\bigwedge_{u\in s(q)} x_u . \qquad (7)
```

By fact 1 an enabled accepted pair activates some left prime and supplies a contained support in its family. By fact 2 and (4) some retained term fires. Conversely, if (7) fires the enabled left proof and the retained right proof pair successfully by (6). The answer is exactly (5) on the **full** cube.

**A cheaper alternative for long terms.** Each $`t_q`$ in (7) can instead use

```math
t_q(X)=\bigwedge_{j:\ q\in V_j} r_j(X). \qquad (8)
```

An enabled $q$ turns on all these bits. Conversely fix an enabled $`p\in U_i`$ when (7) fires. Since $`K(p,q)=1`$, the actual right column $`K(p,\,\cdot\,)`$ contains $q$. Some prime in its decomposition contains $q$, hence its bit in (8) is on. That prime supplies an enabled $`q'`$ with $`K(p,q')=1`$. The witnesses for the other bits may differ. This argument works if the two child gates coincide or one occurs inside the other. The chosen witnesses are enabled on the same raw word and form a valid pair of proof trees.

Use the shorter test for each term. Computing a disjunction of $`c\le d`$ tests needs at most $`ac`$ gates when $`a\ge1`$, including the internal conjunctions. If $`a=0`$ use constants. Including the outer conjunctions and disjunction costs at most $`w(ad+2)`$ in total.

## The whole circuit

Here are the remaining costs, following the [mixed table induction](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#building-the-tables-once) and the [exterior identity through (3)](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#model-and-the-positive-part). Compute all bits once per physical node in topological order.

* Row bits mark prime rows whose union equals the union of enabled rows. A marked representative need not itself be enabled. Column bits have the semantics used in (6). Either table answers any actual context by one OR of at most $w$ bits. For rows use the representatives accepting the context, for columns a decomposition of its column. Leaves use their own values for nonempty primes.
* For a row OR or AND, lift each marked tagged representative or ordered pair of marked representatives to the parent. Contribute it to a fixed prime decomposition of the resulting row. Equality of row unions is preserved. For an OR restrict the context along the tag. For an AND first fix the right proof to replace enabled left proofs by marked representatives, then fix each actual left representative to do the same on the right. These are actual child contexts at both steps. This costs at most $`2w^2`$ gates at an OR, or $`w^2`$ conjunctions plus at most $`w^3`$ gates to collect contributions at an AND.
* For a column OR query the two extended contexts and combine the answers. At a column AND with a row child, for each marked row representative query the opposite child with this proof fixed, conjoin with its mark and disjoin the alternatives. The same row union argument applies. Across all parent primes these rules cost at most $`2w^2`$ and $`w^2(w-1)+2w^2`$ gates respectively.
* With two column children at an AND, compute at most $`w^2`$ products of their bits. For each passing prime, disjoin its products, with at most $`w^3`$ gates across all these primes. For the exception use (7) once. Every use of this prime receives that same bit, even through repeated exterior occurrences.

The root has only the empty context and needs at most one bit. Let $J$ be its answer. If an enabled accepted proof exists, $f$ holds on its support because $G$ vanishes there. Monotonicity gives $`J\le f`$ on every word. When $G$ is low, positivity of $G$ makes every enabled proof pass. When $G$ is high the low cofactor gives the answer. Thus $`f=A\lor J`$, costing at most another $`B+1`$ gates including the low cofactor. This proves (2), also with no miss by omitting the repair. An already positive source can simply be kept.

The same positive circuit works after tying any disjoint input pairs by wiring. With zero guard, each resulting default matrix is all ones or empty and needs at most one rectangle. This uses only the [positive-to-redesign direction](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md) and incurs no lift cost. The [general lift price](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-lift-price/result.md) concerns the broader one-miss class.

## Extensions and the first missing implication

**Any fixed budget.** For at most $k$ added labels in (1), replace $d$ by $`d_k=\sum_{j=0}^k\binom nj`$. The analogue of (4) sums all subsets of the missing labels, giving $`2^h`$ modulo two for $`0\le h\le k`$. Even with several missed primes one may choose a side separately at each and apply the argument in topological order. With $M$ such queries replace the last term in (2) by $`Mw(ad_k+2)`$. We have $`M\le Bw`$. No copying of previously repaired subcircuits is required.

**A weaker condition on minimal words.** For a single query consider the inclusion-minimal unions $`W=s(p)\cup s(q)`$ of accepted pairs. It suffices that for each such $W$ some $i$ has an active left prime and a completed family member on $W$, and that for this pair # Completing a right proof with at most two new labels

**Candidate theorem.** Use the [one-miss model](../../../../SPRINT.md#opening-independent-review). Let $B$ count all binary gates, including the guard. A source with at most one NOT computes a single increasing Boolean output $f$ exactly on all words. Fix consistent choices of prime tables of width at most $`w\ge1`$. If there is a missed prime at an AND, orient its children and write $`K(p,q)`$ for membership of the ordered pair of child proofs. Write $`s(p)`$ for the set of distinct raw labels in a proof. Assume

```math
K(p,q)=1\ \Longrightarrow\ |s(q)\setminus s(p)|\le 2. \qquad (1)
```

Count only the $n$ distinct raw variables used in the output cone. Put d=1+n+\binom{n}{2}`$ and $`a=\min(n,w)`$. Then

```math
S_0(f)\ \le\ B+1+B(w^2+w^3)+w(ad+2)
       \ =\ O\big((B+w+1)^4\big). \qquad (2)
```

The source may have unused inputs. We have $`n\le B+1`$ by counting wires in the connected cone, since a unary gate adds one edge and one vertex. The answer is nonuniform, with binary AND and OR, free inputs, constants and fan-out, and arbitrary depth. No proof needs to be enumerated by the new circuit. There is no assumption on a rejected pair, on multiplicities or on labels supplied from outside the gate.

## A fixed family on many inputs

Let $`\mathcal F`$ be **any** family of subsets of $`[n]`$. Given the set $X$ of present labels, we want to detect whether some member is contained in $X$. Require completeness only when

```math
|S\setminus X|\le 2\qquad\text{for every }S\in\mathcal F. \qquad (3)
```

There is a subfamily of at most $d$ members that works simultaneously for all such inputs. Testing containment of its members also gives soundness on every other input.

To see this, use the field of two elements. Give each $S$ the row $`v(S)`$ with coordinates $`[J\subseteq S]`$ for all sets $J$ of at most two labels, including the empty set. Select rows of the family forming a basis of its span. For fixed $X$ pair each row with $`v([n]\setminus X)`$. Writing $`h=|S\setminus X|`$ gives

```math
\langle v(S),v([n]\setminus X)\rangle
= 1+h+\binom h2 \pmod 2
= [S\subseteq X]\qquad\text{when }h\le 2. \qquad (4)
```

The three integer sums are $`1,2,4`$. If some row has nonzero evaluation, at least one selected row does, by linearity. On (3) every selected row with nonzero evaluation is a genuine witness. Conversely the selected rows themselves belong to the family. The empty family selects nothing. The empty support gives an empty conjunction, equal to one.

The only hardware is an OR of conjunctions of **present input bits** for the selected supports. Arithmetic, complements, row selection and even verification of the promise disappear from the circuit. This is an instance of the polynomial evaluation method of [Wahlström, Section 3, Lemma 3](https://arxiv.org/pdf/2306.03605#page=12). Here a degree-two test is correct on a different restricted set of words for each family. We will derive that restriction from the same positive bit that enables the family.

## Applying the family test to an actual prime

Write $`f(x)=H(x,\neg G(x))`$, with positive $H,G$, and $`D=H(x,1)`$, $`A=H(x,0)`$. Keep the proof syntax when fixing the NOT output. In $D$ an OR proof takes one tagged child, an AND proof both ordered children. Proofs end at raw variables and ones. Zero has none. A proof is enabled on $X$ if its support is contained in $X$. A complete proof is accepted if the guard is zero on its support.

At each physical gate and leaf take the matrix of subproofs versus all output proof contexts with one hole there. Other occurrences have independently filled proofs. An entry records acceptance after filling the hole. Deduplicate as sets of ones. A nonempty row or column is prime if it is no union of strictly smaller members of the same type. Every member is a union of contained primes by finite descent. The chosen type is common to all consumers. A row gate requires row children.

Fix a prime query at a column AND with two column children $L,R$ that fails the test of being a union of products of prime child columns. With any representative context of exterior support $T$ it asks for

```math
m(X)=[\exists p,q:\ s(p)\cup s(q)\subseteq X,\ K(p,q)=1],
\qquad
K(p,q)=[G(T\cup s(p)\cup s(q))=0]. \qquad (5)
```

This query does not test whether $`T\subseteq X`$. Denote the left prime columns by $`U_i`$ and the right ones by $`V_j`$. Their computed bits $`l_i(X),r_j(X)`$ report existence of an enabled proof in the corresponding column. For each $i$ take the family of right proofs

```math
Q_i=\{q:\ \forall p\in U_i,\ K(p,q)=1\},
\qquad
\mathcal F_i=\{s(q):q\in Q_i\}. \qquad (6)
```

Two facts supply exactly the quantifiers needed for (3).

1. Every accepted pair occurs in some $`U_i\times Q_i`$. Indeed $`K(\,\cdot\,,q)`$ is an actual left column obtained by fixing the exterior and $q$. A prime in its decomposition contains $p$ and lies entirely in this column.
2. If $`l_i(X)=1`$, fix any one enabled $`p\in U_i`$. Every $`q\in Q_i`$ pairs with **this same** $p$. Thus $`|s(q)\setminus X|\le |s(q)\setminus s(p)|\le2`$ simultaneously for the entire family. When $`l_i(X)=0`$ the answer of this family's test is immaterial.

Select at most $d$ supports in each family as in (4), and one actual proof in $`Q_i`$ per selected support. Let $`C_i`$ be this list of proofs. The replacement bit is

```math
\bigvee_i \left(l_i(X)\land\bigvee_{q\in C_i} t_q(X)\right),
\qquad t_q(X)=\bigwedge_{u\in s(q)} x_u . \qquad (7)
```

By fact 1 an enabled accepted pair activates some left prime and supplies a contained support in its family. By fact 2 and (4) some retained term fires. Conversely, if (7) fires the enabled left proof and the retained right proof pair successfully by (6). The answer is exactly (5) on the **full** cube.

**A cheaper alternative for long terms.** Each $`t_q`$ in (7) can instead use

```math
t_q(X)=\bigwedge_{j:\ q\in V_j} r_j(X). \qquad (8)
```

An enabled $q$ turns on all these bits. Conversely fix an enabled $`p\in U_i`$ when (7) fires. Since $`K(p,q)=1`$, the actual right column $`K(p,\,\cdot\,)`$ contains $q$. Some prime in its decomposition contains $q$, hence its bit in (8) is on. That prime supplies an enabled $`q'`$ with $`K(p,q')=1`$. The witnesses for the other bits may differ. This argument works if the two child gates coincide or one occurs inside the other. The chosen witnesses are enabled on the same raw word and form a valid pair of proof trees.

Use the shorter test for each term. Computing a disjunction of $`c\le d`$ tests needs at most $`ac`$ gates when $`a\ge1`$, including the internal conjunctions. If $`a=0`$ use constants. Including the outer conjunctions and disjunction costs at most $`w(ad+2)`$ in total.

## The whole circuit

Here are the remaining costs, following the [mixed table induction](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#building-the-tables-once) and the [exterior identity through (3)](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#model-and-the-positive-part). Compute all bits once per physical node in topological order.

* Row bits mark prime rows whose union equals the union of enabled rows. A marked representative need not itself be enabled. Column bits have the semantics used in (6). Either table answers any actual context by one OR of at most $w$ bits. For rows use the representatives accepting the context, for columns a decomposition of its column. Leaves use their own values for nonempty primes.
* For a row OR or AND, lift each marked tagged representative or ordered pair of marked representatives to the parent. Contribute it to a fixed prime decomposition of the resulting row. Equality of row unions is preserved. For an OR restrict the context along the tag. For an AND first fix the right proof to replace enabled left proofs by marked representatives, then fix each actual left representative to do the same on the right. These are actual child contexts at both steps. This costs at most $`2w^2`$ gates at an OR, or $`w^2`$ conjunctions plus at most $`w^3`$ gates to collect contributions at an AND.
* For a column OR query the two extended contexts and combine the answers. At a column AND with a row child, for each marked row representative query the opposite child with this proof fixed, conjoin with its mark and disjoin the alternatives. The same row union argument applies. Across all parent primes these rules cost at most $`2w^2`$ and $`w^2(w-1)+2w^2`$ gates respectively.
* With two column children at an AND, compute at most $`w^2`$ products of their bits. For each passing prime, disjoin its products, with at most $`w^3`$ gates across all these primes. For the exception use (7) once. Every use of this prime receives that same bit, even through repeated exterior occurrences.

The root has only the empty context and needs at most one bit. Let $J$ be its answer. If an enabled accepted proof exists, $f$ holds on its support because $G$ vanishes there. Monotonicity gives $`J\le f`$ on every word. When $G$ is low, positivity of $G$ makes every enabled proof pass. When $G$ is high the low cofactor gives the answer. Thus $`f=A\lor J`$, costing at most another $`B+1`$ gates including the low cofactor. This proves (2), also with no miss by omitting the repair. An already positive source can simply be kept.

The same positive circuit works after tying any disjoint input pairs by wiring. With zero guard, each resulting default matrix is all ones or empty and needs at most one rectangle. This uses only the [positive-to-redesign direction](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md) and incurs no lift cost. The [general lift price](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-lift-price/result.md) concerns the broader one-miss class.

## Extensions and the first missing implication

**Any fixed budget.** For at most $k$ added labels in (1), replace $d$ by $`d_k=\sum_{j=0}^k\binom nj`$. The analogue of (4) sums all subsets of the missing labels, giving $`2^h`$ modulo two for $`0\le h\le k`$. Even with several missed primes one may choose a side separately at each and apply the argument in topological order. With $M$ such queries replace the last term in (2) by $`Mw(ad_k+2)`$. We have $`M\le Bw`$. No copying of previously repaired subcircuits is required.

**A weaker condition on minimal words.** For a single query consider the inclusion-minimal unions $`W=s(p)\cup s(q)`$ of accepted pairs. It suffices that for each such $W$ some $i$ has an active left prime and a completed family member on $W$, and that for (i,W)`$ the set

```math
D_{i,W}=\{|S\setminus W|: S\in\mathcal F_i,\ S\not\subseteq W\}
```

has at most $k$ distinct values. These can be arbitrarily large. Use a rational basis of the incidence rows of degree at most $k$ for each family. On Boolean incidence vectors $z$ of supports, the following polynomial is exactly the completion test for that family on $W$.

```math
\prod_{h\in D_{i,W}}\left(1-\frac{1}{h}\sum_{u\notin W}z_u\right).
```

Replace positive powers of a variable by its first power. This is linear on the feature rows of degree at most $k$, so the **same** basis works for all such $W$. The query is correct on minimal true words and sound everywhere by (6)–(8). Positivity gives completeness on all supersets. In particular, adjoining arbitrarily many fresh required right labels common to the family can enlarge the difference in (1) without increasing these deficits on its witnessed words.

For unrestricted misses the width does not give a fixed bound in this proof on the number of relevant deficit values. Large $k$ can make $`d_k`$ superpolynomial. A large family or even failure of this particular subfamily method gives no lower bound on positive redesign.

## Verification boundary

[Basis.lean](Basis.lean) treats each distinct label as a pair of Boolean functions, membership of the label in the row's support and absence of the label on the query word. The count in Lean sums simultaneous hits. The list has one entry per raw label. The elimination theorem `compress` selects actual rows preserving nonzero evaluations for every query by pivoting on a row and cancelling its coefficient from the remaining coordinates. The lemmas `small` and `representatives` give (4) and the list bound $`2|C_i|\le n(n+1)+2`$. The theorem `repair` proves (7) with any tests lying between direct enabledness and (8). It assumes the two slice decompositions, the interpretation of zero count as enabledness, and the two-miss bound during left activation. The derivations of those assumptions, mixed table costs, extensions and full output identity are hand arguments.

Lean 4.19.0 with `--trust=0 -DwarningAsError=true` reports `propext` and `Quot.sound` for `small`, and additionally `Classical.choice` for `compress`, `representatives` and `repair`. [basis.py](basis.py) checks every family on four labels, all words, tight layer examples and adverse inputs outside (3). Independent review remains open.
