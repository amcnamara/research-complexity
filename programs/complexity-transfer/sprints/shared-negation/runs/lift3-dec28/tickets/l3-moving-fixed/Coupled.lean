import Mathlib.Data.Set.Lattice
import Mathlib.Data.Nat.Basic

namespace Coupled

/-- The first menu modulo permissions is the three unit
vectors. The second consists of 110, 101 and 111. -/
def first (x y z : Bool) :=
  (x ∧ ¬y ∧ ¬z) ∨ (¬x ∧ y ∧ ¬z) ∨ (¬x ∧ ¬y ∧ z)

theorem seed (x y z a b r s : Bool) (u : first x y z) (v : a ∨ b)
    (h₀ : (r && x) = s) (h₁ : (r && y) = (s && a))
    (h₂ : (r && z) = (s && b)) : r = false ∧ s = false := by
  cases r <;> cases s <;> cases x <;> cases y <;> cases z <;>
    cases a <;> cases b <;> simp_all [first]

/-- For the cyclic choice with a nonzero sum in the omitted
coordinate, the only homogeneous solution is zero. -/
theorem cycle (a b c d : Bool) (ab : a = b) (bc : b = c) (cd : c = d)
    (extra : (a ^^ b ^^ c) = false) :
    a = false ∧ b = false ∧ c = false ∧ d = false := by
  subst a
  subst b
  subst c
  cases d <;> simp_all

/-- A family of directions each in the outside sum survives
the simultaneous intersection and subsequent spanning. -/
theorem permanent {I X : Type} (base : I → Set X)
    (D : ℕ → I → Set X) (outside : (I → Set X) → I → Set X)
    (init : ∀ i, base i ⊆ D 0 i)
    (closed : ∀ i, base i ⊆ outside base i)
    (inc : ∀ A B, (∀ i, A i ⊆ B i) → ∀ i, outside A i ⊆ outside B i)
    (step : ∀ n i, base i ∩ D n i ∩ outside (D n) i ⊆ D (n+1) i) :
    ∀ n i, base i ⊆ D n i := by
  intro n
  induction n with
  | zero => exact init
  | succ n ih =>
    intro i x hx
    exact step _ _ ⟨⟨hx, ih _ hx⟩, inc _ _ ih _ (closed _ hx)⟩

example : (2^38 + 1 + 4816*1201 : ℕ) < 2^40 := by decide
example : 1201 + 1 + 1 ≤ (1206 : ℕ) := by decide

#print axioms seed
#print axioms cycle
#print axioms permanent
end Coupled
