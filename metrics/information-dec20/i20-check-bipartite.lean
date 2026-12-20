import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module

/-! A single weighted energy tracks forward distance and backward return. -/
namespace BipartiteReview
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]

noncomputable def energy (g : ℝ) (d v : E) :=
    (g+1) * ‖d‖^2 - ‖d - g • v‖^2

theorem project (P : E →ₗ[ℝ] E) (idem : ∀ x, P (P x) = P x)
    (split : ∀ x, ‖x‖^2 = ‖P x‖^2 + ‖x-P x‖^2)
    (g : ℝ) (hg : 0 ≤ g) (x y v : E) :
    energy g (x-P y) v ≤ energy g (x-y) (P v) + (g+1)*‖x-P x‖^2 := by
  have a := split (x-P y)
  have b := split (x-y)
  have c := split (x-P y-g • v)
  have d := split (x-y-g • P v)
  simp only [map_sub, map_smul, idem] at a b c d
  rw [show x-P y-(P x-P y) = x-P x by module] at a
  rw [show x-y-g • P v-(P x-P y-g • P v) = x-y-(P x-P y) by module] at d
  unfold energy
  rw [c, d, a, b]
  linarith only [mul_nonneg hg (sq_nonneg ‖x-y-(P x-P y)‖),
    sq_nonneg ‖x-P y-g • v-(P x-P y-g • P v)‖]

theorem isometry (U : E →ₗ[ℝ] F) (V : F →ₗ[ℝ] E)
    (iso : ∀ x, ‖U x‖ = ‖x‖) (left : ∀ x, V (U x) = x)
    (contract : ∀ z, ‖V z‖ ≤ ‖z‖) (g : ℝ) (d : E) (v : F) :
    energy g (U d) v ≤ energy g d (V v) := by
  have h := contract (U d-g • v)
  rw [map_sub, map_smul, left] at h
  unfold energy
  rw [iso]
  exact sub_le_sub_left (pow_le_pow_left₀ (norm_nonneg _) h 2) _

#print axioms BipartiteReview.project
#print axioms BipartiteReview.isometry
end BipartiteReview
