import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Arithmetic in (23)–(26). Rounding is on determinants, never on the law. -/
namespace RobustCut
open Finset

/-- D, D0 are real and rounded Gram determinants. F0 is the rounded
bordered determinant with the sign in the text. e bounds each determinant
error. The separation of twice e from D*(1-rho) is eventual in (22). -/
theorem residual (D rho norm e : ℝ) (D0 F0 : ℤ)
    (errD : |D-D0| ≤ e) (errF : |D*rho-F0| ≤ e)
    (sep : 2*e < D*(1-rho))
    (nrm : D*(1-norm) ≤ 1/4) :
    1/4 ≤ D*(norm-rho) := by
  obtain ⟨dl,dh⟩ := abs_le.mp errD
  obtain ⟨fl,fh⟩ := abs_le.mp errF
  have less : (F0 : ℝ) < D0 := by linarith
  have ilt : F0 < D0 := by exact_mod_cast less
  have unit : (F0 : ℝ)+1 ≤ D0 := by exact_mod_cast (show F0+1 ≤ D0 by omega)
  linarith

/-- The discarded indices have at most an eighth of the stated mass.
The last two identities are both sums with signed projections. -/
theorem retain {I : Type*} [Fintype I] (c a : I → ℝ) (drop : I → Prop)
    [DecidablePred drop] (N delta : ℝ) (pn : 0 < N) (pd : 0 < delta)
    (nn : ∀ i, 0 ≤ c i) (total : ∑ i, c i ≤ N)
    (lost : ∑ i, (if drop i then c i else 0) ≤ N*delta/8)
    (first : ∑ i, c i * a i = N*delta)
    (second : ∑ i, c i * (a i)^2 = N*delta) :
    ∃ i, ¬drop i ∧ delta/2 ≤ a i := by
  by_contra none
  have bound (i : I) : c i * a i ≤ c i * (a i)^2 / 4 +
      (if drop i then c i else 0) + c i * (delta/2) := by
    by_cases h : drop i
    · rw [if_pos h]
      have p := mul_nonneg (nn i) (sq_nonneg (a i - 2))
      have q := mul_nonneg (nn i) pd.le
      linarith
    · rw [if_neg h]
      have l : a i < delta/2 := lt_of_not_ge (fun he => none ⟨i,h,he⟩)
      have p := mul_le_mul_of_nonneg_left l.le (nn i)
      have q := mul_nonneg (nn i) (sq_nonneg (a i))
      linarith
  have h := sum_le_sum (s := univ) (fun i _ => bound i)
  simp only [sum_add_distrib, div_eq_mul_inv, ← sum_mul, first, second] at h
  simp only [← div_eq_mul_inv] at h
  linarith [mul_le_mul_of_nonneg_right total pd.le, mul_pos pn pd]

theorem next (D delta a dist r : ℝ)
    (pos : 0 < D) (pd : 0 < delta) (gap : 1/4 ≤ D*delta)
    (kept : delta/2 ≤ a) (cauchy : a^2 ≤ delta*dist)
    (short : dist ≤ 64*r*D) :
    1/16 ≤ D*dist ∧ 64*r*(D*dist) ≤ (64*r*D)^2 := by
  have sq : (delta/2)^2 ≤ a^2 := by nlinarith
  have lo : delta/4 ≤ dist := by
    apply le_of_mul_le_mul_left _ pd
    linarith
  have rp : 0 ≤ 64*r := by
    by_contra! hn
    linarith [mul_neg_of_neg_of_pos hn pos]
  constructor
  · linarith [mul_le_mul_of_nonneg_left lo pos.le]
  · linarith [mul_le_mul_of_nonneg_left short (mul_nonneg rp pos.le)]

-- f is the number of signed entries gained by a perfect row over
-- the ceiling. E bounds total shortfall, u is retained noncut mass.
theorem change (M f E beta u total p actual new : ℝ)
    (nf : 0 ≤ f) (nb : 0 ≤ beta)
    (lo : M-E ≤ total) (hi : total ≤ M+f*beta-u)
    (one : p-E ≤ actual) (rest : M-p-E ≤ total-actual)
    (edit : |new-actual| ≤ beta+u) :
    u ≤ E+f*beta ∧ |new-p| ≤ 2*(E+(f+1)*beta) := by
  obtain ⟨l,h⟩ := abs_le.mp edit
  have prod := mul_nonneg nf nb
  refine ⟨by linarith, abs_le.mpr ⟨?_,?_⟩⟩ <;> linarith

#print axioms residual
#print axioms retain
#print axioms next
#print axioms change
end RobustCut
