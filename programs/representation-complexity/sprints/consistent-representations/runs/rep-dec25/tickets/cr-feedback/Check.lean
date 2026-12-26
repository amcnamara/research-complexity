import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Analysis.SpecialFunctions.Log.Basic

open Finset
namespace Feedback

/-- Probability of j detections out of n, for 0 ≤ p ≤ 1. -/
def mass (n : ℕ) (p : ℝ) (j : ℕ) :=
  p ^ j * (1-p) ^ (n-j) * (n.choose j : ℝ)

theorem mass_sum (n : ℕ) (p : ℝ) :
    ∑ j ∈ range (n + 1), mass n p j = 1 := by
  unfold mass
  rw [← add_pow, add_sub_cancel, one_pow]

theorem shift (n j : ℕ) (p : ℝ) :
    mass n p j * (p * (n + 1 : ℝ) / (j + 1 : ℝ)) = mass (n+1) p (j+1) := by
  have c : (n + 1 : ℝ) * (n.choose j : ℝ) =
      ((n+1).choose (j+1) : ℝ) * (j+1 : ℝ) := by
    exact_mod_cast Nat.succ_mul_choose_eq n j
  unfold mass
  rw [Nat.add_sub_add_right, pow_succ, ← mul_div_assoc,
      div_eq_iff (by positivity : (j + 1 : ℝ) ≠ 0)]
  linear_combination p ^ j * (1-p) ^ (n-j) * p * c

theorem reciprocal (n : ℕ) (p : ℝ) :
    ∑ j ∈ range (n+1), mass n p j * (p * (n+1 : ℝ) / (j+1 : ℝ)) =
      1 - (1-p) ^ (n+1) := by
  simp_rw [shift]
  have h := mass_sum (n+1) p
  rw [sum_range_succ'] at h
  exact eq_sub_of_add_eq (by simpa [mass] using h)

/-- Conditional expected log estimate used after (4). -/
theorem log_tilt (n : ℕ) (hn : 0 < n) {p μ : ℝ} (hp : 0 < p) (hp' : p ≤ 1)
    (hμ : 0 < μ) :
    Real.log (n / μ) ≤ ∑ j ∈ range (n+1), mass n p j *
      Real.log ((j+1 : ℝ) / (p * μ)) := by
  have h : 0 ≤ 1-p := sub_nonneg.mpr hp'
  have hsum :
      ∑ j ∈ range (n+1), mass n p j * (Real.log (n / μ) -
        Real.log ((j+1 : ℝ) / (p * μ))) ≤
      ∑ j ∈ range (n+1), mass n p j * (p * (n+1 : ℝ) / (j+1 : ℝ) - 1) := by
    apply sum_le_sum
    intro j _
    apply mul_le_mul_of_nonneg_left _ (by unfold mass; positivity)
    rw [← Real.log_div (by positivity) (by positivity),
        show (n : ℝ) / μ / ((j+1 : ℝ) / (p * μ)) = p * n / (j+1 : ℝ) by field_simp; ring]
    exact le_trans (Real.log_le_sub_one_of_pos (by positivity))
      (sub_le_sub_right (div_le_div_of_nonneg_right
        (mul_le_mul_of_nonneg_left (by linarith : (n : ℝ) ≤ n+1) hp.le)
        (by positivity)) 1)
  simp only [mul_sub, sum_sub_distrib, ← sum_mul, mul_one, mass_sum, one_mul,
    reciprocal] at hsum
  linarith [pow_nonneg h (n+1)]

/-- One atom of a divergence. Absolute continuity deals with zero denominators. -/
noncomputable def atom (a b : ℝ) := a * Real.log (a / b)

theorem atom_bound {a b t : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hac : b = 0 → a = 0) (ht : 0 < t) :
    a * Real.log t - b * (t-1) ≤ atom a b - a + b := by
  rcases ha.eq_or_lt with h|h
  · rw [← h]
    simp only [atom, zero_mul]
    nlinarith [mul_nonneg hb ht.le]
  have bp : 0 < b := lt_of_le_of_ne hb (fun h' => h.ne' (hac h'.symm))
  have key := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (show 0 < b*t/a by positivity)) ha
  rw [Real.log_div (by positivity) h.ne', Real.log_mul bp.ne' ht.ne',
    mul_sub a _ 1, mul_div_cancel₀ _ h.ne'] at key
  unfold atom
  rw [Real.log_div h.ne' bp.ne']
  linarith

noncomputable def bern (u v : ℝ) := atom u v + atom (1-u) (1-v)

/-- Pointwise Bernoulli inequality for the posterior and prior in (3). -/
theorem bern_bound {u v t : ℝ} (hu : u ∈ Set.Icc (0 : ℝ) 1)
    (hv : v ∈ Set.Icc (0 : ℝ) 1) (h0 : v = 0 → u = 0)
    (h1 : v = 1 → u = 1) (ht : 0 < t) :
    u * Real.log t - v * (t-1) ≤ bern u v := by
  have a := atom_bound hu.1 hv.1 h0 ht
  have b := atom_bound (sub_nonneg.mpr hu.2) (sub_nonneg.mpr hv.2)
    (fun h => sub_eq_zero.mpr (h1 (sub_eq_zero.mp h).symm).symm) zero_lt_one
  rw [Real.log_one] at b
  unfold bern
  linarith

noncomputable def tilt (p μ : ℝ) (j : ℕ) := (j+1 : ℝ) / (p * μ)

theorem lift_log {p μ : ℝ} (hp : 0 < p) (hp' : p ≤ 1) (hμ : 0 < μ)
    {n m : ℕ} (hn : n ≤ m) :
    n * Real.log (n / μ) ≤ ∑ j ∈ range (m+1),
      n * mass n p j * Real.log (tilt p μ j) := by
  have hsub : range (n+1) ⊆ range (m+1) := range_mono (Nat.succ_le_succ hn)
  rw [← sum_subset hsub]
  · by_cases hz : n = 0
    · simp [hz]
    have h := mul_le_mul_of_nonneg_left
      (log_tilt n (Nat.pos_of_ne_zero hz) hp hp' hμ) (Nat.cast_nonneg (α := ℝ) n)
    rw [mul_sum] at h
    simpa only [tilt, mul_assoc] using h
  · intro j _ hj
    have hj' : n < j := by simp at hj; omega
    simp [mass, Nat.choose_eq_zero_of_lt hj']

variable {A I : Type} [Fintype A] [Fintype I]

/-- The sum of posterior block probabilities is the conditional mean occupancy.
    The joint first moment hypothesis is expressed without division by q j. -/
theorem tilted_sum {p μ : ℝ} (hp : 0 < p) (hp' : p ≤ 1) (hμ : 0 < μ)
    {m : ℕ} (w : A → ℝ) (s : A → ℕ) (q : ℕ → ℝ) (u : I → ℕ → ℝ)
    (hw : ∀ a, 0 ≤ w a) (hs : ∀ a, s a ≤ m)
    (hjoint : ∀ j ∈ range (m+1), q j * (∑ i, u i j) =
      ∑ a, w a * (s a * mass (s a) p j)) :
    ∑ a, w a * (s a * Real.log (s a / μ)) ≤
    ∑ j ∈ range (m+1), q j * (∑ i, u i j) * Real.log (tilt p μ j) := by
  calc
    _ ≤ ∑ a, w a * ∑ j ∈ range (m+1), s a * mass (s a) p j *
        Real.log (tilt p μ j) := sum_le_sum fun a _ =>
          mul_le_mul_of_nonneg_left (lift_log hp hp' hμ (hs a)) (hw a)
    _ = _ := by
      simp_rw [mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro j hj
      rw [← mul_sum, hjoint j hj, sum_mul]
      simp only [mul_assoc]

/-- This combines (3) and (4) for a finite joint distribution. Here w weights
    the original states, q the observations, u gives the posterior block means
    and v the prior ones. The conditional and marginal moment identities,
    including the known mean of the thinned count, are explicit hypotheses. -/
theorem block_charge {p μ : ℝ} (hp : 0 < p) (hp' : p ≤ 1) (hμ : 0 < μ)
    {m : ℕ} (w : A → ℝ) (s : A → ℕ) (q : ℕ → ℝ) (u : I → ℕ → ℝ) (v : I → ℝ)
    (hw : ∀ a, 0 ≤ w a) (hs : ∀ a, s a ≤ m)
    (hjoint : ∀ j ∈ range (m+1), q j * (∑ i, u i j) =
      ∑ a, w a * (s a * mass (s a) p j))
    (hq : ∀ j ∈ range (m+1), 0 ≤ q j)
    (hq1 : ∑ j ∈ range (m+1), q j = 1)
    (hey : ∑ j ∈ range (m+1), q j * j = p * μ)
    (hvsum : ∑ i, v i = μ)
    (hv : ∀ i, v i ∈ Set.Icc (0 : ℝ) 1)
    (hu : ∀ i j, j ∈ range (m+1) → u i j ∈ Set.Icc (0 : ℝ) 1)
    (h0 : ∀ i j, j ∈ range (m+1) → v i = 0 → u i j = 0)
    (h1 : ∀ i j, j ∈ range (m+1) → v i = 1 → u i j = 1) :
    (∑ a, w a * (s a * Real.log (s a / μ))) - 1/p ≤
      ∑ i, ∑ j ∈ range (m+1), q j * bern (u i j) (v i) := by
  have cost : ∑ j ∈ range (m+1), q j * (μ * (tilt p μ j - 1)) = 1/p := by
    have g (j : ℕ) : q j * (μ * (tilt p μ j - 1)) =
        (q j * j + q j) / p - q j * μ := by
      unfold tilt
      field_simp
      ring
    simp_rw [g]
    rw [sum_sub_distrib, ← sum_div, sum_add_distrib, ← sum_mul, hq1, hey]
    field_simp
  apply le_trans (sub_le_sub_right (tilted_sum hp hp' hμ w s q u hw hs hjoint) _)
  rw [← cost, ← sum_sub_distrib, sum_comm (s := (univ : Finset I))]
  apply sum_le_sum
  intro j hj
  have vj : μ * (tilt p μ j - 1) = (∑ i, v i) * (tilt p μ j - 1) := by rw [hvsum]
  rw [mul_assoc, ← mul_sub, vj, sum_mul, sum_mul, ← sum_sub_distrib, mul_sum]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
    (bern_bound (hu i j hj) (hv i) (h0 i j hj) (h1 i j hj)
      (by unfold tilt; positivity)) (hq j hj)

/-- Row bound (5) given (2), the previous charge and data processing. -/
theorem row_bound {p info extra bits coords : ℝ} (hp : 0 < p)
    (pois : info ≤ -Real.log (1-p) + p * extra)
    (charge : extra - 1/p ≤ bits) (data : bits ≤ coords) :
    info ≤ 1 - Real.log (1-p) + p * coords := by
  have h := mul_le_mul_of_nonneg_left (le_trans charge data) hp.le
  rw [mul_sub, mul_div_cancel₀ _ hp.ne'] at h
  linarith

/-- Final algebra given the chain rule and independence at the start. -/
theorem amortize {p info coords rows : ℝ} (hp : 0 ≤ p) (hp' : p < 1)
    (chain : info ≤ (1 - Real.log (1-p)) * rows + p * coords)
    (indep : coords ≤ info) :
    info ≤ (1 - Real.log (1-p)) / (1-p) * rows := by
  rw [div_mul_eq_mul_div, le_div_iff₀ (sub_pos.mpr hp')]
  linarith [mul_le_mul_of_nonneg_left indep hp]

#print axioms reciprocal
#print axioms log_tilt
#print axioms bern_bound
#print axioms block_charge
#print axioms row_bound
#print axioms amortize

end Feedback
