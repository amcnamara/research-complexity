import Std

namespace CrossStage

/- All endpoint quantities here are in eighth units. The words on either
   side may be different draws from consecutive stages. -/
theorem simultaneous (h missing u v a b x y off : Int)
    (rank : 8*h-8-8*missing ≤ b-a)
    (left : u ≤ a+x+off+1) (right : b+y+off ≤ v+1)
    (linked : x ≤ y) :
    8*h ≤ v-u + 10 + 8*missing := by omega

/- After clearing a common mass denominator. The good links that fail
   a test require only a nonnegative gain. -/
theorem debit (goal success bad fail slack gainGood gainOther gainBad cover : Int)
    (split : goal ≤ success + bad + fail)
    (works : success ≤ gainGood + slack)
    (other : 0 ≤ gainOther)
    (drop : 0 ≤ gainBad + cover) :
    goal ≤ gainGood + gainOther + gainBad + cover + bad + fail + slack := by omega

theorem clipMark (target raw one : Int) (lo : target ≤ raw)
    (hi : target ≤ one) : target ≤ min one raw :=
  by omega

/- Each first marginal of a link uses a different start. Likewise for
   the second marginals. The two boundary terms can be discarded. -/
theorem endpoints (links starts ends firstEnd lastStart : Nat)
    (sum : links + firstEnd + lastStart = starts + ends) :
    links ≤ starts + ends := by omega

/- Price classes in a fixed context. All masses have common scale n.
   h is the heavy enable mass. -/
theorem dataOnly (n t w h light hit g cap : Int)
    (heavy : h + t + w ≤ n) (collision : hit ≤ h+light)
    (small : g ≤ cap) :
    t+w ≤ n-hit-g+light+cap := by omega

theorem noHeavy (n light hit g cap : Int)
    (collision : hit = light) (small : g ≤ cap) :
    n ≤ n-hit-g+light+cap := by omega

/- Price 3 covers enable or large mark, 2 covers data only. -/
theorem conditionalCost (high t w n : Int) (total : high+t+w = n) :
    3*high+2*t = 3*n-t-3*w := by omega

/- Exponential moment with the constant term left intact.
   u and v denote the powers of the base minus one. -/
theorem moment (n a b c u v : Nat) (sum : n = a+b+c) :
    a + (1+u)*b + (1+v)*c = n + u*b + v*c := by
  rw [sum, Nat.add_mul, Nat.add_mul, Nat.one_mul, Nat.one_mul]
  omega

/- A singleton-layer guard computes a cut of weight plus the label. -/
theorem singleton (weight label layer : Nat) (bit : label ≤ 1) :
    layer+1 ≤ weight+label ↔
      layer < weight ∨ (layer = weight ∧ label = 1) := by omega

theorem decline (scale w : Nat) :
    scale * (w+1) = scale*w + scale := by
  rw [Nat.mul_add, Nat.mul_one]

#print axioms singleton
#print axioms decline
#print axioms simultaneous
#print axioms debit
#print axioms clipMark
#print axioms endpoints
#print axioms dataOnly
#print axioms noHeavy
#print axioms conditionalCost
#print axioms moment
end CrossStage
