import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TwoWordCompression

/-- Multiplying the per-request capacity by a tailored prior mixture.
For a radius perturbation, the remainder r is at most epsilon times a
quantity tending to zero. -/
theorem radius (d c e t r : ℝ) (he : 0 < e)
    (h : (1-e)*c + e*d - r ≤ c) (hr : r ≤ e*t) :
    d ≤ c+t := by
  apply le_of_mul_le_mul_left _ he
  linarith only [h,hr]

/-- Half uniform-input smoothing works even for zero-probability outputs. -/
theorem smooth {ι : Type} [Fintype ι] (p : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (i : ι) (w q : ℝ)
    (hw : 0 ≤ w) (mix : 2*(Fintype.card ι : ℝ)*q =
      (Fintype.card ι : ℝ)*w + ∑ j, p j) :
    p i ≤ 2*(Fintype.card ι : ℝ)*q := by
  rw [mix]
  exact le_add_of_nonneg_of_le (mul_nonneg (Nat.cast_nonneg _) hw)
    (Finset.single_le_sum (fun j _ => hp j) (Finset.mem_univ i))

/-- Disagreement on a product word is paid by the exceptional probability
and residual small ratio on good words. -/
theorem split {ι : Type} [Fintype ι] (p r b : ι → ℝ) (d : ℝ)
    (hp : ∀ i, 0 ≤ p i) (sum : ∑ i, p i = 1)
    (cost : ∀ i, r i ≤ b i + d) :
    ∑ i, p i * r i ≤ (∑ i, p i * b i) + d := by
  calc
    _ ≤ ∑ i, p i * (b i + d) := Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (cost i) (hp i)
    _ = _ := by simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, sum, one_mul]

/-- One-sided count repair: the additions are discarded locally.
Only the excess requests must be sent back literally. -/
theorem repair {ι : Type} [Fintype ι] (count : ι → ℝ) (w m : ℝ) :
    ∑ i, max (count i - w) 0 ≤
    (∑ i, |count i - m|) + (Fintype.card ι : ℝ) * |m-w| := by
  rw [← Finset.card_univ, ← nsmul_eq_mul, ← Finset.sum_const, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  exact max_le (by linarith [le_abs_self (count i - m), le_abs_self (m-w)])
    (add_nonneg (abs_nonneg _) (abs_nonneg _))

#print axioms radius
#print axioms smooth
#print axioms split
#print axioms repair
end TwoWordCompression
