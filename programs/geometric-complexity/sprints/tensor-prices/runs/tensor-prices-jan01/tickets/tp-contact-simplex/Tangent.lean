import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceTangent
open Finset

/-- Normalizing a positive mixture by its trace gives a convex combination
of the separately normalized points. Zero-trace terms may use a dummy point. -/
theorem mix {ι : Type*} [Fintype ι] (a t b p : ι → ℝ) (T : ℝ)
    (ha : ∀ i, 0 ≤ a i) (ht : ∀ i, 0 ≤ t i)
    (pos : 0 < T) (total : ∑ i, a i * t i = T)
    (hb : ∀ i, b i = t i * p i) :
    (∀ i, 0 ≤ a i * t i / T) ∧ (∑ i, a i * t i / T) = 1 ∧
    (∑ i, a i * b i) / T = ∑ i, a i * t i / T * p i := by
  refine ⟨fun i => div_nonneg (mul_nonneg (ha i) (ht i)) pos.le, ?_, ?_⟩
  · simp only [div_eq_mul_inv, ← sum_mul, total, mul_inv_cancel₀ pos.ne']
  · rw [div_eq_mul_inv, sum_mul]
    apply sum_congr rfl
    intro i _
    rw [hb i, div_eq_mul_inv]
    ring

/-- Scaling away from a zero-trace price fixes every normalized reading. -/
theorem ray (t u v : ℝ) (positive : 0 < t) (tracePos : 0 < v) :
    ((1-t)*0+t*u)/((1-t)*0+t*v) = u/v := by
  field_simp
  ring

/-- The cross block of a rank-one matrix is bounded by half the trace. -/
theorem block (left right : ℝ) :
    4*left*right ≤ (left+right)^2 := by
  nlinarith [sq_nonneg (left-right)]

/-- A margin for the only mode with a negative linear part. -/
theorem floor01 (t : ℝ) :
    (1+t^2)/100 ≤ 1-17/50*t + t*(t-1)/20 := by
  nlinarith [sq_nonneg (8*t - 39)]

theorem prices01 (t singles pairs : ℝ) (hs : singles ≤ 17/50*t)
    (hp : t*(t-1)/20 ≤ pairs) :
    (1+t^2)/100 ≤ 1 - singles + pairs ∧
    1 - singles + pairs = (1-17/50*t+t*(t-1)/20) +
      (17/50*t-singles) + (pairs-t*(t-1)/20) := by
  exact ⟨by linarith [floor01 t], by ring⟩

/-- The augmented test word is a square of an affine sign reading. -/
theorem signHit {ι : Type*} [Fintype ι] (s j x : ι → ℝ)
    (bit : ∀ i, s i = 2*x i - 1) :
    (1 - ∑ i, j i * ((1+s i)/2))^2 =
    (1 - ∑ i, j i * x i)^2 := by
  have a (i : ι) : (1+s i)/2 = x i := by rw [bit i]; ring
  simp_rw [a]

#print axioms mix
#print axioms ray
#print axioms block
#print axioms floor01
#print axioms prices01
#print axioms signHit

end PriceTangent
