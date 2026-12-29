import Std

namespace TwoBank
/- The same argument runs with time reversed for the other bank.
   x is the stale candidate, y is the freshly read neighbouring bit.
   The auxiliary pair at either end is written by the neighbour. -/
def rails (mask a : Bool) : Bool × Bool := (!mask && !a, !mask && a)

def accepts (r : Bool × Bool) (a : Bool) : Prop :=
  (r.1 = true → a = false) ∧ (r.2 = true → a = true)

theorem ordinary (m n x y : Bool)
    (left : accepts (rails m y) x) (right : accepts (rails n x) y)
    (unmasked : m = false ∨ n = false) : x = y := by
  rcases unmasked with rfl | rfl
  · cases y <;> simp [accepts, rails] at left <;> exact left
  · cases x <;> simp [accepts, rails] at right <;> exact right.symm

-- In an unmasked edge the old and new physical operands agree at this name.
-- At a masked edge the sending marker carries the required old bit c.
theorem force (m n x y old c : Bool)
    (left : accepts (rails m y) x) (right : accepts (rails n x) y)
    (back : x = ((rails n x).2 || (n && c)))
    (keep : m = false ∨ n = false → old = y)
    (marked : m = true → n = true → c = old) : x = old := by
  by_cases h : m = false ∨ n = false
  · exact (ordinary m n x y left right h).trans (keep h).symm
  · have hm : m = true := by cases m <;> simp at h ⊢
    have hn : n = true := by cases n <;> simp at h ⊢
    simpa [rails, hn, marked hm hn] using back

theorem xor_certificate (old fresh fixed claim : Bool)
    (inputs : old = (fresh ^^ fixed))
    (check : fresh = (claim ^^ fixed)) : claim = old := by
  rw [inputs, check]
  cases claim <;> cases fixed <;> rfl

theorem refinement (fresh mask : Bool) :
    (mask = false → (fresh && !mask) = fresh) ∧
    (mask = true → (fresh && !mask) = false) := by
  cases mask <;> simp

theorem swap (a b : Bool) :
    let x := a ^^ b
    let y := b ^^ x
    (x ^^ y, y) = (b, a) := by
  cases a <;> cases b <;> rfl

#print axioms ordinary
#print axioms force
#print axioms xor_certificate
#print axioms refinement
#print axioms swap
end TwoBank
