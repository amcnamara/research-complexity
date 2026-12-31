import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Selected steps for the arbitrary-reference test. The spaces below can
be the spaces of restricted functions on any finite column sets. -/
namespace ReferenceMotion

open Module Finset

variable {K E F : Type*} [AddCommGroup K] [Module ℝ K] [FiniteDimensional ℝ K]
  [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]

/-- Restrict a space already read on the parent to the surviving columns.
Independent parent rows disappearing there cost at least their count. -/
theorem lost {I : Type*} [Fintype I] (φ : K →ₗ[ℝ] E) (z : I → K)
    (ind : LinearIndependent ℝ z) (zero : ∀ i, φ (z i) = 0) :
    Fintype.card I + finrank ℝ (LinearMap.range φ) ≤ finrank ℝ K := by
  have sub : Submodule.span ℝ (Set.range z) ≤ LinearMap.ker φ := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    exact LinearMap.mem_ker.mpr (zero i)
  have h := Submodule.finrank_mono sub
  rw [finrank_span_eq_card ind] at h
  simpa [add_comm] using (Nat.add_le_add_left h (finrank ℝ (LinearMap.range φ))).trans
    φ.finrank_range_add_finrank_ker.le

/-- A second compatible answer has the same earlier readings. Its
difference from the true witness represents the wrong block in the kernel. -/
theorem alternative {I : Type*} [Fintype I]
    (past : K →ₗ[ℝ] E) (wrong : K →ₗ[ℝ] F)
    (yes no : I → K) (agree : ∀ i, past (no i) = past (yes i))
    (ind : LinearIndependent ℝ (fun i => wrong (no i) - wrong (yes i))) :
    Fintype.card I + finrank ℝ (LinearMap.range past) ≤ finrank ℝ K := by
  apply lost past (fun i => no i - yes i)
  · apply LinearIndependent.of_comp wrong
    simpa [Function.comp_def] using ind
  · intro i
    simp [agree i]

/-- Adding new basis rows can enlarge an increment by at most their count. -/
theorem enlarge {d d' e e' g : ℕ} (more : d ≤ d') (extra : e' ≤ e + g) :
    e' - d' ≤ e - d + g := by omega

/-- Old rank expenditure telescopes on any one fixed training set. -/
theorem telescope (d gain drop : ℕ → ℕ) (t : ℕ) (init : d 0 = 0)
    (step : ∀ h < t, d (h+1) + drop h ≤ d h + gain h) :
    d t + ∑ h ∈ range t, drop h ≤ ∑ h ∈ range t, gain h := by
  induction t with
  | zero => simp [init]
  | succ t ih =>
    have a := ih (fun h hh => step h (by omega))
    have z := step t (by omega)
    rw [sum_range_succ, sum_range_succ]
    omega

/-- Expected old increments are unchanged by testing the other fair bit. -/
theorem swap (before zero one : ℝ) :
    ((zero-before)+(one-before))/2 = ((one-before)+(zero-before))/2 := by ring

/-- Pairwise intersections suffice for sampling at least half the
expected number of independent witnesses when this number is at most one. -/
theorem sample {w m : ℝ} (hw : 0 ≤ w) (cap : w ≤ m) :
    w*m ≤ 2*(w*m - w*(w-1)/2) := by nlinarith [mul_le_mul_of_nonneg_left cap hw]

/-- The final estimate separates information about new rows from total rank. -/
theorem total {p t m b r g L kept old turn both hit : ℝ}
    (lower : p*t*m-p*g-p*r ≤ 2*kept)
    (cover : kept ≤ old + turn + both + hit)
    (agree : old ≤ 3*p*g) (switched : turn ≤ 4*b)
    (ambig : both ≤ (p+t)*g) (read : hit ≤ 2*m*(1+L*g)+2*b) :
    p*t*m ≤ 12*b+4*m+p*r+(9*p+2*t+4*m*L)*g := by linarith

#print axioms lost
#print axioms alternative
#print axioms enlarge
#print axioms telescope
#print axioms swap
#print axioms sample
#print axioms total
end ReferenceMotion
