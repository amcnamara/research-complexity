import Std

namespace OldGates

def gate (a b : Bool) := a && !b

theorem reciprocal (a b x y : Bool) :
    (x = gate a y ∧ y = gate x b) ↔
    ((a = false ∨ b = true) ∧ x = a ∧ y = false) := by
  unfold gate
  cases a <;> cases b <;> cases x <;> cases y <;> decide

theorem read_digit (t d : Bool) :
    gate (t && d) false = (t && d) ∧ gate t (t && !d) = (t && d) := by
  unfold gate
  cases t <;> cases d <;> decide

-- p chooses the negative control. A false active bit means idle.
def required (on r want : Bool) := !on || (r == want)
def a (p on t r want : Bool) := t && (p || !required on r want)
def b (p on t r want : Bool) := t && p && required on r want

theorem active (p on t r want x y : Bool) :
    (x = gate (a p on t r want) y ∧ y = gate x (b p on t r want)) ↔
    ((t = false ∨ required on r want = true) ∧ x = (p && t) ∧ y = false) := by
  rw [reciprocal]
  cases p <;> cases on <;> cases t <;> cases r <;> cases want <;>
    cases x <;> cases y <;> decide

-- The opposite incidence at the lower index and its upper neighbour.
-- 'other' may be any input at the upper positive slot.
theorem extra (p t other x y : Bool) :
    (x = gate (p && t) y ∧ y = gate other (p && t) ∧
      ((p && t) = false → other = false)) →
    x = (p && t) ∧ y = false := by
  unfold gate
  cases p <;> cases t <;> cases other <;> cases x <;> cases y <;> decide

theorem two (u v r : Bool) :
    (required true r u = true ∧ required true r (!v) = true) ↔
    (u ≠ v ∧ r = u) := by
  cases u <;> cases v <;> cases r <;> decide

theorem movement (a b : Bool) :
    gate true false = true ∧ gate false false = false ∧
    gate true true = false ∧ gate false b = false ∧ gate a true = false := by
  unfold gate
  cases a <;> cases b <;> decide

#print axioms reciprocal
#print axioms read_digit
#print axioms active
#print axioms extra
#print axioms two
#print axioms movement
end OldGates
