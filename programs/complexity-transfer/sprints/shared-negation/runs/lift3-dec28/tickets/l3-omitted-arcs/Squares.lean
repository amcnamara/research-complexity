import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Order.Interval.Finset.Nat

namespace OmittedSquares

abbrev Word := ℕ → Prop
def clear (w : Word) (i : ℕ) : Word := fun h => h ≠ i ∧ w h

def Valid (S : Word → Prop) (i j : ℕ) : Prop :=
  ∀ x y, S x → S y → x j → ¬ y j → (∀ h, h < i → (x h ↔ y h)) →
    (∀ h, h < j → (¬ x h ∧ y h ↔ h = i)) → False

/-- Two marked middles sharing the same upper vertex and label would
differ only in which later first endpoint is cleared. The earlier
such word has an alternative with a one at its matched endpoint. -/
theorem upperCollision (S : Word → Prop) (i j l : ℕ)
    (ij : i < j) (il : i < l) (rule : Valid S i j)
    (base : Word) (hi : base i) (zero : ¬ base j)
    (later : S (clear base l))
    (flip : ∃ x, S x ∧ x j ∧ ∀ h, h < j → (x h ↔ clear base i h)) :
    False := by
  obtain ⟨x,sx,one,agree⟩ := flip
  apply rule x (clear base l) sx later one (fun h => zero h.2)
  · intro h before
    rw [agree h (by omega)]
    exact ⟨fun a => ⟨by omega, a.2⟩, fun a => ⟨by omega, a.2⟩⟩
  · intro h before
    rw [agree h before]
    constructor
    · rintro ⟨miss,_,used⟩
      exact by_contra fun ne => miss ⟨ne,used⟩
    · intro eq
      subst h
      exact ⟨fun a => a.1 rfl, by omega, hi⟩

/-- At either end, separate squares charged to the same other edge
are distinguished by their original middle label. -/
theorem oneEnd {Q Y : Type} (s : Finset Q) (y : Q → Y) (f : Y → ℕ)
    (recover : ∀ u ∈ s, ∀ v ∈ s, y u = y v → u = v)
    (separate : ∀ u ∈ s, ∀ v ∈ s, f (y u) = f (y v) → y u = y v)
    (I : Finset ℕ) (hit : ∀ u ∈ s, f (y u) ∈ I) :
    s.card ≤ I.card := by
  apply Finset.card_le_card_of_injOn (fun u => f (y u)) hit
  intro u hu v hv eq
  exact recover u hu v hv (separate u hu v hv eq)

/-- First charge equality to the edge from the lower vertex. On the
other side the original middle must have strictly smaller value. -/
theorem edgeCapacity {Q Y : Type} (low high : Finset Q) (y : Q → Y) (f : Y → ℕ)
    (a b : ℕ) (down : b ≤ a)
    (lowRecover : ∀ u ∈ low, ∀ v ∈ low, y u = y v → u = v)
    (lowSep : ∀ u ∈ low, ∀ v ∈ low, f (y u) = f (y v) → y u = y v)
    (highRecover : ∀ u ∈ high, ∀ v ∈ high, y u = y v → u = v)
    (highSep : ∀ u ∈ high, ∀ v ∈ high, f (y u) = f (y v) → y u = y v)
    (first : ∀ u ∈ low, b ≤ f (y u) ∧ f (y u) ≤ a)
    (second : ∀ u ∈ high, b ≤ f (y u) ∧ f (y u) < a) :
    low.card + high.card ≤ 2*(a-b)+1 := by
  have h1 := oneEnd low y f lowRecover lowSep (Finset.Icc b a)
    (fun u hu => Finset.mem_Icc.mpr (first u hu))
  have h2 := oneEnd high y f highRecover highSep (Finset.Ico b a)
    (fun u hu => Finset.mem_Ico.mpr (second u hu))
  rw [Nat.card_Icc] at h1
  rw [Nat.card_Ico] at h2
  omega

#print axioms upperCollision
#print axioms oneEnd
#print axioms edgeCapacity
end OmittedSquares
