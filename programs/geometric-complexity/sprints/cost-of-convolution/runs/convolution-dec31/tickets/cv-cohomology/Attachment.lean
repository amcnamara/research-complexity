import Mathlib.Analysis.Convex.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Avoidance of zero for the straight homotopies in the full boundary diagram. -/
namespace FullBoundary

variable {E F : Type*} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup F] [Module ℝ F]

/-- For the normal interpolation, use the inner product with the second endpoint. -/
theorem sameHalf (l : E →ₗ[ℝ] ℝ) (a b : E) (ha : a ≠ 0)
    (la : 0 ≤ l a) (lb : 0 < l b) {t : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    (1 - t) • a + t • b ≠ 0 := by
  rcases h0.eq_or_lt with eq | pos
  · subst t
    simpa
  intro h
  have hh := congrArg l h
  rw [map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul, map_zero] at hh
  exact (ne_of_gt (add_pos_of_nonneg_of_pos
    (mul_nonneg (sub_nonneg.mpr h1) la) (mul_pos pos lb))) hh

/-- A common hidden direction is never antipodal to an exterior difference. -/
theorem towardKernel (w : E →ₗ[ℝ] F) (v e : E) (hv : w v ≠ 0)
    (he : w e = 0) (e0 : e ≠ 0) {t : ℝ} (ht : t ≤ 1) :
    (1 - t) • v + t • e ≠ 0 := by
  rcases ht.eq_or_lt with eq | lt
  · subst t
    simpa
  intro h
  have hh := congrArg w h
  rw [map_add, map_smul, map_smul, he, smul_zero, add_zero, map_zero] at hh
  exact (smul_ne_zero (ne_of_gt (sub_pos.mpr lt)) hv) hh

/-- On the shell, the visible displacement can turn to the inward radius. -/
theorem inward (K : Set F) (conv : Convex ℝ K) (hO : (0 : F) ∈ K)
    (z v : F) (outside : z ∉ K) (inside : z + v ∈ K)
    {t : ℝ} (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    (1 - t) • v + t • (-z) ≠ 0 := by
  intro eq
  have h := conv inside hO (sub_nonneg.mpr h1) h0 (sub_add_cancel 1 t)
  rw [smul_zero, add_zero, smul_add, sub_smul, one_smul] at h
  rw [smul_neg, ← sub_eq_add_neg, sub_eq_zero] at eq
  rw [eq, sub_add_cancel] at h
  exact outside h

#print axioms sameHalf
#print axioms towardKernel
#print axioms inward
end FullBoundary
