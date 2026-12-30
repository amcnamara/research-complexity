import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators

/-! The two deterministic implications on a kept cell for one selector.
Different columns can have different exceptional subsets. -/
namespace WeakOrder.Charge
noncomputable section
open Finset
open scoped Classical
variable {J L S : Type*} [Fintype J] [Nonempty J] [Fintype L] [Fintype S]

def peak (b : J → ℝ) := univ.sup' univ_nonempty b

def flag (τ m : ℝ) (b : J → ℝ) : ℝ := if τ ≤ m * peak b then 1 else 0

theorem upper (τ m : ℝ) (b c : J → ℝ) (pm : 0 ≤ m) (le : peak b ≤ peak c) :
    flag τ m b ≤ flag τ m c := by
  unfold flag
  by_cases h : τ ≤ m * peak b
  · rw [if_pos h, if_pos (h.trans (mul_le_mul_of_nonneg_left le pm))]
  · rw [if_neg h]
    split <;> norm_num

/-- Use τ = p θ and m the original row mean. Each nonstar hit is
financed by some actual column, even on a clipped subset. -/
theorem nonstar (τ : ℝ) (m : L → ℝ) (b : L → J → ℝ)
    (pm : ∀ l, 0 ≤ m l) (nb : ∀ l j, 0 ≤ b l j) :
    τ * (∑ l, flag τ (m l) (b l)) ≤ ∑ j, ∑ l, m l * b l j := by
  rw [mul_sum, sum_comm (s := univ) (t := univ)]
  apply sum_le_sum
  intro l _
  have nn (j : J) (_ : j ∈ univ) := mul_nonneg (pm l) (nb l j)
  unfold flag
  split
  next h =>
    obtain ⟨j, hj, e⟩ := exists_mem_eq_sup' univ_nonempty (b l)
    change peak (b l) = b l j at e
    rw [mul_one]
    rw [e] at h
    exact h.trans (single_le_sum nn hj)
  next => rw [mul_zero]; exact sum_nonneg nn

/-- `take` marks the large informative terms. `quota` is zero on
ineligible or discarded columns. `cost` is the squared projected norm
multiplied by the inverse squared informativeness threshold factor. -/
theorem star (τ budget : ℝ) (m : L → ℝ) (b : S → L → J → ℝ) (w : S → ℝ)
    (take : J → S → L → Prop) (quota scale : J → ℝ) (cost : J → L → ℝ)
    (pm : ∀ l, 0 ≤ m l) (pw : ∀ s, 0 ≤ w s) (ps : ∀ j, 0 ≤ scale j)
    (pc : ∀ j l, 0 ≤ cost j l) (row : ∀ l, ∑ j, cost j l ≤ budget)
    (mass : ∀ j s l, take j s l → τ ≤ m l * b s l j)
    (norm : ∀ j s l, take j s l → scale j ≤ cost j l)
    (supply : ∀ j, quota j ≤ ∑ s, w s * ∑ l, if take j s l then (1:ℝ) else 0) :
    (∑ j, scale j * quota j) ≤ budget * ∑ l, ∑ s, w s * flag τ (m l) (b s l) := by
  have each (s : S) (l : L) :
      (∑ j, scale j * (if take j s l then (1:ℝ) else 0)) ≤
      budget * flag τ (m l) (b s l) := by
    unfold flag
    split
    next =>
      rw [mul_one]
      refine le_trans (sum_le_sum ?_) (row l)
      intro j _
      split
      next h => rw [mul_one]; exact norm j s l h
      next => rw [mul_zero]; exact pc j l
    next h =>
      rw [mul_zero]
      apply sum_nonpos
      intro j _
      have nt : ¬take j s l := fun e => h ((mass j s l e).trans
        (mul_le_mul_of_nonneg_left (le_sup' (b s l) (mem_univ j)) (pm l)))
      rw [if_neg nt, mul_zero]
  calc
    _ ≤ ∑ j, scale j * ∑ s, w s * ∑ l, if take j s l then (1:ℝ) else 0 :=
      sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (supply j) (ps j)
    _ = ∑ s, w s * ∑ l, ∑ j, scale j * (if take j s l then (1:ℝ) else 0) := by
      simp only [mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro s _
      rw [sum_comm]
      apply sum_congr rfl
      intro l _
      apply sum_congr rfl
      intro j _
      exact mul_left_comm _ _ _
    _ ≤ ∑ s, w s * ∑ l, budget * flag τ (m l) (b s l) :=
      sum_le_sum fun s _ => mul_le_mul_of_nonneg_left (sum_le_sum fun l _ => each s l) (pw s)
    _ = _ := by
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => mul_left_comm _ _ _

#print axioms upper
#print axioms nonstar
#print axioms star

end
end WeakOrder.Charge
