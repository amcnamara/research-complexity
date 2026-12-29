import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Basic
import Mathlib.Data.Finset.SDiff
import Mathlib.Data.Nat.Basic

namespace Coarse

variable {ι : Type} [DecidableEq ι]

/-- The circuits see the actual marks X only through positive
outside counts. A is a fixed table of possible local extensions. -/
def reject (X : Finset ι) (u : ℕ) (A : Finset ι → Finset ι → Prop) :
    ℕ → Finset ι → Prop
  | 0, J => u < (X \ J).card + J.card
  | d+1, J => u < (X \ J).card + J.card ∨
      ∀ Y, A J Y → ∃ i ∈ Y, i ∉ J ∧ reject X u A d (insert i J)

theorem sound (X : Finset ι) (u : ℕ) (A : Finset ι → Finset ι → Prop)
    (fits : X.card ≤ u)
    (witness : ∀ J, J ⊆ X → ∃ Y, A J Y ∧ Y ⊆ X)
    (d : ℕ) (J : Finset ι) (contained : J ⊆ X) :
    ¬ reject X u A d J := by
  have cost : (X \ J).card + J.card ≤ u := by
    rw [Finset.card_sdiff contained]
    have := Finset.card_le_card contained
    omega
  induction d generalizing J with
  | zero => exact Nat.not_lt_of_ge cost
  | succ d ih =>
    rw [reject]
    rintro (over|all)
    · omega
    · obtain ⟨Y,ok,sub⟩ := witness J contained
      obtain ⟨i,hi,_,bad⟩ := all Y ok
      have added : insert i J ⊆ X := Finset.insert_subset (sub hi) contained
      apply ih _ added _ bad
      rw [Finset.card_sdiff added]
      have := Finset.card_le_card added
      omega

theorem complete (X : Finset ι) (u : ℕ) (A : Finset ι → Finset ι → Prop)
    (grow : ∀ J, Disjoint J X → X.card + J.card ≤ u →
      ∀ Y, A J Y → ∃ i ∈ Y, i ∉ J ∧ i ∉ X)
    (d : ℕ) (J : Finset ι) (apart : Disjoint J X)
    (enough : u < X.card + J.card + d) : reject X u A d J := by
  induction d generalizing J with
  | zero =>
    rw [reject, Finset.sdiff_eq_self_of_disjoint apart.symm]
    omega
  | succ d ih =>
    rw [reject, Finset.sdiff_eq_self_of_disjoint apart.symm]
    by_cases over : u < X.card + J.card
    · exact Or.inl over
    right
    intro Y ok
    obtain ⟨i,h,n,m⟩ := grow J apart (by omega) Y ok
    refine ⟨i,h,n,ih _ (Finset.disjoint_insert_left.mpr ⟨m,apart⟩) ?_⟩
    rw [Finset.card_insert_of_not_mem n]
    omega

/-- Upper iteration from above and iteration supplied by the
negative seeds agree once the former reaches its fixed point. -/
def step (f : Finset ι → Finset ι) (x : Finset ι) : ℕ → Finset ι
  | 0 => x
  | n+1 => f (step f x n)

omit [DecidableEq ι] in
theorem sandwich (f : Finset ι → Finset ι) (mono : Monotone f)
    (X Y Z : Finset ι) (high : Y ⊆ X) (low : Z ⊆ Y)
    (stable : f Z = Z) (n : ℕ) (reached : step f X n = Z) :
    step f Y n = Z := by
  have bounds : Z ⊆ step f Y n ∧ step f Y n ⊆ step f X n := by
    clear reached
    induction n with
    | zero => exact ⟨low,high⟩
    | succ n ih =>
      rw [step, step]
      exact ⟨(show Z ⊆ f Z by rw [stable]).trans (mono ih.1), mono ih.2⟩
  exact Finset.Subset.antisymm (reached ▸ bounds.2) bounds.1

/-- Doubled dimension increments. Any fresh socket contradicts
the joint independence bound, and otherwise equality is forced. -/
theorem tight {increase edges fresh : ℕ}
    (bound : increase ≤ edges) (profile : edges * 2 + fresh ≤ increase * 2) :
    fresh = 0 ∧ increase = edges := by omega

#print axioms sound
#print axioms complete
#print axioms sandwich
#print axioms tight
end Coarse
