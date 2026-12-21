import Std
namespace FixedReadout

-- The numerator of the averaged directed Pauli score on a basis column.
def filterSum : List Bool → Int
  | [] => 1
  | x :: xs => filterSum xs + (if x then filterSum xs else -filterSum xs)

theorem column (xs : List Bool) :
    filterSum xs = if xs.all id then (2:Int)^xs.length else 0 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    cases x <;> cases h : xs.all id <;>
      simp [filterSum, ih, h, Int.pow_succ] <;> omega

-- A finite numerator version of the union bound used for diagonal readout.
theorem unionLoss (a d n : Nat) (h : a ≤ d) :
    d^(n+1) ≤ a^(n+1) + (n+1)*(d-a)*d^n := by
  induction n with
  | zero => simp; omega
  | succ n ih =>
    have step := Nat.mul_le_mul_right a ih
    have le := Nat.mul_le_mul_left ((n+1)*(d-a)*d^n) h
    have eq : d^(n+1)*d = d^(n+1)*a + (d-a)*d^(n+1) := by
      rw [Nat.mul_comm (d-a), ← Nat.left_distrib, Nat.add_sub_of_le h]
    rw [Nat.pow_succ d (n+1), eq, Nat.pow_succ a (n+1), Nat.succ_mul (n+1), Nat.add_mul]
    rw [Nat.add_mul] at step
    rw [Nat.mul_assoc ((n+1)*(d-a)) (d^n) d, ← Nat.pow_succ] at le
    rw [← Nat.add_assoc]; exact Nat.add_le_add_right (Nat.le_trans step (Nat.add_le_add_left le _)) _

#print axioms column
#print axioms unionLoss
end FixedReadout
