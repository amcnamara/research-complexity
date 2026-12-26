# A shared last NOT and two ways of storing proof contexts

Consider one total Boolean function $f$ given by a deterministic, single-output DAG. There are $B$ binary AND/OR gates, $`h\ge1`$ paid unary NOTs, free raw bits $x$, constants zero and one, and unrestricted wires, depth and reuse. Write $`B_j(f)`$ for the minimum binary count with at most $j$ NOTs under **arbitrary redesign**, infinite if infeasible. All computations are exact. Size is nonuniform.

Order the NOTs topologically. Retain the first $`h-1`$, whose outputs are $`u_i`$. The hypothesis on the answer is

```math
x\le y,\quad u(x)=u(y)\quad\Longrightarrow\quad f(x)\le f(y). \qquad (1)
```

For an increasing answer this holds for every order. It also allows answers that decrease between different histories.

**Theorem.** Form a positive proof system from this circuit as below. If its tables admit the row and column choices below with width $`w\ge1`$, then

```math
B_{h-1}(f)\ \le\ B+1+(B+2h-2)(w^2+w^3). \qquad (2)
```

In fact the $`+1`$ can be omitted with the default proof system. There is no charge per unfolded occurrence, number of histories or consumer. The table sizes and tests are finite functions of the source. Enumerating them can be very expensive. No polynomial bound on synthesis time is asserted.

**Attribution.** The row construction specializes [Carme, Gilleron, Lemay, Terlutte and Tommasi, Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) to a finite typed language, with physical gate and child position included in the alphabet. Their Theorems 3 and 4 distinguish top-down residual automata and the class in which their canonical construction applies. Here the proof language enforces one circuit history, and (9) permits opposite choices at a product. The resulting cost counts binary gates on the shared DAG.

## Common signal and the initial prediction

Treat the retained $`u_i`$ as formal inputs alongside $x$. Write $`g_i(x,u_{\lt i})`$ for the positive circuit feeding NOT $i$, $`G=g_h`$, and $`H(x,u,z)`$ for the positive output when **every** consumer of the last NOT reads the same $z$. Let $`A=H(x,u,0)`$ and $`D=H(x,u,1)`$. On the realized inputs $`A\le f\le D`$, with $`f=A`$ at $`G=1`$ and $`f=D`$ at $`G=0`$.

The pivotal inputs have $`A=0,D=1`$. Call the pivotal zeros of $G$ the set $P$ and its pivotal ones $N$. For any $k$ wires $L$ available before the last NOT, a positive replacement using those wires exists exactly when

```math
\forall x\in P,\ y\in N,\qquad L(x)\nleq L(y). \qquad (3)
```

Necessity follows by order. Sufficiency follows by taking the upward closure of $`L(P)`$ in the $k$-cube. This costs at most $`\max(0,2^k-2)`$ binary gates. A monotone bit on one input is free, and two ordered cofactors combine as their lower value OR the tested bit AND their upper value, using two gates. Constants cover $`k=0`$. Thus one copy of the original circuit with that substitution costs at most $`B+\max(0,2^k-2)`$ and $`h-1`$ NOTs. The replacement drives every old use.

For $`L=(x,u)`$ condition (3) is equivalent to (1). Comparable realizations of $L$ have identical histories. At a first difference the earlier NOT whose input increased would have output decreasing. A fall within one history forces $G$ to rise, with both endpoints pivotal by order of $`A,D`$. Conversely any forbidden pair in (3) gives such a fall. This equivalence concerns retention of the prefix. An unrestricted replacement may change it.

The next construction avoids having to identify a small list of wires. It shares work on internal positive proofs.

## Certifying the history

Use a positive DAG $Q$ on the formal inputs $`(x,u)`$ with output

```math
D\ \land\ \bigwedge_{i\lt h}(g_i\lor u_i). \qquad (4)
```

Start with $D$, adjoining each factor with one OR and one AND. Use the original positive pieces for every $`g_i`$. Each retained NOT output is a formal leaf even when a proof also requires its input. The binary DAG for (4) has at most $`B+2h-2`$ gates. Its factors after $D$ always hold on realized inputs, but they change which proofs reach the output.

A proof takes one tagged child of an OR, both ordered children of an AND, and ends at input labels or constant one. A zero has no proof. Unfold only for this definition. A proof is enabled if all its leaves are true. Its support $`(s,t)`$ is the pair of sets of raw and formal labels used, identified with bit vectors. Every enabled complete proof satisfies

```math
s\le x,\qquad t=u(x),\qquad u(s)=t. \qquad (5)
```

Indeed each $`u_i=1`$ forces its own leaf in (4) and no false leaf can occur. Induct over $i$ to recover the same history at $s$. If $`u_i=1`$, decreasing the raw word with the same preceding history preserves $`g_i=0`$. If $`u_i=0`$, the proof contains a proof of $`g_i=1`$ supported on $s$ and the preceding true formal leaves. This forces $`g_i=1`$ there too. Acyclicity justifies the induction, regardless of how many proof occurrences the same gate supplies.

Take the following set $K$ of complete proofs, defined before choosing the input on which the new circuit runs.

```math
p\in K\quad\Longleftrightarrow\quad G(s(p),t(p))=0. \qquad (6)
```

Let $`J(x,u)`$ assert existence of an enabled proof in $K$. At $`G(x,u)=0`$ every enabled complete proof passes (6) by monotonicity of $G$. Thus $`J=D`$ there. Conversely an enabled passing proof has $`D(s,t)=1`$, hence $`f(s)=1`$ by (5) and (6). Condition (1) gives $`f(x)=1`$. It follows on **all** realized inputs that

```math
J\le f,\qquad f=A\lor J=H(x,u,J). \qquad (7)
```

This proves both the redesign identity and a single shared substitution. For the latter, $J$ uses only the raw bits, earlier NOT outputs and its own new gates. No wire from the continuation needs to be fed back into it. Keep the old binary gates and earlier NOTs and supply this one signal. Alternatively compute $A$ and OR it with $J$ for one extra gate.

**Freedom in the proof system.** It is enough to have a positive producer in place of $D$ agreeing with $D$ wherever $`G=0`$ on realizations. For example, a node known to be the guard can be frozen low there. One can also take any single language $K$ of complete proofs for which $`J\le f`$ on all realizations and $`J=1`$ on $P$. These two requirements suffice for substitution and (7) since the only positives missing from $A$ are in $P$. In particular unreachable proofs can be completed arbitrarily. The source-only test (4)–(6) needs no such choice. If the chosen positive proof DAG has $b$ binary gates, use $b$ in place of $`B+2h-2`$ in (2). A language with only soundness gives a lower approximation $`A\lor J\le f`$ using the same budget.

## Two kinds of table

For **one** $K$, form a zero-one matrix at each physical gate or leaf $v$ of $Q$.

* Rows are proofs at $v$. Columns are all complete proof contexts with a single hole of type $v$, taking the union over all occurrences. Other occurrences, including other uses of $v$, are filled independently.
* The bit $`M_v(p,c)`$ is membership of $`c[p]`$ in $K$. These are syntactically valid substitutions even if the result will never be enabled. Regard each row or column as a set of its one positions.

An actual nonempty row is prime if it is not the union of strictly smaller rows. Identify duplicates. Every row is a union of prime rows by finite descent. Any generating list drawn from the rows must include the primes. Define prime columns dually. Let $`r_v,c_v`$ count them. Choose one actual representative for each. Empty unions and disjunctions are allowed. These counts can be computed by enumerating finite proofs and contexts without inspecting a proposed target circuit. In the default test, identical supports give identical rows, and equal unions of the filled leaf labels give identical columns.

For each physical gate select one of the following two representations with one choice shared by all consumers.

* **Rows.** Use $`r_v`$ bits. The union of the active prime rows must equal the union of all enabled rows. No particular decomposition of that union is required.
* **Columns.** Use $`c_v`$ bits. For each prime column indicate whether it contains an enabled proof.

Either table answers the question for **any actual context** by one OR of at most the table width many bits. For rows take the active representatives accepting the context. For columns decompose its column as a union of prime columns. At a leaf both kinds cost zero, since only the unique leaf proof, if any, can be enabled. The root asks the question for the empty context, with at most one bit in either representation.

Use width $w$ bounding each chosen size and at least one. A row gate takes row children. A column OR takes either kind. A column AND can always take one row child and either kind on the other side. Two column children at an AND are also permitted under the following **local test**. For every prime parent context $d$, the set

```math
\{(p,q):d[p\land q]\in K\} \qquad (8)
```

must be a union of Cartesian products of prime child columns. Equivalently take all such products contained in the set and check coverage. Only this last option needs the test. The all-row choice always works at width $`\max(1,\max_v r_v)`$.

## Building the tables once

For a row OR, lift each active representative through its tagged edge. Decompose the resulting parent row into primes and OR the contributions to each bit. A parent context extended by that tag is a child context, so restricting the union of rows is exact. This takes at most $`2w^2`$ gates.

For a row AND, conjoin each pair of active table bits. For each pair of representatives make the same fixed decomposition of its composite parent row and OR the contributions. To see why substitution works, fix a parent context $d$ and a genuine proof $q$ on the right. For the left child, $`d[\square\land q]`$ is an actual context. Replace the union over enabled left proofs by the union over active left representatives. **Each representative is itself a proof**, so the same reasoning now applies on the right with that representative fixed. This proves the parent invariant in every context with at most $`w^2+w^3`$ gates. Representatives themselves need not be enabled. Two reads of the same child can use different proofs because the two original enabled proofs hold on the very same word.

For a column OR, ask both children about the extended contexts and OR the replies, for at most $`2w^2`$ gates in total. For a column AND with a row child on the left, answer each required context $d$ by

```math
\bigvee_i \left(a_i\land
   \mathrm{reply}_{\mathrm{right}}(d[p_i\land\square])\right), \qquad (9)
```

where $`a_i`$ marks active left representative $`p_i`$. This is the first substitution above followed by a context query. It requires at most $`w^2`$ queries of at most $`w-1`$ gates each, $`w^2`$ conjunctions and at most $`w^2`$ gates to collect them. The other order is symmetric. For two column children, precompute their at most $`w^2`$ pairwise conjunctions. Each required parent answer ORs the products from (8), at most $`w^3`$ further gates. Independently enabled child proofs can always be paired.

These rules prove (2) by topological induction. Nothing in the construction enumerates proof occurrences **in the output DAG**. Hardwired decompositions only specify which of the charged gates to connect. Enlarging $K$ can increase or decrease the widths. Substituting a new source, changing the proof syntax or retaining a different history can change them as well. No lower bound on $`B_{h-1}`$ follows from a bad table on one source.

## Controls

**The history factors matter.** Let $`u_1=\neg a`$, $`u_2=\neg u_1`$, $`G=u_1`$, and $`H=u_2\land z`$. The total answer is the increasing bit $a$. Omitting the factors in (4) leaves the proof $`u_2`$ without a raw leaf. Here the raw word zero would give $`u_2=0`$, so (5) fails. For an actual false acceptance take $`u_1=\neg a`$, $`G=u_1\land b`$, $`D=b`$ and $`H=b\land z`$. Now $`f=a\land b`$. On $`(a,b)=(0,1)`$ the proof $b$ alone passes (6) with $`t=0`$ and the substitution returns one. The factors repair both problems. In the second case an unrestricted redesign uses just one binary gate and no NOTs.

**Two column lists need a join test.** On three input labels take $`L=x_1\lor x_2\lor x_3`$, $`Q=L\land L`$ with the very same wire twice, and $K$ selecting unequal leaf choices. The two lists of prime columns at $L$ are the same three two-element sets. Every product of two such sets contains a diagonal entry. No product is usable in (8), which has six ones. Thus the OR of allowed pair products misses all six. Storing the three rows once for both uses works. The bit on enabled proofs is just the two-of-three threshold, costing four binary gates via $`x_1x_2\lor((x_1\lor x_2)x_3)`$.

There is even an instance of this failure for the default language. Give the other side separate labels $`y_1,y_2,y_3`$ and take $`Q=(\bigvee_i x_i)\land(\bigvee_j y_j)`$, $`G=\bigvee_i x_i y_i`$, $`C=\bigvee_{i\ne j}x_i y_j`$, $`H=Q\land(z\lor C)`$. Fold constants in $`D=Q`$. The answer is the increasing bit $C$. A proof chooses one index per side, and (6) accepts exactly the six unequal pairs. Again the proposed products cover none of them. A positive circuit for $C$ costs at most eleven binary gates. Neither failure excludes different local operations or unrestricted redesign.

**Dropping (1).** With $`G=x_1`$ and $`H=z`$ the answer decreases and no positive circuit exists. Failure with a longer prefix can be less conclusive. With $`u_1=\neg x_1`$ unused and $`G=x_2,\ H=z`$, the answer violates (1), yet a fresh single NOT suffices.
