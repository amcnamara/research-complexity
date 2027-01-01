import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExposedList
open Finset

/-- A conic certificate for the word loss gives a convex certificate
for the translated point, including unused weight. -/
theorem translate {I : Type*} [Fintype I] (z a : I → ℝ) (v g t : ℝ)
    (ha : ∀ i, 0 ≤ a i) (ht : (∑ i, a i) ≤ t)
    (hg : g = ∑ i, a i * (v-z i)) :
    0 ≤ t - (∑ i, a i) ∧ 0 ≤ (∑ i, a i) ∧
    t*v-g = (t-∑ i, a i)*v + ∑ i, a i*z i := by
  refine ⟨sub_nonneg.mpr ht, sum_nonneg (fun i _ => ha i), ?_⟩
  rw [hg]
  simp only [mul_sub, sum_sub_distrib, ← sum_mul]
  ring

/-- The same multiplier row pays every old loser as well as the winners. -/
theorem pay {I : Type*} [Fintype I] (s a : I → ℝ) (h v g t : ℝ)
    (hg : g = ∑ i, a i * (v-s i)) :
    t*(h-v)+g = (t-∑ i, a i)*(h-v) + ∑ i, a i*(h-s i) := by
  rw [hg]
  simp only [mul_sub, sum_sub_distrib, ← sum_mul]
  ring

/-- A nonnegative linear combination of nonnegative prefix readings. -/
theorem positive {I : Type*} [Fintype I] (p z : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hz : ∀ i, 0 ≤ z i) :
    0 ≤ ∑ i, p i*z i := sum_nonneg fun i _ => mul_nonneg (hp i) (hz i)

/-- Every column difference uses just the affine part. -/
theorem diff (g₁ g₂ h v₁ v₂ t : ℝ) :
    g₁ + t*(h-v₁) - (g₂+t*(h-v₂)) = g₁-g₂+t*(v₂-v₁) := by ring

#print axioms translate
#print axioms pay
#print axioms positive
#print axioms diff
end ExposedList
