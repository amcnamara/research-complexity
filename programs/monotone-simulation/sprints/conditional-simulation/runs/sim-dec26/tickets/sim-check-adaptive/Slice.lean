import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace AdaptiveSlice
open Finset
open scoped Classical

variable {X E A : Type}

-- pat gives the high coordinates within the support. The table supplies
-- the former NOT outputs. A body reads the input and those controls.
def controls (tab : Finset E → A → Prop) (j : ℕ) (p : Finset E) (i : A) : Prop :=
  ∃ s ⊆ p, s.card = j ∧ tab s i

theorem exactControl (tab : Finset E → A → Prop) (p : Finset E) :
    controls tab p.card p = tab p := by
  funext i
  apply propext
  constructor
  · rintro ⟨s,le,sz,h⟩
    rwa [← eq_of_subset_of_card_le le sz.ge]
  · exact fun h => ⟨p, Subset.rfl, rfl, h⟩

def score (pat : X → Finset E) (tab : Finset E → A → Prop)
    (body : X → (A → Prop) → Prop) (x : X) (j : ℕ) : Prop :=
  j < (pat x).card ∨
  (j ≤ (pat x).card ∧ body x (controls tab j (pat x)))

-- The body needs no monotonicity in its input before controls are supplied
-- for the numerical identity. For positive implementation use 'increasing'.
theorem scoreSpec (pat : X → Finset E) (tab : Finset E → A → Prop)
    (body : X → (A → Prop) → Prop) (x : X) (j : ℕ) :
    score pat tab body x j ↔
      j < (pat x).card + (if body x (tab (pat x)) then 1 else 0) := by
  unfold score
  by_cases h : j = (pat x).card
  · subst j
    rw [exactControl]
    split <;> simp_all
  · split <;> omega

theorem increasing [Preorder X] (pat : X → Finset E) (tab : Finset E → A → Prop)
    (body : X → (A → Prop) → Prop)
    (ext : ∀ x y, x ≤ y → pat x ⊆ pat y)
    (pos : ∀ x y f g, x ≤ y → (∀ a, f a → g a) → body x f → body y g)
    (x y : X) (le : x ≤ y) (j : ℕ) (hit : score pat tab body x j) :
    score pat tab body y j := by
  have sub := ext x y le
  have big := card_le_card sub
  rcases hit with lt | ⟨small,h⟩
  · exact Or.inl (lt_of_lt_of_le lt big)
  · refine Or.inr ⟨small.trans big, pos x y _ _ le ?_ h⟩
    rintro a ⟨s,l,k,u⟩
    exact ⟨s,l.trans sub,k,u⟩

theorem eleven (pat : X → Finset E) (tab : Finset E → A → Prop)
    (body : X → (A → Prop) → Prop) (x : X) (cap : (pat x).card ≤ 10) :
    ((range 11).filter (score pat tab body x)).card =
      (pat x).card + (if body x (tab (pat x)) then 1 else 0) := by
  let u := (pat x).card + (if body x (tab (pat x)) then 1 else 0)
  have bound : u ≤ 11 := by unfold u; split <;> omega
  have eq : (range 11).filter (score pat tab body x) = range u := by
    ext j
    rw [mem_filter, mem_range, mem_range, scoreSpec]
    exact ⟨fun h => h.2, fun h => ⟨lt_of_lt_of_le h bound, h⟩⟩
  rw [eq, card_range]

-- yes and no refer to acceptance before discards. defY and defN are
-- the losses. y and n are sampled positive bit means after rescaling.
theorem separate (yes no defY defN rate i k span gamma y n : ℝ)
    (adv : gamma ≤ yes-no) (positive : 0 < gamma)
    (loss : defY ≤ gamma/4) (saved : 0 ≤ defN)
    (slope : 0 ≤ rate) (distance : k-i ≤ span) (cost : rate*span ≤ gamma/4)
    (lower : (yes-defY+rate*i)/11 - gamma/88 ≤ y)
    (upper : n ≤ (no-defN+rate*k)/11 + gamma/88) :
    n < y := by
  linarith [mul_le_mul_of_nonneg_left distance slope]

#print axioms exactControl
#print axioms scoreSpec
#print axioms increasing
#print axioms eleven
#print axioms separate
end AdaptiveSlice
