import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The quadratic loss in the Bernoulli product in proof.md. -/
namespace RowNeighbors
open Real Set Finset

theorem log_quadratic {x : ℝ} (lo : -1 < x) (hi : x ≤ 1) :
    log (1 + x) ≤ x - x^2 / 4 := by
  let F (t : ℝ) := x*t - (x*t)^2/4 - log (1 + x*t)
  let slope (t : ℝ) := x*x*t*(1-x*t) / (2*(1+x*t))
  have pos (t : ℝ) (ht : t ∈ Icc (0 : ℝ) 1) : 0 < 1 + x*t := by
    rcases ht.1.eq_or_lt with h | h
    · simp [← h]
    · nlinarith [ht.2, mul_pos (show 0 < x+1 by linarith) h]
  have deriv (t : ℝ) (ht : t ∈ Icc (0 : ℝ) 1) : HasDerivAt F (slope t) t := by
    have ht' := (pos t ht).ne'
    have d := (hasDerivAt_id' t).const_mul x
    have lg := (d.const_add 1).log ht'
    convert (d.sub ((d.pow 2).div_const 4)).sub lg using 1
    dsimp [slope]
    field_simp
    ring
  have cont : ContinuousOn F (Icc 0 1) :=
    fun t ht => (deriv t ht).continuousAt.continuousWithinAt
  obtain ⟨t, ht, he⟩ := exists_hasDerivAt_eq_slope F slope
    (show (0 : ℝ) < 1 by norm_num) cont (fun x hx => deriv x (Ioo_subset_Icc_self hx))
  have nn : 0 ≤ slope t := by
    have h := pos t (Ioo_subset_Icc_self ht)
    exact div_nonneg (mul_nonneg (mul_nonneg (mul_self_nonneg x) ht.1.le)
      (by nlinarith [ht.1, ht.2])) (by linarith)
  rw [he] at nn
  simpa [F, sub_nonneg] using nn

/-- Pass from the adjusted column frequency to the actual one.
Here x = (a - d)β/d, y = (f - d)β/d and e = βε/d. -/
theorem perturbed_log {x y e : ℝ}
    (hx : -1 < x) (hx' : x ≤ 1) (hy : -1 ≤ y) (hy' : y ≤ 1)
    (he : 0 ≤ e) (close : x ≤ y + e) :
    log (1 + x) ≤ y - y^2 / 4 + 3*e/2 := by
  apply (log_quadratic hx hx').trans
  rcases le_total x y with h | h
  · nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 4-x-y by linarith)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 2+x+y by linarith)]


variable {I : Type*} [Fintype I]

/-- Sum the perturbation bound. The budget is the logarithm of (2) after
absorbing the displayed uniform error. The incidence identity is supplied. -/
theorem projection_loss (x y f : I → ℝ) (d β e L deficit : ℝ)
    (hd : 0 ≤ d) (hd' : d ≤ 1)
    (hx : ∀ i, -1 < x i) (hx' : ∀ i, x i ≤ 1)
    (hy : ∀ i, -1 ≤ y i) (hy' : ∀ i, y i ≤ 1)
    (he : 0 ≤ e) (close : ∀ i, x i ≤ y i + e)
    (budget : (∑ _i : I, 3 * e / 2) - L ≤ ∑ i, log (1 + x i))
    (norm : ∀ i, β * (f i - d) = d * y i)
    (incidence : deficit = -d * ∑ i, y i)
    (deficit_nonneg : 0 ≤ -(∑ i, y i)) :
    deficit + β^2/4 * (∑ i, (f i - d)^2) ≤ L := by
  have hf := sum_le_sum (s := univ) fun i _ =>
    perturbed_log (hx i) (hx' i) (hy i) (hy' i) he (close i)
  rw [sum_add_distrib, sum_sub_distrib] at hf
  have h₁ : deficit ≤ -(∑ i, y i) := by
    rw [incidence]
    nlinarith
  have h₂ : β^2/4 * (∑ i, (f i - d)^2) ≤ ∑ i, (y i)^2 / 4 := by
    rw [mul_sum]
    apply sum_le_sum
    intro i _
    calc
      _ = (d * y i)^2/4 := by rw [← norm]; ring
      _ ≤ (y i)^2 / 4 := by
        rw [mul_pow]
        nlinarith [mul_le_mul_of_nonneg_right (show d^2 ≤ 1 by nlinarith) (sq_nonneg (y i))]
  linarith

/-- If the mean squared deviation is at most 1/128 and the mean cut
cost at most C, one index gives a balanced cut of cost at most 2C. -/
theorem select_cut [Nonempty I] (f cost : I → ℝ) (d C : ℝ)
    (hd : 1/2 ≤ d) (hd' : d ≤ 5/8) (hc : 0 ≤ C)
    (nn : ∀ i, 0 ≤ cost i)
    (variance : 128 * (∑ i, (f i - d)^2) ≤ (Fintype.card I : ℝ))
    (total : ∑ i, cost i ≤ (Fintype.card I : ℝ)*C) :
    ∃ i, 1/4 ≤ f i ∧ f i ≤ 3/4 ∧ cost i ≤ 2*C := by
  classical
  let good := univ.filter fun i => |f i - d| < 1/8
  let bad := univ.filter fun i => ¬ |f i - d| < 1/8
  have bound : (bad.card : ℝ) ≤ 64 * (∑ i, (f i - d)^2) := by
    calc
      _ = ∑ _i ∈ bad, (1 : ℝ) := by simp
      _ ≤ ∑ i ∈ bad, 64 * (f i - d)^2 := by
        apply sum_le_sum
        intro i hi
        have ha := le_of_not_gt (mem_filter.mp hi).2
        nlinarith [sq_abs (f i - d)]
      _ ≤ ∑ i, 64 * (f i - d)^2 :=
        sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => by positivity
      _ = _ := by rw [mul_sum]
  have split : (good.card : ℝ) + bad.card = (Fintype.card I : ℝ) := by
    simpa [good, bad] using
      (sum_filter_add_sum_filter_not univ (fun i => |f i - d| < 1/8)
        (fun _ : I => (1 : ℝ)))
  have enough : (Fintype.card I : ℝ) ≤ 2 * (good.card : ℝ) := by linarith
  have someGood : good.Nonempty := by
    have hpos : (0 : ℝ) < Fintype.card I := by exact_mod_cast Fintype.card_pos
    have pos : (0 : ℝ) < good.card := by linarith
    exact card_pos.mp (by exact_mod_cast pos)
  by_contra noCut
  have hlt : (∑ _i ∈ good, 2*C) < ∑ i ∈ good, cost i := by
    apply sum_lt_sum_of_nonempty someGood
    intro i hi
    have h := abs_lt.mp (mem_filter.mp hi).2
    exact lt_of_not_ge fun hcost => noCut ⟨i, by linarith [h.1], by linarith [h.2], hcost⟩
  have hle : ∑ i ∈ good, cost i ≤ ∑ i, cost i :=
    sum_le_sum_of_subset_of_nonneg (subset_univ _) fun i _ _ => nn i
  rw [sum_const, nsmul_eq_mul] at hlt
  linarith [mul_le_mul_of_nonneg_right enough hc]

#print axioms log_quadratic
#print axioms perturbed_log
#print axioms projection_loss
#print axioms select_cut
end RowNeighbors
