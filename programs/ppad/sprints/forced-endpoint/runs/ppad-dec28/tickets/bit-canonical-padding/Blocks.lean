import Mathlib.Data.Prod.Basic
import Mathlib.Tactic.Ring

namespace CanonicalBlocks

variable {W A U X : Type}

/-- The anchor projection is a, and u projects to the large untouched block.
    The remaining coordinates contain the free pivots. -/
theorem onlyTail (z : W) (a : W → A) (u : W → U) (S P : W → W) (s p : U → U)
    (sz : S z = z) (pz : P z = z)
    (plant : ∀ w, a (S w) = a z)
    (anchor : ∀ v, a v = a z → a (P v) = a z)
    (succ : ∀ w, a w = a z → u (S w) = s (u w))
    (pred : ∀ v, a v = a z → u (P v) = p (u v))
    (baseS : s (u z) = u z)
    (base : ∀ i, p (s i) = i → i = u z)
    (rest : ∀ v, a v = a z → u v = u z → P v = z) (w : W) :
    P (S w) = w ↔ w = z := by
  constructor
  · intro hw
    have ha : a w = a z := by rw [← hw]; exact anchor _ (plant w)
    have hu : u w = u z := by
      apply base
      rw [← succ w ha, ← pred (S w) (plant w), hw]
    exact hw.symm.trans (rest _ (plant w) (by rw [succ w ha, hu, baseS]))
  · rintro rfl
    rw [sz, pz]

def edge {α : Type} (S P : α → α) (x y : α) := S x = y ∧ P y = x
def both (f : X → X) (g : W → W) (a : X × W) := (f a.1, g a.2)

theorem product (S P : X → X) (s p : W → W) (z : W)
    (sz : s z = z) (pz : p z = z)
    (only : ∀ w, p (s w) = w ↔ w = z) (x y : X) (v w : W) :
    edge (both S s) (both P p) (x, v) (y, w) ↔ edge S P x y ∧ v = z ∧ w = z := by
  simp only [edge, both, Prod.mk.injEq]
  constructor
  · rintro ⟨⟨hxy, hvw⟩, ⟨hyx, hwv⟩⟩
    have h := (only v).mp (by rw [hvw, hwv])
    exact ⟨⟨hxy, hyx⟩, h, by rw [← hvw, h, sz]⟩
  · rintro ⟨⟨hxy, hyx⟩, rfl, rfl⟩
    exact ⟨⟨hxy, sz⟩, ⟨hyx, pz⟩⟩

/-- After deleting three anchors, the pivot block has b coordinates.
    a and c count pinned rows in the other and pivot blocks. -/
theorem rowPrice (u b a c : ℕ) (ha : a ≤ 2*u) (hc : c ≤ 2*b) :
    (2*u-a) + (2*b-c) + 6 = 2*(u+b+3)-(a+c) := by omega

end CanonicalBlocks
#print axioms CanonicalBlocks.onlyTail
#print axioms CanonicalBlocks.product
#print axioms CanonicalBlocks.rowPrice
