import Mathlib.Data.Nat.Basic
import Mathlib.Data.Int.Order.Basic

namespace FilterTest

/-- A proposed table may be arbitrary. Use its projection only when
it contains all propagated local lists. -/
theorem safe {V A : Type} (raw lists table : V → A → Prop)
    (sol : (V → A) → Prop)
    (accept : (∀ v a, lists v a → table v a) →
      ∀ x, (∀ v, table v (x v)) → (∀ v, lists v (x v)) → sol x)
    (x : V → A) (orig : ∀ v, raw v (x v))
    (survive : ∀ v, lists v (x v))
    (covered : ∀ v a, lists v a → table v a) :
    (∃ y, sol y) ∧ ∀ v, ∃ y, sol y ∧ raw v (y v) := by
  have good := accept covered x (fun v => covered v _ (survive v)) survive
  exact ⟨⟨x,good⟩,fun v => ⟨x,good,orig v⟩⟩

theorem forced {V A : Type} (raw : V → A → Prop)
    (sol : (V → A) → Prop) (v : V) (a : A)
    (only : ∀ y, sol y → y v = a)
    (missing : ¬raw v a) :
    ¬ (∀ w, ∃ y, sol y ∧ raw w (y w)) := by
  intro tests
  obtain ⟨y, h, uses⟩ := tests v
  exact missing ((only y h) ▸ uses)

theorem signs {I : Type} (yes no : I → Prop)
    (total : ∀ i, yes i ∨ no i) (unique : ¬ ∃ i, yes i ∧ no i) (i : I) :
    no i ↔ ¬yes i := by
  constructor
  · exact fun n y => unique ⟨i,y,n⟩
  · exact fun n => (total i).resolve_left n

/-- Taking a maximum along comparable stars makes each drop visible. -/
theorem liftRank (q : ℕ → ℤ) (k : ℕ → ℕ)
    (step : ∀ i j, i < j → q j < q i → k i < k j)
    {i j : ℕ} (ordered : i ≤ j) (same : k i = k j) : q i ≤ q j := by
  apply le_of_not_gt
  intro lower
  have h : i < j := lt_of_le_of_ne ordered (by rintro rfl; exact lt_irrefl _ lower)
  have := step i j h lower
  omega

#print axioms safe
#print axioms forced
#print axioms signs
#print axioms liftRank
end FilterTest
