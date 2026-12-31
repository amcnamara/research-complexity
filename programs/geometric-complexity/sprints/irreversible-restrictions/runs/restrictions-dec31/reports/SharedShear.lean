import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

namespace SharedShear

open Finset Module Submodule
variable {E : Type*} [AddCommGroup E] [Module ℝ E]

noncomputable def move (v : E) (w : E →ₗ[ℝ] ℝ) (t : ℝ) (x : E) :=
  x + (t * w x) • v

theorem inverse (v : E) (w : E →ₗ[ℝ] ℝ) (hv : w v = 0) (t : ℝ) (x : E) :
    move v w (-t) (move v w t x) = x := by
  simp [move, hv, neg_mul, neg_smul]

theorem evaluation (q v : E) (w f : E →ₗ[ℝ] ℝ) (hw : w q = 1)
    (hf : f v = 1) (t : ℝ) : f (move v w t q) = f q + t := by
  simp [move, hw, hf]

-- Equality of kernels determines the values of normalized forms.
theorem normalized (v : E) (f g : E →ₗ[ℝ] ℝ) (hf : f v = 1) (hg : g v = 1)
    (same : ∀ z, f z = 0 → g z = 0) : f = g := by
  ext x
  have h := same (x - f x • v) (by simp [hf])
  simp [hg] at h
  exact (sub_eq_zero.mp h).symm

-- The finite set of normalized values includes zero. One may set b = u = 0
-- to deduce that every moved form is nonzero at the test price.
theorem distinct (a b t u r : ℝ) (gap : a = b ∨ 2*r ≤ |a-b|)
    (ht : |t| < r) (hu : |u| < r) (ne : t ≠ u) : a+t ≠ b+u := by
  intro eq
  rcases gap with h|h
  · exact ne (by linarith)
  · obtain ⟨t1,t2⟩ := abs_lt.mp ht
    obtain ⟨u1,u2⟩ := abs_lt.mp hu
    have lt : |a-b| < 2*r := abs_lt.mpr ⟨by linarith, by linarith⟩
    exact (not_lt_of_ge h) lt

-- A second difference isolates a summand across its own wall.
omit [AddCommGroup E] [Module ℝ E] in
theorem isolate {I : Type*} [Fintype I] (k : I) (f : I → E → ℝ)
    (x y z : E) (alone : ∀ i, i ≠ k → f i x + f i y = 2 * f i z)
    (bend : f k x + f k y ≠ 2 * f k z) :
    (∑ i, f i x) + (∑ i, f i y) ≠ 2 * ∑ i, f i z := by
  intro eq
  have id : (∑ i, (f i x + f i y - 2 * f i z)) =
      f k x + f k y - 2 * f k z := by
    apply sum_eq_single_of_mem k (mem_univ k)
    exact fun i _ hi => sub_eq_zero.mpr (alone i hi)
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, eq, sub_self] at id
  exact bend (sub_eq_zero.mp id.symm)

-- A span of any number of shifted readings stays in the kernel.
variable {F : Type*} [AddCommGroup F] [Module ℝ F]

theorem spanLoss (pi : E →ₗ[ℝ] F) (X : Submodule ℝ E)
    [FiniteDimensional ℝ X] (menu : Set E)
    (flat : ∀ a ∈ menu, pi a = 0) (g : ℕ) (need : g ≤ finrank ℝ (X.map pi)) :
    g + finrank ℝ ↥(X ⊓ span ℝ menu) ≤ finrank ℝ X := by
  have k : span ℝ menu ≤ LinearMap.ker pi :=
    span_le.mpr (fun _ h => LinearMap.mem_ker.mpr (flat _ h))
  have eq := (pi.domRestrict X).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict,
      ← finrank_map_subtype_eq X, map_comap_subtype] at eq
  have lim := finrank_mono (show X ⊓ span ℝ menu ≤ X ⊓ LinearMap.ker pi from
    inf_le_inf le_rfl k)
  omega

-- The same real record inequality at n-1 gives g > M - loss.
theorem record (M g loss shared cost p : ℝ)
    (earlier : M-loss < g) (overlap : g+shared ≤ cost) (cap : cost ≤ M)
    (kept : p ≤ shared) : shared < loss ∧ p < loss := by
  constructor <;> linarith

theorem joint (M g loss Q cost : ℝ)
    (earlier : M-loss < g) (rank : M-Q+g ≤ cost)
    (replay : cost ≤ M-Q+M) :
    0 ≤ 2*M-Q-cost ∧ 2*M-Q-cost < loss := by
  constructor <;> linarith

#print axioms inverse
#print axioms evaluation
#print axioms normalized
#print axioms distinct
#print axioms isolate
#print axioms spanLoss
#print axioms record
#print axioms joint
end SharedShear
