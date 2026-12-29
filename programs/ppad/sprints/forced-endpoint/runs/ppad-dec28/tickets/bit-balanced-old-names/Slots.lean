import Std

namespace BalancedSlots

-- The omitted slots and nongeneric boundary costs are lower order.
-- l excludes slots lacking a unique safe field, or enough clean digits.
theorem switches {m n d j miss b l kept : Nat}
    (fields : 2*n+miss = 4*m+d+j) (few : miss ≤ b)
    (outside : l ≤ miss+d+j+5*b)
    (pairs : 4*m ≤ 2*kept+3*l+4*b)
    (small : 3*n+30*b ≤ 8*m) : 17*b ≤ kept := by omega

-- At most two slots are paid per tail of a fixed read and per common
-- address.  c counts indices with common address, not just images.
theorem masks {m n d j miss b c kept : Nat}
    (fields : 2*n+miss = 4*m+d+j) (few : miss ≤ b)
    (common : 2*m+c ≤ n+b)
    (outside : 4*m ≤ kept+miss+d+2*j+2*c+3*b)
    (small : 3*n+30*b ≤ 8*m) : 50*b ≤ kept := by omega

def D (x y : Bool) := x && !y

-- p picks the changing end of the port pair.
def lo (p t pass : Bool) := if p then t else t && !pass
def hi (p t pass : Bool) := if p then t && pass else false

theorem ports (p t pass x y : Bool) :
    (x = D (lo p t pass) y ∧ y = D x (hi p t pass)) ↔
      ((t = false ∨ pass = true) ∧ x = (p && t) ∧ y = false) := by
  cases p <;> cases t <;> cases pass <;> cases x <;> cases y <;> decide

theorem pay (x t : Bool) (bound : t = false → x = false) :
    D x t = false ∧ D false x = false := by
  cases t
  · simp [D,bound]
  · simp [D]

-- For each index, use at most four extra records when both names are protected.
theorem capacity (ports paid : Nat) (cap : ports ≤ 4)
    (apart : ports+paid=4) : paid ≤ 4 ∧ 4-ports = paid := by omega

#print axioms switches
#print axioms masks
#print axioms ports
#print axioms pay
#print axioms capacity
end BalancedSlots
