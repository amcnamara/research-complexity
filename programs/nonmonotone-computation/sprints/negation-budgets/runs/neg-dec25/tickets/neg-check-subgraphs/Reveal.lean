import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite comparison for a witness that may depend on the permutation.
   x is a full permutation. j is a revealed partial permutation.
   w j is the probability of choosing its rows. Only j, not the hidden
   completion, determines the selected residual area v j. -/
namespace Reveal

open Finset Real
noncomputable section

variable {X J E : Type}

/-- Combine cell survival probabilities without independence across cells.
    The maximum residual area need only dominate the witness on S. -/
theorem area (S : Finset J) (cells : Finset E) (w v : J → ℝ)
    (keep : E → J → Prop) [∀ e, DecidablePred (keep e)] [∀ j, DecidablePred (fun e => keep e j)]
    (b : ℝ) (hw : ∀ j, 0 ≤ w j)
    (survive : ∀ e ∈ cells, b * (∑ j ∈ S, w j) ≤
      ∑ j ∈ S, if keep e j then w j else 0)
    (select : ∀ j ∈ S, ((cells.filter fun e => keep e j).card : ℝ) ≤ v j) :
    (cells.card : ℝ) * b * (∑ j ∈ S, w j) ≤ ∑ j ∈ S, w j * v j := by
  calc
    _ = ∑ _e ∈ cells, b * (∑ j ∈ S, w j) := by
      rw [sum_const, nsmul_eq_mul, mul_assoc]
    _ ≤ ∑ e ∈ cells, ∑ j ∈ S, if keep e j then w j else 0 := sum_le_sum survive
    _ = ∑ j ∈ S, ∑ e ∈ cells, if keep e j then w j else 0 := sum_comm
    _ ≤ _ := by
      apply sum_le_sum
      intro j hj
      rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
      exact mul_le_mul_of_nonneg_left (select j hj) (hw j)

/-- Exponential tilting on a subset, allowing unnormalized weights. -/
theorem tilt (S : Finset J) (w v : J → ℝ) (c V ρ : ℝ)
    (hw : ∀ j, 0 ≤ w j) (hc : 0 ≤ c)
    (prob : ρ ≤ ∑ j ∈ S, w j)
    (mean : V * (∑ j ∈ S, w j) ≤ ∑ j ∈ S, w j * v j) :
    ρ * exp (c * V) ≤ ∑ j ∈ S, w j * exp (c * v j) := by
  have diff : 0 ≤ ∑ j ∈ S, w j * (v j - V) := by
    simp only [mul_sub, sum_sub_distrib, ← sum_mul]
    rw [mul_comm V] at mean
    exact sub_nonneg.mpr mean
  calc
    _ ≤ (∑ j ∈ S, w j) * exp (c * V) :=
      mul_le_mul_of_nonneg_right prob (exp_pos _).le
    _ ≤ (∑ j ∈ S, w j) * exp (c * V) +
        (∑ j ∈ S, w j * (v j - V)) * (c * exp (c * V)) :=
      le_add_of_nonneg_right (mul_nonneg diff (mul_nonneg hc (exp_pos _).le))
    _ = ∑ j ∈ S, w j * (exp (c * V) * (c * (v j - V) + 1)) := by
      rw [sum_mul, sum_mul, ← sum_add_distrib]
      exact sum_congr rfl fun j _ => by ring
    _ ≤ _ := by
      apply sum_le_sum
      intro j _
      apply mul_le_mul_of_nonneg_left _ (hw j)
      calc
        _ ≤ exp (c * V) * exp (c * (v j - V)) :=
          mul_le_mul_of_nonneg_left (add_one_le_exp _) (exp_pos _).le
        _ = _ := by rw [← exp_add]; congr 1; ring

/-- For each revealed j the fixed-set estimate bounds its avoiding completions.
    S x may depend on all of x. Cover is needed for every j in S x, including
    those at which the chosen subset differs from the witness of x. -/
theorem compare [Fintype J] (bad : Finset X) (S : X → Finset J) (A : J → Finset X)
    (w v total : J → ℝ) (c V ρ : ℝ) (hw : ∀ j, 0 ≤ w j) (hc : 0 ≤ c)
    (cover : ∀ x ∈ bad, ∀ j ∈ S x, x ∈ A j)
    (prob : ∀ x ∈ bad, ρ ≤ ∑ j ∈ S x, w j)
    (mean : ∀ x ∈ bad, V * (∑ j ∈ S x, w j) ≤ ∑ j ∈ S x, w j * v j)
    (avoid : ∀ j, ((A j).card : ℝ) ≤ total j * exp (-(c * v j))) :
    (bad.card : ℝ) * (ρ * exp (c * V)) ≤ ∑ j, w j * total j := by
  classical
  let gain (j : J) := w j * exp (c * v j)
  have pos (j : J) : 0 ≤ gain j := mul_nonneg (hw j) (exp_pos _).le
  calc
    _ = ∑ _x ∈ bad, ρ * exp (c * V) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ x ∈ bad, ∑ j, if x ∈ A j then gain j else 0 := by
      apply sum_le_sum
      intro x hx
      refine (tilt (S x) w v c V ρ hw hc (prob x hx) (mean x hx)).trans ?_
      rw [← sum_filter]
      apply sum_le_sum_of_subset_of_nonneg
      · intro j hj
        exact mem_filter.mpr ⟨mem_univ j, cover x hx j hj⟩
      · exact fun j _ _ => pos j
    _ = ∑ j, ∑ x ∈ bad, if x ∈ A j then gain j else 0 := sum_comm
    _ ≤ _ := by
      apply sum_le_sum
      intro j _
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      have sub : bad.filter (fun x => x ∈ A j) ⊆ A j :=
        fun _ hx => (mem_filter.mp hx).2
      have le : ((bad.filter fun x => x ∈ A j).card : ℝ) ≤ (A j).card :=
        Nat.cast_le.mpr (card_le_card sub)
      refine (mul_le_mul_of_nonneg_right (le.trans (avoid j)) (pos j)).trans ?_
      unfold gain
      rw [show total j * exp (-(c * v j)) * (w j * exp (c * v j)) =
        w j * total j * (exp (-(c * v j)) * exp (c * v j)) by ring,
        ← exp_add, neg_add_cancel, exp_zero, mul_one]

end
end Reveal

#print axioms Reveal.area
#print axioms Reveal.tilt
#print axioms Reveal.compare
