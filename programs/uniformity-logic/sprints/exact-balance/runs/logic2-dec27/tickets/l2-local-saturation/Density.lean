import Std

namespace Saturation

/-- A positive component score in the multiple costs one per component.
    Cancelling the common sheet number gives the order bound. -/
theorem density (n m t w d x y : Int)
    (sheets : 0 < t) (bound : 0 ≤ w) (change : 0 ≤ y)
    (live : n ≤ 2 * m) (isolates : d ≤ 2)
    (copies : t * m ≤ w * (t * (d + 2*x - 2*y))) :
    n ≤ 4 * w * (x + 1) := by
  have h : t * m ≤ t * (w * (d + 2*x - 2*y)) := by
    rw [Int.mul_left_comm t w]
    exact copies
  have size : m ≤ w * (d + 2*x - 2*y) := by
    exact Int.le_of_mul_le_mul_left h sheets
  have a : d + 2*x - 2*y ≤ (x+1)*2 := by omega
  have b := Int.mul_le_mul_of_nonneg_left a bound
  rw [← Int.mul_assoc w (x+1) 2] at b
  rw [Int.mul_assoc 4 w (x+1)]
  omega

#print axioms density
end Saturation
