import Mathlib.Data.Nat.Choose.Basic

namespace WitnessOrder

/-- w majority sites and x remaining minority sites. -/
def volume (w x : ℕ) := (w+x).choose x

theorem pos (w x : ℕ) : 0 < volume w x :=
  Nat.choose_pos (Nat.le_add_left _ _)

theorem ratio (w x : ℕ) :
    (x+1) * volume w (x+1) = (w+x+1) * volume w x := by
  unfold volume
  rw [← Nat.add_assoc, Nat.mul_comm (x+1)]
  exact (Nat.succ_mul_choose_eq (w+x) x).symm

theorem marginal (a b x y : ℕ) (h : a ≤ b) (k : x ≤ y) :
    volume a (y+1) * volume b x ≤ volume a y * volume b (x+1) := by
  have cross : (a+y+1) * (x+1) ≤ (y+1) * (b+x+1) := by
    rw [Nat.add_assoc a, Nat.add_assoc b, Nat.add_mul, Nat.mul_add (y+1) b,
      Nat.mul_comm (y+1) b]
    exact Nat.add_le_add_right (Nat.mul_le_mul h (Nat.succ_le_succ k)) _
  apply Nat.le_of_mul_le_mul_left _ (show 0 < (y+1) * (x+1) from Nat.mul_pos (Nat.succ_pos y) (Nat.succ_pos x))
  calc
    _ = ((y+1) * volume a (y+1)) * ((x+1) * volume b x) := by ac_rfl
    _ = ((a+y+1) * (x+1)) * (volume a y * volume b x) := by rw [ratio]; ac_rfl
    _ ≤ ((y+1) * (b+x+1)) * (volume a y * volume b x) := Nat.mul_le_mul_right _ cross
    _ = ((y+1) * volume a y) * ((x+1) * volume b (x+1)) := by rw [ratio]; ac_rfl
    _ = _ := by ac_rfl

/-- Transfer t unqueried minority bits in a single exchange. The target
    begins with at least x unqueried bits, and has the lower majority count. -/
theorem transfer (a b x y t : ℕ) (h : a ≤ b) (k : x ≤ y) :
    volume a (y+t) * volume b x ≤ volume a y * volume b (x+t) := by
  induction t with
  | zero => exact le_rfl
  | succ t ih =>
    have step := marginal a b (x+t) (y+t) h (Nat.add_le_add_right k t)
    apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos (pos a (y+t)) (pos b (x+t)))
    calc
      _ = (volume a (y+t+1) * volume b (x+t)) *
          (volume a (y+t) * volume b x) := by ac_rfl
      _ ≤ (volume a (y+t) * volume b (x+t+1)) *
          (volume a y * volume b (x+t)) := Nat.mul_le_mul step ih
      _ = _ := by ac_rfl

#print axioms marginal
#print axioms transfer
end WitnessOrder
