import Std

namespace MeanStability

/-- Truncated fall capacity below the chosen budget, in integer units. -/
theorem step (q : Nat) : 2^q - 1 ≤ q * 2^q := by
  cases q with
  | zero => decide
  | succ r =>
    rw [Nat.succ_mul]
    exact Nat.le_trans (Nat.sub_le _ _) (Nat.le_add_left _ _)

theorem ratio (q j : Nat) (h : q ≤ j) :
    j * (2^q - 1) ≤ q * (2^j - 1) := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step j h ih =>
    have one : 2^j ≥ 1 := Nat.pow_pos (by decide)
    have sub : 2^q ≤ 2^j := Nat.pow_le_pow_right (by decide) h
    have prod := Nat.mul_le_mul_left q sub
    have base := step q
    have eq : 2^(j+1) - 1 = (2^j - 1) + 2^j := by rw [Nat.pow_succ]; omega
    rw [Nat.succ_mul, eq, Nat.mul_add]
    omega

theorem low (q h : Nat) (big : 3 ≤ h) (lt : q < h) :
    4*h*(2^q-1) ≤ 3*q*(2^h-1) := by
  have cmp := ratio q (h-1) (by omega)
  have a := Nat.mul_le_mul_right (2^q - 1) (show 4*h ≤ 6*(h-1) by omega)
  have sub : 2^(h-1) ≥ 1 := Nat.pow_pos (by decide)
  have twice : 2 * (2^(h-1)-1) ≤ 2^h-1 := by
    have eq : 2^h = 2^(h-1)*2 :=
      calc
        _ = 2^(h-1+1) := by rw [Nat.sub_add_cancel (show 1 ≤ h by omega)]
        _ = _ := Nat.pow_succ _ _
    omega
  have b := Nat.mul_le_mul_left q twice
  rw [Nat.mul_assoc 6] at a
  rw [Nat.mul_left_comm q 2] at b
  rw [Nat.mul_assoc 3]
  omega

/-- After multiplying through by a common denominator, pi is H times
    high mass, x is H times the required advantage net of slack, and
    w is the excess charge. -/
theorem stability (pi x w lowCost over loss : Int)
    (l : 0 ≤ lowCost) (t : 0 ≤ over) (e : 0 ≤ loss)
    (identity : w = lowCost + over + pi - x)
    (test : 4*x ≤ 4*pi - 4*loss + 3*lowCost) :
    lowCost + 4*over + 4*loss ≤ 4*w ∧ x - 3*w ≤ pi ∧ pi ≤ x+w := by
  omega

end MeanStability
#print axioms MeanStability.step
#print axioms MeanStability.ratio
#print axioms MeanStability.low
#print axioms MeanStability.stability
