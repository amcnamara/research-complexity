import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

namespace HiddenOutput

/-- Only the correct score needs good approximation. Both scores must
    be below the nonpositive parent log mass on arbitrary inputs. -/
theorem guarded {a b x y p : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hs : 1 ≤ a+b) (hx : x ≤ p) (hy : y ≤ p) (hp : p ≤ 0) :
    a*x+b*y ≤ p := by
  calc
    _ ≤ a*p+b*p := add_le_add (mul_le_mul_of_nonneg_left hx ha)
      (mul_le_mul_of_nonneg_left hy hb)
    _ = (a+b)*p := (add_mul _ _ _).symm
    _ ≤ p := by nlinarith

/-- Bound the error even if the small-weight branch has a large loss. -/
theorem branch {a b x y p r d M : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hs : 1 ≤ a+b) (hw : a+b ≤ 1+r) (hp : -M ≤ p)
    (hx : p-x ≤ d) (hy : p-y ≤ M) (hd : 0 ≤ d) (hm : 0 ≤ M)
    (hl : b ≤ r) :
    p-(a*x+b*y) ≤ (1+r)*d + 2*r*M := by
  have h1 : a*(p-x) ≤ (1+r)*d :=
    (mul_le_mul_of_nonneg_left hx ha).trans
      (mul_le_mul_of_nonneg_right (by linarith) hd)
  have h2 := mul_le_mul_of_nonneg_left hy hb
  have h3 := mul_le_mul_of_nonneg_right hl hm
  have h4 := mul_le_mul_of_nonneg_left hp (sub_nonneg.mpr hs)
  have h5 := mul_le_mul_of_nonneg_right hw hm
  linarith

/-- A squared integer defect of at least one suppresses faulty records. -/
theorem suppress {G H J : ℝ} (hg : G ≤ 0) (hh : 1 ≤ H) (hj : 0 ≤ J) :
    Real.exp (G - J*H) ≤ Real.exp (-J) := by
  apply Real.exp_le_exp.mpr
  nlinarith

#print axioms guarded
#print axioms branch
#print axioms suppress
end HiddenOutput
