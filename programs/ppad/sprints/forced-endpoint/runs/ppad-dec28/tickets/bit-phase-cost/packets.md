# Data packets and scattered neighbours

**WIDTH · sharing · candidate.** In the [matching model](matching.md) there is a second substantial family admitting the target phases simultaneously with linear path length. It depends on where occupied sites point, with no assumption on their number or the number of runs. There is a sharp obstruction to extending the argument by allowing arbitrary small packets from a polynomial library.

## The upper bound

Work with $`D_k`$ and $`\pi=\beta\circ\alpha^{-1}`$. Put $`q=\lfloor\log_2 k\rfloor`$. Fix any partition of the source indices into $`O(k/q)`$ groups of size at most $q$. Fix also any polynomial collection $`\mathcal T`$ of target sets of size at most $q$ covering all target indices. The contents and ordering of the sets are available in the nonuniform design. For a source group $U$ let $`c_U`$ be the **least** number of sets from $`\mathcal T`$ covering $`\pi(U\cap X)`$, using the data word also as a subset. Write $`c=\sum_U c_U`$. This count is instance dependent.

The following acyclic program has polynomial total size. Every positive input has a witness with $`O(k/q+c)`$ phases and $`O(k\log k)`$ length.

1. Read the bits in $U$. Keep the subset of occupied sources still to check in a mask. If none remain, continue to the next source group.
2. Guess a target set $`T\in\mathcal T`$. Read all its data bits. Choose a **nonempty** subset of pending sources to check against this packet.
3. On wiring, for each such source $i$ guess a row $j$ and a member $`v\in T`$ whose remembered bit is clear. Test the full names $`\alpha(j)=i`$ and $`\beta(j)=v`$. Clear these sources and repeat while pending. The wiring paths may be chosen separately for every input and source.

Each passed check proves the correct match since the source array is a permutation. No occupied source can be skipped. Conversely, a minimum cover admits an assignment of its sources to packets with no unused packet. All required guesses succeed on a positive input. The program needs no procedure for finding a cover. It can always use as many as one packet per occupied source.

The two stored masks and the subset choices take $`O(q)`$ bits. All packet numbers, guesses and indices of the loops have $`O(\log k)`$ bits altogether. Tabulating the state transitions requires only polynomially many vertices and arcs, with binary guesses permitted. Order the graph by group, decreasing pending count and then progress inside each check. Each source is removed once. Reading the groups costs $`O(k)`$, selecting and reading each target packet costs $`O(\log k)`$, and the row and target guesses and verifications cost $`O(\log k)`$ per removed source. This bounds even unsuccessful path length by $`O(k\log k)`$ using bounded choices.

One may reverse the sides or guess any one of polynomially many partitions at the start. Use the four [matching calls](matching.md#from-two-paths-to-matchings) with independent choices. If their total packet count is $`O(n/\log n)`$, this gives one program on actual prints with the desired witnesses, including when each path is a different permutation. Contiguous destination packets, for example, suffice when each occupied source group points to only a bounded number of destination groups on average. This permits many possible orders within groups and many choices of the block permutation. Also a source word of weight $`O(k/\log k)`$ has the required cover for arbitrary permutations. The [bounded-deficit branch](saturation.md#a-packet-construction-at-bounded-deficit) can coexist with these alternatives and the ordinary scan, since they use the same completion.

## Why merely changing packets fails

Permit any polynomial library of pairs of source and target subsets, each of size at most $`q'=O(\log^a k)`$ for fixed $a$. This includes the cross product of any two polynomial libraries of packets, arbitrary overlaps, noncontiguous indices and packet choices made after inspecting both inputs. For a uniform permutation a fixed pair $`(U,T)`$ contains at least $r$ matching edges with probability at most

```math
 \binom{|U|}{r}\left(\frac{|T|}{k-r+1}\right)^r .
```

Choose the sources of the edges and expose the images without replacement. For a library of size at most $`k^C`$ choose any integer $`r\gt C+1`$. By a union bound, with probability tending to one **every** packet pair contains fewer than $r$ matching edges. On that permutation choose any half-set $X$ and let $Y$ be the complement of its image. These are positive inputs. Covering the $`k/2`$ occupied source edges by the packet pairs requires $`\Omega(k)`$ pairs, even for an adaptive, nondeterministically chosen cover. With both sides allowed as source, one can apply the same argument to the edges whose occupied end is on either side.

This count is a lower bound for explicit coverage by such sets. [The separate local argument](local.md) applies even to arbitrary wiring predicates whose conclusions follow from groups of phases. The number of literals examined within one phase can be arbitrarily large in that argument. Neither estimate assumes that unrestricted witnesses must explicitly cover edges one packet at a time.
