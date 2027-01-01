import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local estimates for quantitative transfer between score spread and a cube margin.
The comparison graph and the assumed separator are inputs. -/
namespace SpreadTransfer
open Finset

theorem excess (u w l h z : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hw : l ≤ w) (hw' : w ≤ h)
    (hz : z ≤ h*u) (hz' : z ≤ w-l*(1-u)) (a : Bool) :
    z - w*u ≤ (h-l)*(if a then 1-u else u) := by
  cases a
  · simp only [Bool.false_eq_true, ↓reduceIte]
    nlinarith [mul_nonneg (sub_nonneg.mpr hw) hu]
  · simp only [↓reduceIte]
    nlinarith [mul_nonneg (sub_nonneg.mpr hw') (sub_nonneg.mpr hu')]

theorem exclude (loss tol score gap d a b : ℝ)
    (hl : loss ≤ -gap + a*d) (ht : tol ≤ b*d)
    (hv : score ≤ 0) (he : 0 ≤ loss + tol + score) :
    gap ≤ (a+b)*d := by linarith

/-- An interior lift with output zero or one at the true graph forces small
    distance from that same endpoint even at a positive objective gap. -/
theorem digit (m z b s g : ℝ) (hz : z ≤ b) (hc : m-z ≤ s-b)
    (v : Bool) (hb : if v then s-b ≤ g else b ≤ g) :
    (if v then m-z else z) ≤ g := by
  cases v <;> simp only [Bool.false_eq_true, ↓reduceIte] at hb ⊢
  · exact hz.trans hb
  · exact hc.trans hb

theorem activation {I : Type} [Fintype I] (v : I → ℝ)
    (a s error C scale d : ℝ) (hC : 0 ≤ C)
    (hs : s-error ≤ scale) (hd : ∑ i, v i ≤ d*error)
    (ha : scale-C*(∑ i, v i) ≤ a) :
    s-(1+C*d)*error ≤ a := by
  linarith [mul_le_mul_of_nonneg_left hd hC]

theorem absorb (loss s omega gap delta A B H : ℝ)
    (hg : 0 ≤ gap) (hd : 0 < delta) (hd' : delta ≤ 1)
    (ha : s-A*gap ≤ omega) (ha' : 0 ≤ A) (hb : delta*omega ≤ B*gap)
    (hl : -loss ≤ H*s) (hh : 0 ≤ H) :
    0 ≤ loss + (H*(A+B)/delta)*gap := by
  have hs : delta*s ≤ (A+B)*gap := by
    have aux := mul_le_mul_of_nonneg_left ha hd.le
    have aux' := mul_le_mul_of_nonneg_right hd' (mul_nonneg ha' hg)
    linarith
  have aux := mul_le_mul_of_nonneg_left hs hh
  have aux' := mul_le_mul_of_nonneg_left hl hd.le
  rw [div_mul_eq_mul_div, add_comm, ← neg_le_iff_add_nonneg, le_div_iff₀ hd]
  linarith

#print axioms excess
#print axioms exclude
#print axioms digit
#print axioms activation
#print axioms absorb
end SpreadTransfer
