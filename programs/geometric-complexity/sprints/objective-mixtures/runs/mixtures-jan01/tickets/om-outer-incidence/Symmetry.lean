import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite identities of symmetry.md. -/
namespace SymmetryContacts

/-- Between two candidate thresholds a single true level cannot block both. -/
theorem distinct {δ ξ r s a b : ℝ} (hξ : 0 < ξ) (ha : 0 < a)
    (hs : ξ*δ ≤ s) (hr : r ≤ δ) (hl : a/2 ≤ r) (hu : s ≤ b)
    (gap : b ≤ ξ*a/4) : False := by
  have h := mul_le_mul_of_nonneg_left (hl.trans hr) hξ.le
  nlinarith [mul_pos hξ ha]

noncomputable def loss (x : ℝ) : ℝ := (x-1)*(x-2)/2

/-- Formal weights need not be positive. -/
theorem integrate {I : Type*} [Fintype I] (h j : I → ℝ)
    (f μ J a b : ℝ)
    (h0 : ∑ i, h i = 1) (h1 : ∑ i, h i * j i = μ)
    (h2 : ∑ i, h i * (j i * (j i - 1) / 2) = J) :
    (∑ i, h i * (loss (f+j i) + (f+j i-1)*a+b)) =
        loss f + (f-1)*(a+μ) + b + J + μ*a := by
  calc
    _ = ∑ i, (h i * (loss f + (f-1)*a+b) + h i * j i * (f-1+a)
        + h i * (j i * (j i-1)/2)) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      unfold loss
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib, ← Finset.sum_mul, h0, h1, h2]
      ring

theorem telescope (x y u v e z : ℝ)
    (hx : x = u+e) (hy : y = v+z) : x*y = u*v + e*y + u*z := by
  rw [hx,hy]
  ring

theorem largeSelf {p q l : ℝ} (hl : 6 ≤ l) (hq : 5*p^2 ≤ 6*q) :
    25/72*(p*l)^2 ≤ q*(l*(l-1)/2) := by
  have h : 5*l^2 ≤ 6*(l*(l-1)) := by nlinarith
  have hn : 0 ≤ q := by nlinarith [sq_nonneg p]
  have h1 := mul_le_mul_of_nonneg_right h hn
  have h2 := mul_le_mul_of_nonneg_right hq (sq_nonneg l)
  linarith

theorem reserve (x : ℝ) : 0 < 1 - 11*x/10 + 25/72*x^2 := by
  nlinarith [sq_nonneg (125*x-198)]

theorem sizes {I : Type*} [Fintype I] (a e : I → ℝ) (f : ℝ) :
    ((∑ i, a i) - ∑ i, e i) * f = ∑ i, (a i-e i)*f := by
  rw [← Finset.sum_sub_distrib, Finset.sum_mul]

theorem slot {u v C h : ℝ} (hc : |v| ≤ C) (hh : |u| * C ≤ h) :
    0 ≤ h-|u| * C ∧ 0 ≤ C+v ∧ 0 ≤ C-v ∧
    h + u*v = (h - |u| * C) + max u 0 * (C+v) + max (-u) 0 * (C-v) := by
  obtain ⟨ha,hb⟩ := abs_le.mp hc
  refine ⟨by linarith,by linarith,by linarith,?_⟩
  rcases le_total 0 u with hu|hu
  · rw [abs_of_nonneg hu,max_eq_left hu,max_eq_right (neg_nonpos.mpr hu)]
    ring
  · rw [abs_of_nonpos hu,max_eq_right hu,max_eq_left (neg_nonneg.mpr hu)]
    ring

#print axioms distinct
#print axioms integrate
#print axioms telescope
#print axioms largeSelf
#print axioms reserve
#print axioms sizes
#print axioms slot
end SymmetryContacts
