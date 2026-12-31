import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SampledRestrictions
open Module Submodule

variable {V C D T : Type*} [AddCommGroup V] [Module ℝ V] [Fintype D]

/-- Scalar interpolation suffices simultaneously for every output. The event
depends only on the scalar sampling matrix, before specifying the row vectors. -/
theorem covers (x : T → D → ℝ)
    (interp : ∀ a : D → ℝ, (∀ t, ∑ d, x t d * a d = 0) → ∀ d, a d = 0)
    (rows : C → D → V) (S : Submodule ℝ V)
    (sample : ∀ c t, ∑ d, x t d • rows c d ∈ S) :
    ∀ c d, rows c d ∈ S := by
  intro c d
  apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff S _).mp
  intro φ hφ
  apply interp (fun e => φ (rows c e)) _ d
  intro t
  have h := (S.mem_dualAnnihilator φ).mp hφ _ (sample c t)
  simpa only [map_sum, map_smul, smul_eq_mul] using h

/-- Each element is a distinct active column of the paired union.
The empirical error budget is summed only over a pivot set. -/
theorem charge (J : Finset C) (mass price : C → ℝ) (j ε : ℝ)
    (rank : j ≤ ∑ i ∈ J, mass i)
    (budget : (J.card : ℝ) * ε ≤ j / 2)
    (bound : ∀ i ∈ J, mass i ≤ 4 * price i + ε) :
    j / 8 ≤ ∑ i ∈ J, price i := by
  have h := rank.trans (Finset.sum_le_sum bound)
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul] at h
  linarith

#print axioms covers
#print axioms charge
end SampledRestrictions
