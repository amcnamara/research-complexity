# The row hypothesis and the one-label boundary

**Supervisor corollary.** Restrict Alice to any nonempty $`A\subseteq[m]^n`$ and keep all Bob tables. Use input clauses with distinct variables, drop tautologies, and require one fixed signed clause at every ordinary difference. Every difference must be sound and at least one must occur on every pair. This does not require reporting all violations. No further communication or private data enter the decoder.

Let $`J=\{i:|\pi_i A|=1\}`$. The **minimum number of ports** is the smallest size of a subfamily of clauses on $J$ alone having no common satisfying word, with value infinity if there is none. A clause on $J$ uses only variables in $J$. The empty clause gives one port, so suppose all clauses are nonempty.

**Proof.** First consider a nonconstant row bit in any such encoding. Take rows on opposite sides of its split and a literal from each signed answer clause. If the two literals can simultaneously be satisfied at the respective selected cells, either value of Bob's bit fails on one row. The only obstruction is the same cell with opposite satisfying bits. This holds for every literal pair and every crossing row pair. Hence both clauses are units, opposite on a single variable of $J$. This is the cell test of the [full-row proof](https://github.com/amcnamara/research-complexity/blob/22a40659811b7eaadec8a588c0218fcfc1d8bfb7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/terminals.md#ordinary-answers).

Fix one reference row. Retain at most one clause per port, the sign for this row, discarding clauses outside $J$. For each word on $J$ give Bob those bits on the unique addresses there, and both bit values somewhere on each other projected support. Some port differs on the reference row. For a nonconstant row bit we have already retained the corresponding unit. For a constant row bit the same clause fails on every row against this table. It cannot use a variable outside $J$, since a row attaining a satisfying cell for that literal alone would satisfy the clause. Thus a retained clause fails on each word on $J$. In particular even two opposite units require two ports.

Conversely, give each clause of the subfamily a constant row bit one, with column bit equal to the clause's truth value on the unique selected addresses. These directed ports separate and every difference is sound.

[rows.py](rows.py) tests the nonconstant case. It gives each row one of three statuses (absent or one of the two signs), keeps both signs present and enumerates ordered nonempty clause pairs. The two sets of tables falsifying their respective clauses throughout the corresponding row sides must cover every table. The test also checks that they are disjoint in every feasible case.

| Variables | Addresses | Split and label pairs | Legal |
|---|---:|---:|---:|
| 2 | 2 | 3,200 | 16 |
| 2 | 3 | 1,194,240 | 144 |
| 3 | 2 | 4,089,800 | 600 |

The first count reproduces the supervisor's check. In general put $`f(r)=3^r-2^{r+1}+1`$. The total count is $`f(m^n)(3^n-1)^2`$. Choosing the common cell, polarity and a split within its fixed-address family gives $`2nm f(m^{n-1})`$ legal choices.

## With longer lists, projections alone need not suffice

Take one clause for each of the $`2^n`$ words, false exactly there. Each word thus has its own unique answer. On the $m$ diagonal rows $`(j,\ldots,j)`$ any ordered sequence of $m$ words can occur in a single column. Let $`2\le m\lt 2^n`$. The minimum list length is **$m$**, and exactly $`\binom{2^n}{m}`$ ports are needed at that length.

Indeed any two diagonal rows differ everywhere. Below the global threshold each row bit must be constant by the joint realization argument in [the port test](lists.md). On a table with $m$ distinct words one differing port must list all $m$ labels. Every such subset can occur and a constant row bit uses only one sign. Conversely take one constant row bit per subset and let Bob disagree just when the list contains all labels of that column.

At the same individual projections the full product has price $`2^n`$ for $`m\ge3`$. For $m=2$ and $`n\ge2`$ its price is $`3\cdot2^{n-2}`$ because forcing two bits of the missed words leaves at most $`2^{n-2}`$ choices and all four patterns attain the limit. This gives conflicting parallel edges immediately. The discrepancy comes from changing the row family, without changing the relation, the individual address sets or Bob's information.
