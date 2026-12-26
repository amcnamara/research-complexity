import Std

namespace HourOneMargin

-- t copies of a seed, m = a+1 weights above zero, G spare ranks.
theorem fits (a t G D : Nat) (ht : 0 < t) (hD : 0 < D) :
    t * (a / D) ≤ G ↔ a / (G / t + 1) < D := by
  rw [Nat.div_lt_iff_lt_mul (Nat.succ_pos _), Nat.mul_comm D]
  rw [← Nat.div_lt_iff_lt_mul hD, Nat.lt_succ_iff, Nat.le_div_iff_mul_le ht, Nat.mul_comm]

theorem charge (a t G : Nat) (ht : 0 < t) :
    (a / (G / t + 1)) * G < t * (a+1) := by
  have hg : G < (G / t + 1) * t := (Nat.div_lt_iff_lt_mul ht).mp (by omega)
  have h := Nat.mul_le_mul_left (a / (G / t + 1)) (Nat.le_of_lt hg)
  rw [← Nat.mul_assoc] at h
  have hb := Nat.mul_le_mul_right t (Nat.div_mul_le_self a (G / t + 1))
  rw [Nat.mul_succ, Nat.mul_comm t a]
  omega

theorem reversePair (x y : Bool) :
    ((! (x || y)) || (y && !(x && y))) = !x ∧
    ((! (x || y)) || (x && !(x && y))) = !y := by
  cases x <;> cases y <;> decide

#print axioms fits
#print axioms charge
#print axioms reversePair
end HourOneMargin
