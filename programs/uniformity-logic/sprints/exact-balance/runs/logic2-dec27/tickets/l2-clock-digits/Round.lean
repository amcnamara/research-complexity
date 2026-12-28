import Std

/-! The open cut permits small slope errors. Scale rational values by d. -/
namespace ClockDigits

def rounded (d x a : Int) : Prop := -2*d < 3*(d*a-x) ∧ 3*(d*a-x) ≤ d

theorem third (d x : Int) (hd : 0 < d) :
    rounded d x ((3*x+d)/(3*d)) := by
  have e := Int.emod_add_ediv (3*x+d) (3*d)
  have lo := Int.emod_nonneg (3*x+d) (show 3*d ≠ 0 by omega)
  have hi := Int.emod_lt_of_pos (3*x+d) (show 0 < 3*d by omega)
  rw [Int.mul_assoc] at e
  unfold rounded
  omega

theorem digits (d x y a b : Int) (hd : 0 < d)
    (ha : rounded d x a) (hb : rounded d y b)
    (h : d ≤ y-x ∧ y-x ≤ 6*d) : 1 ≤ b-a ∧ b-a ≤ 6 := by
  unfold rounded at ha hb
  constructor
  · apply Classical.byContradiction
    intro hbad
    have h₀ := Int.mul_le_mul_of_nonneg_left (show b ≤ a by omega) (show 0 ≤ d by omega)
    omega
  · apply Classical.byContradiction
    intro hbad
    have h₁ := Int.mul_le_mul_of_nonneg_left (show a+7 ≤ b by omega) (show 0 ≤ d by omega)
    rw [Int.mul_add, Int.mul_comm d 7] at h₁
    omega

theorem scaled (d z : Int) (hd : 0 < d)
    (h : -2*d < d*z ∧ d*z < 3*d) : -1 ≤ z ∧ z ≤ 2 := by
  constructor
  · apply Classical.byContradiction
    intro hbad
    have hl := Int.mul_le_mul_of_nonneg_left (show z ≤ -2 by omega) (show 0 ≤ d by omega)
    rw [Int.mul_comm d (-2)] at hl
    omega
  · apply Classical.byContradiction
    intro hbad
    have hu := Int.mul_le_mul_of_nonneg_left (show 3 ≤ z by omega) (show 0 ≤ d by omega)
    rw [Int.mul_comm d 3] at hu
    omega

theorem double (d x y a b : Int) (hd : 0 < d)
    (ha : rounded d x a) (hb : rounded d y b)
    (he : -d ≤ 3*(2*x-y) ∧ 3*(2*x-y) ≤ d) :
    -1 ≤ 2*a-b ∧ 2*a-b ≤ 2 := by
  apply scaled d _ hd
  unfold rounded at ha hb
  rw [Int.mul_sub, ← Int.mul_assoc, Int.mul_comm d 2, Int.mul_assoc]
  omega

theorem divide (d x y a b : Int) (hd : 0 < d)
    (ha : rounded d x a) (hb : rounded d y b)
    (he : -d ≤ 3*(x-3*y) ∧ 3*(x-3*y) ≤ d) :
    -1 ≤ a-3*b ∧ a-3*b ≤ 2 := by
  apply scaled d _ hd
  unfold rounded at ha hb
  rw [Int.mul_sub, ← Int.mul_assoc, Int.mul_comm d 3, Int.mul_assoc]
  omega

#print axioms third
#print axioms digits
#print axioms double
#print axioms divide

end ClockDigits
