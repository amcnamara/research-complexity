import Mathlib.Algebra.Module.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Abel

/- One common displacement puts a full tangential box in a near face. -/
namespace TangentBox
open Finset

/-- The ordered coordinate difference of any maximizer at the perturbed
    price is nonnegative, even when the original maximizer is not unique. -/
theorem monotone (gap step h : ℝ) (old : gap ≤ 0) (new : 0 ≤ gap + step*h)
    (pos : 0 < step) : 0 ≤ h := by
  exact nonneg_of_mul_nonneg_right (by linarith : 0 ≤ step*h) pos

/-- Select the other end of a nontrivial integral segment and normalize
    by the coordinate difference h. -/
theorem loss (gap step h δ : ℝ) (old : gap ≤ 0) (new : 0 ≤ gap + step*h)
    (one : 1 ≤ h) (small : step ≤ δ) :
    0 ≤ -gap/h ∧ -gap/h ≤ δ ∧ 0 < 1/h ∧ 1/h ≤ 1 := by
  have hp : 0 < h := by linarith
  have ub := mul_le_mul_of_nonneg_right small hp.le
  exact ⟨div_nonneg (neg_nonneg.mpr old) hp.le, (div_le_iff₀ hp).mpr (by linarith),
    one_div_pos.mpr hp, (div_le_iff₀ hp).mpr (by linarith)⟩

/-- Signed pivot coordinate of the normalized chord. -/
theorem compensate (gap h v u s r : ℝ) (hp : 0 < h) (unit : s*s = 1)
    (eq : gap = v*(h*u) + s*r) :
    r/h = -s*(v*u+(-gap/h)) := by
  field_simp
  rw [eq]
  linear_combination -r * unit

variable {I E : Type} [Fintype I] [AddCommGroup E] [Module ℝ E]

theorem totalLoss (u l : I → ℝ) (δ ε : ℝ)
    (coord : ∀ i, |u i| ≤ 1) (size : ∀ i, 0 ≤ l i ∧ l i ≤ δ)
    (room : (Fintype.card I : ℝ)*δ ≤ ε) :
    0 ≤ ∑ i, |u i| * l i ∧ (∑ i, |u i| * l i) ≤ ε := by
  constructor
  · exact sum_nonneg fun i _ => mul_nonneg (abs_nonneg _) (size i).1
  · calc
      _ ≤ ∑ _i : I, δ := by
        apply sum_le_sum
        intro i _
        have h := mul_le_mul_of_nonneg_right (coord i) (size i).1
        linarith [(size i).2]
      _ = (Fintype.card I : ℝ)*δ := by simp
      _ ≤ _ := room

theorem pivotRoom (n ε w d : ℝ) (unit : 1 ≤ n) (precision : ε ≤ 1)
    (old : -n ≤ w) (side : w ≤ 0) (enough : 0 ≤ d) (tiny : d ≤ ε) :
    -2*n ≤ w+d-ε ∧ w+d-ε ≤ 0 := by
  constructor <;> linarith

theorem assemble (f : I → E) (pivot : E) (u v l : I → ℝ) (ε : ℝ) :
    (∑ i, (u i • f i - (u i * v i + |u i| * l i) • pivot)) +
        ((∑ i, u i * v i)+(∑ i, |u i| * l i)-ε) • pivot =
    (∑ i, u i • f i) - ε • pivot := by
  simp only [sum_sub_distrib,sub_smul,add_smul,Finset.sum_smul,sum_add_distrib]
  abel

#print axioms monotone
#print axioms loss
#print axioms compensate
#print axioms totalLoss
#print axioms pivotRoom
#print axioms assemble
end TangentBox
