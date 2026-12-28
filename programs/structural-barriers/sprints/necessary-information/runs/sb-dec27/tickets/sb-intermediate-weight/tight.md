# The double logarithm is sharp for arbitrary classes passing (8)

This is a limit on the precise **selection criterion** behind [the upper bound](joint.md). Use an optimal fractional cover and a global law maximizing its weighted logarithm. The first classes can all pass [condition (8)](gain.md#full-gain), be intersections of complements of supports, and fit in $`o(p)`$ bits. Nevertheless a single reader can require

```math
\Theta\left(w^{1/4}\ln\ln w\right)
```

bits on this partition, even with arbitrary joint encoding of every bit. A reader that also knows the class for free needs only $`O(w^{1/4})`$. Changing the first map gives one bit on this instance. Thus this result does not resolve the optimized question.

The construction replaces the matching on two endpoints in [the pair test](pairs.md) by many distinct patterns on a short list of other suppliers. The incidences of an endpoint are covered by spreading weight over that list. Extra questions ensure optimality of the displayed representation and isolate the classes.

## Parameters and main questions

Take $g$ growing, $`l=2\lfloor(\ln\ln g)/2\rfloor`$, and assume $l$ sufficiently large. There is a family $`\mathcal C`$ of $`m=2^{\Theta(l)}`$ balanced binary strings of length $l$ such that for any distinct $s,t$ each directed difference has at least $`l/8`$ positions. Indeed on $`a=l/2`$ bits greedily take words with mutual distance at least $`a/4`$. A deleted ball has size at most $`3^{a/4}(1+1/3)^a\lt 2^{0.82a}`$ by weighting the binomial sum. Append the complement of each chosen word. Here $`m=g^{o(1)}`$.

The private suppliers are $`x_{\sigma,i,b}`$ with $`\sigma\in\mathcal C^g`$, $`i\in[g]`$ and $`b\in\{0,1\}`$. There are also $gl$ suppliers $`v_{i,j}`$ indexed by group and position. Main questions are $`z=(i,s,t,b)`$ with distinct $`s,t\in\mathcal C`$. Among private suppliers the intended support is exactly

```math
x_{\sigma,i,b}\text{ with }\sigma_i=s,\qquad
x_{\sigma,i,1-b}\text{ with }\sigma_i=t .
```

Among the $v$ suppliers it consists of $`v_{i,j}`$ with $`s_j=b`$ and $`t_j=1-b`$. Call this the witness set of $z$. It has at least $`l/8`$ members.

For each choice $`(i,s,b)`$ call the private suppliers with that group and bit and $`\sigma_i=s`$ an endpoint. Call a main question incident to the endpoint if its intended support includes it. For each endpoint and each position $j$ with $`s_j=b`$ form a rectangle on the endpoint and $`v_{i,j}`$, with right side all main questions incident to this endpoint and witnessed by $`v_{i,j}`$. Give it weight $`8/l`$. It contributes to private incidences, giving coverage at least one on each. Total weight per endpoint is four.

## Completing the incidence matrix and proving optimality

Put $`N=gl\lceil g^3/l\rceil`$. Make $N$ new supplier–question pairs $`(a_e,z_e)`$ called slots. Assign exactly $`N/(gl)`$ slots to each $v$, writing $`v(e)`$ for the assigned supplier. Add three further kinds of pairs $`(a_L,z_L)`$, $`(a_C,z_C)`$ and $`(a_v,z_v)`$ for every $v$. The subscripts here are distinct tags. Add test questions $`q_{i,s}`$ for $`i\in[g],s\in\mathcal C`$.

Define the entire incidence relation by the union of the following rectangles. Only positive weights are used.

* Give each endpoint rectangle its own slot assigned to its witness $v$. Enlarge the left side by $`a_e`$ and the right by $`z_e`$, keeping weight $`8/l`$. Use the remaining weight $`1-8/l`$ on $`\{a_e,v(e)\}\times\{z_e\}`$.
* For each $`q_{i,s}`$ use one other slot of weight one. Use $`a_e,v(e)`$ and **all** private suppliers with $`\sigma_i\ne s`$ on the left, and $`z_e,q_{i,s}`$ on the right. There are enough slots, since each $v$ is needed by just $m$ endpoint rectangles and $`gm=o(N)`$.
* At all other slots use $`\{a_e,v(e)\}\times\{z_e\}`$ of weight one.
* Use a unit rectangle with left side $`a_L`$, all private suppliers and all $v$, and right side $`z_L`$ and all $`z_e`$.
* Use a unit rectangle with **all nonprivate suppliers** on the left and $`z_C`$ and all $`q_{i,s}`$ on the right.
* For each $v$ use a unit rectangle with left side $`a_v,v`$ and all $`a_e`$ assigned to $v$, and right side $`z_v`$ and all main questions witnessed by $v$.

This gives coverage at least one throughout the union. In the split slots, the $`a_e,z_e`$ incidence has total weight one, the other incidences on $`z_e`$ have the unit rectangle for $`z_L`$, and all nonprivate main incidences have a unit witness rectangle. The private main incidences are exactly the intended ones. Test questions have the stated complement predicate on private suppliers and admit all other suppliers.

The $`N+gl+2`$ designated pairs for the slots and the three further kinds of pairs are pairwise incompatible in one complete rectangle. Distinct slots miss one another's questions. Supplier $`a_L`$ sees all slot questions but no slot supplier sees $`z_L`$. Supplier $`a_C`$ sees no other designated question, and each $`a_v`$ sees only its own and $`z_C`$ among designated questions. This verifies every cross condition. Thus the optimum and the parameters of the earlier upper proof satisfy

```math
w=N+gl+2\sim g^4,\qquad p=\lfloor w^{3/4}\rfloor,\qquad
k=32w/p\sim32g,\qquad J=1+\ln\ln w\sim l.
```

Take $`\mu`$ uniform on the $gl$ witnesses $v$. This maximizes the weighted logarithm. Every slot term and every witness rectangle has left probability $`1/(gl)`$ and the other two rectangles have probability one. For each witness the reciprocal sum of [the derivative test](entropy.md#parameters-and-notation) is $`(N/(gl)+1)gl+2=w`$. A private supplier has reciprocal sum at most $`(4+gm)gl+1=o(w)`$. All other suppliers have reciprocal sum at most $`2gl+2`$. Thus all directional derivatives are nonpositive and concavity suffices. The particular optimal cover and maximizer are part of the example. No assertion is made about every optimizer here.

## The first classes

For each $`\sigma`$ take the class $`F_\sigma`$ of all its $`2g`$ private suppliers with the uniform conditional law. It is the intersection of the complements of the supports of $`q_{i,\sigma_i}`$ over $i$. For each remaining supplier $x$ take the class of all suppliers whose admitted questions form a subset of those of $x$, with point mass at $x$. This is an intersection of complements as well. Use the private classes first, then these other classes in order of increasing size of the admitted question set of their defining supplier. The first containing rule selects the intended private classes. Equal admitted sets among other suppliers need only a single representative.

There are at most $`m^g+N+2gl+2`$ classes, requiring $`O(gl+\log N)=o(p)`$ bits. Even their uniform distribution covers each supplier with probability at least $`e^{-p/16}`$ eventually. The nonprivate classes trivially pass (8) because a question incident to their class is admitted by the point of full mass.

For $`F_\sigma`$ consider any test set $G$ of class incidence probability $`0\le a\le1/2`$. Every nonmain question admits the entire class or none, so no such question contributes to its live indices. The only live terms for $G$ are endpoint terms for some of the $`2ga`$ private suppliers it meets. Each has $`r_i=k/(2g)`$ and $`b_i=k/(gl)`$ in the notation of (8), using $i$ now as the rectangle index. Their total weight is at most $`8ga`$ and the sum of weight times $`r_i`$ is at most $`4ka`$.

If $a=0$ the test is immediate. Otherwise use [the scale sum bound](menus.md#every-test-in-8) $`d_a(r)\le9(r/h)\ln(1/a)`$ where $`h\ge4\log_2\ln w`$ is the number of scales. The left side of (8) is at most

```math
8ga+36\frac{gl}{h}a\ln(1/a)\le k H(a)
```

for all sufficiently large $g$. Indeed $`H(a)\ge a\ln(1/a)`$ and $`\limsup (8g/\ln2+36gl/h)/k\le (8/\ln2+9\ln2)/32\lt1`$. This covers all tests, including unions crossing groups.

## One-bit labels and the conflict count

Use $`D_2(b,z)=b`$. An observer value $`\rho\in\mathcal C^g`$ permits main questions $`(i,s,t,b)`$ precisely when $`\rho_i\in\{s,t\}`$. Its answer is $b$ for $s$ and $`1-b`$ for $t$. For $`x_{\sigma,i,b}`$ use the separate label $b$ if $`\sigma_i=\rho_i`$ and $`1-b`$ otherwise. For $`v_{i,j}`$ use the bit at position $j$ of $`\rho_i`$. Give the same label to its assigned slot suppliers and its $`a_v`$. The other two special suppliers have no main questions. All suppliers of a permitted main question now have its required label. For one additional observer value permit every question with answer and labels zero. This includes all auxiliary incidences in the legal task.

For each $`\sigma`$ choose the report on the first class $`F_\sigma`$ and observer $`\rho=\sigma`$. For distinct choices $`\sigma,\tau`$ choose $i$ with $`\sigma_i\ne\tau_i`$. The question $`(i,\sigma_i,\tau_i,0)`$ is legal somewhere in both classes for their respective observers and has opposite answers. Hence the reports must all differ. It follows that

```math
|B|\ge g\log_2 m=\Omega(kl).
```

Sending the observer value itself including its extra option costs $`O(gl)`$, giving equality in order. This argument applies to an unrestricted common reader. If the first message is given to the reader for free, send on a private class the $g$ equality bits $`[\rho_i=\sigma_i]`$ and a flag for the extra observer. The question and the class determine the endpoint being tested. On other classes it suffices to give the representative's label. The $g$ equality bits are also necessary on a private class by choosing a single alternative to each $`\sigma_i`$ and testing the corresponding pair in each group.

Finally $`\log_2|X|=O(gl+\log N)=o(p)`$. A redesigned first map can identify the supplier and send the separate label on the second link. One bit is necessary since some fixed question has both answers. Thus the obstruction is sharp for using the numerical condition (8) as a sufficient test for **arbitrary** acceptable classes. It leaves open what a better selection of the classes can achieve.

## A variant where the first budget really binds

One can retain the separation without fitting the entire supplier alphabet on the first link. Append a disjoint [ordinary indexing component](examples.md#equal-size-measures) with $g$ groups, $`g^3`$ rows, the dummy option in each row and the all-dummy word omitted. Use disjoint supplier and question alphabets and matching component tags in the observer promise. Give the indexing component the hard output. The weight becomes $`w'=w+g^4\sim 2g^4`$, since no rectangle crosses components. Use the old cover and a unit rectangle per indexing question. The new budget is $`p'=\lfloor (w')^{3/4}\rfloor`$ and $`k'=32w'/p'\sim32\cdot2^{1/4}g`$. Now $`\log |X|/p'\to\infty`$.

Mix the former global law and the uniform distribution on ordinary words with component probabilities $`w/w'`$ and $`g^4/w'`$. Their derivative bounds scale to $`w'`$ in both components. In the indexing component this holds because each unit rectangle has conditional probability $`1/g`$ and no supplier belongs to more than $`g^3`$ such rectangles.

Keep the classes on the first component and add one class for the entire second component with the uniform law on ordinary words. Each class can exclude the other component by intersecting complements of all its supports, since there are no empty supplier rows. For a private class the previous estimate for the left side of (8) now reads
```math
8ga+36\frac{w'}{w}\frac{gl}{h'}a\ln(1/a),
```
where $`h'\ge4\log_2\ln w'`$. This still fits $`k'H(a)`$, since $`(8/\ln2+18\ln2)/(32\cdot2^{1/4})\lt1`$. For a set of indexing questions of class mass $`a\le1/2`$ there are at most $`2ga`$ distinct questions, by multiplying the miss probabilities across rows and using $`-\ln(1-a)\le2a`$. For each term $`r_i/b_i=w'/g^4`$ and $`d_a(r_i)\le r_i`$. Hence the charge is at most $`2ga(1+w'/g^4)\le k'H(a)`$ eventually. The zero case is immediate.

The fixed partition still needs $`\Theta(gl)`$ report bits by the original conflicts, with the full $g$-bit table sufficient on the added component. Under **any** first map some class projects to at least $`g2^{-p'/g^3}=\Omega(g)`$ groups on an indexing row, by counting the $`g^{g^3}`$ ordinary words. Arbitrary table entries force that many report bits. Identifying the first component's supplier when applicable and sending the full requested indexing table otherwise attains $`O(g)`$, including the tag. Thus even with a matching-order optimized lower bound, the numerical class condition alone permits the full double logarithm.

[The finite replay](tight.py) checks a three-group instance of the first construction with four balanced strings of length sixteen and 32 slots per witness. This finite choice gives enough slots for the derivative comparison. It checks every positive pair's coverage, all incompatible designated pairs, the reciprocal sums, test complements, main labels, conflicts and numerical inequalities for the possible class masses. It does not test the asymptotic estimates by extrapolation.
