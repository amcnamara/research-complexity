import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointEntropy

/-- X,Y,P denote the three unconditional entropies, x,y,z,h denote
H(X|U), H(Y|U), H(Z|XU), H(X|YZU). -/
theorem weighted (α b γ l m X Y P x y z h : ℝ) :
    α * (l-X+x-y-h) + (1-α)*(m-P) + b*(X-Y-x+y) + γ*(P-X-z) =
    α*l + (1-α)*m - ((α-b+γ)*X+b*Y+(1-α-γ)*P)
      - (α*h + γ*z + (α-b)*(y-x)) := by ring

/-- Comparison at the same tilted input proves strict negative difference
once its conditional report entropy per rare input is below α. -/
theorem rare {α v h i : ℝ} (ha : 0 < α) (hv : 0 < v) (hh : h < α)
    (bound : α*i ≤ (1-α)*v*h) : i < v*(1-h) := by
  apply lt_of_mul_lt_mul_left _ ha.le
  nlinarith [mul_lt_mul_of_pos_left hh hv]

/-- A deficit larger than the balancing error transfers the scalar gap
to the signed maximum at the combined budgets. -/
theorem balance {g t d c α b γ p : ℝ} (ha : 0 ≤ α) (hu : α ≤ 1)
    (gap : α*g+(1-α)*t+b*d+γ*c+|g-t| < p) :
    max g t < p-b*d-γ*c := by
  rcases le_total g t with h | h
  · rw [max_eq_right h]
    rw [abs_of_nonpos (sub_nonpos.mpr h)] at gap
    nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr h)]
  · rw [max_eq_left h]
    rw [abs_of_nonneg (sub_nonneg.mpr h)] at gap
    nlinarith [mul_nonneg ha (sub_nonneg.mpr h)]

#print axioms weighted
#print axioms rare
#print axioms balance

end JointEntropy
