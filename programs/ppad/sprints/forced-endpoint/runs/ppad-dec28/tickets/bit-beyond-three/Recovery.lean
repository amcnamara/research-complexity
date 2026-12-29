import Mathlib.Data.Nat.Basic

namespace Matched

/-- Select any changed digit as x. Pad unused digits with the same zero.
    Total parity implies exactly one other change. -/
theorem twoChanges (x y z a b c : Bool) (changed : x ≠ a)
    (total : ((x ^^ y) ^^ z) = ((a ^^ b) ^^ c)) :
    (y ≠ b ∧ z = c) ∨ (z ≠ c ∧ y = b) := by
  cases x <;> cases y <;> cases z <;> cases a <;> cases b <;>
    cases c <;> simp_all

/-- Rename the other change y. The column of x must contain y as well. -/
theorem column (x y a b fixed same : Bool) (changed : x ≠ a)
    (parity : ((x ^^ (same && y)) ^^ fixed) =
              ((a ^^ (same && b)) ^^ fixed)) :
    same = true := by
  cases same
  · cases x <;> cases a <;> cases fixed <;> simp_all
  · rfl

/-- For two changes in distinct rows, the one remaining digit cannot
    block the change at both OR outputs. -/
theorem rows (x y z a b r s : Bool) (dx : x ≠ a) (dy : y ≠ b)
    (disjoint : (r && s) = false)
    (first : (x || (r && z)) = (a || (r && z)))
    (second : (y || (s && z)) = (b || (s && z))) : False := by
  cases r <;> cases s <;> simp_all

/-- Two nonzero words can have identical mixed readouts on four
    positions while the one-bit all-zero predicate is still determined. -/
def lines (x y z w : Bool) : Bool × Bool × Bool × Bool × Bool :=
  (x || z, y || w, x ^^ y, z, w)

theorem collision :
    lines false false true true = lines true true true true := by decide

theorem product (x y z w : Bool) :
    ((x || z) || (y || w)) = false ↔
    x = false ∧ y = false ∧ z = false ∧ w = false := by
  cases x <;> cases y <;> cases z <;> cases w <;> decide

/-- A tested data proposal and the reverse or forward copy guard. -/
theorem guard (v g : Bool) :
    (g = (v && !g)) ↔ (v = false ∧ g = false) := by
  cases v <;> cases g <;> decide

/-- Select the owners of all outside first splits at the same time. -/
theorem enlarged (n w h d : ℕ) (few : 3*n ≤ d) (next : w ≤ 2*n)
    (recover : n+w ≤ d → n+w ≤ w+h) : n ≤ h := by
  have := recover (by omega)
  omega

/-- The term loss is the surplus allowed by the multigraph count.
    A terminal port need not correspond to a different physical output. -/
theorem shared (m g s ports u a two b excess loss : ℕ)
    (terminals : ports ≤ s)
    (allPins : m ≤ a + ports)
    (slots : m + g + excess + u = 2*g + ports)
    (outgoing : 2*a + b ≤ excess + two)
    (graph : two ≤ b + ports + loss) :
    3*m + u ≤ g + 4*s + loss := by omega

theorem masked (m g s u loss : ℕ)
    (bound : 3*m + u ≤ g + 4*s + loss)
    (contacts : m ≤ u + s) :
    4*m ≤ g + 5*s + loss := by omega

#print axioms twoChanges
#print axioms column
#print axioms rows
#print axioms collision
#print axioms product
#print axioms guard
#print axioms enlarged
#print axioms shared
#print axioms masked
end Matched
