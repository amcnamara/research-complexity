import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! The source map names at most one source per tournament.
All sums below allow negative weights and real coefficients. -/

namespace DeleteSources
open Finset

variable {Ω V J : Type*} [Fintype Ω] [Fintype V] [Fintype J]

noncomputable def pair (μ f : Ω → ℝ) : ℝ := ∑ x, μ x * f x

noncomputable def part (s : Ω → Option V) (μ : Ω → ℝ) (i : Option V)
    (x : Ω) : ℝ := by
  classical
  exact if s x = i then μ x else 0

theorem split (s : Ω → Option V) (μ f : Ω → ℝ) :
    pair (part s μ none) f =
      pair μ f - ∑ v : V, pair (part s μ (some v)) f := by
  classical
  unfold pair
  rw [sum_comm, ← sum_sub_distrib]
  refine sum_congr rfl fun x _ => ?_
  cases e : s x with
  | none => simp [part, e]
  | some v => simp [part, e, ite_mul]

theorem dropMass (s : Ω → Option V) (μ : Ω → ℝ)
    (norm : pair μ (fun _ => 1) = 1)
    (bare : ∀ v, pair (part s μ (some v)) (fun _ => 1) = 0) :
    pair (part s μ none) (fun _ => 1) = 1 := by
  simp [split, norm, bare]

theorem dropBound (s : Ω → Option V) (μ f : Ω → ℝ) (b : ℝ) (hb : 0 ≤ b)
    (column : (∀ x, s x = none → f x = 0) ∨
      (|pair μ f| ≤ b ∧ ∀ v, |pair (part s μ (some v)) f| ≤ b)) :
    |pair (part s μ none) f| ≤ (Fintype.card V + 1 : ℝ) * b := by
  classical
  rcases column with h | ⟨h, h'⟩
  · have hz : pair (part s μ none) f = 0 := by
      refine sum_eq_zero fun x _ => ?_
      by_cases he : s x = none
      · rw [h x he, mul_zero]
      · simp [part, he]
    rw [hz, abs_zero]
    positivity
  rw [split]
  refine (abs_sub _ _).trans ?_
  have hs := (abs_sum_le_sum_abs (fun v => pair (part s μ (some v)) f) univ).trans
    (sum_le_sum (fun v _ => h' v))
  refine (add_le_add h hs).trans ?_
  simp only [sum_const, card_univ, nsmul_eq_mul]
  exact le_of_eq (by ring)

theorem pay (s : Ω → Option V) (μ : Ω → ℝ) (f : J → Ω → ℝ)
    (c : J → ℝ) (b : ℝ) (hb : 0 ≤ b)
    (norm : pair μ (fun _ => 1) = 1)
    (bare : ∀ v, pair (part s μ (some v)) (fun _ => 1) = 0)
    (column : ∀ j, (∀ x, s x = none → f j x = 0) ∨
      (|pair μ (f j)| ≤ b ∧ ∀ v, |pair (part s μ (some v)) (f j)| ≤ b))
    (identity : ∀ x, ∑ j, c j * f j x = 1) :
    1 ≤ (∑ j, |c j|) * ((Fintype.card V + 1 : ℝ) * b) := by
  have he : ∑ j, c j * pair (part s μ none) (f j) = 1 := by
    simp only [pair, mul_sum]
    rw [sum_comm, ← dropMass s μ norm bare]
    refine sum_congr rfl fun x _ => ?_
    rw [← identity x, mul_sum]
    exact sum_congr rfl fun j _ => by ring
  calc
    1 = |∑ j, c j * pair (part s μ none) (f j)| := by rw [he, abs_one]
    _ ≤ ∑ j, |c j * pair (part s μ none) (f j)| := abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      rw [sum_mul]
      refine sum_le_sum fun j _ => ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (dropBound s μ _ b hb (column j)) (abs_nonneg _)

#print axioms split
#print axioms dropMass
#print axioms dropBound
#print axioms pay

end DeleteSources
