import Std

/- Abstract distance and score bookkeeping for the sparse anchor argument. -/
namespace Anchors

theorem crossing (d : Nat → Nat) (b l : Nat)
    (start : b < d 0) (last : d l = 0)
    (step : ∀ i, d i ≤ d (i+1) + 1) :
    ∃ i, i < l ∧ d i = b + 1 ∧ d (i+1) = b := by
  suffices ∀ j, d j ≤ b → ∃ i, i < j ∧ d i = b + 1 ∧ d (i+1) = b from
    this l (by omega)
  intro j
  induction j with
  | zero => omega
  | succ j ih =>
    intro next
    by_cases h : d j ≤ b
    · obtain ⟨i, hi, a, c⟩ := ih h
      exact ⟨i, by omega, a, c⟩
    · have := step j
      exact ⟨j, by omega, by omega, by omega⟩

theorem alternatives {α : Type} (R P U : α → Prop)
    (test : ∀ z, R z → P z) (reject : ∀ z, U z → ¬P z)
    (lower : α → Prop) (noTrue : ∀ z, lower z → ¬R z)
    (x : α) (unforced : ¬U x) :
    let base := fun z => P z ∧ ¬lower z
    (∀ z, R z → base z ∧ (base z ∨ z = x)) ∧
    (∀ z, U z → ¬base z ∧ ¬(base z ∨ z = x)) ∧
    (∀ z, lower z → ¬base z) := by
  dsimp
  refine ⟨?_, ?_, ?_⟩
  · intro z rz
    have p : P z ∧ ¬ lower z := ⟨test z rz, fun hz => noTrue z hz rz⟩
    exact ⟨p, Or.inl p⟩
  · intro z uz
    have q : ¬(P z ∧ ¬lower z) := fun h => reject z uz h.1
    refine ⟨q, ?_⟩
    rintro (h | rfl)
    · exact q h
    · exact unforced uz
  · exact fun _ l h => h.2 l

theorem missed (b D spare g loss d : Nat)
    (trim : spare + g + 1 ≤ b + D)
    (mask : loss ≤ spare) (count : d ≤ 1 + loss + g) :
    d ≤ b + D := by omega

theorem tight (b D before residual lower : Nat)
    (a : before = b + D + 1)
    (c : residual + D = before)
    (e : lower + b = residual) :
    residual = b + 1 ∧ lower = 1 ∧ b + D < before := by omega

theorem even (s h i j : Nat) (bit : h ≤ 1) (ok : h ≤ s)
    (C : Nat → Prop) (same : C j ↔ i ≤ s - h + j)
    (later : ∀ l, j < l → ¬ C l) :
    (∃ l, i ≤ s + l ∧ C l) ↔ i ≤ s - h + j := by
  constructor
  · rintro ⟨l, guard, c⟩
    rcases Nat.lt_trichotomy l j with lt | eq | gt
    · omega
    · exact same.mp (eq ▸ c)
    · exact (later l gt c).elim
  · intro a
    exact ⟨j, by omega, same.mpr a⟩

#print axioms crossing
#print axioms alternatives
#print axioms missed
#print axioms tight
#print axioms even
end Anchors
