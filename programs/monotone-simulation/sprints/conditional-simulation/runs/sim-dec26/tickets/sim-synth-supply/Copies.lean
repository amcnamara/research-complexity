import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Supply
open Finset

/-- A hidden low flag exposes no more blanks than the independent mask
    when its row has a hit. -/
theorem firstLive {α : Type} [DecidableEq α] (p : ℕ → α) (n : ℕ) (hit : 0 < n) :
    ({p 0} : Finset α) ⊆ (range n).image p := by
  intro i hi
  rw [mem_singleton] at hi
  exact mem_image.mpr ⟨0, mem_range.mpr hit, hi.symm⟩

/-- Moving the exceptional coordinates to a guessed subword and requiring
    all guessed positives gives a sound increasing extension. -/
def extend {α : Type} [DecidableEq α] (bad : Finset α)
    (C : Finset α → Prop) (x : Finset α) : Prop :=
  ∃ a ⊆ bad, a ⊆ x ∧ C ((x \ bad) ∪ a)

theorem retained {α : Type} [DecidableEq α] (bad x : Finset α)
    (C : Finset α → Prop) (hx : C x) : extend bad C x := by
  refine ⟨x ∩ bad, inter_subset_right, inter_subset_left, ?_⟩
  rwa [sdiff_union_inter]

theorem extension {α : Type} [DecidableEq α] (bad : Finset α)
    (C F : Finset α → Prop)
    (up : ∀ x y : Finset α, x ⊆ y → F x → F y)
    (pos : ∀ x y : Finset α, x ⊆ y → x ∩ bad = y ∩ bad → C x → C y)
    (sound : ∀ x, C x → F x) :
    (∀ x y : Finset α, x ⊆ y → extend bad C x → extend bad C y) ∧
      ∀ x, extend bad C x → F x := by
  constructor
  · intro x y sub h
    obtain ⟨a, ha, ax, pass⟩ := h
    refine ⟨a, ha, ax.trans sub, pos _ _ ?_ ?_ pass⟩
    · intro i hi
      rcases mem_union.mp hi with hz|hz
      · exact mem_union.mpr (.inl (mem_sdiff.mpr
          ⟨sub (mem_sdiff.mp hz).1, (mem_sdiff.mp hz).2⟩))
      · exact mem_union.mpr (.inr hz)
    · ext i
      simp only [mem_inter, mem_union, mem_sdiff]
      by_cases h : i ∈ bad <;> simp [h]
  · intro x h
    obtain ⟨a, _, ax, pass⟩ := h
    exact up _ _ (union_subset sdiff_subset ax) (sound _ pass)

/-- The number of exterior additions required to reach a late weight
    after forcing a guessed set of groups low. -/
theorem fill (a m h x keep late room w : ℕ)
    (offset : x+h ≤ a+m) (subset : keep ≤ x)
    (guard : a ≤ keep) (enough : m ≤ late+h) (supply : late ≤ room) :
    a+late-keep ≤ room ∧ w+(keep-a)+(a+late-keep) = w+late := by omega

/-- A dyadic probability class retains an inverse polynomial fraction
    of the uniform mean tested on it. -/
theorem dyadic (m n f charge mass : ℝ)
    (good : 0 ≤ f)
    (cover : mass ≤ 2*n*m) (lower : m*(n*f) ≤ charge) :
    mass * f ≤ 2*charge := by
  linarith only [mul_le_mul_of_nonneg_right cover good, lower]

#print axioms firstLive
#print axioms retained
#print axioms extension
#print axioms fill
#print axioms dyadic
end Supply
