import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/- Finite steps in boundary.md. -/
namespace CutBoundary
open Finset Real

variable {I : Type*} [Fintype I]

/-- Once the remote words have been fixed, a and b are the scaled conditional
likelihoods of the two panels. Each has oscillation at most s. -/
theorem panels (w a b : I → ℝ) (s : ℝ)
    (hw : ∀ i, 0 ≤ w i) (norm : ∑ i, w i = 1)
    (ha : ∀ i j, |a i - a j| ≤ s) (hb : ∀ i j, |b i - b j| ≤ s) :
    |∑ i, w i * (a i * b i) - (∑ i, w i * a i) * (∑ i, w i * b i)| ≤ s^2 := by
  have centered (x : I → ℝ) (hx : ∀ i j, |x i - x j| ≤ s) (i : I) :
      |x i - ∑ j, w j * x j| ≤ s := by
    have eq : ∑ j, w j * (x i - x j) = x i - ∑ j, w j * x j := by
      simp_rw [mul_sub, sum_sub_distrib, ← sum_mul, norm, one_mul]
    rw [← eq]
    apply le_trans (abs_sum_le_sum_abs _ _)
    calc
      _ ≤ ∑ j, w j * s := by
        apply sum_le_sum
        intro j _
        rw [abs_mul, abs_of_nonneg (hw j)]
        exact mul_le_mul_of_nonneg_left (hx i j) (hw j)
      _ = _ := by rw [← sum_mul, norm, one_mul]
  let A := ∑ i, w i * a i
  let B := ∑ i, w i * b i
  have eq : ∑ i, w i * ((a i - A) * (b i - B)) =
      (∑ i, w i * (a i * b i)) - A * B := by
    have expand (i : I) : w i * ((a i - A) * (b i - B)) =
        w i * (a i * b i) - w i * a i * B - w i * b i * A + w i * (A*B) := by ring
    simp_rw [expand, sum_add_distrib, sum_sub_distrib, ← sum_mul, norm]
    change _ - A * B - B * A + 1 * (A * B) = _
    ring
  change |(∑ i, w i * (a i * b i)) - A * B| ≤ s^2
  rw [← eq]
  apply le_trans (abs_sum_le_sum_abs _ _)
  calc
    _ ≤ ∑ i, w i * s^2 := by
      apply sum_le_sum
      intro i _
      rw [abs_mul, abs_of_nonneg (hw i), abs_mul, pow_two]
      apply mul_le_mul_of_nonneg_left _ (hw i)
      exact mul_le_mul (centered a ha i) (centered b hb i) (abs_nonneg _)
        ((abs_nonneg _).trans (centered a ha i))
    _ = _ := by rw [← sum_mul, norm, one_mul]

/-- For the entrywise square root of a probability table a²,b²,c²,d²,
the two squared singular values are l and 1-l. -/
theorem pair (a b c d l : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (mass : a^2 + b^2 + c^2 + d^2 = 1)
    (det : l * (1 - l) = (a*d - b*c)^2) :
    l ≤ 1 - 4 * (a^2*d^2 - b^2*c^2)^2 := by
  have h : 2 * (a*d + b*c) ≤ 1 := by nlinarith [sq_nonneg (a-d), sq_nonneg (b-c)]
  have h2 := pow_le_pow_left₀ (by positivity) h 2
  calc
    l = 1 - l*(1-l) - (1-l)^2 := by ring
    _ ≤ 1 - (a*d - b*c)^2 := by rw [det]; linarith [sq_nonneg (1-l)]
    _ ≤ _ := by
      have hc' := mul_le_mul_of_nonneg_left h2 (sq_nonneg (a*d - b*c))
      nlinarith only [hc']

/-- Total overlapping mass on a set of label pairs with a common bound
on squared affinity. Weights can be subprobabilities. -/
theorem badMass (w m : I → ℝ) (b : ℝ) (hb : 0 ≤ b)
    (mass : ∑ i, w i ≤ 1) (bad : ∀ i, m i ^ 2 ≤ w i * b) :
    (∑ i, m i)^2 ≤ (Fintype.card I : ℝ) * b := by
  calc
    _ ≤ (Fintype.card I : ℝ) * ∑ i, m i^2 := by
      simpa using sum_mul_sq_le_sq_mul_sq univ (fun _ : I => (1 : ℝ)) m
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
      refine (sum_le_sum (s := univ) (fun i _ => bad i)).trans ?_
      rw [← sum_mul]
      exact mul_le_of_le_one_left hb mass

/-- Charge every removed path in every component coloring that separates
its endpoints. The overload condition charges the selected edges once. -/
theorem greedy {P : Type*} [Fintype P]
    (w : I → ℝ) (cross : I → P → ℝ) (γ cost slack : ℝ)
    (hw : ∀ i, 0 ≤ w i) (norm : ∑ i, w i = 1)
    (half : ∀ p, γ ≤ 2 * ∑ i, w i * cross i p)
    (budget : ∀ i, ∑ p, cross i p ≤ cost + slack)
    (overload : 4 * cost ≤ Fintype.card P * γ) :
    Fintype.card P * γ ≤ 4 * slack := by
  have h : (Fintype.card P : ℝ) * γ ≤ 2 * (cost + slack) := by
    calc
      _ = ∑ _p : P, γ := by simp
      _ ≤ ∑ p, 2 * ∑ i, w i * cross i p := sum_le_sum (fun p _ => half p)
      _ = 2 * ∑ i, w i * ∑ p, cross i p := by
        rw [← mul_sum, sum_comm]
        simp_rw [mul_sum]
      _ ≤ 2 * ∑ i, w i * (cost + slack) := by
        apply mul_le_mul_of_nonneg_left _ (by norm_num)
        exact sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (budget i) (hw i))
      _ = _ := by rw [← sum_mul, norm, one_mul]
  linarith

#print axioms panels
#print axioms pair
#print axioms badMass
#print axioms greedy
end CutBoundary
