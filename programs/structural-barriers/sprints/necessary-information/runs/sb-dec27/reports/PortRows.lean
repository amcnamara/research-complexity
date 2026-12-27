import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Finite estimates for the supports in port_rows.md. -/
namespace PortRows
open Finset

/-- The log loss in a single column, using only an upper error on the
normalized permanent factor. -/
theorem column (a f c : ℝ) (ha : 0 < a) (hu : a ≤ 1) (hf : 0 ≤ f)
    (hf' : f ≤ 1) (hc : 0 ≤ c) (h : a ≤ f + c) :
    Real.log (2*a) ≤ 2*f - 1 - 2/3 * (f-1/2)^2 + 8/3*c := by
  have hp : 0 < 2*a := by linarith
  let r := Real.sqrt (2*a)
  have sq : r^2 = 2*a := Real.sq_sqrt hp.le
  have hr : 0 < r := Real.sqrt_pos.2 hp
  have top : r ≤ 17/12 := by nlinarith
  have non : 0 ≤ 6 - (r+1)^2 := by nlinarith
  have pen : (2*a - 1)^2 ≤ 6 * (r-1)^2 := by
    rw [← sq]
    nlinarith [mul_nonneg (sq_nonneg (r-1)) non]
  have lg : Real.log r = Real.log (2*a) / 2 := Real.log_sqrt hp.le
  have diff : Real.log (2*a) ≤ 2*a - 1 - 2/3 * (a-1/2)^2 := by
    nlinarith [Real.log_le_sub_one_of_pos hr]
  have lo : 0 ≤ 8/3 - 2/3*(a+f) := by linarith
  have gap := mul_le_mul_of_nonneg_right (show a-f ≤ c by linarith) lo
  nlinarith [mul_nonneg hc (show 0 ≤ a+f by linarith)]

/-- Each intervening endpoint pays its deficit twice. -/
theorem path (x y z w b₀ b₁ b₂ b₃ : ℝ)
    (h₁ : |x-y| ≤ b₀+b₁) (h₂ : |y-z| ≤ b₁+b₂) (h₃ : |z-w| ≤ b₂+b₃) :
    |x-w| ≤ b₀ + 2*b₁ + 2*b₂ + b₃ := by
  rw [abs_le] at *
  constructor <;> linarith

/-- Combine the permanent comparison with the mean distance for two
independent rows. The unweighted means are written as sums divided by n. -/
theorem gap {ι : Type} [Fintype ι] (a f : ι → ℝ) (d c err n : ℝ)
    (hn : 0 < n) (card : (Fintype.card ι : ℝ) = n) (hc : 0 ≤ c)
    (ha : ∀ i, 0 < a i) (hu : ∀ i, a i ≤ 1) (hf : ∀ i, 0 ≤ f i)
    (hf' : ∀ i, f i ≤ 1) (h : ∀ i, a i ≤ f i + c)
    (mass : 0 ≤ ∑ i, Real.log (2*a i))
    (routing : (∑ i, 2*f i*(1-f i)) ≤ 6*(n*d - ∑ i, f i) + n*err) :
    7/12 - 4/3*c - err/6 ≤ d := by
  have bound : (∑ i, Real.log (2*a i)) ≤
      ∑ i, (2*f i - 7/6 + 1/3*(2*f i*(1-f i)) + 8/3*c) := by
    apply sum_le_sum
    intro i _
    nlinarith [column (a i) (f i) c (ha i) (hu i) (hf i) (hf' i) hc (h i)]
  rw [sum_add_distrib, sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum,
    sum_const, sum_const, card_univ, nsmul_eq_mul, nsmul_eq_mul, card] at bound
  apply le_of_mul_le_mul_left _ hn
  linarith

#print axioms column
#print axioms path
#print axioms gap
end PortRows
