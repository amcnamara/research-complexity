import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

namespace AllContinuations
open Module LinearMap

variable {U X : Type} [AddCommGroup U] [AddCommGroup X]
  [Module ℝ U] [Module ℝ X]

/-- The domain is already the span of observed coefficient differences.
    Even a section into a larger ambient space fixes the entire kernel
    under subtraction, after the inclusion into that space. -/
theorem unavoidable {V : Type} [AddCommGroup V] [Module ℝ V]
    (A : U →ₗ[ℝ] X) (i : U →ₗ[ℝ] V) (S : X →ₗ[ℝ] V) :
    (ker A).map i ≤ range (i - S.comp A) := by
  rintro _ ⟨u, hu, rfl⟩
  refine ⟨u, ?_⟩
  simp [mem_ker.mp hu]

/-- A section with image in the observed span attains the bound. -/
theorem optimal [FiniteDimensional ℝ U] (A : U →ₗ[ℝ] X)
    (onto : Function.Surjective A) :
    ∃ S : X →ₗ[ℝ] U, A.comp S = LinearMap.id ∧
      range (LinearMap.id - S.comp A) = ker A ∧
      finrank ℝ X + finrank ℝ (ker A) = finrank ℝ U := by
  have eq := range_eq_top.mpr onto
  obtain ⟨S, h⟩ := A.exists_rightInverse_of_surjective eq
  refine ⟨S, h, le_antisymm ?_ ?_, ?_⟩
  · rintro _ ⟨u, rfl⟩
    have aux : A (S (A u)) = A u := LinearMap.congr_fun h (A u)
    simp [aux]
  · intro u hu
    refine ⟨u, ?_⟩
    simp [mem_ker.mp hu]
  · have k := A.finrank_range_add_finrank_ker
    rw [eq] at k
    simpa using k

/-- At a retained multiplier its incoming coefficient is zero.
    With positive slack the mask is strictly inactive. If the
    masked input is tied the choice is entirely free. -/
theorem mask (f m tag bit : ℝ) (hf : 0 ≤ f) (hm : 0 ≤ m) (ht : 0 ≤ tag)
    (comp : f*m = 0) (pos : 0 < tag ↔ 0 < f)
    (branch : m - tag < 0 → bit = 0) :
    max 0 (m - tag) = m ∧ f*bit = 0 := by
  rcases hf.eq_or_lt with h|h
  · have z : tag = 0 := le_antisymm (le_of_not_gt fun p =>
      (pos.mp p).ne h) ht
    simp [z, ← h, max_eq_right hm]
  · have z := (mul_eq_zero.mp comp).resolve_left h.ne'
    have lt : m - tag < 0 := sub_neg.mpr (z.symm ▸ pos.mpr h)
    rw [max_eq_left lt.le, branch lt, mul_zero, z]
    exact ⟨rfl, rfl⟩

/-- Two different resolutions at the signal and the control are
    permitted when the amplitude is zero. -/
theorem switch (A v left right : ℝ)
    (hit : A = 0 ∧ v = 0 ∨
      left = right ∧ v = A * (2*left - 1)) :
    2*A*left = A+v ∧ -2*A*right = -(A+v) ∧ 2*A*left - 2*A*right = 0 := by
  rcases hit with ⟨rfl, rfl⟩|⟨rfl, h⟩
  · simp
  · constructor
    · linarith
    · constructor <;> linarith

#print axioms unavoidable
#print axioms optimal
#print axioms mask
#print axioms switch
end AllContinuations
