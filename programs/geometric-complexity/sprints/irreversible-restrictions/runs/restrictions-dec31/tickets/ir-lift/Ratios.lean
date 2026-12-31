import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Real.Basic
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A single finite list works for all later choices of the projection vector.
   Intersect all possible failure kernels in parallel, dropping dimension
   at each step. See section 2 of polygon.md. -/
namespace LiftRatios

open Module Polynomial

variable {E G : Type} [AddCommGroup E] [Module ℝ E]
  [FiniteDimensional ℝ E] [Finite G]

theorem samples (A : G → ℝ → E →ₗ[ℝ] ℝ)
    (roots : ∀ g x, (∃ t, A g t x ≠ 0) → Set.Finite {t | A g t x = 0})
    (n : ℕ) (ι : Type) [Finite ι] (S : ι → Submodule ℝ E)
    (dim : ∀ i, finrank ℝ (S i) ≤ n) (lo : ℝ) :
    ∃ ts : List ℝ, ts.length = n ∧ ts.Pairwise (· < ·) ∧
      (∀ t ∈ ts, lo < t) ∧
      ∀ i, ∀ x ∈ S i, x ≠ 0 → ∃ t ∈ ts,
        ∀ g, A g t x = 0 → ∀ u, A g u x = 0 := by
  classical
  induction n generalizing ι lo with
  | zero =>
    refine ⟨[], rfl, by simp, by simp, ?_⟩
    intro i x hx ne
    rw [Submodule.finrank_eq_zero.mp (Nat.eq_zero_of_le_zero (dim i))] at hx
    exact (ne (by simpa using hx)).elim
  | succ n ih =>
    let J := {ig : ι × G // ∃ x ∈ S ig.1, ∃ u, A ig.2 u x ≠ 0}
    have wit : ∀ j : J, ∃ x ∈ S j.val.1, ∃ u, A j.val.2 u x ≠ 0 :=
      fun j => j.property
    choose y hy nz using wit
    have fin : Set.Finite (⋃ j : J, {t | A j.val.2 t (y j) = 0}) :=
      Set.finite_iUnion fun j => roots _ _ (nz j)
    obtain ⟨b, hb⟩ := fin.bddAbove
    obtain ⟨t, ht⟩ := exists_gt (max b lo)
    have step : ∀ j : J, A j.val.2 t (y j) ≠ 0 := by
      intro j h
      exact (not_le_of_gt (lt_of_le_of_lt (le_max_left _ _) ht))
        (hb (Set.mem_iUnion.mpr ⟨j, h⟩))
    let U : J → Submodule ℝ E := fun j => S j.val.1 ⊓ LinearMap.ker (A j.val.2 t)
    have drop : ∀ j, finrank ℝ (U j) ≤ n := by
      intro j
      have dec : finrank ℝ (U j) < finrank ℝ (S j.val.1) := by
        apply lt_of_not_ge
        intro bad
        have h : U j = S j.val.1 := Submodule.eq_of_le_of_finrank_le inf_le_left bad
        have hu : y j ∈ U j := h.symm ▸ hy j
        exact step j (LinearMap.mem_ker.mp hu.2)
      exact Nat.le_of_lt_succ (lt_of_lt_of_le dec (dim j.val.1))
    obtain ⟨ts, len, sorted, above, works⟩ := ih J U drop t
    have hlo := lt_of_le_of_lt (le_max_right _ _) ht
    refine ⟨t :: ts, by simp [len], List.pairwise_cons.mpr ⟨above, sorted⟩, ?_, ?_⟩
    · intro s hs
      rcases List.mem_cons.mp hs with rfl | h
      · exact hlo
      exact lt_trans hlo (above _ h)
    intro i x hx ne
    by_cases ok : ∀ g, A g t x = 0 → ∀ u, A g u x = 0
    · exact ⟨t, List.mem_cons_self, ok⟩
    push_neg at ok
    obtain ⟨g, zero, u, hit⟩ := ok
    let j : J := ⟨(i, g), x, hx, u, hit⟩
    obtain ⟨s, hs, clean⟩ := works j x ⟨hx, LinearMap.mem_ker.mpr zero⟩ ne
    exact ⟨s, List.mem_cons_of_mem _ hs, clean⟩

theorem ratios (a b c : G → E →ₗ[ℝ] ℝ) :
    ∃ ts : List ℝ, ts.length = finrank ℝ E ∧ ts.Pairwise (· < ·) ∧
      (∀ t ∈ ts, 0 < t) ∧ ∀ x : E, x ≠ 0 → ∃ t ∈ ts,
        ∀ g, a g x + t * b g x + t^2 * c g x = 0 →
          a g x = 0 ∧ b g x = 0 ∧ c g x = 0 := by
  let A : G → ℝ → E →ₗ[ℝ] ℝ := fun g t => a g + t • b g + t^2 • c g
  have roots : ∀ g x, (∃ t, A g t x ≠ 0) → Set.Finite {t | A g t x = 0} := by
    intro g x h
    let p : ℝ[X] := C (a g x) + X * C (b g x) + X^2 * C (c g x)
    have ev : ∀ t : ℝ, eval t p = A g t x := by
      intro t
      simp [p, A]
      ring
    have ne : p ≠ 0 := by
      obtain ⟨t, ht⟩ := h
      intro hp
      apply ht
      rw [← ev t, hp, eval_zero]
    exact (finite_setOf_isRoot ne).subset fun t ht => (ev t).trans ht
  obtain ⟨ts, len, sorted, pos, good⟩ :=
    samples A roots (finrank ℝ E) Unit (fun _ => ⊤) (by simp) 0
  refine ⟨ts, len, sorted, pos, ?_⟩
  intro x ne
  obtain ⟨t, ht, test⟩ := good () x Submodule.mem_top ne
  refine ⟨t, ht, ?_⟩
  intro g hit
  have h := test g (by simpa [A] using hit)
  have h0 := h 0
  have h1 := h 1
  have h2 := h (-1)
  simp [A] at h0 h1 h2
  exact ⟨h0, by linarith, by linarith⟩

#print axioms samples
#print axioms ratios

end LiftRatios
