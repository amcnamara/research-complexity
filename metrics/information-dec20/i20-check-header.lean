import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace HeaderCheck
open Finset

/-- One positive header contributes at most one to the density second moment. -/
theorem likelihood {ι : Type*} (s : Finset ι) (w q : ι → ℝ) (p : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hq : ∀ i ∈ s, 0 ≤ q i ∧ q i ≤ 1)
    (hp : 0 < p) (avg : ∑ i ∈ s, w i * q i = p) :
    ∑ i ∈ s, w i * p * (q i / p)^2 ≤ 1 := by
  calc
    _ ≤ ∑ i ∈ s, w i * q i / p := by
      apply sum_le_sum
      intro i hi
      have z := hq i hi
      have sq : (q i)^2 ≤ q i := by nlinarith [z.1,z.2]
      rw [div_pow]
      rw [mul_div_assoc', div_le_div_iff₀ (pow_pos hp 2) hp]
      linarith [mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left sq (hw i hi)) (sq_nonneg p)]
    _ = 1 := by simp_rw [div_eq_mul_inv]; rw [← sum_mul, avg, mul_inv_cancel₀ hp.ne']

/-- A randomized binary channel sends the actual short fractions a,g to
the closest endpoints A,G of separated intervals. -/
theorem degrade (a A G g : ℝ)
    (ha : 0 ≤ a) (hA : a ≤ A) (sep : A < G) (hG : G ≤ g) (hg : g ≤ 1) :
    ∃ p q : ℝ, 0 ≤ p ∧ p ≤ q ∧ q ≤ 1 ∧
      p*(1-a)+q*a = A ∧ p*(1-g)+q*g = G := by
  let t := (G-A)/(g-a)
  have h : 0 < g-a := by linarith
  have ht : 0 ≤ t := div_nonneg (by linarith) h.le
  have h1 : t ≤ 1 := (div_le_iff₀ h).mpr (by linarith)
  have eq : t*(g-a) = G-A := div_mul_cancel₀ _ h.ne'
  refine ⟨A-t*a, A-t*a+t, ?_, by linarith, ?_, ?_, ?_⟩
  · nlinarith
  · nlinarith
  · ring
  · linarith

#print axioms likelihood
#print axioms degrade
end HeaderCheck
