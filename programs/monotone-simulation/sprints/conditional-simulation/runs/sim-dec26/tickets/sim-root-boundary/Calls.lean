import Std

namespace Calls

/- Order the high baseline and low singleton computations until the
   first unequal call in the wrong direction. -/
theorem firstSite (n : Nat) (ordered : Nat → Prop)
    (same : (∀ i, i < n → ordered i) → False) :
    ∃ i, i < n ∧ ¬ordered i ∧ ∀ j, j < i → ordered j := by
  induction n with
  | zero => exact False.elim (same (by intro i hi; omega))
  | succ n ih =>
    by_cases h : ∀ i, i < n → ordered i
    · refine ⟨n, by omega, ?_, h⟩
      intro yes
      apply same
      intro i hi
      rcases Nat.eq_or_lt_of_le (Nat.lt_succ_iff.mp hi) with he | hl
      · exact he.symm ▸ yes
      · exact h i hl
    · obtain ⟨i,hi,fst,prior⟩ := ih h
      exact ⟨i, by omega, fst, prior⟩

/- At the first drop, the upper rail tuple must be exact and must
   describe a point where the two predicates differ. -/
theorem hit {R W : Type} (lo hi : R) (le : R → R → Prop) (exactAt : R → W → Prop)
    (x : W) (a b : R → Prop)
    (ord : le lo hi) (mon : ∀ u v, le u v → a u → a v)
    (agree : ∀ v, ¬exactAt v x → (a v ↔ b v))
    (rise : a lo) (fall : ¬b hi) : exactAt hi x := by
  apply Classical.byContradiction
  intro miss
  exact fall ((agree hi miss).mp (mon _ _ ord rise))

/- A high baseline site can name just one such set. -/
theorem distinct {X R : Type} (sites : X → Nat) (upper : Nat → R)
    (exactAt : R → X → Prop) (forced : ∀ x, exactAt (upper (sites x)) x)
    (one : ∀ r x y, exactAt r x → exactAt r y → x = y) :
    ∀ x y, sites x = sites y → x = y := by
  intro x y same
  apply one (upper (sites x)) _ _ (forced x)
  rw [same]
  exact forced y

/- Two levels of labels. At the inner level the separating map may
   depend on the outer bin. -/
theorem assembly {X A B C D : Type}
    (f live : X → Prop) (h : A → X → B) (k : C → X → D)
    (term : A → B → C → D → Prop)
    (keep : ∀ a c x, live x → f x → term a (h a x) c (k c x))
    (good : ∃ a, ∀ b, ∃ c, ∀ d, term a b c d → ∃ x, live x ∧ f x) :
    (∀ a, ∃ b, ∀ c, ∃ d, term a b c d) ↔ ∃ x, live x ∧ f x := by
  constructor
  · intro pass
    obtain ⟨a, right⟩ := good
    obtain ⟨b, all⟩ := pass a
    obtain ⟨c, select⟩ := right b
    obtain ⟨d, value⟩ := all c
    exact select d value
  · rintro ⟨x, hx, fx⟩ a
    exact ⟨h a x, fun c => ⟨k c x, keep a c x hx fx⟩⟩

theorem wire {X : Type} (valid bit : X → Prop) (x : X)
    (ok : valid x) (unique : ∀ y, valid y → y = x) :
    (∃ y, valid y ∧ bit y) ↔ bit x := by
  constructor
  · rintro ⟨y, hy, val⟩
    exact unique y hy ▸ val
  · exact fun h => ⟨x, ok, h⟩

#print axioms firstSite
#print axioms hit
#print axioms distinct
#print axioms assembly
#print axioms wire
end Calls
