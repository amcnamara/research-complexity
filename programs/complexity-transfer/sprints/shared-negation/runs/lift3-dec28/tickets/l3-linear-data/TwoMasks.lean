import Mathlib.Data.Finset.Card

/-! A positive observation with antichain values on both slices of each
of two distinct masks loses all its variation there. -/
namespace LinearData
open Finset

variable {ι β : Type} [DecidableEq ι] [Preorder β]
variable {A B W : Finset ι} {k : ℕ} {z : Finset ι → β}

/-- The two consequences of a local antichain, for a given mask. -/
structure ExactAt (z : Finset ι → β) (W A : Finset ι) (k : ℕ) : Prop where
  up : ∀ X ⊆ W \ A, X.card = k → z (X ∪ A) = z X
  flat : ∀ X ⊆ W \ A, X.card = k → ∀ Y ⊆ W \ A, Y.card = k →
    z X ≤ z Y → z X = z Y

omit [Preorder β] in
theorem exchanges {U : Finset ι}
    (step : ∀ X ⊆ U, X.card = k → ∀ i ∈ X, ∀ j ∈ U, j ∉ X →
      z X = z (insert j (X.erase i)))
    (X Y : Finset ι) (xs : X ⊆ U) (ys : Y ⊆ U)
    (xc : X.card = k) (yc : Y.card = k) : z X = z Y := by
  by_cases eq : X = Y
  · rw [eq]
  obtain ⟨i, hx, hy⟩ : ∃ i ∈ X, i ∉ Y := by
    by_contra! sub
    exact eq (eq_of_subset_of_card_le sub (by omega))
  obtain ⟨j, hj, hn⟩ : ∃ j ∈ Y, j ∉ X := by
    by_contra! sub
    exact eq (eq_of_subset_of_card_le sub (by omega)).symm
  have nc : (insert j (X.erase i)).card = k := by
    rw [card_insert_of_not_mem (fun h => hn (mem_of_mem_erase h)), card_erase_add_one hx, xc]
  rw [step X xs xc i hx j (ys hj) hn]
  exact exchanges step _ Y (insert_subset (ys hj) ((erase_subset _ _).trans xs)) ys nc yc
termination_by (X \ Y).card
decreasing_by
  rw [insert_sdiff_of_mem _ hj]
  apply card_lt_card
  refine ⟨fun a ha => mem_sdiff.mpr ⟨mem_of_mem_erase (mem_sdiff.mp ha).1,
    (mem_sdiff.mp ha).2⟩, ?_⟩
  intro sub
  exact (not_mem_erase _ _) (mem_sdiff.mp (sub (mem_sdiff.mpr ⟨hx,hy⟩))).1

theorem collapse (mono : Monotone z) (ea : ExactAt z W A k) (eb : ExactAt z W B k)
    (room : k ≤ ((W \ A) \ B).card) (diff : ∃ i ∈ B, i ∈ W \ A)
    (X Y : Finset ι) (xs : X ⊆ W \ A) (ys : Y ⊆ W \ A)
    (xc : X.card = k) (yc : Y.card = k) : z X = z Y := by
  let U := (W \ A) \ B
  have ua : U ⊆ W \ A := sdiff_subset
  have ub : U ⊆ W \ B := fun i h => mem_sdiff.mpr
    ⟨(mem_sdiff.mp (mem_sdiff.mp h).1).1, (mem_sdiff.mp h).2⟩
  have move : ∀ S ⊆ W \ A, S.card = k → ∀ T ⊆ U, T.card = k → S ⊆ T ∪ B → z S = z T := by
    intro S hs cs T ht ct sub
    apply ea.flat S hs cs T (ht.trans ua) ct
    exact (mono (show S ≤ T ∪ B from sub)).trans_eq (eb.up T (ht.trans ub) ct)
  have out : ∀ S ⊆ W \ A, S.card = k → ∃ T ⊆ U, T.card = k ∧ z S = z T := by
    intro S hs cs
    have sub : S \ B ⊆ U := fun i h => mem_sdiff.mpr
      ⟨hs (mem_sdiff.mp h).1, (mem_sdiff.mp h).2⟩
    obtain ⟨T, st, tu, ct⟩ := exists_subsuperset_card_eq sub
      ((card_le_card sdiff_subset).trans cs.le) room
    refine ⟨T, tu, ct, move S hs cs T tu ct ?_⟩
    intro i hi
    by_cases bi : i ∈ B
    · exact mem_union_right _ bi
    · exact mem_union_left _ (st (mem_sdiff.mpr ⟨hi,bi⟩))
  obtain ⟨X', ux, cx, ex⟩ := out X xs xc
  obtain ⟨Y', uy, cy, ey⟩ := out Y ys yc
  rw [ex, ey]
  refine exchanges ?_ X' Y' ux uy cx cy
  intro S hs cs i hi j hj hn
  obtain ⟨b, hb, hba⟩ := diff
  have erase : S.erase i ⊆ U := (erase_subset _ _).trans hs
  have cb : (insert b (S.erase i)).card = k := by
    rw [card_insert_of_not_mem (fun h => (mem_sdiff.mp (erase h)).2 hb), card_erase_add_one hi, cs]
  have cj : (insert j (S.erase i)).card = k := by
    rw [card_insert_of_not_mem (fun h => hn (mem_of_mem_erase h)), card_erase_add_one hi, cs]
  have sub := insert_subset hba (erase.trans ua)
  have m1 := move _ sub cb S hs cs
    (insert_subset (mem_union_right _ hb) ((erase_subset _ _).trans subset_union_left))
  have m2 := move _ sub cb _ (insert_subset hj erase) cj (insert_subset (mem_union_right _ hb)
    ((subset_insert j (S.erase i)).trans subset_union_left))
  exact m1.symm.trans m2

/-- A pin that was exact for one mask is safe in the favorable
directions on both full layers, including outside that mask. -/
theorem pin {c : β} (mono : Monotone z) (room : k ≤ (W \ A).card)
    (same : ∀ S ⊆ W \ A, S.card = k → z S = c ∧ z (S ∪ A) = c)
    (X Y : Finset ι) (xs : X ⊆ W) (ys : Y ⊆ W)
    (xc : X.card = k) (yc : Y.card = k + A.card) : z X ≤ c ∧ c ≤ z Y := by
  have sub : X \ A ⊆ W \ A := fun i h => mem_sdiff.mpr
    ⟨xs (mem_sdiff.mp h).1, (mem_sdiff.mp h).2⟩
  obtain ⟨S, xs', sw, sc⟩ := exists_subsuperset_card_eq sub
    ((card_le_card sdiff_subset).trans xc.le) room
  have size : k ≤ (Y \ A).card := by
    have := le_card_sdiff A Y
    omega
  obtain ⟨T, ty, tc⟩ := exists_subset_card_eq size
  have tw : T ⊆ W \ A := fun i h => mem_sdiff.mpr
    ⟨ys (mem_sdiff.mp (ty h)).1, (mem_sdiff.mp (ty h)).2⟩
  constructor
  · apply LE.le.trans_eq _ (same S sw sc).2
    apply mono
    intro i hi
    by_cases ha : i ∈ A
    · exact mem_union_right _ ha
    · exact mem_union_left _ (xs' (mem_sdiff.mpr ⟨hi,ha⟩))
  · rw [← (same T tw tc).1]
    exact mono (show T ⊆ Y from ty.trans sdiff_subset)

#print axioms exchanges
#print axioms collapse
#print axioms pin

end LinearData
