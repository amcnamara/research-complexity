import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReadoutMenu
open MvPolynomial

abbrev Form := MvPolynomial Bool ℝ

/-- Mixed derivatives commute, including on the boundary coefficients. -/
theorem swap (p : Form) (i j : Bool) :
    pderiv i (pderiv j p) = pderiv j (pderiv i p) := by
  induction p using MvPolynomial.induction_on with
  | C c => simp
  | add p q hp hq => simp only [map_add, hp, hq]
  | mul_X p k h =>
    simp only [pderiv_mul, map_add, h, pderiv_X, Pi.single_apply]
    split_ifs <;> simp
    ring

noncomputable def line (a : ℝ) : Form := C (1 - a) * X false + C a * X true

noncomputable def single (a b : ℝ) (p : Form) : Form :=
  line a * pderiv false p + line (1-b) * pderiv true p

/-- Complementing both ends of a single site changes the joint total by
a known first difference of the marginal polynomial. -/
theorem toggle (a b : ℝ) (p q : Form) :
    (line a * p + line (1-b) * q) - (line b * p + line (1-a) * q) =
    C (a-b) * (X true - X false) * (p+q) := by
  simp only [line, map_sub, map_one]
  ring

theorem recover (a b : ℝ) (p : Form) (k : Bool) :
    pderiv k (single a b p) - single a b (pderiv k p) =
    pderiv k (line a) * pderiv false p +
    pderiv k (line (1-b)) * pderiv true p := by
  unfold single
  simp only [map_add, pderiv_mul, swap p k false, swap p k true]
  ring

/-- One step of spatial amplification once the tridiagonal pivot is positive. -/
theorem amplify (s u v t : ℝ) (hs : 0 < s) (hm : s ≤ 2/5)
    (ht : 3/5 ≤ t) (h : s*u = -t*v) :
    3/2 * |v| ≤ |u| := by
  have he := congrArg abs h
  rw [abs_mul, abs_mul, abs_neg, abs_of_pos hs, abs_of_pos (show 0 < t by linarith)] at he
  linarith [mul_le_mul_of_nonneg_right hm (abs_nonneg u),
    mul_le_mul_of_nonneg_right ht (abs_nonneg v)]

#print axioms swap
#print axioms toggle
#print axioms recover
#print axioms amplify
end ReadoutMenu
