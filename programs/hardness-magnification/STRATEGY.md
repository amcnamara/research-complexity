# What a successful transfer must pay

1. Write the proposed implication for a fixed $k$. Use $N$ for truth-table bits and $n$ for arity. Record input, output, promise, basis, wire convention and every quantifier before comparing sizes.
2. Model the proposed reduction by output length $M$, preprocessing cost $p$, number of invocations $b$ and final decoding cost $d$. If calls really can be wired independently into one decision circuit, then $C(g)\le p+bC(f)+d$. Derive the useful lower bound on $C(f)$ after subtracting costs and converting lengths. If gates are shared, only disjoint sets can support additive lower charges.
3. Run the same proposed proof allowing gates for arbitrary functions of few inputs. Specify their number $q$, maximum arity $r$, and maximum number $a$ on any path. Compare identical parameter ranges in the [locality literature](LITERATURE.md). If the lower proof still applies where an oracle upper bound is known, locate the contradiction before changing the model.
4. When a method fails, exhibit the first lemma that genuinely requires an ordinary circuit inside an oracle gate. Failure of a proof with oracles is a screening test. A successful ordinary lower bound still has to follow.
5. For the rank comparison request one explicit matrix family, row and column maps and a uniform bound over the allowed shifts. Check the definition independently of peer work. A restricted factorization or fixed error tolerance is insufficient.

Keep local output dependence, number of oracle inputs, and circuit depth as separate resources. A single parity can inspect every input. The [opening test](BASELINE.md) charges one such parity as one observation. Its [finite control](control.py) tests counting and translation only.
