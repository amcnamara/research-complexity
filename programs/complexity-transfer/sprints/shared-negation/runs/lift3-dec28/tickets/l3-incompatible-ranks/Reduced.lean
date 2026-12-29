import Mathlib.Algebra.Group.Basic

namespace Reduced
variable {G : Type} [AddCommGroup G]

/-- Two feasible assignments in one block that both pass the test
against the other blocks can differ only within their image. -/
theorem cancel (t x y a b : G) (p : t = x + a) (q : t = y + b) :
    x - y = b - a := by
  have e := p.symm.trans q
  rw [sub_eq_sub_iff_add_eq_add]
  rw [add_comm b y]
  exact e

/-- Coincident projected images let one compare two lifts with the
same outside witnesses. A transverse switch difference must vanish. -/
theorem transverse (D S : G → Prop)
    (zero : ∀ z, D z → S z → z = 0)
    (x y c : G) (shared : S (x - y))
    (admitted : D (x + c)) (matchY : y + c = 0) :
    x = y := by
  have e : x + c = x - y := by
    have : c = -y := by
      apply add_left_cancel (a := y)
      rw [matchY, add_neg_cancel]
    rw [this,sub_eq_add_neg]
  rw [e] at admitted
  exact sub_eq_zero.mp (zero _ admitted shared)

/-- Once only the permission direction is undetermined modulo the
remaining blocks, every actual completion has the same address. -/
theorem unique (I : Type) (A : I → G) (inj : Function.Injective A)
    (D : G → Prop) (diff : ∀ a b, D a → D b → D (a-b))
    (free : ∀ i j, D (A i - A j) → A i - A j = 0)
    (i j : I) (a b t : G) (ha : D a) (hb : D b)
    (left : t = A i + a) (right : t = A j + b) :
    i = j := by
  apply inj
  apply sub_eq_zero.mp
  apply free
  rw [cancel t (A i) (A j) a b left right]
  exact diff _ _ hb ha

#print axioms cancel
#print axioms transverse
#print axioms unique
end Reduced
