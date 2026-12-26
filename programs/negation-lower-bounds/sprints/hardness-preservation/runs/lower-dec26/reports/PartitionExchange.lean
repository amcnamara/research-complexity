import Std

/- Only the score deduction.  The probabilistic construction in the note
supplies the exchange at each winner, for the same family of cuts. -/
namespace PartitionExchange

variable {Word : Type} (score : Word → Nat) (cut : Nat → Word → Prop)
  (stage : Nat → Word → Prop) (rise : Word → Word → Prop)

theorem grow (T : Nat) (start : Word) (hstart : stage 0 start)
    (readout : ∀ j x, cut j x ↔ j ≤ score x)
    (boundary : ∀ y z, rise y z → score y < score z)
    (swap : ∀ i x, i < T → stage i x →
      ∃ y z, cut (score x) y ∧ rise y z ∧ stage (i+1) z) :
    ∃ z, stage T z ∧ score start + T ≤ score z := by
  suffices ∀ i, i ≤ T → ∃ x, stage i x ∧ score start + i ≤ score x from
    this T (Nat.le_refl _)
  intro i
  induction i with
  | zero =>
    intro _
    exact ⟨start, hstart, Nat.le_refl _⟩
  | succ i ih =>
    intro hi
    obtain ⟨x, hx, hs⟩ := ih (by omega)
    obtain ⟨y, z, hy, hz, hnext⟩ := swap i x hi hx
    have hxy := (readout (score x) y).mp hy
    have hyz := boundary y z hz
    exact ⟨z, hnext, by omega⟩

theorem noGuard (x y : Word) (readout : ∀ j w, cut j w ↔ j ≤ score w)
    (lower : score y < score x) (same : cut (score x) y) : False :=
  (Nat.not_le_of_lt lower) ((readout _ _).mp same)

#print axioms grow
#print axioms noGuard
end PartitionExchange
