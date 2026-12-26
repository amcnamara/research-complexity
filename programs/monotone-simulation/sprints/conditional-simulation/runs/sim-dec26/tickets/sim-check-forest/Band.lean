import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.BooleanAlgebra
import Mathlib.Tactic.Ring

namespace ForestCheck
open Finset

variable {E : Type} [DecidableEq E] [Fintype E]

/-- An answer is increasing separately in the two sets of available labels. -/
def positive (A : Finset E → Finset E → Prop) : Prop :=
  ∀ ⦃Y T Y' T'⦄, Y ⊆ Y' → T ⊆ T' → A Y T → A Y' T'

def wired (A : Finset E → Finset E → Prop) (Y H : Finset E) :=
  A Y (Yᶜ \ H)

/-- T is sufficient on Y, and no request in T is hidden. -/
theorem keeps {A : Finset E → Finset E → Prop} (mono : positive A)
    {Y H T : Finset E} (valid : T ⊆ Yᶜ) (enough : A Y T) (safe : Disjoint T H) :
    wired A Y H := by
  apply mono (Subset.refl Y) _ enough
  intro e he
  exact mem_sdiff.mpr ⟨valid he, fun h => disjoint_left.mp safe he h⟩

/-- The only assumed rejection is at the higher weight. The reserve R
is initially low, and adding any subset preserves falsity. -/
theorem rejects {A : Finset E → Finset E → Prop} (mono : positive A)
    (bad : Finset E → Prop) (w g a t : ℕ)
    (reject : ∀ Z : Finset E, Z.card = w + g → bad Z → ¬ A Z Zᶜ)
    (Y H R : Finset E) (size : R.card = a + g) (hidden : R ⊆ H)
    (low : Disjoint Y R) (label : ∀ F ⊆ R, bad (Y ∪ F))
    (weight : Y.card + a = w + t) (range : t ≤ a + g) : ¬ wired A Y H := by
  obtain ⟨F, sub, count⟩ := exists_subset_card_eq (s := R) (n := a + g - t) (by omega)
  have separate : Disjoint Y F := low.mono_right sub
  have exactWeight : (Y ∪ F).card = w + g := by
    rw [card_union_of_disjoint separate]
    omega
  intro accepted
  apply reject _ exactWeight (label F sub)
  apply mono subset_union_left _ accepted
  intro e he
  obtain ⟨hY, hH⟩ := mem_sdiff.mp he
  exact mem_compl.mpr fun h => (mem_union.mp h).elim (mem_compl.mp hY)
    (fun hf => hH (hidden (sub hf)))

/-- Each fixed per-weight circuit suffices at its own weight and rejects
all false inputs up through that weight plus the gap. -/
theorem band {X : Type} (weight : X → ℕ) (yes : X → Prop)
    (C : ℕ → X → Prop) (start len g : ℕ) (span : len ≤ g + 1)
    (cover : ∀ a, start ≤ a → a < start + len →
      ∀ x, weight x = a → yes x → C a x)
    (sound : ∀ a, start ≤ a → a < start + len →
      ∀ x, weight x ≤ a + g → C a x → yes x)
    (x : X) (lo : start ≤ weight x) (hi : weight x < start + len) :
    (∃ a, start ≤ a ∧ a < start + len ∧ C a x) ↔ yes x := by
  constructor
  · rintro ⟨a, ha, hb, h⟩
    exact sound a ha hb x (by omega) h
  · exact fun h => ⟨weight x, lo, hi, cover _ lo hi x rfl h⟩

theorem charge (len d L r s : ℕ) (h : len ≤ d) :
    let copies := len * (8 * L * (r + 1))
    copies * s + (copies - 1) ≤ 8 * d * L * (r + 1) * (s + 1) := by
  dsimp
  calc
    _ ≤ len * (8 * L * (r + 1)) * s + len * (8 * L * (r + 1)) :=
      Nat.add_le_add_left (Nat.sub_le _ _) _
    _ = len * (8 * L * (r + 1) * (s + 1)) := by ring
    _ ≤ d * (8 * L * (r + 1) * (s + 1)) := Nat.mul_le_mul_right _ h
    _ = _ := by ring

#print axioms keeps
#print axioms rejects
#print axioms band
#print axioms charge
end ForestCheck
