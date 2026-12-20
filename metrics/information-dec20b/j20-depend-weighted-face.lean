import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace WeightedFace
open Finset

/-- Mark each legal word on both sides. Only legal rows have to sum
to one. Illegal rows of the proposal may send mass to failure. -/
theorem split {ι κ : Type} [Fintype ι] [Fintype κ]
    (q w : ι → ℝ) (K : ι → κ → ℝ)
    (hk : ∀ i j, 0 ≤ K i j)
    (h : ∀ i, ∑ j, K i j = 1) :
    ∑ i, Real.sqrt (q i * w i) =
    ∑ j, ∑ i, Real.sqrt ((q i*K i j)*(w i*K i j)) := by
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  calc
    _ = ∑ j, K i j * Real.sqrt (q i * w i) := by rw [← sum_mul, h, one_mul]
    _ = _ := by
      apply sum_congr rfl
      intro j _
      rw [show q i*K i j*(w i*K i j) = K i j ^ 2 * (q i*w i) by ring,
        Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (hk i j)]

/-- Aggregate the bounds on marked sections. p is full proposal mass
including all illegal unpinned words in each section. -/
theorem aggregate {κ : Type} [Fintype κ] (a p c : κ → ℝ)
    (hp : ∀ j, 0 ≤ p j) (hc : ∀ j, 0 ≤ c j)
    (hs : ∑ j, p j ≤ 1) (ha : ∀ j, (a j)^2 ≤ p j*c j) :
    (∑ j, a j)^2 ≤ ∑ j, c j := by
  have hb : |∑ j, a j| ≤ ∑ j, Real.sqrt (p j) * Real.sqrt (c j) := by
    apply (abs_sum_le_sum_abs _ _).trans
    apply sum_le_sum
    intro j _
    rw [← Real.sqrt_mul (hp j), ← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt (ha j)
  rw [← sq_abs]
  apply (pow_le_pow_left₀ (abs_nonneg _) hb 2).trans
  apply (sum_mul_sq_le_sq_mul_sq _ _ _).trans
  simp_rw [Real.sq_sqrt (hp _), Real.sq_sqrt (hc _)]
  exact mul_le_of_le_one_left (sum_nonneg (fun j _ => hc j)) hs

noncomputable def markCost (w : Fin 4 → ℝ) (t : ℝ) : Option (Fin 4) → ℝ
  | none => 3*t
  | some j => w j - t

theorem costSum (n : ℕ) (w : Fin n → Fin 4 → ℝ) (t : Fin n → ℝ) :
    ∑ m : Fin n → Option (Fin 4), ∏ i, markCost (w i) (t i) (m i) =
    ∏ i, ((∑ j, w i j) - t i) := by
  rw [← Fintype.prod_sum (fun i j => markCost (w i) (t i) j)]
  apply prod_congr rfl
  intro i _
  rw [Fintype.sum_option]
  simp [markCost, sum_sub_distrib]
  ring

/-- Spectral tail overlap at a point. -/
theorem tail (p q w t : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ht : 0 ≤ t) (hd : p ≤ t^2 * w) :
    min p q ≤ t * Real.sqrt (q*w) := by
  have h : (min p q)^2 ≤ t^2 * (q*w) := by
    calc
      _ ≤ q*p := by
        rw [sq]
        exact mul_le_mul (min_le_right _ _) (min_le_left _ _) (le_min hp hq) hq
      _ ≤ q*(t^2*w) := mul_le_mul_of_nonneg_left hd hq
      _ = _ := by ring
  apply le_trans (le_abs_self _)
  rw [← Real.sqrt_sq_eq_abs, ← Real.sqrt_sq ht, ← Real.sqrt_mul (sq_nonneg _)]
  exact Real.sqrt_le_sqrt h

#print axioms split
#print axioms aggregate
#print axioms costSum
#print axioms tail
end WeightedFace
