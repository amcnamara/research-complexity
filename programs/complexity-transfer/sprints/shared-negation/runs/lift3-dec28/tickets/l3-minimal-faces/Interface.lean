import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators

/-! Gluing even with overlapping test regions. Value none labels the
retained vertices. At those vertices every local solution is read with
the retained assignment substituted. -/
namespace Interfaces

variable {V K T : Type*}

def inside (i j : Option K) : Prop := j = none ∨ j = i

theorem glue (owner : V → Option K) (ok : V → T → Prop)
    (eqBits : V → V → T → T → Prop) (kept : V → V → Prop)
    (cover : ∀ u v, kept u v → ∃ i, inside i (owner u) ∧ inside i (owner v))
    (inactive : ∀ u v, ¬kept u v → ∀ a b, ok u a → ok v b → eqBits u v a b)
    (sectionAt : Option K → V → T)
    (base : ∀ i u, owner u = none → sectionAt i u = sectionAt none u)
    (localOk : ∀ i u, inside i (owner u) → ok u (sectionAt i u))
    (localEdge : ∀ i u v, kept u v → inside i (owner u) → inside i (owner v) →
        eqBits u v (sectionAt i u) (sectionAt i v)) :
    ∃ y : V → T, (∀ u, ok u (y u)) ∧ (∀ u v, eqBits u v (y u) (y v)) := by
  let y u := sectionAt (owner u) u
  have valid : ∀ u, ok u (y u) := fun u => localOk _ u (Or.inr rfl)
  have agree (i : Option K) (u) (hu : inside i (owner u)) : y u = sectionAt i u := by
    unfold y
    rcases hu with h | h
    · rw [h, base i u h]
    · rw [h]
  refine ⟨y, valid, ?_⟩
  intro u v
  by_cases h : kept u v
  · obtain ⟨i, hu, hv⟩ := cover u v h
    rw [agree i u hu, agree i v hv]
    exact localEdge i u v h hu hv
  · exact inactive u v h _ _ (valid _) (valid _)

/-- A witness using one incoming bit forces its slope to vanish.
The two endpoint totals have the same indexing by internal edges. -/
theorem slope {E B : Type*} [Fintype E] [Fintype B] [DecidableEq B]
    (s x : E → ZMod 2) (b : B → ZMod 2) (i : B)
    (orthogonal : (∑ e, s e * x e) + (∑ e, s e * x e) +
        (∑ j, b j * (if i = j then 1 else 0)) = 0) :
    b i = 0 := by
  have twice (a : ZMod 2) : a + a = 0 := by
    rw [← two_mul, show (2 : ZMod 2) = 0 from by decide, zero_mul]
  rw [twice, zero_add] at orthogonal
  simpa [mul_ite] using orthogonal

/-- The partial obligations suffice for one decision. -/
theorem splice {X : Type*} (U V A B G : X → Prop)
    (pos : ∀ x, U x → B x) (neg : ∀ x, V x → ¬ A x)
    (yes : ∀ x, ¬ A x → B x → U x → G x)
    (no : ∀ x, ¬ A x → B x → V x → ¬ G x) (x : X) :
    (U x → A x ∨ (B x ∧ G x)) ∧ (V x → ¬ (A x ∨ (B x ∧ G x))) := by
  constructor
  · intro h
    by_cases a : A x
    · exact Or.inl a
    exact Or.inr ⟨pos _ h, yes _ a (pos _ h) h⟩
  · intro h y
    rcases y with a | ⟨b, g⟩
    · exact neg _ h a
    exact no _ (neg _ h) b h g

#print axioms glue
#print axioms slope
#print axioms splice
end Interfaces
