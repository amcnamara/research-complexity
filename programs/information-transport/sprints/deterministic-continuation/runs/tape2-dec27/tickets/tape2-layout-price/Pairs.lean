import Std

namespace TagPrice

def squares : List Nat → Nat
  | [] => 0
  | x :: xs => x*x + squares xs

def pairs : List Nat → Nat
  | [] => 0
  | x :: xs => x*(x-1) + pairs xs

theorem split (xs : List Nat) : squares xs = pairs xs + xs.sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have step : x*x = x*(x-1)+x := by
      cases x with
      | zero => rfl
      | succ x =>
        rw [Nat.succ_sub_one]
        exact Nat.mul_succ _ _
    rw [squares, pairs, List.sum_cons, step, ih]
    omega

theorem twice (x y : Nat) : x*y + x*y ≤ x*x + y*y := by
  have aux : ∀ a b : Nat, a ≤ b → a*b + a*b ≤ a*a + b*b := by
    intro a b h
    obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm c a]
    omega
  rcases Nat.le_total x y with h | h
  · exact aux _ _ h
  · rw [Nat.mul_comm x y, Nat.add_comm (x*x)]
    exact aux _ _ h

theorem oneRow (x : Nat) (ys : List Nat) :
    x*ys.sum + x*ys.sum ≤ ys.length*(x*x) + squares ys := by
  induction ys with
  | nil => simp [squares]
  | cons y ys ih =>
    have := twice x y
    rw [List.sum_cons, Nat.mul_add, List.length_cons, Nat.succ_mul, squares]
    omega

theorem allRows (xs ys : List Nat) :
    xs.sum*ys.sum + xs.sum*ys.sum ≤ ys.length*squares xs + xs.length*squares ys := by
  induction xs with
  | nil => simp [squares]
  | cons x xs ih =>
    have := oneRow x ys
    rw [List.sum_cons, Nat.add_mul, List.length_cons, Nat.succ_mul, squares,
        Nat.mul_add]
    omega

theorem collisions (xs : List Nat) (enough : 2*xs.length ≤ xs.sum) :
    xs.sum*xs.sum ≤ 2*xs.length*pairs xs := by
  have h := allRows xs xs
  rw [split, Nat.mul_add] at h
  have := Nat.mul_le_mul_right xs.sum enough
  rw [Nat.mul_assoc] at this
  rw [Nat.mul_assoc]
  omega

#print axioms split
#print axioms collisions
end TagPrice
