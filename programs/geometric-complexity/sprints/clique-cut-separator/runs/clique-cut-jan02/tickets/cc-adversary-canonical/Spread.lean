import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace CanonicalSpread

/-- A split of a unit flow sends at least the mass that followed the
    reference word, less the mass sent on the other label. -/
theorem step (old next keep other mismatch loss : ℝ)
    (h : 1-loss ≤ old) (hs : old = keep + other)
    (ho : other ≤ mismatch) (hk : keep ≤ next) :
    1-(loss+mismatch) ≤ next := by linarith

/-- Contributions on off-diagonal collisions are between minus
    epsilon times the negative mass and epsilon times the positive. -/
theorem collision {ι : Type*} (I : Finset ι) (a b k : ι → ℝ) (e : ℝ)
    (ha : ∀ i ∈ I, 0 ≤ a i) (hb : ∀ i ∈ I, 0 ≤ b i)
    (hk : ∀ i ∈ I, 0 ≤ k i ∧ k i ≤ e) :
    -e * (∑ i ∈ I, b i) ≤ ∑ i ∈ I, k i * (a i - b i) ∧
    (∑ i ∈ I, k i * (a i - b i)) ≤ e * (∑ i ∈ I, a i) := by
  rw [mul_sum, mul_sum]
  constructor <;> refine sum_le_sum (fun i hi => ?_)
  · have hk' := mul_le_mul_of_nonneg_right (hk i hi).2 (hb i hi)
    nlinarith [mul_nonneg (hk i hi).1 (ha i hi)]
  · have hk' := mul_le_mul_of_nonneg_right (hk i hi).2 (ha i hi)
    nlinarith [mul_nonneg (hk i hi).1 (hb i hi)]

/-- The checks at the missing word and a contributing row use the
    same mass, so no extra factor is lost in the upper estimate. -/
theorem spread (P Q F e err K G m rest : ℝ)
    (he : F = P - Q)
    (hy : F-err ≤ K) (hy' : K ≤ e*P)
    (hz : 0 ≤ G) (hz' : G ≤ e*F + err)
    (hm : G = m + rest) (hl : -(e*Q) ≤ rest) (hu : rest ≤ e*P) :
    F ≤ e*P+err ∧ -(e*P) ≤ m ∧ m ≤ e*P+err := by
  subst F
  constructor
  · linarith
  constructor <;> linarith

/-- The two implications needed from the all-ones reading. -/
theorem mass (p q d h : ℝ) (hh : 0 < h)
    (he : p-q = 1) (hp : 1 ≤ h⁻¹*p+d) :
    h*(1-d) ≤ p ∧ 2*h*(1-d)-1 ≤ p+q := by
  have h1 := mul_le_mul_of_nonneg_left hp hh.le
  rw [mul_add, ← mul_assoc, mul_inv_cancel₀ hh.ne'] at h1
  constructor <;> linarith

#print axioms step
#print axioms collision
#print axioms spread
#print axioms mass
end CanonicalSpread
