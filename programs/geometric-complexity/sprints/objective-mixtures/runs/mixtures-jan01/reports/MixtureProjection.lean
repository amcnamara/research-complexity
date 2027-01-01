import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureProjection
open Finset

/-- Cauchy's bound for the expected number of vertices preceding their neighbours. -/
theorem early {ι : Type*} (S : Finset ι) (w : ι → ℝ)
    (pos : ∀ i ∈ S, 0 < w i) :
    (S.card : ℝ)^2 ≤ (∑ i ∈ S, w i) * ∑ i ∈ S, (w i)⁻¹ := by
  let b := ∑ i ∈ S, w i
  let n : ℝ := S.card
  have h : 0 ≤ ∑ i ∈ S, (n^2*w i - 2*n*b + b^2*(w i)⁻¹) := by
    apply sum_nonneg
    intro i hi
    have hp := pos i hi
    have he : n^2*w i - 2*n*b + b^2*(w i)⁻¹ = (n*w i - b)^2 / w i := by
      field_simp
      ring
    rw [he]
    exact div_nonneg (sq_nonneg _) hp.le
  rw [sum_add_distrib, sum_sub_distrib, sum_const, nsmul_eq_mul,
    ← mul_sum, ← mul_sum] at h
  change 0 ≤ n^2*b - n*(2*n*b) + b^2*(∑ i ∈ S, (w i)⁻¹) at h
  by_cases hs : S.Nonempty
  · have hb : 0 < b := sum_pos pos hs
    change n^2 ≤ b * ∑ i ∈ S, (w i)⁻¹
    apply le_of_mul_le_mul_left _ hb
    nlinarith
  · simp [not_nonempty_iff_eq_empty.mp hs]

/-- The four tight masks imply one filler difference that is constant off its endpoints. -/
theorem filler (a b x y s ax ay bx by' : ℝ)
    (h₁ : s+a+x+ax = 0) (h₂ : s+a+y+ay = 0)
    (h₃ : s+b+x+bx = 0) (h₄ : s+b+y+by' = 0) :
    ax-bx = ay-by' := by linarith

/-- The pin equations determine the outside linear term and the two cross terms. -/
theorem pins (c a b ab t u v : ℝ)
    (ha : c+a = 0) (hb : c+b = 0) (hp : c+a+b+ab = 0)
    (hu : c+a+t+u = 0) (hv : c+b+t+v = 0) :
    a = -c ∧ b = -c ∧ ab = c ∧ u = -t ∧ v = -t := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- Almost full coefficient rank forces the same defect bound on every free block. -/
theorem block (ambient used visible usedVisible error : ℕ)
    (rank : ambient ≤ used + error)
    (projection : used + visible ≤ ambient + usedVisible) :
    visible ≤ usedVisible + error := by omega

/-- A surjective restriction of the hidden changes kills every supported equation. -/
theorem hidden {ι : Type*} [DecidableEq ι] (S : Finset ι) (c : ι → ℝ)
    (H : (ι → ℝ) → Prop) (onto : ∀ v : ι → ℝ, ∃ d, H d ∧ ∀ i ∈ S, d i = v i)
    (kill : ∀ d, H d → ∑ i ∈ S, c i * d i = 0) (j : ι) (hj : j ∈ S) :
    c j = 0 := by
  obtain ⟨d, hd, eq⟩ := onto (fun i => if i = j then 1 else 0)
  have z := kill d hd
  rw [sum_congr rfl (fun i hi => congrArg (c i * ·) (eq i hi))] at z
  simpa [mul_ite, hj] using z

#print axioms early
#print axioms filler
#print axioms pins
#print axioms block
#print axioms hidden
end MixtureProjection
