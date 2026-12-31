import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace IrPair

/-- At a terminal switched by itself, the two predecessor equations
have unequal ratios after choosing the padding. -/
theorem zeroShift (bm bp wm wp dm dp shift : ℝ)
    (lo : dm * bm = shift) (hi : dp * bp = shift)
    (common : dm * wm = dp * wp)
    (different : bp * wm ≠ bm * wp) :
    shift = 0 := by
  have h : shift * (bp * wm - bm * wp) = 0 := by
    rw [mul_sub, sub_eq_zero]
    calc
      shift * (bp * wm) = (dm * wm) * (bm * bp) := by rw [← lo]; ring
      _ = (dp * wp) * (bm * bp) := by rw [common]
      _ = shift * (bm * wp) := by rw [← hi]; ring
  exact (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr different)

#print axioms zeroShift
end IrPair
