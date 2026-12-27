import Std

namespace PackedRoles

inductive Role
  | O | U | F | E
  deriving DecidableEq

open Role

def grow : List Role → List Role
  | [] => [E]
  | O :: xs | F :: xs => O :: grow xs
  | U :: xs | E :: xs => U :: F :: F :: grow xs

def layout : Nat → List Role
  | 0 => []
  | j+1 => grow (layout j)

def selected : Role → Bool
  | O | F => false
  | U | E => true

def digits (xs : List Role) := (xs.map selected).count true

/-- Project the actual roles to the selection schedule. -/
def expand : List Bool → List Bool
  | [] => [true]
  | false :: xs => false :: expand xs
  | true :: xs => true :: false :: false :: expand xs

theorem projection (xs : List Role) :
    (grow xs).map selected = expand (xs.map selected) := by
  induction xs with
  | nil => rfl
  | cons x xs ih => cases x <;> simp [grow, selected, expand, ih]

def ends : List Role → Prop
  | [] => False
  | E :: xs => xs = []
  | _ :: xs => ends xs

theorem delimiter (xs : List Role) : ends (grow xs) := by
  induction xs with
  | nil => simp [grow, ends]
  | cons x xs ih => cases x <;> simp [grow, ends, ih]

theorem counts (xs : List Role) :
    (grow xs).length = xs.length + 2 * digits xs + 1 ∧
    digits (grow xs) = digits xs + 1 := by
  induction xs with
  | nil => simp [grow, digits, selected]
  | cons x xs ih =>
    unfold digits at *
    cases x <;> simp [grow, selected, List.count_cons, ih.1, ih.2] <;> omega

theorem shape (j : Nat) : (layout j).length = j^2 ∧ digits (layout j) = j := by
  induction j with
  | zero => simp [layout, digits]
  | succ j ih =>
    rw [layout, (counts _).1, (counts _).2, ih.1, ih.2]
    simp only [Nat.pow_two, Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    simp only [and_true]
    omega

def weight (old side corner : Nat) : Role → Nat
  | O | U => old
  | F => side
  | E => corner

def total (xs : List Role) (old side corner : Nat) :=
  (xs.map (weight old side corner)).sum

/-- One full block per old block. Only old selected blocks buy two new
    sides, and the old corner is treated exactly like a selected block. -/
theorem weights (xs : List Role) (old side corner : Nat) :
    total (grow xs) old side corner =
    xs.length * old + 2 * digits xs * side + corner := by
  induction xs with
  | nil => simp [grow, total, weight, digits]
  | cons x xs ih =>
    unfold total digits at *
    cases x <;>
      simp only [grow, List.map_cons, List.sum_cons, weight, ih, List.length_cons,
                 selected, List.count_cons, reduceCtorEq, ↓reduceIte, Bool.false_eq_true,
                 Nat.succ_mul] <;>
      simp [Nat.mul_add, Nat.add_mul] <;> omega

/-- This is exactly the input to PackedClock.area. -/
theorem capacity (i c q r : Nat) :
    total (layout (i+1)) (c*q^2) (c*(q*r)) (c*r^2) =
    c*(i^2*q^2 + 2*i*(q*r) + r^2) := by
  rw [layout, weights, (shape i).1, (shape i).2, Nat.mul_add c, Nat.mul_add c]
  ac_rfl

/-- Charge every header and all unused payload even on partial sides. -/
theorem physical (i b : Nat) : total (layout (i+1)) b b b = b*(i+1)^2 := by
  rw [layout, weights, (shape i).1, (shape i).2, ← Nat.add_mul, ← Nat.succ_mul,
      Nat.mul_comm _ b]
  congr 1
  simp only [Nat.pow_two, Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
  omega

#print axioms projection
#print axioms delimiter
#print axioms shape
#print axioms capacity
#print axioms physical
end PackedRoles
