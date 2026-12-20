import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ContainmentCheck

/-- The pushforward of the retained common mass is dominated
    by both scaled conditional laws, including after collisions. -/
theorem pooled {ι : Type*} (s : Finset ι) (P Q c : ι → ℝ)
    (p q b δ : ℝ) (hb : 0 < b) (hp : p ≤ 3*b) (hq : q ≤ 3*b)
    (hP : ∀ i ∈ s, 0 ≤ P i) (hQ : ∀ i ∈ s, 0 ≤ Q i)
    (cp : ∀ i ∈ s, c i ≤ p*P i) (cq : ∀ i ∈ s, c i ≤ q*Q i)
    (keep : δ*b/2 ≤ ∑ i ∈ s, c i) :
    δ/6 ≤ ∑ i ∈ s, min (P i) (Q i) := by
  have upper : ∀ i ∈ s, c i ≤ 3*b*min (P i) (Q i) := by
    intro i hi
    rcases le_total (P i) (Q i) with h | h
    · rw [min_eq_left h]
      exact (cp i hi).trans (mul_le_mul_of_nonneg_right hp (hP i hi))
    · rw [min_eq_right h]
      exact (cq i hi).trans (mul_le_mul_of_nonneg_right hq (hQ i hi))
  have h := keep.trans (Finset.sum_le_sum upper)
  rw [← Finset.mul_sum] at h
  apply le_of_mul_le_mul_right _ hb
  linarith

theorem tailRatio (n x y : ℝ) (hn : 0 ≤ n) (hx : 0 ≤ x) (hy : x ≤ y) :
    (n-y)/(n+y+2) ≤ (n-x)/(n+x+2) := by
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  linarith [mul_le_mul_of_nonneg_left hy hn]

theorem gap (n x : ℝ) (hn : 0 ≤ n) (hx : 0 ≤ x) :
    1 - (n-x)/(n+x+2) = (2*x+2)/(n+x+2) := by
  have h : 0 < n+x+2 := by linarith
  field_simp
  ring

#print axioms pooled
#print axioms tailRatio
#print axioms gap
end ContainmentCheck
