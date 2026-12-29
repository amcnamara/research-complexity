import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

namespace PricedComponents

/-- Parent history rails are correct. The positive OR flags compare to
the endpoints indexed by the actual count. -/
theorem gate {ι : Type} [LinearOrder ι] {K : ι} (e : ι → ℤ) (sorted : Monotone e)
    (a : ℤ) : (∃ k, k ≤ K ∧ a ≤ e k) ↔ a ≤ e K := by
  constructor
  · rintro ⟨k, h, g⟩
    exact g.trans (sorted h)
  · exact fun h => ⟨K, le_rfl, h⟩

/-- Inside the moving interval only the true count has a live flag,
including at repeated endpoints. -/
theorem live {ι : Type} [LinearOrder ι] {K : ι} {a : ℤ} (l r : ι → ℤ)
    (ordered : ∀ i j, i < j → r i ≤ l j)
    (lower : l K < a) (upper : a ≤ r K)
    (k : ι) : (k ≤ K ∧ a ≤ r k) ↔ k = K := by
  constructor
  · rintro ⟨hk,ha⟩
    rcases hk.eq_or_lt with h | h
    · exact h
    · exact ((not_lt_of_ge (ha.trans (ordered k K h))) lower).elim
  · rintro rfl
    exact ⟨le_rfl,upper⟩

/-- Conditional centering by the square telescoping identity. -/
theorem centerStep (x p : ℝ) :
    p * (x + p / 2) = ((x + p)^2 - x^2) / 2 := by
  linarith

/-- Upper and lower clipping arithmetic, in the actual cut coordinate. -/
theorem clips {l m r j z h : ℤ} (_left : l ≤ m) (_right : m ≤ r)
    (inL : l < j-z) (inR : j-z ≤ r) :
    ((j ≤ z + m + min h (r-m)) ↔ j-m-h ≤ z) ∧
    ((z + m - min h (m-l) < j) ↔ z < j-m+h) := by
  omega

/-- Numerical consequence with M equal to the physical input length. -/
theorem paid {P v d h ρ D t : ℝ} (stars : v*t ≤ D) (host : P = 16*v)
    (cuts : h*ρ-P*d ≤ D+P*t) (drift : P*d ≤ h*ρ/2) : h*ρ/34 ≤ D := by
  rw [host] at cuts drift
  linarith

#print axioms gate
#print axioms live
#print axioms centerStep
#print axioms clips
#print axioms paid

end PricedComponents
