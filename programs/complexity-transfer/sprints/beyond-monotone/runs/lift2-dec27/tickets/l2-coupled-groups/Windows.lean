import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith

/-! One-sided windows for both connectives, with guards on overlapping maps. -/
namespace CoupledWindow

/-- A clipped decision for every guessed exterior count. -/
def offsetTest (s : ℕ) (out : ℕ → Prop) := ∃ t : ℕ, t ≤ s ∧ out t

theorem offset (w s : ℕ) (a b : ℤ) (f : Prop) (out : ℕ → Prop)
    (pos : ∀ t : ℕ, f → a - t ≤ (w : ℤ) → out t)
    (neg : ∀ t : ℕ, ¬f → (w : ℤ) ≤ b - t → ¬out t) :
    (f → a ≤ (w : ℤ) + s → offsetTest s out) ∧
    (¬f → (w : ℤ) + s ≤ b → ¬offsetTest s out) := by
  constructor
  · intro hf hw
    exact ⟨s, le_rfl, pos s hf (by omega)⟩
  · rintro hf hw ⟨t, hts, ho⟩
    exact neg t hf (by omega) ho

variable {I : Type}

/-- The product need only be increasing in the block decisions. -/
theorem aggregate (gate : (I → Prop) → Prop)
    (mono : ∀ f d, (∀ i, f i → d i) → gate f → gate d)
    (f d : I → Prop) (w a b : ℤ)
    (pos : ∀ i, f i → a ≤ w → d i)
    (neg : ∀ i, ¬f i → w ≤ b → ¬d i) :
    (gate f → a ≤ w → gate d) ∧ (¬gate f → w ≤ b → ¬gate d) := by
  classical
  constructor
  · exact fun hf hw => mono f d (fun i hi => pos i hi hw) hf
  · intro hf hw hd
    apply hf
    apply mono d f _ hd
    intro i hi
    by_contra h
    exact neg i h hw hi

/-- Only one good guard is needed on a positive. All live guards matter
on a negative. The score is the score of the actual host word. -/
theorem joint (yes no escape : Prop) (guard value decision : I → Prop)
    (score : I → ℕ) (z a b : ℕ)
    (live : a ≤ z ∧ z ≤ b)
    (lower : yes → ¬escape → ∃ i, guard i ∧ value i ∧ z ≤ score i)
    (upper : no → ¬escape ∧ ∀ i, guard i → ¬value i ∧ score i ≤ z)
    (pos : ∀ i, value i → a ≤ score i → decision i)
    (neg : ∀ i, ¬value i → score i ≤ b → ¬decision i) :
    (yes → escape ∨ ∃ i, guard i ∧ decision i) ∧
    (no → ¬(escape ∨ ∃ i, guard i ∧ decision i)) := by
  constructor
  · intro hy
    by_cases h : escape
    · exact Or.inl h
    · obtain ⟨i, hg, hv, hw⟩ := lower hy h
      exact Or.inr ⟨i, hg, pos i hv (live.1.trans hw)⟩
  · rintro hn (h | ⟨i, hg, hd⟩)
    · exact (upper hn).1 h
    · obtain ⟨hv, hw⟩ := (upper hn).2 i hg
      exact neg i hv (hw.trans live.2) hd

#print axioms offset
#print axioms aggregate
#print axioms joint
end CoupledWindow
