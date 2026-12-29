import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! Extract one face using the second moment bounds at each degree
and the survival frequency of each individual monomial. -/

namespace JointThin
open Finset

variable {U J I : Type} [Fintype U] [Fintype J]

/-- For a single degree, m bounds the square root of the number of terms,
z bounds their coefficient norm. -/
lemma oneDegree (s : Finset I) (a : I → ℝ) (m z : ℝ) (hm : 0 ≤ m) (hz : 0 ≤ z)
    (count : (s.card : ℝ) ≤ m^2) (energy : ∑ i ∈ s, (a i)^2 ≤ z^2) :
    ∑ i ∈ s, |a i| ≤ m*z := by
  have h : (∑ i ∈ s, |a i|)^2 ≤ (s.card : ℝ) * ∑ i ∈ s, |a i|^2 :=
    sq_sum_le_card_mul_sum_sq
  simp only [sq_abs] at h
  have h' : (∑ i ∈ s, |a i|)^2 ≤ (m*z)^2 := by
    rw [mul_pow]
    exact h.trans (mul_le_mul count energy (by positivity) (sq_nonneg _))
  exact le_of_sq_le_sq h' (mul_nonneg hm hz)

/-- U indexes candidate faces, J the positive degrees and I the supports.
Use 0/1 indicators for keep. No independence of survival is needed. -/
theorem chooseFace [Nonempty U] (terms : J → Finset I)
    (a : I → ℝ) (keep : U → I → ℝ) (m z r : J → ℝ)
    (hm : ∀ j, 0 ≤ m j) (hz : ∀ j, 0 ≤ z j) (hr : ∀ j, 0 ≤ r j)
    (count : ∀ j, ((terms j).card : ℝ) ≤ (m j)^2)
    (energy : ∀ j, ∑ i ∈ terms j, (a i)^2 ≤ (z j)^2)
    (freq : ∀ j, ∀ i ∈ terms j, ∑ u, keep u i ≤ (Fintype.card U : ℝ) * r j) :
    ∃ u, ∑ j, ∑ i ∈ terms j, keep u i * |a i| ≤ ∑ j, r j * (m j * z j) := by
  have bound : (∑ u, ∑ j, ∑ i ∈ terms j, keep u i * |a i|) ≤
      ∑ _ : U, ∑ j, r j * (m j * z j) := by
    rw [sum_comm, sum_const, card_univ, nsmul_eq_mul, mul_sum]
    apply sum_le_sum
    intro j _
    rw [sum_comm, ← mul_assoc]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left
      (oneDegree _ a _ _ (hm j) (hz j) (count j) (energy j))
      (mul_nonneg (by positivity) (hr j)))
    rw [mul_sum]
    exact sum_le_sum fun i hi => by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (freq j i hi) (abs_nonneg _)
  obtain ⟨u, _, hu⟩ := exists_le_of_sum_le univ_nonempty bound
  exact ⟨u, hu⟩

#print axioms chooseFace
end JointThin
