import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Truncated switch levels on a finite partition of the real axis. -/
namespace SelectorWindows
open Finset
variable {I H : Type*} [Fintype I] [Fintype H]

/-- A unit payment cap leaves at most one unit of level length to inspect. -/
theorem window {d z x : ℝ} (cap : x ≤ 1) (paid : z + x ≤ d) :
    x ≤ d - max z (d - 1) := by
  rw [le_sub_comm, max_le_iff]
  constructor <;> linarith

/-- On a finite partition, a window may depend on the realized path.
Only its length is charged at the common threshold. -/
theorem clipPath (weight kept value : I → ℝ) (u : ℝ)
    (hu : 0 ≤ u) (hlen : (∑ i, kept i) ≤ 1)
    (hk : ∀ i, 0 ≤ kept i) (hw : ∀ i, kept i ≤ weight i) :
    (∑ i, kept i * value i) ≤ u + ∑ i, weight i * max (value i - u) 0 := by
  calc
    _ ≤ ∑ i, (kept i * u + weight i * max (value i - u) 0) := by
      refine sum_le_sum fun i _ => ?_
      have ha := mul_le_mul_of_nonneg_left (le_max_left (value i - u) 0) (hk i)
      have hb := mul_le_mul_of_nonneg_right (hw i) (le_max_right (value i - u) 0)
      linarith only [ha, hb]
    _ ≤ _ := by
      rw [sum_add_distrib, ← sum_mul]
      exact add_le_add (by simpa using mul_le_mul_of_nonneg_right hlen hu) le_rfl

/-- Averaging after the pathwise step requires no independence of the
level variables. The bound on each expected excess is an input. -/
theorem average (weight : I → ℝ) (prob val : H → ℝ) (excess : H → I → ℝ)
    (u k : ℝ) (hw : ∀ i, 0 ≤ weight i)
    (hp : ∀ h, 0 ≤ prob h) (one : ∑ h, prob h = 1)
    (path : ∀ h, val h ≤ u + ∑ i, weight i * excess h i)
    (tail : ∀ i, (∑ h, prob h * excess h i) ≤ k) :
    (∑ h, prob h * val h) ≤ u + (∑ i, weight i) * k := by
  calc
    _ ≤ ∑ h, prob h * (u + ∑ i, weight i * excess h i) :=
      sum_le_sum fun h _ => mul_le_mul_of_nonneg_left (path h) (hp h)
    _ = u + ∑ i, weight i * (∑ h, prob h * excess h i) := by
      simp only [mul_add, sum_add_distrib, ← sum_mul, one, one_mul]
      congr 1
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun i _ => sum_congr rfl fun h _ => mul_left_comm _ _ _
    _ ≤ _ := by
      rw [sum_mul]
      exact add_le_add le_rfl (sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (tail i) (hw i))

/-- With the chosen exponential threshold, the integrated tail costs at
most 32 even if the total level length is small. -/
theorem residual {d s : ℝ} (ds : d ≤ 1 + s) (hs : 0 ≤ s) :
    d * (160 / (5 * (1 + s))) ≤ 32 := by
  rw [← mul_div_assoc]
  apply (div_le_iff₀ (by linarith : 0 < 5 * (1 + s))).mpr
  linarith

#print axioms window
#print axioms clipPath
#print axioms average
#print axioms residual
end SelectorWindows
