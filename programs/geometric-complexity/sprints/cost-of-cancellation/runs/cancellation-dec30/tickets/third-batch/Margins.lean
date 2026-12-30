import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

/-! Norm estimates in the quantitative independent-sums argument. -/

namespace RepackMargins

open Module

variable {E F : Type} [NormedAddCommGroup F]

/-- A separated projected list has at most one bad tuple even with a
fixed translation contributed by all unselected columns and toggles. -/
theorem singleBad {ι : Type} (f : ι → F) (δ : ℝ)
    (sep : ∀ i j, i ≠ j → δ ≤ ‖f i - f j‖) (z : F)
    (i j : ι) (hi : ‖f i + z‖ < δ/2) (hj : ‖f j + z‖ < δ/2) :
    i = j := by
  by_contra ne
  have b := norm_sub_le (f i + z) (f j + z)
  rw [add_sub_add_right_eq_sub] at b
  linarith [sep i j ne]

/-- The projected mixed difference has norm at least twice δ.
At least one diagonal has norm at least half δ, before halving it. -/
theorem diagonal (a b c d : F) (δ : ℝ)
    (gap : 2*δ ≤ ‖(a - b) - (c - d)‖) :
    δ/2 ≤ ‖a‖ ∨ δ/2 ≤ ‖b‖ ∨ δ/2 ≤ ‖c‖ ∨ δ/2 ≤ ‖d‖ := by
  by_contra! h
  rcases h with ⟨ha,hb,hc,hd⟩
  linarith [norm_sub_le (a-b) (c-d), norm_sub_le a b, norm_sub_le c d]

variable [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]

/-- The anchor is well-conditioned on the surviving coefficients.
The small right singular spaces of its two alternatives are disjoint. -/
theorem anchor (f g : E → F) (μ : ℝ) (S T : Submodule ℝ E)
    (gap : ∀ x, μ * ‖x‖ ≤ ‖f x - g x‖)
    (smallF : ∀ x ∈ S, x ≠ 0 → ‖f x‖ < μ/2 * ‖x‖)
    (smallG : ∀ x ∈ T, x ≠ 0 → ‖g x‖ < μ/2 * ‖x‖) :
    finrank ℝ S + finrank ℝ T ≤ finrank ℝ E := by
  apply Submodule.finrank_add_finrank_le_of_disjoint
  rw [Submodule.disjoint_def]
  intro x hx hy
  by_contra h
  linarith [gap x, norm_sub_le (f x) (g x), smallF x hx h, smallG x hy h]

#print axioms singleBad
#print axioms diagonal
#print axioms anchor
end RepackMargins
