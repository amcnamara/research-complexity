import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ShallowPool

/-- In a linearly ordered exposure an increasing bit can have only
    one pivotal edge. The random ordering almost surely has no ties. -/
theorem uniquePivotal {E : Type} [LinearOrder E] (f : Set E → Prop)
    (h : ∀ a b : Set E, a ⊆ b → f a → f b)
    {i j : E} (il : ¬ f {e | e < i}) (ih : f {e | e ≤ i})
    (jl : ¬ f {e | e < j}) (jh : f {e | e ≤ j}) : i = j := by
  rcases lt_trichotomy i j with lt | eq | gt
  · exact (jl (h _ _ (fun _ he => lt_of_le_of_lt he lt) ih)).elim
  · exact eq
  · exact (il (h _ _ (fun _ he => lt_of_le_of_lt he gt) jh)).elim

/-- A Boolean load on a small support can be completed positively
    to one plus the Hamming weight. -/
theorem helperMono {E : Type} (g : Finset E → ℕ) (bit : ∀ x, g x ≤ 1)
    {x y : Finset E} (inc : x ⊆ y) :
    x.card + 1 - g x ≤ y.card + 1 - g y := by
  by_cases eq : x = y
  · rw [eq]
  have lt := Finset.card_lt_card (show x ⊂ y from
    ⟨inc, fun hy => eq (Finset.Subset.antisymm inc hy)⟩)
  have := bit y
  omega

theorem countPairs (x : ℕ) (h : 2 ≤ x) : x ≤ x * (x - 1) :=
  Nat.le_mul_of_pos_right x (by omega)

/-- Conditional loss in the bounded score. -/
theorem gap (yes no gamma eps slope span tail low high : ℝ)
    (bias : gamma ≤ yes - no) (s : 0 ≤ slope)
    (distance : high - low ≤ span)
    (budget : slope * span + tail ≤ gamma - eps) :
    eps ≤ yes + slope * low - (no + slope * high + tail) := by
  linarith [mul_le_mul_of_nonneg_left distance s]

#print axioms uniquePivotal
#print axioms helperMono
#print axioms countPairs
#print axioms gap

end ShallowPool
