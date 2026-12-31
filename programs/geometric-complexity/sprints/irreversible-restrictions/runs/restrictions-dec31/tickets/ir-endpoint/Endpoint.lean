import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-!
The multiplier argument in Section 4 of adaptive.md.
A base optimizer and the test point may depend on the slot.
The reweighted column need only be supported on testable slots.
-/

namespace Endpoint

variable {I : Type*} [Fintype I]

/-- At a tight point every positive slack is free of dual charge. -/
theorem tight {μ s : I → ℝ} (m : ∀ i, 0 ≤ μ i) (p : ∀ i, 0 ≤ s i)
    (paid : ∑ i, μ i * s i = 0) (j : I) (hp : 0 < s j) : μ j = 0 := by
  have h : μ j * s j ≤ ∑ i, μ i * s i :=
    Finset.single_le_sum (f := fun i => μ i * s i)
      (fun i _ => mul_nonneg (m i) (p i)) (Finset.mem_univ j)
  rw [paid] at h
  exact le_antisymm (le_of_mul_le_mul_right (by simpa using h : μ j * s j ≤ 0 * s j) hp) (m j)

/-- One positive move identifies its multiplier, even if old slacks also change. -/
theorem isolate {μ base moved : I → ℝ} {δ t : ℝ} (i : I) (m : ∀ j, 0 ≤ μ j)
    (b : ∀ j, 0 ≤ base j) (p : ∀ j, 0 ≤ moved j)
    (paid : ∑ j, μ j * base j = 0) (loss : ∑ j, μ j * moved j = δ * t)
    (ht : 0 < t) (one : moved i = t)
    (old : ∀ j, j ≠ i → 0 < moved j → 0 < base j) : μ i = δ := by
  classical
  rw [Finset.sum_eq_single i] at loss
  · rw [one] at loss
    exact mul_right_cancel₀ ht.ne' loss
  · intro j _ hji
    rcases (p j).eq_or_lt with h | h
    · exact mul_eq_zero_of_right _ h.symm
    · exact mul_eq_zero_of_left (tight m b paid j (old j hji h)) _
  · simp

/-- A nonnegative column paying a positive target slack somewhere cannot pay
zero at the base price if each slot of its support admits the single-slot move. -/
theorem noCollapse {μ col : I → ℝ} {δ : ℝ}
    (m : ∀ j, 0 ≤ μ j) (p : ∀ j, 0 ≤ col j) (hd : 0 < δ)
    (test : ∀ i, 0 < col i → ∃ (base moved : I → ℝ) (t : ℝ),
      (∀ j, 0 ≤ base j) ∧ (∀ j, 0 ≤ moved j) ∧
      (∑ j, μ j * base j = 0) ∧ (∑ j, μ j * moved j = δ * t) ∧
      0 < t ∧ moved i = t ∧ (∀ j, j ≠ i → 0 < moved j → 0 < base j))
    (v : I → ℝ) (target : 0 < ∑ j, v j * col j) :
    ∑ j, μ j * col j ≠ 0 := by
  intro collapsed
  have hz : ∀ i, col i = 0 := by
    intro i
    rcases (p i).eq_or_lt with h | h
    · exact h.symm
    obtain ⟨base, moved, t, b, r, paid, loss, ht, one, old⟩ := test i h
    have he := isolate i m b r paid loss ht one old
    exact False.elim (hd.ne ((tight m p collapsed i h).symm.trans he))
  simp [hz] at target

#print axioms tight
#print axioms isolate
#print axioms noCollapse

end Endpoint
