import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharedPrices

/-- At the minimum wire price, all report posterior classes on a blank
must have the same mass. The posterior excludes the named class. -/
theorem posterior {d weight : ℝ} (hd : 1 < d)
    (eq : (1-weight)/(d-1) = 1/d) :
    d*weight = 1 := by
  have h1 : d - 1 ≠ 0 := by linarith
  have h2 : d ≠ 0 := by linarith
  have h := (div_eq_div_iff h1 h2).mp eq
  linarith

theorem credit (xy xz y x xyzu xu zu : ℝ)
    (ind : xyzu = xu + zu) :
    (xz - y - xyzu) - ((xy-y)-xu) = (xz-x) - (xy-x) - zu := by
  linarith

theorem product {joint x y hx hy hxy a b c w : ℝ}
    (hj : joint = a+b-hxy)
    (h1 : x = a-hx) (h2 : y = b-hy) (sub : hxy ≤ hx+hy)
    (hw : 0 ≤ w) (hc : 0 ≤ c) :
    w*x+w*y ≤ w*joint+c := by
  have h : x+y ≤ joint := by linarith
  linarith [mul_le_mul_of_nonneg_left h hw]

/-- The bad fraction in each class raised to the number of trials
is union bounded over the words. -/
theorem list {bad bound : ℝ} {k : ℕ}
    (hb : 0 ≤ bad) (h : bad ≤ bound)
    {m : ℝ} (hm : 0 ≤ m) (tail : m*bound^k < 1) :
    m*bad^k < 1 :=
  lt_of_le_of_lt (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hb h k) hm) tail

#print axioms posterior
#print axioms credit
#print axioms product
#print axioms list
end SharedPrices
