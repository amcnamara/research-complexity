import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Eliminating the number of lists. U is their summed price and T is
the inflated price. A and B are the two length factors. -/

namespace TotalPrice

theorem splitPrice {M a A B t T U R : ℝ}
    (hm : 0 ≤ M) (ha : 0 ≤ a)
    (assembly : M ≤ A*(T+t*R)) (listLower : a*M*t^2 ≤ B*U^2) :
    M ≤ 2*A*T ∨ a*M^3 ≤ 4*A^2*B*(U*R)^2 := by
  by_cases h : M ≤ 2*A*T
  · exact Or.inl h
  right
  have bound : M ≤ 2*A*t*R := by linarith
  have sq := mul_self_le_mul_self hm bound
  calc
    a*M^3 = a*M*(M*M) := by ring
    _ ≤ a*M*((2*A*t*R)*(2*A*t*R)) :=
      mul_le_mul_of_nonneg_left sq (mul_nonneg ha hm)
    _ = a*M*t^2*(4*A^2*R^2) := by ring
    _ ≤ B*U^2*(4*A^2*R^2) :=
      mul_le_mul_of_nonneg_right listLower (by positivity)
    _ = _ := by ring

theorem fourthPower {M a A B t T U R : ℝ}
    (hm : 0 ≤ M) (ha : 0 ≤ a) (haU : a ≤ U) (huT : U ≤ T)
    (hr : 0 ≤ R) (hb : 0 ≤ B) (hba : B ≤ A)
    (assembly : M ≤ A*(T+t*R)) (listLower : a*M*t^2 ≤ B*U^2) :
    a*M^3 ≤ 8*A^3*(T+R)^4 := by
  have hp := hb.trans hba
  have hu := ha.trans haU
  have ht := hu.trans huT
  have hsum : T ≤ T+R := by linarith
  rcases splitPrice hm ha assembly listLower with h | h
  · have upper : M ≤ 2*A*(T+R) :=
      h.trans (mul_le_mul_of_nonneg_left hsum (by positivity))
    calc
      _ ≤ (T+R)*(2*A*(T+R))^3 :=
        mul_le_mul (haU.trans (huT.trans hsum))
          (pow_le_pow_left₀ hm upper 3) (by positivity) (by positivity)
      _ = _ := by ring
  have bil : U*R ≤ (T+R)^2 := by
    rw [sq]
    exact mul_le_mul (huT.trans hsum) (by linarith) hr (by positivity)
  have scale : 4*A^2*B ≤ 8*A^3 := by
    calc
      _ ≤ 4*A^2*A := mul_le_mul_of_nonneg_left hba (by positivity)
      _ ≤ _ := by nlinarith [show 0 ≤ A^3 by positivity]
  calc
    _ ≤ _ := h
    _ ≤ 8*A^3*((T+R)^2)^2 :=
      mul_le_mul scale (pow_le_pow_left₀ (by positivity) bil 2)
        (by positivity) (by positivity)
    _ = _ := by ring

#print axioms splitPrice
#print axioms fourthPower

end TotalPrice
