import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

namespace InternalRestriction
open Module Submodule

variable {X : Type*}

def hinge (a : X → ℝ) : X → ℝ := fun x => max (a x) 0

/-- One state contains all freely available linear readouts as functions on X. -/
inductive Build (L : Submodule ℝ (X → ℝ)) :
    ℕ → Submodule ℝ (X → ℝ) → Prop
  | raw : Build L 0 L
  | add {n W} (earlier : Build L n W) {a : X → ℝ} (ready : a ∈ W) :
      Build L (n+1) (W ⊔ span ℝ {hinge a})

/-- Any causal witness can be compressed to its dimension over the raw signals.
All of the same readouts, including the scalar, remain available. -/
theorem exactCost {L W : Submodule ℝ (X → ℝ)} [FiniteDimensional ℝ L]
    {n : ℕ} (p : Build L n W) :
    FiniteDimensional ℝ W ∧ ∃ r ≤ n, Build L r W ∧ finrank ℝ W = finrank ℝ L + r := by
  induction p with
  | raw => exact ⟨inferInstance, 0, le_rfl, .raw, rfl⟩
  | @add n U _ a ready ih =>
    obtain ⟨hU, r, small, prior, size⟩ := ih
    by_cases mem : hinge a ∈ U
    · rw [sup_eq_left.mpr ((span_singleton_le_iff_mem _ _).mpr mem)]
      exact ⟨hU, r, Nat.le_succ_of_le small, prior, size⟩
    · refine ⟨inferInstance, r+1, Nat.succ_le_succ small, .add prior ready, ?_⟩
      have eq := U.finrank_sup_add_finrank_inf_eq (span ℝ {hinge a})
      have nz : hinge a ≠ 0 := by
        intro h
        exact mem (h.symm ▸ U.zero_mem)
      rw [(disjoint_span_singleton_of_not_mem mem).eq_bot, finrank_bot, add_zero,
        finrank_span_singleton nz, size, Nat.add_assoc] at eq
      exact eq

/-- The branch test allows arbitrary errors supported on the nonpositive side. -/
theorem flexible (x y : ℝ) :
    max y 0 = max x 0 ↔ (0 < x → y = x) ∧ (x ≤ 0 → y ≤ 0) := by
  constructor
  · intro h
    constructor
    · intro hx
      rw [max_eq_left hx.le] at h
      rcases le_total y 0 with hy | hy
      · rw [max_eq_right hy] at h
        linarith
      · rwa [max_eq_left hy] at h
    · intro hx
      rw [max_eq_right hx] at h
      exact (le_max_left y 0).trans h.le
  · rintro ⟨pos, neg⟩
    rcases lt_or_ge 0 x with hx | hx
    · rw [pos hx]
    · rw [max_eq_right hx, max_eq_right (neg hx)]

#print axioms exactCost
#print axioms flexible

end InternalRestriction
