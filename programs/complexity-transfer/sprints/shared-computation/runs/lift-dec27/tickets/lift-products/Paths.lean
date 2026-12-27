import Std

/-! Local certificates for paths in the absence sets of the two players. -/
namespace LiftProducts.Paths

def odd (a b c : Bool) : Bool := a ^^ b ^^ c

/-- An even absence triple OR another triple with two marked edges
of different membership necessarily has odd union. -/
theorem crossing (a b c z : Bool) (even : odd a b c = false) (ne : a ≠ b) :
    odd (a || true) (b || true) (c || z) = true := by
  cases a <;> cases b <;> cases c <;> cases z <;> simp_all [odd]

/-- An odd second triple with a marked edge outside the even first
triple also has odd union. -/
theorem witness (a b c v w : Bool) (even : odd a b c = false) (off : a = false)
    (second : odd true v w = true) :
    odd (a || true) (b || v) (c || w) = true := by
  cases a <;> cases b <;> cases c <;> cases v <;> cases w <;> simp_all [odd]

/-- The residual parity equation used at the exceptional vertices. -/
theorem residual (a b c u v w : Bool) :
    odd (a || u) (b || v) (c || w) =
      (odd a b c ^^ odd (!a && u) (!b && v) (!c && w)) := by
  cases a <;> cases b <;> cases c <;> cases u <;> cases v <;> cases w <;> rfl

/-- Mismatch descends to one of the two intervals. -/
theorem halves (x y left mid right : Bool) (bad : (x ^^ y) ≠ (left ^^ right)) :
    x ≠ (left ^^ mid) ∨ y ≠ (mid ^^ right) := by
  revert bad
  cases x <;> cases y <;> cases left <;> cases mid <;> cases right <;> decide

#print axioms crossing
#print axioms witness
#print axioms residual
#print axioms halves
end LiftProducts.Paths
