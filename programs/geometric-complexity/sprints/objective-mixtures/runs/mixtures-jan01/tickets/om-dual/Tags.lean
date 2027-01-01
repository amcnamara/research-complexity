import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/- Scalar computations in a quadratic reading that vanishes on selected masks.
   B_ij denotes a pair coefficient throughout. -/
namespace MixtureTags

/-- Given a pin P and two mode bits M,N with at most one active,
    tightness on P, PM, PN, PMN forces B_MN = 0. -/
theorem mode_cross (c P M N PM PN MN : ℝ)
    (hp : c-P = 0) (ha : c-P-M+PM = 0) (hb : c-P-N+PN = 0)
    (hd : c-P-M-N+PM+PN+MN = 0) : MN = 0 := by
  linarith

/-- U,V store opposite literals. The two comparison masks
    differ by mode M alone, with other mode crosses zero. -/
theorem tag (c M U V UV MU MV MY other : ℝ)
    (hp : c-U-V+UV = 0) (hm : c-U-V-M+UV+MU+MV = 0)
    (hd : -M+MY+MV+other = 0) (ho : other = 0) : MY = MU := by
  linarith

/-- Two equal mode-anchor pair readings, the second anchor always off.
    M and P are distinct labels set to one on the restricted words. -/
theorem invisible (c M P X Y MX MY PY MP : ℝ)
    (he : MX = MY) (hm : c-M = 0) (hp : c-P = 0)
    (hx : c-M-X+MX = 0)
    (hpy : c-P-Y+PY = 0) (hmp : c-M-P+MP = 0)
    (ha : c-M-P-Y+MP+MY+PY = 0) : X = 0 := by
  linarith

/-- An anchor Z and its complement V carry a pair product.
    Tightness also identifies the pair reading on the two inputs. -/
theorem product_reading (c X Y Z V P ZV PZ PV XV YV XY : ℝ)
    (hp : c-P = 0) (hpz : c-P-Z+PZ = 0) (hpv : c-P-V+PV = 0)
    (hv : c-Z-V+ZV = 0) (hz : c-P-Z-V+PZ+PV+ZV = 0)
    (hx : c-X-V+XV = 0) (hy : c-Y-V+YV = 0)
    (hxy : c-X-Y-V+XY+XV+YV = 0) : XY = Z := by
  linarith

/-- The three product masks really are tight. -/
theorem product_masks (x y : ℝ)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    let v := 1-x*y
    (x+v = 1 ∨ x+v = 2) ∧ (y+v = 1 ∨ y+v = 2) ∧
      (x+y+v = 1 ∨ x+y+v = 2) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> norm_num

/-- The base ties the refined face. A perturbation constant on
    face differences up to the same reading orders the face the same way. -/
theorem common_point (x y t u d e : ℝ) (hxy : x = y)
    (hu : t-u = d) (hd : 0 ≤ d) (he : 0 ≤ e) :
    (1-e)*y+e*u ≤ (1-e)*x+e*t := by
  nlinarith [mul_nonneg he hd]

#print axioms mode_cross
#print axioms tag
#print axioms invisible
#print axioms product_reading
#print axioms product_masks
#print axioms common_point

end MixtureTags
