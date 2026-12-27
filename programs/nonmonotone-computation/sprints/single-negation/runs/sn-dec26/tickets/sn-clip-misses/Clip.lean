import Mathlib.Data.Finset.Card

/-! The support comparison for an arbitrary lower-child producer.
Every occurrence may choose a different proof. -/
namespace ClipMiss

variable {I W P : Type}
variable {a b d p : ℕ} {Y : W → Finset I}

def clears (Y : W → Finset I) (x : Finset I) : Prop :=
  ∀ i, ¬ x ⊆ Y i

def clip (Y : W → Finset I) (a b : ℕ) (x : Finset I) : Prop :=
  b < x.card ∨ (a ≤ x.card ∧ clears Y x)

theorem ordered {s x : Finset I} (sub : s ⊆ x)
    (ok : clip Y a b s) : clip Y a b x := by
  have size := Finset.card_le_card sub
  rcases ok with over | ⟨low,hit⟩
  · exact Or.inl (over.trans_le size)
  · exact Or.inr ⟨low.trans size, fun i h => hit i (sub.trans h)⟩

theorem children (lo : a < p) (hi : p ≤ b) (x : Finset I) :
    (clip Y a (p-1) x ↔ clip Y a b x ∨ p ≤ x.card) ∧
    (clip Y p b x ↔ clip Y a b x ∧ p ≤ x.card) := by
  unfold clip
  by_cases h : clears Y x <;> simp only [h, and_true, and_false, or_false] <;> omega

def produces (s : P → Finset I) (L : Finset I → Prop) : Prop :=
  ∀ x, L x ↔ ∃ u, s u ⊆ x

theorem minSize (lo : a < p) (s : P → Finset I)
    (prod : produces s (clip Y a (p-1))) (u : P) : a ≤ (s u).card := by
  have own := (prod (s u)).mpr ⟨u, Finset.Subset.refl _⟩
  rcases own with over | h
  · omega
  · exact h.1

variable [DecidableEq I]

/-- The AND of two independent uses of the old output still produces L. -/
theorem production (s : P → Finset I) (prod : produces s (clip Y a (p-1))) :
    produces (fun z : P × P => s z.1 ∪ s z.2) (clip Y a (p-1)) := by
  intro x
  rw [prod x]
  constructor
  · rintro ⟨u, sub⟩
    exact ⟨(u,u), Finset.union_subset sub sub⟩
  · rintro ⟨⟨u,v⟩,sub⟩
    exact ⟨u, Finset.Subset.trans Finset.subset_union_left sub⟩

theorem coverage (lo : a < p) (hi : p ≤ b) (s : P → Finset I)
    (prod : produces s (clip Y a (p-1))) (x : Finset I) :
    (clip Y p b x ∨ (∃ u v, s u ∪ s v ⊆ x ∧ clears Y (s u ∪ s v))) ↔
      clip Y a b x := by
  constructor
  · rintro (up | ⟨u,v,sub,ok⟩)
    · exact ((children lo hi x).2.mp up).1
    · have bound : a ≤ (s u ∪ s v).card :=
        (minSize lo s prod u).trans (Finset.card_le_card Finset.subset_union_left)
      exact ordered sub (Or.inr ⟨bound, ok⟩)
  · intro yes
    by_cases h : p ≤ x.card
    · exact Or.inl ((children lo hi x).2.mpr ⟨yes,h⟩)
    · obtain ⟨u,sub⟩ := (prod x).mp ((children lo hi x).1.mpr (Or.inl yes))
      have own := (prod (s u)).mpr ⟨u, Finset.Subset.refl _⟩
      have small := Finset.card_le_card sub
      have ok : clears Y (s u) := (own.resolve_left (by omega)).2
      exact Or.inr ⟨u,u,Finset.union_subset sub sub, by simpa only [Finset.union_idempotent]⟩

def row (r : Finset I) : Option I → Prop
  | none => True
  | some i => i ∈ r

def col (Y : W → Finset I) (c : Finset I) : Option I → Prop
  | none => clears Y c
  | some i => ∃ w, c ⊆ Y w ∧ i ∉ Y w

/-- A one-hole context c contains the whole other use of the producer.
One common list of rectangles, indexed by labels plus one constant row test,
works for all locations of the hole. -/
theorem matrix (lo : a < p) (large : d ≤ a)
    (sep : ∀ u v, u ≠ v → (Y u ∩ Y v).card < d)
    (s : P → Finset I) (prod : produces s (clip Y a (p-1)))
    (r c : Finset I) (other : ∃ v, s v ⊆ c) :
    clears Y (r ∪ c) ↔ ∃ t, row r t ∧ col Y c t := by
  classical
  obtain ⟨v,sub⟩ := other
  have count := (large.trans (minSize lo s prod v)).trans (Finset.card_le_card sub)
  constructor
  · intro ok
    by_cases free : clears Y c
    · exact ⟨none, trivial, free⟩
    · unfold clears at free
      push_neg at free
      obtain ⟨w,fit⟩ := free
      have neq : ¬ r ⊆ Y w := fun h => ok w (Finset.union_subset h fit)
      obtain ⟨i,hit,miss⟩ := Finset.not_subset.mp neq
      exact ⟨some i, hit, w, fit, miss⟩
  · rintro ⟨t,hr,hc⟩ w union
    have fit : c ⊆ Y w := Finset.Subset.trans Finset.subset_union_right union
    cases t with
    | none => exact hc w fit
    | some i =>
      obtain ⟨z,hz,out⟩ := hc
      have same : z = w := by
        by_contra ne
        exact Nat.not_le_of_lt (sep z w ne) (count.trans (Finset.card_le_card (Finset.subset_inter hz fit)))
      subst z
      exact out (union (Finset.mem_union_left _ hr))

theorem default_diag {x y : Finset I} (sx : x.card + 1 = p) (sy : y.card + 1 = p) :
    (x ∪ y).card < p ↔ x = y := by
  constructor
  · intro lt
    have ax := Finset.eq_of_subset_of_card_le
      (Finset.subset_union_left : x ⊆ x ∪ y) (by omega)
    have ay := Finset.eq_of_subset_of_card_le
      (Finset.subset_union_right : y ⊆ x ∪ y) (by omega)
    exact ax.trans ay.symm
  · rintro rfl
    rw [Finset.union_idempotent]
    omega

#print axioms children
#print axioms production
#print axioms coverage
#print axioms matrix
#print axioms default_diag
end ClipMiss
