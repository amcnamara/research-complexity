import Cover
import Mathlib.Analysis.Convex.SpecificFunctions.Basic

namespace UnaryNet
open Finset Real
open scoped Classical
noncomputable section


theorem chord {x : ℝ} (hx : 0 ≤ x) (h : x ≤ 1) (l : ℝ) :
    exp (l*x) ≤ (exp l - 1)*x + 1 := by
  have e := convexOn_exp.2 (Set.mem_univ l) (Set.mem_univ (0 : ℝ))
    hx (sub_nonneg.mpr h) (by ring)
  simp only [smul_eq_mul, mul_zero, add_zero, exp_zero, mul_one] at e
  rw [mul_comm l x]
  linarith

theorem row {X : Type} [Fintype X] (p : X → ℝ) (u l : ℝ)
    (nn : 0 ≤ l) (unit : ∀ x, 0 ≤ p x ∧ p x ≤ 1)
    (bound : ∑ x, p x ≤ (Fintype.card X : ℝ) * u) :
    ∑ x, exp (l * p x) ≤ (Fintype.card X : ℝ) * exp ((exp l - 1) * u) := by
  have nl : 0 ≤ exp l - 1 := sub_nonneg.mpr (one_le_exp_iff.mpr nn)
  calc
    _ ≤ ∑ x, ((exp l - 1) * p x + 1) :=
      sum_le_sum fun x _ => chord (unit x).1 (unit x).2 l
    _ = (exp l - 1) * (∑ x, p x) + Fintype.card X := by
      simp [sum_add_distrib, ← mul_sum]
    _ ≤ (exp l - 1) * (Fintype.card X * u) + Fintype.card X :=
      add_le_add_right (mul_le_mul_of_nonneg_left bound nl) _
    _ = Fintype.card X * ((exp l - 1)*u + 1) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (add_one_le_exp _) (by positivity)

theorem moment {I : Type} [Fintype I] {X : I → Type} [∀ i, Fintype (X i)]
    (p : ∀ i, X i → ℝ) (u : I → ℝ) (l t : ℝ) (nn : 0 ≤ l)
    (unit : ∀ i x, 0 ≤ p i x ∧ p i x ≤ 1)
    (bound : ∀ i, ∑ x, p i x ≤ (Fintype.card (X i) : ℝ) * u i) :
    ((univ.filter (fun x : ∀ i, X i => t ≤ ∑ i, p i (x i))).card : ℝ) ≤
      Fintype.card (∀ i, X i) * exp ((exp l - 1) * (∑ i, u i) - l*t) := by
  let bad := univ.filter (fun x : ∀ i, X i => t ≤ ∑ i, p i (x i))
  rw [exp_sub, ← mul_div_assoc, le_div_iff₀ (exp_pos _)]
  calc
    _ = ∑ _x ∈ bad, exp (l*t) := by simp [bad]
    _ ≤ ∑ x ∈ bad, exp (l * (∑ i, p i (x i))) := by
      exact sum_le_sum fun _ h => exp_le_exp.mpr
        (mul_le_mul_of_nonneg_left (mem_filter.mp h).2 nn)
    _ ≤ ∑ x : ∀ i, X i, exp (l * (∑ i, p i (x i))) :=
      sum_le_univ_sum_of_nonneg fun _ => exp_nonneg _
    _ = ∏ i, ∑ j, exp (l * p i j) := by
      rw [Fintype.prod_sum (fun i j => exp (l * p i j))]
      simp only [mul_sum, exp_sum]
    _ ≤ ∏ i, ((Fintype.card (X i) : ℝ) * exp ((exp l - 1)*u i)) := by
      apply prod_le_prod
      · exact fun _ _ => sum_nonneg fun _ _ => exp_nonneg _
      · exact fun i _ => row _ _ _ nn (unit i) (bound i)
    _ = _ := by
      rw [prod_mul_distrib, Fintype.card_pi, Nat.cast_prod, mul_sum, exp_sum]

#print axioms moment
end
end UnaryNet
