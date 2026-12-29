import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace ScoreParity

variable {I : Type*} [Fintype I] [DecidableEq I]

def flip (j : I) (x : I → Bool) (i : I) : Bool := if i = j then !(x i) else x i

def sign (x : I → Bool) : ℝ := ∏ i, if x i then (-1 : ℝ) else 1

omit [Fintype I] in
theorem twice (j : I) (x : I → Bool) : flip j (flip j x) = x := by
  ext i
  by_cases h : i = j <;> simp [flip, h]

theorem signFlip (j : I) (x : I → Bool) : sign (flip j x) = -sign x := by
  have h :
      (∏ i ∈ univ.erase j, if flip j x i then (-1 : ℝ) else 1) =
      (∏ i ∈ univ.erase j, if x i then (-1 : ℝ) else 1) := by
    apply prod_congr rfl
    intro i hi
    simp [flip, (mem_erase.mp hi).1]
  unfold sign
  rw [← prod_erase_mul univ (fun i => if flip j x i then (-1 : ℝ) else 1) (mem_univ j),
      ← prod_erase_mul univ (fun i => if x i then (-1 : ℝ) else 1) (mem_univ j), h]
  cases hx : x j <;> simp [flip, hx]

/-- A term missing a switch has zero correlation with parity. -/
theorem cancel (f : (I → Bool) → ℝ) (j : I) (avoid : ∀ x, f (flip j x) = f x) :
    ∑ x, sign x * f x = 0 := by
  let e : (I → Bool) ≃ (I → Bool) := ⟨flip j, flip j, twice j, twice j⟩
  have h := e.sum_comp (fun x => sign x * f x)
  change ∑ x, sign (flip j x) * f (flip j x) = ∑ x, sign x * f x at h
  simp_rw [signFlip, avoid, neg_mul, sum_neg_distrib] at h
  linarith

/-- Distinct terms may omit different coordinates. -/
theorem noExpansion {K : Type*} (s : Finset K) (f : K → (I → Bool) → ℝ)
    (avoids : ∀ k ∈ s, ∃ j : I, ∀ x, f k (flip j x) = f k x)
    (sep : ∀ x, 0 < sign x * (∑ k ∈ s, f k x)) : False := by
  have h : 0 < ∑ x, sign x * (∑ k ∈ s, f k x) := sum_pos (fun x _ => sep x) univ_nonempty
  simp_rw [mul_sum] at h
  rw [sum_comm] at h
  refine (ne_of_gt h) (sum_eq_zero ?_)
  intro k hk
  obtain ⟨j,hj⟩ := avoids k hk
  exact cancel (f k) j hj

/-- A fixed-total selector charges two pairs of events rather than a triple. -/
theorem selected {K : Type*} (s : Finset K) (h a b : K → ℝ)
    (q : ℝ) (total : ∑ i ∈ s, h i = q) :
    ∑ i ∈ s, h i * (a i - b i) =
     (∑ i ∈ s, h i * a i) + (∑ i ∈ s, h i * (1-b i)) - q := by
  rw [← total, ← sum_add_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intros
  ring

#print axioms twice
#print axioms signFlip
#print axioms cancel
#print axioms noExpansion
#print axioms selected

end ScoreParity
