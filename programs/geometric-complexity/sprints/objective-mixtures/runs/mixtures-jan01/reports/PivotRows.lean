import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace MixturePivots
open Finset Module

theorem tied (bit entry : ℤ) (h : bit = 0 ∨ bit = 1) :
    (1-entry*bit)+entry*bit = 1 ∧ (bit = 1 → (1-entry*bit) = 1-entry) := by
  rcases h with rfl|rfl <;> simp

theorem rectangle (p i k j : ℝ) :
    (p+i+j)*(p+i+j-1)/2 - (p+i)*(p+i-1)/2 -
      (p+k+j)*(p+k+j-1)/2 + (p+k)*(p+k-1)/2 = (i-k)*j := by ring

/-- A signed combination killing hidden changes is unchanged if each
    coordinate is first corrected against the same pivot basis. -/
theorem cancel {I P : Type} [Fintype I] [Fintype P]
    (d x : I → ℝ) (v : P → ℝ) (r : I → P → ℝ)
    (h : ∀ p, ∑ i, d i * r i p = 0) :
    ∑ i, d i * (x i - ∑ p, r i p * v p) = ∑ i, d i * x i := by
  simp only [mul_sub, sum_sub_distrib, mul_sum, ← mul_assoc]
  rw [sum_comm (f := fun i p => d i * r i p * v p)]
  simp [← sum_mul, h]

/-- Difference of the two error maps for a shared tuple. -/
theorem shared {M V : Type} [AddCommGroup M] [Module ℝ M]
    [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    (A B : M →ₗ[ℝ] V) {e : ℕ}
    (hA : finrank ℝ (LinearMap.range A) ≤ e)
    (hB : finrank ℝ (LinearMap.range B) ≤ e) :
    finrank ℝ (LinearMap.range (A - B)) ≤ 2 * e := by
  have h : LinearMap.range (A - B) ≤ LinearMap.range A ⊔ LinearMap.range B := by
    rintro _ ⟨x,rfl⟩
    exact sub_mem (Submodule.mem_sup_left (LinearMap.mem_range_self A x))
      (Submodule.mem_sup_right (LinearMap.mem_range_self B x))
  have h1 := Submodule.finrank_mono h
  have h2 := Submodule.finrank_sup_add_finrank_inf_eq
    (LinearMap.range A) (LinearMap.range B)
  omega


/-- A nonzero column difference is impossible for the recorded matrices. -/
theorem distinguish {L e rank : ℕ} (h : L = 3 * e + 1)
    (survives : L ≤ rank + e) (sharedRecord : rank ≤ 2 * e) : False := by
  omega

#print axioms tied
#print axioms rectangle
#print axioms cancel
#print axioms shared
#print axioms distinguish
end MixturePivots
