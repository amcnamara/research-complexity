import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

namespace UnaryPair

-- A whole walk includes the two steps at its ends.
def diff (b : Bool) : ℤ := if b then 1 else 0

def delta (a b : Bool) : ℤ := diff (a && !b) - diff (!a && b)

theorem localStep : ∀ a b, delta a b = diff a - diff b := by decide

def chain (last : Bool) : Bool → List Bool → ℤ
  | x, [] => delta x last
  | x, y :: ys => delta x y + chain last y ys

theorem chainSum (last first : Bool) (ys : List Bool) :
    chain last first ys = diff first - diff last := by
  induction ys generalizing first with
  | nil => exact localStep _ _
  | cons z zs ih =>
    rw [chain, localStep, ih]
    ring

theorem walk (first : Bool) (ys : List Bool) :
    (2*diff first-1) * chain (!first) first ys = 1 := by
  rw [chainSum]
  cases first <;> decide

-- One signed orientation. The first term adds just one of the two
-- neighbouring literals. The second adds only the initial sign.
theorem pieces : ∀ t x y p : Bool,
    (2*diff t-1) * diff p * (diff x-diff y)
    + (diff t - diff (!t)) * delta x y * diff (!p)
    = (2*diff t-1) * delta x y := by decide

-- At the all-zero switch word, each adjacent difference cancels.
-- r is the value of the raw violation and c its arbitrary coefficient.
def both (r p t x y : Bool) (c : ℤ) : ℤ :=
  diff r * diff p * ((2*diff t-1)*(diff x-diff y)+c)
  + diff r * diff p * ((2*diff (!t)-1)*(diff x-diff y))

theorem cancel (r p t x y : Bool) (c : ℤ) :
    both r p t x y c + both r (!p) t x y c = c * diff r := by
  have comp : ∀ z : Bool, diff (!z) = 1 - diff z := by decide
  unfold both
  rw [comp t, comp p]
  ring

-- First mismatch provides the exact complement of a pattern.
def mismatch : List Bool → ℤ
  | [] => 0
  | x :: xs => diff (!x) + diff x * mismatch xs

theorem partition (xs : List Bool) :
    mismatch xs + (xs.map diff).prod = 1 := by
  induction xs with
  | nil => simp [mismatch]
  | cons x xs ih =>
    simp only [mismatch, List.map_cons, List.prod_cons, add_assoc, ← mul_add, ih]
    cases x <;> decide

#print axioms walk
#print axioms pieces
#print axioms cancel
#print axioms partition
end UnaryPair
