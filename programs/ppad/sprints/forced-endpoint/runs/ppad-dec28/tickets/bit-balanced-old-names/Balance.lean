import Std

namespace BalancedControls

-- Each u,v uses X_u and X_w in S. In P both use Y_u and Y_v.
-- S_w uses X_v and X_w, P_w uses Y_v and one external name.
def block (d u v w a b c : Bool) : Prop :=
  a = (u && w) ∧ b = (u && w) ∧ c = (v && w) ∧
  u = (a && !b) ∧ v = (a && !b) ∧ w = (b && d)

theorem zero (d u v w a b c : Bool) :
    block d u v w a b c ↔
    u = false ∧ v = false ∧ w = false ∧
    a = false ∧ b = false ∧ c = false := by
  unfold block
  cases d <;> cases u <;> cases v <;> cases w <;>
    cases a <;> cases b <;> cases c <;> decide

-- A padding cycle has both maps x_i XOR x_(i+1).
theorem padding {I : Type} (s : I → I) (onto : ∀ i, ∃ j, s j = i)
    (x y : I → Bool)
    (f : ∀ i, y i = (x i ^^ x (s i))) (g : ∀ i, x i = (y i ^^ y (s i))) :
    ∀ i, x i = false ∧ y i = false := by
  have base : ∀ j, x j = false := by
    intro j
    obtain ⟨u,rfl⟩ := onto j
    obtain ⟨v,rfl⟩ := onto u
    have h := g v
    rw [f v, f (s v)] at h
    have cancel (a b c : Bool) (hh : a = ((a ^^ b) ^^ (b ^^ c))) : c = false := by
      revert hh
      cases a <;> cases b <;> cases c <;> decide
    exact cancel _ _ _ h
  intro i
  exact ⟨base i, by rw [f,base,base];rfl⟩

def gate (a b : Bool) := a && !b
-- A bank cell is t times its parity. The other selected cell with
-- the complementary parity can be masked at either column.
theorem exchange (t e : Bool) :
    gate (t && e) false = (t && e) ∧ gate t (t && !e) = (t && e) ∧
    gate (t && e) t = false ∧ gate (t && !e) t = false ∧
    gate false (t && e) = false ∧ gate false (t && !e) = false := by
  cases t <;> cases e <;> decide

theorem flag (t e g : Bool) :
    ((t && e) ^^ (t && g)) = (t && (e ^^ g)) := by
  cases t <;> cases e <;> cases g <;> decide

-- Two rows see complementary pairs at red. Move the first name only.
theorem motion (x : Bool) :
    gate (!x) false = (!x) ∧ gate x true = false ∧
    gate true x = (!x) ∧ gate false (!x) = false := by
  cases x <;> decide

#print axioms zero
#print axioms padding
#print axioms exchange
#print axioms flag
#print axioms motion
end BalancedControls
