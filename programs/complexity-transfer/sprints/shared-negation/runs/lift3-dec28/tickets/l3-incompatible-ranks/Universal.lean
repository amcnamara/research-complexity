import Mathlib.Data.Nat.Basic

namespace Universal

/-- On equal local counts the predicate selecting omitted
permissions cannot have changed. -/
theorem masked {i j u v : ℕ} (rise : i ≤ j) (cap : u ≤ 1)
    (tie : i = j → u ≤ v) : 2*i+u ≤ 2*j+v := by
  by_cases eq : i = j
  · have := tie eq
    omega
  · omega

theorem positive {V A : Type} (raw : V → A → Prop)
    (rows : (V → A) → Prop) (hidden : V → Prop)
    (x : V → A) (h : rows x) (r : ∀ v, raw v (x v)) :
    ∃ y, rows y ∧ ∀ v, hidden v → raw v (y v) :=
  ⟨x,h,fun v _ => r v⟩

/-- The projected agreement test can use a different representative
of the same omitted tuple. -/
theorem representative {V A : Type} (raw : V → A → Prop)
    (hidden : V → Prop) (x y : V → A)
    (same : ∀ v, hidden v → x v = y v)
    (hit : ∀ v, hidden v → raw v (x v)) : ∀ v, hidden v → raw v (y v) := by
  intro v h
  rw [← same v h]
  exact hit v h

/-- One combined count suffices for two unrelated lists of bits. -/
theorem omitCount (a b : ℕ) {x : ℕ}  :
    (a + b + x ≤ a + b) ↔ x = 0 := by omega

#print axioms masked
#print axioms positive
#print axioms representative
#print axioms omitCount
end Universal
