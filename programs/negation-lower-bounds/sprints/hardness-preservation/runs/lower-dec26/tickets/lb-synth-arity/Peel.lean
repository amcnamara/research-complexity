import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- The tests on both sides of the slice identity depend on the same
initial Boolean rule, restricted to supports that omit the deleted bits. -/
open Finset
noncomputable section
namespace WeightedPeel
variable {α : Type}
variable (f : Finset α → Prop) (w : α → ℝ) (a D : ℝ)

def cost (s : Finset α) := ∑ i ∈ s, w i

def state (s x : Finset α) : Prop :=
  f x ∨ a + D < cost w x + cost w s

theorem terminal (h : ∀ x, f x → a ≤ cost w x)
    {s : Finset α} (large : D < cost w s) (x : Finset α) :
    state f w a D s x ↔ a + D - cost w s < cost w x := by
  unfold state
  specialize h x
  constructor
  · rintro (yes | hi)
    · linarith [h yes]
    · linarith
  · exact fun h' => Or.inr (by linarith)

theorem start (h : ∀ x, a + D < cost w x → f x) (x : Finset α) :
    state f w a D ∅ x ↔ f x := by
  simpa [state,cost] using (or_iff_left_of_imp (h x))

theorem increasing (hf : Monotone f) (hw : ∀ i, 0 ≤ w i)
    (s : Finset α) : Monotone (state f w a D s) := by
  intro x y hxy
  have cmp : cost w x ≤ cost w y :=
    sum_le_sum_of_subset_of_nonneg hxy (fun i _ _ => hw i)
  rintro (hx | hx)
  · exact Or.inl (hf hxy hx)
  · exact Or.inr (by linarith)

variable [DecidableEq α]

def votes (s R x : Finset α) : Finset α := by
  classical
  exact R.filter (fun i => state f w a D (insert i s) (x.erase i))

/-- A tie on the middle layer is answered by the table of the current
state. The whole gate is increasing even on inconsistent child bits. -/
def slice (g : Finset α → Prop) (k : ℕ) (x z : Finset α) : Prop :=
  k < x.card + z.card ∨ (k = x.card + z.card ∧ g x)

omit [DecidableEq α] in
theorem slice_mono (g : Finset α → Prop) (k : ℕ)
    {x y z t : Finset α} (hx : x ⊆ y) (hz : z ⊆ t)
    (h : slice g k x z) : slice g k y t := by
  have lx := card_le_card hx
  have lz := card_le_card hz
  by_cases hi : k < y.card + t.card
  · exact Or.inl hi
  rcases h with h | ⟨eq,yes⟩
  · omega
  have : x = y := eq_of_subset_of_card_le hx (by omega)
  exact Or.inr ⟨by omega,this ▸ yes⟩

theorem combine (hf : Monotone f) (hw : ∀ i, 0 ≤ w i)
    (s R x : Finset α) (free : ∀ i ∈ R, i ∉ s) (hx : x ⊆ R) :
    slice (state f w a D s) R.card x (votes f w a D s R x) ↔ state f w a D s x := by
  classical
  let z := votes f w a D s R x
  have rem : (R \ x).card = R.card - x.card := card_sdiff hx
  have size := card_le_card hx
  change slice _ _ _ z ↔ _
  constructor
  · intro h
    apply Classical.byContradiction
    intro no
    have few : z ⊆ R \ x := by
      intro i hi
      obtain ⟨inR,hz⟩ := mem_filter.mp hi
      refine mem_sdiff.mpr ⟨inR,fun on => no ?_⟩
      rcases hz with yes | hi'
      · exact Or.inl (hf (erase_subset i x) yes)
      · right
        have rew : cost w x = cost w (x.erase i) + w i :=
          (sum_erase_add _ _ on).symm
        have new : cost w (insert i s) = w i + cost w s :=
          sum_insert (free i inR)
        linarith
    have le := card_le_card few
    rcases h with big | h'
    · omega
    · exact no h'.2
  · intro yes
    have many : R \ x ⊆ z := by
      intro i hi
      obtain ⟨inR,off⟩ := mem_sdiff.mp hi
      refine mem_filter.mpr ⟨inR,?_⟩
      rw [erase_eq_of_not_mem off]
      rcases yes with h | h
      · exact Or.inl h
      · right
        have new : cost w (insert i s) = w i + cost w s :=
          sum_insert (free i inR)
        linarith [hw i]
    have le := card_le_card many
    by_cases hi : R.card < x.card + z.card
    · exact Or.inl hi
    · exact Or.inr ⟨by omega,yes⟩

#print axioms start
#print axioms terminal
#print axioms increasing
#print axioms slice_mono
#print axioms combine

end WeightedPeel
end
