import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

namespace UnaryGuard

def bit (x : Bool) : ℤ := if x then 1 else 0

def jump (x y : Bool) : ℤ :=
  bit (x && !y) - bit (!x && y)

theorem jump_sub : ∀ x y, jump x y = bit x - bit y := by decide

def walk (last : Bool) : Bool → List Bool → ℤ
  | x, [] => jump x last
  | x, y :: rest => jump x y + walk last y rest

theorem telescope (last first : Bool) (tail : List Bool) :
    walk last first tail = bit first - bit last := by
  induction tail generalizing first with
  | nil => exact jump_sub _ _
  | cons y rest ih =>
    rw [walk, jump_sub, ih]
    ring

-- The terminal bit is the complement of the initial bit.
theorem signedSelector (first : Bool) (tail : List Bool) :
    (2 * bit first - 1) * walk (!first) first tail = 1 := by
  rw [telescope]
  cases first <;> decide

theorem offCenter : ∀ g h : Bool,
    bit (!h) = bit (!g) + bit (g && !h) - bit (!g && h) := by decide

theorem opposite : ∀ g h : Bool,
    bit (g && h) + bit (!g && !h) + bit (g && !h) + bit (!g && h) = 1 := by decide

-- Triples contain signed term weight, term value, and its guard.
abbrev Term := ℤ × ℤ × Bool

def old (p : Term) : ℤ := p.1 * p.2.1

def corrected (h : Bool) (p : Term) : ℤ :=
  let g := p.2.2
  old p * (bit g + bit (!g && h) - bit (g && !h))

theorem correctList (h : Bool) (terms : List Term) :
    (terms.map (corrected h)).sum = (terms.map old).sum * bit h := by
  induction terms with
  | nil => simp
  | cons t l ih =>
    simp only [List.map_cons, List.sum_cons, ih, add_mul]
    have eq : ∀ g h : Bool,
        bit g + bit (!g && h) - bit (g && !h) = bit h := by decide
    simp [corrected, eq]

-- Each off-diagonal branch contributes its indicator. A nonnegative
-- slack on the old identity is now gated by three positive literals.
theorem transport (a b h : Bool) (terms : List Term) (J : ℤ)
    (cert : (terms.map old).sum = 1 + J) :
    bit (!a) * bit (!b) + bit (!a) * bit b + bit a * bit (!b) +
      bit a * bit b * (bit (!h) + (terms.map (corrected h)).sum) =
        1 + bit a * bit b * bit h * J := by
  rw [correctList, cert]
  have comp : ∀ z : Bool, bit (!z) = 1 - bit z := by decide
  rw [comp, comp, comp]
  ring

#print axioms signedSelector
#print axioms offCenter
#print axioms opposite
#print axioms correctList
#print axioms transport

end UnaryGuard
