import Mathlib.Data.Fintype.Basic

namespace Inactive

variable {V : Type} (edge : V → V → Prop)

/-- A low end or a low continuation with a checked successor.
The only escape from the current label except a loop goes to a
label already proved blocked. -/
inductive Blocked : V → Prop
  | turn (v a : V) (ne : v ≠ a)
      (out : ∀ w, edge v w → w = v ∨ w = a)
      (stay : ∀ w, edge a w → w = a) : Blocked v
  | next (v u : V) (out : ∀ w, edge v w → w = v ∨ w = u)
      (tail : Blocked u) : Blocked v

variable {edge}

theorem fixed (σ : V → V) (inj : Function.Injective σ)
    (allowed : ∀ v, edge v (σ v)) {v : V} (low : Blocked edge v) : σ v = v := by
  induction low with
  | turn v a ne out stay =>
    rcases out _ (allowed v) with h | h
    · exact h
    · exact (ne (inj (h.trans (stay _ (allowed a)).symm))).elim
  | next v u out _ ih =>
    rcases out _ (allowed v) with h | h
    · exact h
    · exact h.trans (inj (h.trans ih.symm)).symm

/-- The start record has no loop. Either of its two targets is
forced to match itself. Applies even with repeated continuation labels. -/
theorem noMatch {r a p : V} (nr : r ≠ a) (np : r ≠ p)
    (out : ∀ w, edge r w → w = a ∨ w = p)
    (stay : ∀ w, edge a w → w = a) (tail : Blocked edge p) :
    ¬ ∃ σ : V → V, Function.Injective σ ∧ ∀ v, edge v (σ v) := by
  rintro ⟨σ, inj, ok⟩
  rcases out _ (ok r) with h | h
  · exact nr (inj (h.trans (stay _ (ok a)).symm))
  · exact np (inj (h.trans (fixed σ inj ok tail).symm))

/-- Input order includes all inactive sites. The endpoint map need
not be surjective. True minima have one chosen member per pair.
Each false maximum omits one whole pair and nothing else. -/
theorem extremes {I Z : Type} (e : I → Bool → Z) (f : (Z → Prop) → Prop)
    (inc : ∀ x y, (∀ j, x j → y j) → f x → f y)
    (yes : ∀ c : I → Bool, f (fun j => ∃ i, e i (c i) = j))
    (no : ∀ i, ¬ f (fun j => ∀ b, e i b ≠ j)) (x : Z → Prop) :
    f x ↔ ∀ i, ∃ b, x (e i b) := by
  constructor
  · intro hx i
    by_contra h
    apply no i
    refine inc x _ ?_ hx
    rintro j hj b rfl
    exact h ⟨b, hj⟩
  · intro good
    obtain ⟨c, hc⟩ := Classical.axiomOfChoice good
    apply inc _ x _ (yes c)
    rintro j ⟨i, rfl⟩
    exact hc i

/-- With only one pair left free a frozen vector cannot give
a constant or a wire on that pair. -/
theorem remainingPair {W : Type} (g : Bool → Bool → W)
    (slot : W → Bool → Bool → Bool) (v : W)
    (restore : ∀ a b, slot (g a b) a b = (a || b))
    (frozen : ∀ a b, g a b = v) :
    ¬ ((∃ c, ∀ a b, slot v a b = c) ∨
      (∀ a b, slot v a b = a) ∨ (∀ a b, slot v a b = b)) := by
  have eq (a b : Bool) : slot v a b = (a || b) := by
    rw [← frozen a b, restore]
  rintro (⟨c, h⟩ | left | right)
  · have x := h false false
    have y := h true true
    rw [eq] at x y
    exact Bool.false_ne_true (x.trans y.symm)
  · have x := left false true
    rw [eq] at x
    exact Bool.false_ne_true x.symm
  · have x := right true false
    rw [eq] at x
    exact Bool.false_ne_true x.symm

#print axioms fixed
#print axioms noMatch
#print axioms extremes
#print axioms remainingPair

end Inactive
