import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.Data.Set.Finite.Range
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

namespace WinnerTransfer

variable {X Y W : Type*}

/-- For finite scores, all secondary maximizers on the primary winning set
    remain tied, and every loser loses strictly for every large scale. -/
theorem refineScores [Finite X] (p q : X → ℝ) (a b : ℝ)
    (hp : ∀ i, p i ≤ a) (hq : ∀ i, p i = a → q i ≤ b) :
    ∃ M : ℝ, ∀ m > M, ∀ i,
      m * p i + q i ≤ m * a + b ∧
      (m * p i + q i = m * a + b ↔ p i = a ∧ q i = b) := by
  let cut (i : X) := (q i - b) / (a - p i)
  obtain ⟨M, hM⟩ := (Set.finite_range cut).bddAbove
  refine ⟨M, fun m hm i => ?_⟩
  rcases (hp i).eq_or_lt with hi | hi
  · have hs := hq i hi
    rw [hi]
    exact ⟨add_le_add_left hs _, by simp⟩
  · have hc : cut i < m := lt_of_le_of_lt (hM (Set.mem_range_self i)) hm
    have ht := (div_lt_iff₀ (sub_pos.mpr hi)).mp hc
    have hl : m * p i + q i < m * a + b := by linarith
    exact ⟨hl.le, iff_of_false hl.ne (fun h => hi.ne h.1)⟩

variable [AddCommGroup W] [Module ℝ W]

/-- Primary and separating prices vanish on all shadow scores. Every
    requested vector of attainable shadow scores is still attained under
    the exact two-way target tie. Y need not be finite. -/
theorem transfer [Finite X] (P : W →ₗ[ℝ] (X → ℝ)) (Q : W →ₗ[ℝ] (Y → ℝ))
    (x y : X) (w s : W)
    (hw : ∀ i, P w i ≤ P w x ∧ (P w i = P w x ↔ i = x ∨ i = y))
    (hs : P s x ≠ P s y) (hwQ : Q w = 0) (hsQ : Q s = 0) (v : W) :
    ∃ u, Q u = Q v ∧ ∀ i, P u i ≤ P u x ∧ (P u i = P u x ↔ i = x ∨ i = y) := by
  let c := (P v x - P v y) / (P s x - P s y)
  let q := v - c • s
  have tie : P q x = P q y := by
    have hc : c * (P s x - P s y) = P v x - P v y :=
      div_mul_cancel₀ _ (sub_ne_zero.mpr hs)
    simp only [q, map_sub, map_smul, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    linarith
  have hq : ∀ i, P w i = P w x → P q i = P q x := by
    intro i h
    rcases (hw i).2.mp h with rfl | rfl
    · rfl
    · exact tie.symm
  obtain ⟨M, hM⟩ := refineScores (P w) (P q) (P w x) (P q x)
    (fun i => (hw i).1) (fun i h => (hq i h).le)
  let m := M + 1
  have hm : M < m := lt_add_one M
  refine ⟨m • w + q, ?_, fun i => ?_⟩
  · simp [q, hwQ, hsQ]
  · simp only [map_add, map_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    refine ⟨(hM m hm i).1, ?_⟩
    rw [(hM m hm i).2, ← (hw i).2]
    exact ⟨And.left, fun h => ⟨h, hq i h⟩⟩

#print axioms refineScores
#print axioms transfer

end WinnerTransfer
