import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace IntervalColumns

/-- An arbitrary linear test of the three observations. The coefficients
may include division by the two different class sizes. -/
def obs (a b c i l : ℝ) := a + b * i + c * l

variable (a b c i l d W U V J : ℝ)

/-- Weighted transport at an interior graph split. -/
theorem transport (u : U ≠ 0) (v : V ≠ 0) (j : J ≠ 0) :
    U * (d * W / U) * obs a b c (i-1) l +
    V * (d * W / V) * obs a b c i (l-1) -
    J * (d * W / J) * obs a b c (i-1) (l-1) =
    W * d * obs a b c i l := by
  unfold obs
  field_simp
  ring

/-- On an axis only two receivers are needed. Exchange the coefficients
of the marked counts to treat the reflected axis. -/
theorem axis (u : U ≠ 0) (v : V ≠ 0) :
    U * (2 * d * W / U) * obs a b c (i-1) 0 -
    V * (d * W / V) * obs a b c (i-2) 0 =
    W * d * obs a b c i 0 := by
  unfold obs
  field_simp
  ring

/-- The last three columns of the integer pass have an integral inverse. -/
theorem terminal (A B n u v : ℤ) (x y z : ℝ)
    (total : x + A * y + B * z = n) (left : y = u) (right : z = v) :
    x = ((n - A * u - B * v : ℤ) : ℝ) := by
  subst y z
  push_cast
  linarith

/-- Real repairs using the balanced pair, its neighbor and one point
on the preceding graph layer. T, P, R are the scaled discrepancies. -/
theorem triangle (T P R : ℝ) (u : U ≠ 0) (v : V ≠ 0) (j : J ≠ 0) :
    U * ((R - (l-1) * T) / U) * obs a b c i l +
    V * ((P - i * T) / V) * obs a b c (i+1) (l-1) +
    J * (((i+l) * T - P - R) / J) * obs a b c i (l-1) =
    a * T + b * P + c * R := by
  unfold obs
  field_simp
  ring

/-- Comparing growth of the new fractions with the cost of the lex shadow.
Here the two loss parameters have absorbed the asymptotic errors. -/
theorem shadow (h k k' x y z : ℝ) (rank : k' < h) (sep : k' ≤ k)
    (pos : 0 ≤ y) (growth : h * x ≤ (h-k) * y)
    (deletion : (h-k') * z ≤ h * x) : z ≤ y := by
  apply le_of_mul_le_mul_left _ (sub_pos.mpr rank)
  exact deletion.trans (growth.trans (mul_le_mul_of_nonneg_right
    (sub_le_sub_left sep _) pos))

#print axioms transport
#print axioms axis
#print axioms terminal
#print axioms triangle
#print axioms shadow

end IntervalColumns
