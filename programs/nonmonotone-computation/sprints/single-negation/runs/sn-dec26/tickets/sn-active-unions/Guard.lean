import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/- A physical gate is an element of V. A family of words is represented
   only by the guard valuations that it induces. -/
namespace ActiveUnions

open Finset

variable {V : Type} [DecidableEq V] {I : Type}

/-- The members of a request cannot all be true in any one valuation. -/
def Blocked (ev : I → V → Prop) (s : Finset V) : Prop :=
  ∀ i, ∃ v ∈ s, ¬ev i v

/-- At most one false member per word suffices. -/
theorem prune [Fintype I] (ev : I → V → Prop) {s : Finset V} (h : Blocked ev s) :
    ∃ u ⊆ s, u.card ≤ Fintype.card I ∧ Blocked ev u := by
  classical
  choose f hf hg using h
  refine ⟨univ.image f, ?_, ?_, ?_⟩
  · intro v hv
    obtain ⟨i, _, rfl⟩ := mem_image.mp hv
    exact hf i
  · simpa using (card_image_le (s := (univ : Finset I)) (f := f))
  · intro i
    exact ⟨f i, mem_image.mpr ⟨i, mem_univ i, rfl⟩, hg i⟩

/-- One step replaces an internal gate g in a conjunction by its children. -/
inductive Op (V : Type) where
  | join (g a b : V)
  | meet (g a b : V)

def Laws (ev : I → V → Prop) : Op V → Prop
  | .join g a b => ∀ i, ev i g ↔ ev i a ∨ ev i b
  | .meet g a b => ∀ i, ev i g ↔ ev i a ∧ ev i b

/-- The small states available after a product step. -/
def Short (t : ℕ) (F : Finset V → Prop) (s : Finset V) : Prop :=
  ∃ u ⊆ s, u.card ≤ t ∧ F u

/-- Abstract guards allow different legal expansion orders at different states.
    A DAG fixes one smaller step per internal state. -/
inductive Step (t : ℕ) (F : Finset V → Prop) (leaf : Finset V → Prop)
    (s : Finset V) : Type where
  | base (h : F s ↔ leaf s)
  | disj (r : Finset V) (g a b : V) (fresh : g ∉ r) (eq : s = insert g r)
      (test : F s ↔ F (insert a r) ∧ F (insert b r))
  | conj (r : Finset V) (g a b : V) (fresh : g ∉ r) (eq : s = insert g r)
      (test : F s ↔ Short t F (insert a (insert b r)))

variable {t : ℕ} {F leaf : Finset V → Prop} {s : Finset V}

def Valid (ev : I → V → Prop) (step : Step t F leaf s) : Prop :=
  match step with
  | .base _ => True
  | .disj _ g a b _ _ _ => Laws ev (.join g a b)
  | .conj _ g a b _ _ _ => Laws ev (.meet g a b)

def Smaller (rank : Finset V → ℕ) (step : Step t F leaf s) : Prop :=
  match step with
  | .base _ => True
  | .disj r _ a b _ _ _ =>
      rank (insert a r) < rank s ∧ rank (insert b r) < rank s
  | .conj r _ a b _ _ _ =>
      ∀ u ⊆ insert a (insert b r), u.card ≤ t → rank u < rank s

def Terminal (step : Step t F leaf s) : Prop :=
  match step with
  | .base _ => True
  | _ => False

/-- Simultaneous induction for both directions. The base test can block
    more sets than a relaxed family, but must respect a real negative word. -/
theorem evaluate [Fintype I] (ev : I → V → Prop) (small : Fintype.card I ≤ t)
    (neg : Unit → V → Prop) (rank : Finset V → ℕ)
    (steps : ∀ u : Finset V, u.card ≤ t → Step t F leaf u)
    (legal : ∀ u h, Valid ev (steps u h) ∧ Valid neg (steps u h))
    (decrease : ∀ u h, Smaller rank (steps u h))
    (base : ∀ u h, Terminal (steps u h) →
      (Blocked ev u → leaf u) ∧ (leaf u → Blocked neg u))
    (hs : s.card ≤ t) :
    (Blocked ev s → F s) ∧ (F s → Blocked neg s) := by
  suffices main : ∀ n (u : Finset V), rank u < n → u.card ≤ t →
      (Blocked ev u → F u) ∧ (F u → Blocked neg u) from
    main (rank s + 1) s (Nat.lt_succ_self _) hs
  intro n
  induction n with
  | zero => intro u h; exact (Nat.not_lt_zero _ h).elim
  | succ n ih =>
    intro u h hu
    have dl := decrease u hu
    have ⟨p, q⟩ := legal u hu
    have ends := base u hu
    generalize steps u hu = st at dl p q ends
    cases st with
    | base ht =>
      obtain ⟨l, r⟩ := ends trivial
      exact ⟨fun hb => ht.mpr (l hb), fun hf => r (ht.mp hf)⟩
    | disj r g a b fresh e ht =>
      change (∀ i, ev i g ↔ ev i a ∨ ev i b) at p
      change (∀ i, neg i g ↔ neg i a ∨ neg i b) at q
      subst u
      have lm := Nat.le_of_lt_succ h
      have hr : r.card < t := by
        rw [card_insert_of_not_mem fresh] at hu
        omega
      have la := ih _ (lt_of_lt_of_le dl.1 lm) ((card_insert_le a r).trans hr)
      have lb := ih _ (lt_of_lt_of_le dl.2 lm) ((card_insert_le b r).trans hr)
      simp only [Blocked, exists_mem_insert] at la lb ⊢
      constructor
      · intro hi
        apply ht.mpr
        constructor
        · apply la.1; intro i
          rcases hi i with hn | hn
          · exact Or.inl (fun ha => hn ((p i).mpr (.inl ha)))
          · exact Or.inr hn
        · apply lb.1; intro i
          rcases hi i with hn | hn
          · exact Or.inl (fun hb => hn ((p i).mpr (.inr hb)))
          · exact Or.inr hn
      · intro hf i
        obtain ⟨ha, hb⟩ := ht.mp hf
        rcases la.2 ha i with na | nr
        · rcases lb.2 hb i with nb | nr
          · exact Or.inl (fun hg => ((q i).mp hg).elim na nb)
          · exact .inr nr
        · exact .inr nr
    | conj r g a b fresh e ht =>
      change (∀ i, ev i g ↔ ev i a ∧ ev i b) at p
      change (∀ i, neg i g ↔ neg i a ∧ neg i b) at q
      subst u
      have lm := Nat.le_of_lt_succ h
      constructor
      · intro hi
        have full : Blocked ev (insert a (insert b r)) := by
          simp only [Blocked, exists_mem_insert] at hi ⊢
          intro i
          rcases hi i with hn | nr
          · by_cases ha : ev i a
            · exact Or.inr (Or.inl (fun hb => hn ((p i).mpr ⟨ha, hb⟩)))
            · exact Or.inl ha
          · exact .inr (.inr nr)
        obtain ⟨v, sub, card, block⟩ := prune ev full
        have cv := card.trans small
        exact ht.mpr ⟨v, sub, cv, (ih _ (lt_of_lt_of_le (dl v sub cv) lm) cv).1 block⟩
      · intro hf i
        obtain ⟨v, sub, card, pos⟩ := ht.mp hf
        obtain ⟨x, hx, bad⟩ := (ih _ (lt_of_lt_of_le (dl v sub card) lm) card).2 pos i
        have := sub hx
        simp only [mem_insert] at this
        rcases this with rfl | rfl | hr
        · exact ⟨g, mem_insert_self _ _, fun hg => bad ((q i).mp hg).1⟩
        · exact ⟨g, mem_insert_self _ _, fun hg => bad ((q i).mp hg).2⟩
        · exact ⟨x, mem_insert_of_mem hr, bad⟩

end ActiveUnions

#print axioms ActiveUnions.prune
#print axioms ActiveUnions.evaluate
