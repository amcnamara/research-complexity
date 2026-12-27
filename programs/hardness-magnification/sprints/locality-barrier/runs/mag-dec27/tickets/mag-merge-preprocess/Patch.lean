import Std

namespace Patch

/-- A list of column loads. The additive form avoids truncated subtraction. -/
def total : List Nat → Nat
  | [] => 0
  | x :: xs => x + total xs

def ordered : List Nat → Nat
  | [] => 0
  | x :: xs => x * (x - 1) + ordered xs

private theorem term (x m : Nat) :
    2*m*x ≤ x*(x-1) + x + m*m := by
  have sq : x*(x-1) + x = x*x := by
    cases x with
    | zero => rfl
    | succ x => simp [Nat.mul_succ]
  rw [sq]
  rcases Nat.le_total m x with h|h
  · obtain ⟨z,rfl⟩ := Nat.exists_eq_add_of_le h
    rw [Nat.mul_add, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm z m,
      Nat.mul_assoc 2, Nat.mul_assoc 2]
    omega
  · obtain ⟨z,rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm z x, Nat.mul_assoc]
    omega

theorem tangent (xs : List Nat) (m : Nat) :
    2*m*total xs ≤ ordered xs + total xs + xs.length*(m*m) := by
  induction xs with
  | nil => simp [ordered, total]
  | cons x xs ih =>
    rw [ordered, total, List.length_cons, Nat.succ_mul xs.length, Nat.mul_add (2*m)]
    have := term x m
    omega

/-- Choose m below the observed average and at least two. -/
theorem columns (xs : List Nat) (m : Nat)
    (enough : xs.length*m ≤ total xs) (size : 2 ≤ m) :
    xs.length*m*(m-1) ≤ ordered xs := by
  have a := tangent xs m
  have b := Nat.mul_le_mul_right (m+m-1) enough
  have c : 2*m*total xs = total xs * (m+m-1) + total xs := by
    rw [Nat.mul_comm _ (total xs), Nat.two_mul]
    conv => rhs; rhs; rw [← Nat.mul_one (total xs)]
    rw [← Nat.mul_add, Nat.sub_add_cancel (by omega)]
  rw [c] at a
  rw [show m+m-1 = (m-1)+m by omega, Nat.mul_add, Nat.mul_assoc xs.length m m] at b
  rw [show m+m-1 = (m-1)+m by omega] at a
  omega

/-- A direction maximizing the number of pairs in the translation count.
    The caller supplies the double-count identity for paired locations. -/
theorem best (xs : List Nat) (m k h : Nat)
    (enough : xs.length*m ≤ total xs) (size : 2 ≤ m)
    (mass : ordered xs ≤ 2*(k-1)*h) :
    xs.length*m*(m-1) ≤ 2*(k-1)*h :=
  Nat.le_trans (columns xs m enough size) mass

#print axioms tangent
#print axioms columns
#print axioms best
end Patch
