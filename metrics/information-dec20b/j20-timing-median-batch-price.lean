import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BatchPrice

-- The distribution of the cyclic shift of a uniform digit is uniform.
theorem shifted_pilot (a b c d t : ℝ) :
    ((a+b+c+d)/4+t*(d-b) + ((a+b+c+d)/4+t*(a-c))
      + ((a+b+c+d)/4+t*(b-d)) + ((a+b+c+d)/4+t*(c-a)))/4 =
      (a+b+c+d)/4 := by ring

-- At the terminal channel, a contrast has zero cross term with any past sum.
theorem cyclic_increment (a b c d u : ℝ) :
    ((u+d-b)^2+(u+a-c)^2+(u+b-d)^2+(u+c-a)^2)/4 =
    u^2+((d-b)^2+(a-c)^2)/2 := by ring

-- Each a,b,c,d is a response minus the parent response.
theorem energy (a b c d : ℝ) :
    ((d-b)^2+(a-c)^2)/2 ≤ 4*((a^2+b^2+c^2+d^2)/4) := by
  linarith [sq_nonneg (d+b), sq_nonneg (a+c)]

theorem cdf_test (mass central : ℝ)
    (hlo : 49/100 ≤ mass) (hhi : mass ≤ 51/100)
    (hc : 45/100 ≤ central) :
    58/100 ≤ mass+central/5 ∧ mass-central/5 ≤ 42/100 := by
  constructor <;> linarith

theorem price (n pilot terminal w cost : ℝ)
    (hw : 0 < w) (hn : 0 ≤ terminal) (h : pilot + terminal ≤ n)
    (test : cost ≤ 2 * pilot / w^2 + 8 * terminal / (25*w^2)) :
    w^2 * cost ≤ 2 * n := by
  have h' : 2*pilot/w^2 + 8*terminal/(25*w^2) =
      (2*pilot+8*terminal/25)/w^2 := by
    rw [add_div, div_div]
  rw [h', le_div_iff₀ (sq_pos_of_pos hw)] at test
  linarith

#print axioms shifted_pilot
#print axioms cyclic_increment
#print axioms energy
#print axioms cdf_test
#print axioms price
end BatchPrice
