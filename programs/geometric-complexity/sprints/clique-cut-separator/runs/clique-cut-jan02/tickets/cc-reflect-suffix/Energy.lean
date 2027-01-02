import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixEnergy

/-- After a Gram selection of 2h² readings, the missing energy
exceeds the allowed energy by a relative gap at least 1/(2h+1). -/
theorem gap (h : ℝ) (hh : 1 ≤ h) :
    (2*h+1)*(2*h^2*h) ≤ 2*h*((h+1)*(2*h^2-h+1)) := by
  linarith

/-- The Rayleigh bound remains informative after averaging columns.
U and V are energies at missing and observed points divided by
the common lower scale. -/
theorem ray (q w b U V : ℝ)
    (hw : w ≤ 1) (hb : b ≤ 1) (hu : w ≤ U) (hv : V ≤ b*(1-w))
    (hq : 0 ≤ q) (hq' : q ≤ 1) (cmp : (1-q)*U ≤ (1+q)*V) :
    w-b*(1-w) ≤ q := by
  have left := mul_le_mul_of_nonneg_left hu (sub_nonneg.mpr hq')
  have right := mul_le_mul_of_nonneg_left hv (show 0 ≤ 1+q by linarith)
  have ub : w + b*(1-w) ≤ 1 := by
    linarith [mul_le_mul_of_nonneg_right hb (sub_nonneg.mpr hw)]
  linarith [mul_le_mul_of_nonneg_left ub hq]

/-- A large diagonal entry forces a large mean square by the
coefficient bound, with no assumption about the other missing entries. -/
theorem force (v w m h e : ℝ) (hv : 0 ≤ v) (den : 0 ≤ m-h+1)
    (bound : (m-h+1)*w ≤ h) (cauchy : e^2 ≤ w*v) :
    (m-h+1)*e^2 ≤ h*v := by
  calc
    _ ≤ (m-h+1)*(w*v) := mul_le_mul_of_nonneg_left cauchy den
    _ = ((m-h+1)*w)*v := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right bound hv

/-- The dense row restriction transfers the trace bound. -/
theorem dense (M d D n r : ℝ) (hd : 0 < d) (h : d ≤ D)
    (cmp : (M-1)*d ≤ n*D) (tr : n ≤ r^2*d^2) : M-1 ≤ r^2*D^2 := by
  have hD := le_trans hd.le h
  have c := mul_le_mul_of_nonneg_right tr hD
  have k := le_trans cmp c
  have lhs : M-1 ≤ r^2*(d*D) := by
    apply le_of_mul_le_mul_right _ hd
    calc
      _ ≤ r^2*d^2*D := k
      _ = r^2*(d*D)*d := by ring
  rw [sq D]
  exact le_trans lhs (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_right h hD) (sq_nonneg r))

#print axioms gap
#print axioms ray
#print axioms force
#print axioms dense
end SuffixEnergy
