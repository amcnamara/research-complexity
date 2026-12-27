import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LetterCosts
open Finset

variable {G I : Type} [Fintype G] [Fintype I]

/-- One oriented contribution of a score table at a letter. The input D
is the charge for this table on the two symbols, before gate pricing. -/
theorem orientation (z v D : ℝ) (hz : z = 0 ∨ z = 1) (hv : |v| ≤ D) :
    0 ≤ D/2 - (z-1/2)*v := by
  rw [abs_le] at hv
  rcases hz with h | h <;> rw [h] <;> linarith

theorem both (z t u v D : ℝ) :
    (D/2 - (z-1/2)*(u-v)) + (D/2 - (t-1/2)*(v-u)) = D - (z-t)*(u-v) := by
  ring

/-- Gate differences d, multipliers w, table differences a and an
arbitrary matrix b of repeated gate uses. Every directed use cancels. -/
theorem gates (d w : G → ℝ) (a : G → I → ℝ) (b : G → G → ℝ) :
    (∑ h, d h * (w h * ((∑ i, a h i) + ∑ g, b h g * d g)
      - ∑ g, w g * b g h * d g)) =
    ∑ i, ∑ h, w h * d h * a h i := by
  simp only [mul_sub, mul_add, sum_sub_distrib, sum_add_distrib, mul_sum]
  have cancel : (∑ h, ∑ g, d h * (w h * (b h g * d g))) =
      ∑ h, ∑ g, d h * (w g * b g h * d g) := by
    rw [sum_comm]
    apply sum_congr rfl
    intro h _
    apply sum_congr rfl
    intro g _
    ring
  rw [cancel, add_sub_cancel_right, sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro h _
  ring

/-- Error in a product from lower approximations of the normalized factors. -/
theorem truncation (a b u v t n : ℝ)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (ha : u ≤ a) (hb : v ≤ b)
    (ea : a-u ≤ t) (eb : b-v ≤ t) (au : a ≤ 1) (bn : b ≤ n) :
    0 ≤ a*b-u*v ∧ a*b-u*v ≤ t*(n+1) := by
  have ht : 0 ≤ t := by linarith
  constructor
  · exact sub_nonneg.mpr (mul_le_mul ha hb hv (by linarith))
  · have h₁ := mul_le_mul ea bn (by linarith : 0 ≤ b) ht
    have h₂ := mul_le_mul (show u ≤ 1 by linarith) eb (by linarith : 0 ≤ b-v)
      (by norm_num)
    linarith

theorem splice (h k e t : ℝ) :
    (h-e*k)+e*(k-t) = h-e*t := by ring

#print axioms orientation
#print axioms both
#print axioms gates
#print axioms truncation
#print axioms splice
end LetterCosts
