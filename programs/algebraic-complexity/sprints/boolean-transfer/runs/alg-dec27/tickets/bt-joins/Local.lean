import Std

/-!
Arithmetic for comparing odd-degree graphs and matchings.
The path calculation uses the actual Boolean labels of the vertices.
The final estimate takes as input the two scaled expectation bounds.
-/
namespace OddCutTransfer

def bit (a b : Bool) : Nat := if a = b then 0 else 1

def triangle (a b c : Bool) : Nat :=
  if a = c ∧ a ≠ b then 2 else 0

theorem step : ∀ a b c, bit a b + bit b c = bit a c + triangle a b c := by
  decide

def lastBit (b : Bool) : List Bool → Bool
  | [] => b
  | c :: tail => lastBit c tail

def crossings (b : Bool) : List Bool → Nat
  | [] => 0
  | c :: tail => bit b c + crossings c tail

def savings (a b : Bool) : List Bool → Nat
  | [] => 0
  | c :: tail => triangle a b c + savings a c tail

theorem shortcut (a b : Bool) (xs : List Bool) :
    bit a b + crossings b xs = bit a (lastBit b xs) + savings a b xs := by
  induction xs generalizing b with
  | nil => rfl
  | cons c tail ih =>
    rw [crossings, lastBit, savings]
    have h := step a b c
    have g := ih c
    omega

/-- In each triple, ij or a pair from ij to the named leaf must occur.
The latter three counts together cannot exceed two. -/
theorem forced_pair (ij p q r : Nat) (h : ij+p = 1) (k : ij+q = 1)
    (l : ij+r = 1) (budget : p+q+r ≤ 2) : ij = 1 := by
  omega

def square (f : Bool → Bool → Int) : Int :=
  f false false + f false true + f true false + f true true

def line (f : Bool → Int) : Int := f false + f true

def star (a b c d : Bool) : Int :=
  let k := bit a b + bit a c + bit a d
  if k = 3 then 1 else if k = 1 then -1 else 0

def metric (a b c : Bool) : Int :=
  if bit a b + bit a c = 2 then 1 else -1

/-- Sum the star test over the two unpinned positions. -/
theorem star_pins : ∀ a b : Bool,
    square (fun i j => star a b i j) ≤ 0 ∧
    square (fun i j => star a i b j) ≤ 0 ∧
    square (fun i j => star a i j b) ≤ 0 ∧
    square (fun i j => star i a b j) ≤ 0 ∧
    square (fun i j => star i a j b) ≤ 0 ∧
    square (fun i j => star i j a b) ≤ 0 := by
  decide

theorem metric_pins : ∀ a b : Bool,
    line (fun i => metric a b i) ≤ 0 ∧
    line (fun i => metric a i b) ≤ 0 ∧
    line (fun i => metric i a b) ≤ 0 := by
  decide

/-- Clear a common denominator. h is the scaled number of copies,
mass the scaled product of the multiplier and the number of copies.
No integrality of the matching law is used in the hand proof. -/
theorem gap (unit h mass a high low : Nat)
    (small : a ≤ unit) (enough : 12*unit ≤ mass)
    (upper : low + mass ≤ h + 3*unit)
    (lower : 3*h + unit ≤ high + mass + a + 2*unit) :
    3*low + mass ≤ high := by
  omega

#print axioms step
#print axioms shortcut
#print axioms forced_pair
#print axioms star_pins
#print axioms metric_pins
#print axioms gap
end OddCutTransfer
