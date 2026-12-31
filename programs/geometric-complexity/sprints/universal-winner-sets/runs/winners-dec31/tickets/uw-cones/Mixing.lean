import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace ConeMix

open Finset

/-- On two different supports, each block must satisfy the two
certificate inequalities. The price coefficients can then be chosen
from different tests independently, as the lifted change is common. -/
theorem mixed {J : Type} [Fintype J]
    (a b c dx dh : J → ℝ) (ds dp : ℝ)
    (left : ∀ j, dh j + a j * dx j ≤ 0)
    (right : ∀ j, dh j + b j * dx j ≤ 0)
    (mix : ∀ j, c j = a j ∨ c j = b j)
    (interval : 0 ≤ ds)
    (output : dp = (∑ j, dh j) - ds) :
    dp + (∑ j, c j * dx j) ≤ 0 := by
  have block (j : J) : dh j + c j * dx j ≤ 0 := by
    rcases mix j with e | e
    · rw [e]
      exact left j
    · rw [e]
      exact right j
  have total := sum_nonpos (s := univ) (fun j _ => block j)
  rw [sum_add_distrib] at total
  linarith

/-- At the base word with exactly the two cross bits, the two
singles can both be present while their pair price is zero. -/
theorem escape (dp single₁ single₂ pair : ℝ)
    (base : dp = -1) (first : single₁ = 1)
    (second : single₂ = 1) (offPair : pair = 0) :
    0 < dp + (single₁ + single₂ + pair) := by
  linarith

/-- The same maximizer on two prices rules out a translation
whenever the second price is positive on the displacement. -/
theorem noTranslate (value change upper : ℝ)
    (win : value = upper) (cross : 0 < change) :
    ¬ (value + change ≤ upper) := by
  linarith

#print axioms mixed
#print axioms escape
#print axioms noTranslate
end ConeMix
