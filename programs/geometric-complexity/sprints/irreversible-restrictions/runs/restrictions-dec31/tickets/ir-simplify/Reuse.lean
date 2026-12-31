import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace Reuse
open Module Submodule
variable {X : Type*}

noncomputable def hinge (f : X → ℝ) (x : X) : ℝ := max (f x) 0

/-- A space contains all signed linear readings that are available at this step.
Each new positive part is charged once, regardless of subsequent uses. -/
inductive Available (B : Submodule ℝ (X → ℝ)) : Submodule ℝ (X → ℝ) → ℕ → Prop
  | start : Available B B 0
  | step {V : Submodule ℝ (X → ℝ)} {n : ℕ} (prev : Available B V n)
      (f : X → ℝ) (hf : f ∈ V) : Available B (V ⊔ ℝ ∙ hinge f) (n + 1)

/-- The whole function space survives in one shorter construction. -/
theorem compress {B V : Submodule ℝ (X → ℝ)} [FiniteDimensional ℝ B] {n : ℕ}
    (h : Available B V n) :
    FiniteDimensional ℝ V ∧
      ∃ r ≤ n, finrank ℝ V = finrank ℝ B + r ∧ Available B V r := by
  induction h with
  | start => exact ⟨inferInstance, 0, le_rfl, by simp, .start⟩
  | @step W k _ f hf ih =>
    obtain ⟨fd, r, hr, dim, kept⟩ := ih
    letI := fd
    refine ⟨inferInstance, ?_⟩
    by_cases dep : hinge f ∈ W
    · rw [sup_eq_left.mpr ((span_singleton_le_iff_mem _ _).mpr dep)]
      exact ⟨r, hr.trans (Nat.le_succ _), dim, kept⟩
    · refine ⟨r + 1, Nat.succ_le_succ hr, ?_, .step kept f hf⟩
      have nz : hinge f ≠ 0 := fun eq => dep (eq.symm ▸ W.zero_mem)
      have add := W.finrank_sup_add_finrank_inf_eq (ℝ ∙ hinge f)
      rw [(disjoint_span_singleton_of_not_mem dep).eq_bot, finrank_bot, add_zero,
          finrank_span_singleton nz, dim, Nat.add_assoc] at add
      exact add

#print axioms compress
end Reuse
