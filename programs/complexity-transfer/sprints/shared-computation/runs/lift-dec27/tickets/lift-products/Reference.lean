import Std

/-! A reference column reduces charged cubic checks to paths and cycles. -/
namespace LiftProducts.Reference

def parity (x y z : Bool) : Bool := x ^^ y ^^ z
def value (a b c x y z : Bool) : Bool :=
  parity (a && x) (b && y) (c && z)

/-- For a passing reference, the test at the actual mask is even parity
on the changed positions. -/
theorem change (a b c r s t u v w : Bool) :
    value a b c (r ^^ u) (s ^^ v) (t ^^ w) =
      (value a b c r s t ^^ value a b c u v w) := by
  cases a <;> cases b <;> cases c <;>
    cases r <;> cases s <;> cases t <;>
    cases u <;> cases v <;> cases w <;> rfl

/-- If all three positions change, a reference or actual empty star
cannot pass at charge one. Otherwise two nonempty pieces of size
at most two give the two odd checks. -/
theorem split (a b c r s t : Bool)
    (ref : value a b c r s t = true)
    (act : value a b c (!r) (!s) (!t) = true) :
    (r.toNat + s.toNat + t.toNat = 1 ∧
      (!r).toNat + (!s).toNat + (!t).toNat = 2) ∨
    (r.toNat + s.toNat + t.toNat = 2 ∧
      (!r).toNat + (!s).toNat + (!t).toNat = 1) := by
  cases a <;> cases b <;> cases c <;>
    cases r <;> cases s <;> cases t <;> simp_all [value, parity] <;> decide

/-- The split of the even check into two odd checks preserves the
required total and the set of solutions within the reference rows. -/
theorem checks (a b c r s t : Bool)
    (ref : value a b c r s t = true) :
    parity a b c = false ↔
      value a b c r s t = true ∧ value a b c (!r) (!s) (!t) = true := by
  cases a <;> cases b <;> cases c <;>
    cases r <;> cases s <;> cases t <;> simp_all [value, parity]

/-- Move a known boundary bit to the required parity. -/
theorem absorb (a b c d : Bool) :
    parity a b c = d ↔ (a ^^ b) = (d ^^ c) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

#print axioms change
#print axioms split
#print axioms checks
#print axioms absorb
end LiftProducts.Reference
