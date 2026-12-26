import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sets
import Mathlib.Data.Finset.Card

namespace Exchange

variable {R C : Type}

/-- One chosen entry per indicated row. -/
def rows (s : Finset R) (x : R → C) : Finset (R × C) :=
  s.map ⟨fun r => (r, x r), fun _ _ h => congrArg Prod.fst h⟩

@[simp] theorem mem_rows {s : Finset R} {x : R → C} {r : R} {c : C} :
    (r, c) ∈ rows s x ↔ r ∈ s ∧ x r = c := by
  simp [rows]

variable [Fintype R] [DecidableEq R] [DecidableEq C]

/-- The input formed by pasting the two positive supports and filling all
exceptional rows from the context. Off the exceptions the row sets have
not yet been shown complementary. -/
def mix (s t : Finset R) (x y : R → C) : Finset (R × C) :=
  rows s x ∪ rows tᶜ y

/-- Conditions sufficient to satisfy two pieces of a signed proof.
Both pieces may demand positive entries from the recorded rows. -/
theorem signed_mix (s t e : Finset R) (x y : R → C)
    (hs : Disjoint s e) (ht : Disjoint t e) (agree : ∀ r ∈ e, x r = y r)
    (f : Finset (R × C) → Prop)
    (sound : ∀ z, rows (s ∪ e) x ⊆ z → rows tᶜ y ⊆ z →
      (∀ r ∈ e, ∀ c, x r ≠ c → (r, c) ∉ z) → f z) :
    f (mix s t x y) := by
  apply sound
  · rintro ⟨r,c⟩ h
    obtain ⟨hr, rfl⟩ := mem_rows.mp h
    rcases Finset.mem_union.mp hr with hr | hr
    · exact Finset.mem_union_left _ (mem_rows.mpr ⟨hr, rfl⟩)
    · apply Finset.mem_union_right
      exact mem_rows.mpr ⟨Finset.mem_compl.mpr (Finset.disjoint_left.mp ht.symm hr),
        (agree r hr).symm⟩
  · exact Finset.subset_union_right
  · intro r hr c hne h
    rcases Finset.mem_union.mp h with h | h
    · exact Finset.disjoint_left.mp hs (mem_rows.mp h).1 hr
    · exact hne ((agree r hr).trans (mem_rows.mp h).2)

/-- If the smaller inside set is pasted to the larger one's context,
acceptance up to the row count requires the two row splits to coincide. -/
theorem same_split (s t : Finset R) (x y : R → C)
    (f : Finset (R × C) → Prop)
    (minimum : ∀ z, f z → z.card ≤ Fintype.card R → ∀ r, ∃ c, (r,c) ∈ z)
    (xy : f (mix s t x y)) (yx : f (mix t s y x)) : s = t := by
  have one : ∀ (a b : Finset R) (u v : R → C), a.card ≤ b.card →
      f (mix a b u v) → a = b := by
    intro a b u v hab ok
    have size : (mix a b u v).card ≤ Fintype.card R := by
      refine (Finset.card_union_le _ _).trans ?_
      simp only [rows, Finset.card_map]
      exact (Nat.add_le_add_right hab _).trans_eq (Finset.card_add_card_compl b)
    have sub : b ⊆ a := by
      intro r hr
      obtain ⟨c, hc⟩ := minimum _ ok size r
      rcases Finset.mem_union.mp hc with h | h
      · exact (mem_rows.mp h).1
      · exact False.elim ((Finset.mem_compl.mp (mem_rows.mp h).1) hr)
    exact (Finset.eq_of_subset_of_card_le sub hab).symm
  rcases le_total s.card t.card with h | h
  · exact one s t x y h xy
  · exact (one t s y x h yx).symm

#print axioms signed_mix
#print axioms same_split
end Exchange
