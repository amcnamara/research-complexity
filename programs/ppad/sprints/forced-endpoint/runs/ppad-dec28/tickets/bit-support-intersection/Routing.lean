import Std

/-! A partial bijection with common padding gives raw proposals on
every word. The padding occupies both sides and can contain cycles. -/
namespace Routing

structure Ports (α : Type) where
  out : α → Prop
  inc : α → Prop
  f : α → α
  g : α → α
  next : ∀ x, out x → inc (f x) ∧ g (f x) = x
  prev : ∀ x, inc x → out (g x) ∧ f (g x) = x

variable {α : Type}

-- Extract the two domains and their partial bijection from raw proposals.
def extract (s p : α → α) : Ports α where
  out x := p (s x) = x
  inc x := s (p x) = x
  f := s
  g := p
  next _ h := ⟨congrArg s h, h⟩
  prev _ h := ⟨congrArg p h, h⟩

namespace Ports
open Classical

variable (a : Ports α)

noncomputable def S (x : α) := if a.out x then a.f x else x
noncomputable def P (x : α) := if a.inc x then a.g x else x

theorem out_eq (x : α) : a.P (a.S x) = x ↔ a.out x ∨ ¬ a.inc x := by
  by_cases ho : a.out x
  · have h := a.next x ho
    simp [S, P, ho, h.1, h.2]
  by_cases hi : a.inc x
  · have ne : a.g x ≠ x := fun e => ho (e ▸ (a.prev x hi).1)
    simp [S, P, hi, ho, ne]
  simp [S, P, ho, hi]

theorem inc_eq (x : α) : a.S (a.P x) = x ↔ a.inc x ∨ ¬ a.out x := by
  by_cases hi : a.inc x
  · have h := a.prev x hi
    simp [S, P, hi, h.1, h.2]
  by_cases ho : a.out x
  · have ne : a.f x ≠ x := fun e => hi (e ▸ (a.next x ho).1)
    simp [S, P, hi, ho, ne]
  simp [S, P, ho, hi]

theorem valid (r : α) (ho : a.out r) (hi : ¬ a.inc r) :
    a.P r = r ∧ a.S r ≠ r ∧ a.P (a.S r) = r := by
  have ne : a.f r ≠ r := fun e => hi (e ▸ (a.next r ho).1)
  exact ⟨by simp [P, hi], by simp [S, ho, ne], (a.out_eq r).mpr (.inl ho)⟩

theorem endpoints (x : α) :
    ((a.P (a.S x) = x ∧ a.S (a.P x) ≠ x) ↔ (a.out x ∧ ¬ a.inc x)) ∧
    ((a.S (a.P x) = x ∧ a.P (a.S x) ≠ x) ↔ (a.inc x ∧ ¬ a.out x)) := by
  by_cases ho : a.out x <;> by_cases hi : a.inc x <;>
    simp [Ne, out_eq, inc_eq, ho, hi]

end Ports

#print axioms extract
#print axioms Ports.valid
#print axioms Ports.endpoints

end Routing
