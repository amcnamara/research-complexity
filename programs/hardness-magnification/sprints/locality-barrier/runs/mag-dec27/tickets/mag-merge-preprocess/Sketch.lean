import Std

namespace Sketch

/-- Counts on A for two rows of common weight w. The common ordered
    sample of t positions hits A exactly h times. Distances to the
    sample estimate are recorded after multiplication by t. -/
theorem combine (w x y t h error : Nat) (yBound : y ≤ w)
    (cx : t*x ≤ w*h+error) (cy : w*h ≤ t*y+error) :
    t*(x+(w-y)) ≤ t*w+2*error := by
  have drop := Nat.mul_le_mul_left t yBound
  rw [Nat.mul_add, Nat.mul_sub]
  omega

/-- Multiplicative error applied on a path following one of the
    two equal-weight children. -/
inductive Reach (t e base : Nat) : Nat → Nat → Prop
  | initial (w : Nat) (h : w ≤ base) : Reach t e base 0 w
  | move {k w v : Nat} (a : Reach t e base k w)
      (b : t*v ≤ (t+e)*w) : Reach t e base (k+1) v

theorem path {t e base k w : Nat} (h : Reach t e base k w) :
    t^k*w ≤ (t+e)^k*base := by
  induction h with
  | initial w h => simpa using h
  | @move k w v old step ih =>
    rw [Nat.pow_succ, Nat.mul_assoc, Nat.pow_succ, Nat.mul_comm ((t+e)^k),
      Nat.mul_assoc]
    refine Nat.le_trans (Nat.mul_le_mul_left _ step) ?_
    rw [← Nat.mul_assoc, Nat.mul_comm (t^k), Nat.mul_assoc]
    exact Nat.mul_le_mul_left _ ih

#print axioms combine
#print axioms path
end Sketch
