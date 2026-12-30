import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace DownsetTest

open Finset

/-- The integer numerator when m times an average is used to estimate a sum. -/
def estimate {d b a : ℕ} (m : ℕ) (v : Fin b → Fin d → ℤ)
    (w : Fin a → Fin b) (j : Fin d) : ℤ := m * ∑ i, v (w i) j

/-- Strict error below a half, after clearing denominators. -/
def rounds {d : ℕ} (a : ℕ) (target guess : Fin d → ℤ) : Prop :=
  ∀ j, -(a : ℤ) < 2 * (guess j - a * target j) ∧
    2 * (guess j - a * target j) < (a : ℤ)

theorem unique_sum {d a : ℕ} {x y g : Fin d → ℤ}
    (hx : rounds a x g) (hy : rounds a y g) : x = y := by
  funext j
  have u := hx j
  have v := hy j
  have mulstep : ∀ s t : ℤ, s < t → (a : ℤ) * s + a ≤ (a : ℤ) * t := by
    intro s t h
    have h' : s + 1 ≤ t := by omega
    simpa [mul_add] using mul_le_mul_of_nonneg_left h' (Int.ofNat_nonneg a)
  rcases lt_trichotomy (x j) (y j) with h | h | h
  · have := mulstep _ _ h
    omega
  · exact h
  · have := mulstep _ _ h
    omega

/-- A finite cover by cells with at most b vertices. Once sampling succeeds,
    all distinct target sums can be encoded by a cell and an ordered sample. -/
theorem capacity_sums {d b a : ℕ} {C T : Type} [Fintype C] [Fintype T]
    (m : ℕ) (v : C → Fin b → Fin d → ℤ) (points : T → Fin d → ℤ)
    (inj : Function.Injective points)
    (sample : ∀ t, ∃ c : C, ∃ w : Fin a → Fin b,
      rounds a (points t) (estimate m (v c) w)) :
    Fintype.card T ≤ Fintype.card C * b^a := by
  classical
  have h (t : T) : ∃ p : C × (Fin a → Fin b),
      rounds a (points t) (estimate m (v p.1) p.2) := by
    obtain ⟨c, w, hw⟩ := sample t
    exact ⟨(c,w), hw⟩
  let code t := Classical.choose (h t)
  have ok (t : T) : rounds a (points t)
      (estimate m (v (code t).1) (code t).2) := Classical.choose_spec (h t)
  have hi : Function.Injective code := by
    intro x y eq
    have hx := ok x
    rw [eq] at hx
    exact inj (unique_sum hx (ok y))
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective code hi

#print axioms unique_sum
#print axioms capacity_sums

end DownsetTest
