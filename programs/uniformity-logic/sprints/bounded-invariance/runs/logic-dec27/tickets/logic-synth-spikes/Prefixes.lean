import Std

/- At T every source parameter up to capacity T can be encoded.
   Zero is harmless. Tests whose first error has not yet been seen
   require extra care when first t is constant on several t. -/
namespace Prefixes

def clean (bad : Nat → Prop) (n : Nat) := ∀ t, t ≤ n → ¬ bad t
def group (bad : Nat → Prop) (capacity : Nat → Nat) (T : Nat) :=
  ∃ t, t ≤ capacity T ∧ bad t
def starts (bad : Nat → Prop) (v : Nat) :=
  bad v ∧ ∀ t, t < v → ¬ bad t

variable {bad : Nat → Prop} {capacity first : Nat → Nat}

theorem exactPrefix {X r : Nat}
    (record : ∀ t, t ≤ r ↔ ∃ T, T ≤ X ∧ t ≤ capacity T) :
    clean (group bad capacity) X ↔ clean bad r := by
  constructor
  · intro ok t ht b
    obtain ⟨T, le, fit⟩ := (record t).mp ht
    exact ok T le ⟨t, fit, b⟩
  · intro ok T le b
    obtain ⟨t, fit, hit⟩ := b
    exact ok t ((record t).mpr ⟨T, le, fit⟩) hit

theorem firstBad (fits : ∀ t, t ≤ capacity (first t))
    (early : ∀ t T, t ≤ capacity T → first t ≤ T)
    {v : Nat} (hv : starts bad v) :
    starts (group bad capacity) (first v) := by
  refine ⟨⟨v, fits v, hv.1⟩, ?_⟩
  intro T lt hit
  obtain ⟨t, fitsT, bt⟩ := hit
  exact hv.2 t (Nat.lt_of_not_ge fun ge => Nat.not_le_of_lt lt
    (early v T (Nat.le_trans ge fitsT))) bt

theorem collision (fits : ∀ t, t ≤ capacity (first t))
    {n v : Nat} (hv : starts bad v) (lt : n < v) (eq : first n = first v) :
    clean bad n ∧ ¬clean (group bad capacity) (first n) := by
  refine ⟨fun t le => hv.2 t (Nat.lt_of_le_of_lt le lt), ?_⟩
  rw [eq]
  exact fun good => good (first v) (Nat.le_refl _) ⟨v, fits v, hv.1⟩

theorem least {u : Nat} (h : bad u) : ∃ v, starts bad v := by
  induction u using Nat.strongRecOn with
  | ind u ih =>
    by_cases earlier : ∃ t, t < u ∧ bad t
    · obtain ⟨t, lt, hit⟩ := earlier
      exact ih t lt hit
    · exact ⟨u, h, fun t lt hit => earlier ⟨t, lt, hit⟩⟩

theorem recover (fits : ∀ t, t ≤ capacity (first t)) (n : Nat) :
    clean bad n ↔ clean (group bad capacity) (first n) ∨
      ∃ v, starts bad v ∧ n < v := by
  constructor
  · intro ok
    by_cases ex : ∃ v, bad v
    · obtain ⟨u, b⟩ := ex
      obtain ⟨v, hv⟩ := least b
      exact Or.inr ⟨v, hv, Nat.lt_of_not_ge fun ge => ok v ge hv.1⟩
    · exact Or.inl (by
        intro T _ hit
        obtain ⟨t, _, b⟩ := hit
        exact ex ⟨t, b⟩)
  · rintro (fast | ⟨v, hv, lt⟩)
    · exact fun t le b => fast (first n) (Nat.le_refl _)
        ⟨t, Nat.le_trans le (fits n), b⟩
    · exact fun t le => hv.2 t (Nat.lt_of_le_of_lt le lt)

#print axioms exactPrefix
#print axioms firstBad
#print axioms collision
#print axioms recover
end Prefixes
