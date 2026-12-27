/- Integer form of the first-hit second moment charge in scales.md. -/
import Std
namespace Traversal

/-- A first majority at scale a. Unit m is a common multiple of all scales. -/
structure Hit (m : Nat) where
  a : Nat
  copies : Nat
  pos : 1 ≤ a
  bound : a ≤ m
  eq : copies * a = m

variable {m : Nat}

/-- Write the squared orbit mean as u/v. -/
def Good (u v : Nat) (x : Hit m) :=
  9*v ≤ 16*(x.a*u) ∧ 8*(x.a*u) ≤ 25*v

def cost (u v : Nat) (x : Hit m) :=
  x.copies*((x.a*u + 3*v)*(x.a*u + 3*v))

theorem on_hit (u v : Nat) (x : Hit m) (h : Good u v x) :
    cost u v x ≤ m*(40*(u*v)) := by
  let y := x.a*u
  have lo : 9*v ≤ 16*y := h.left
  have hi : 8*y ≤ 25*v := h.right
  have p := Nat.mul_le_mul (show 3*(y + 3*v) ≤ 19*y by omega)
    (show 8*(y + 3*v) ≤ 49*v by omega)
  rw [Nat.mul_mul_mul_comm 3, Nat.mul_mul_mul_comm 19] at p
  have sq : (y+3*v)*(y+3*v) ≤ 40*(y*v) := by omega
  apply Nat.le_trans (Nat.mul_le_mul_left x.copies sq)
  dsimp [y]
  rw [Nat.mul_assoc x.a, Nat.mul_left_comm 40, ← Nat.mul_assoc, x.eq]
  exact Nat.le_refl _

theorem crude_bound (u v : Nat) (x : Hit m) (h : u ≤ v) :
    cost u v x ≤ m*(16*(m*(v*v))) := by
  have a := Nat.mul_le_mul_left x.a h
  have b := Nat.mul_le_mul_right v x.pos
  have c : x.a*u + 3*v ≤ 4*(x.a*v) := by omega
  have p := Nat.mul_le_mul c c
  rw [Nat.mul_mul_mul_comm 4, Nat.mul_mul_mul_comm x.a] at p
  apply Nat.le_trans (Nat.mul_le_mul_left x.copies p)
  rw [Nat.mul_assoc x.a, Nat.mul_left_comm (4*4), ← Nat.mul_assoc, x.eq]
  exact Nat.mul_le_mul_left m (Nat.mul_le_mul_left 16 (Nat.mul_le_mul_right _ x.bound))

/-- Each outcome is charged once. A missed selection costs zero. -/
def charge (u v : Nat) : Option (Hit m) → Nat
  | none => 0
  | some x => cost u v x

def wrong (u v : Nat) : Option (Hit m) → Nat
  | none => 0
  | some x => if 9*v ≤ 16*(x.a*u) ∧ 8*(x.a*u) ≤ 25*v then 0 else 1

theorem aggregate (u v : Nat) (h : u ≤ v) (xs : List (Option (Hit m))) :
    (xs.map (charge u v)).sum ≤
      xs.length * (m*(40*(u*v))) + (xs.map (wrong u v)).sum * (m*(16*(m*(v*v)))) := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    cases x with
    | none => simp only [charge, wrong, Nat.zero_mul]; omega
    | some z =>
      by_cases hz : Good u v z
      · have p := on_hit u v z hz
        unfold Good at hz
        simp only [charge, wrong, if_pos hz, Nat.zero_mul]
        omega
      · have p := crude_bound u v z h
        unfold Good at hz
        simp only [charge, wrong, if_neg hz, Nat.one_mul]
        omega

#print axioms on_hit
#print axioms crude_bound
#print axioms aggregate
end Traversal
