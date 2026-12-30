import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset Real

namespace MixedEntropy
variable {ι Ω : Type*} [DecidableEq ι]

/-- The real cost in natural logarithms of one support item. -/
noncomputable def term (u : ℝ) (used : Prop) [Decidable used] : ℝ :=
  log (1-u) + (if used then (1:ℝ) else 0) * (log u - log (1-u) - log 2)

theorem marginal (w : Finset Ω) (S : Ω → Finset ι) (i : ι) (u : ℝ)
    (hu : 0 < u) (hu' : u ≤ 1/2)
    (freq : (∑ x ∈ w, if i ∈ S x then (1:ℝ) else 0) ≤ w.card * u) :
    -(w.card * (u * (log 2 + 1 - log u))) ≤
      ∑ x ∈ w, term u (i ∈ S x) := by
  have hb : 0 < 1-u := by linarith
  have hneg : log u - log (1-u) - log 2 ≤ 0 := by
    have h := Real.log_le_log hu (show u ≤ 1-u by linarith)
    linarith [Real.log_nonneg (show (1:ℝ) ≤ 2 by norm_num)]
  have aux : -(1-u) * log (1-u) ≤ u := by
    have e := Real.add_one_le_exp (-log (1-u))
    rw [exp_neg, exp_log hb, ← one_div] at e
    linarith [(le_div_iff₀ hb).mp e]
  unfold term
  rw [sum_add_distrib, ← sum_mul, sum_const, nsmul_eq_mul]
  linarith [mul_le_mul_of_nonpos_right freq hneg,
    mul_le_mul_of_nonneg_left aux (Nat.cast_nonneg w.card : (0:ℝ) ≤ w.card)]

theorem item_exp (u : ℝ) (hu : 0 < u) (hu' : u ≤ 1/2) (P : Prop) [Decidable P] :
    exp (term u P + (if P then (1:ℝ) else 0) * log 2) =
        if P then u else 1-u := by
  by_cases h : P
  · simp only [term, if_pos h, one_mul]
    convert exp_log hu using 2
    ring
  · simp [term, h, exp_log (show 0 < 1-u by linarith)]

/-- Support accounting in (6) with k already subtracted from the ranks.
The cap is the conditional cube bound summed over the conditioning variable.
All marginal rates are unconditional. -/
theorem support (w : Finset Ω) (s : Finset ι) (S : Ω → Finset ι)
    (gap : Ω → ℝ) (u : ι → ℝ)
    (sub : ∀ x ∈ w, S x ⊆ s)
    (pos : ∀ i ∈ s, 0 < u i) (small : ∀ i ∈ s, u i ≤ 1/2)
    (freq : ∀ i ∈ s, (∑ x ∈ w, if i ∈ S x then (1:ℝ) else 0) ≤ w.card * u i)
    (cap : ∀ t ∈ s.powerset,
      (∑ x ∈ w, (if S x = t then exp ((gap x - t.card) * log 2) else 0)) ≤ w.card) :
    (∑ x ∈ w, gap x) * log 2 ≤
      w.card * ∑ i ∈ s, u i * (log 2 + 1 - log (u i)) := by
  let mass := fun t : Finset ι => (∏ i ∈ t, u i) * ∏ i ∈ s \ t, (1-u i)
  let score := fun x => gap x * log 2 + ∑ i ∈ s, term (u i) (i ∈ S x)
  have hh (x : Ω) (hx : x ∈ w) :
      exp (score x) = exp ((gap x - (S x).card) * log 2) * mass (S x) := by
    have he : score x = (gap x - (S x).card) * log 2 +
        ∑ i ∈ s, (term (u i) (i ∈ S x) + (if i ∈ S x then (1:ℝ) else 0) * log 2) := by
      rw [sum_add_distrib, ← sum_mul, sum_ite_mem, inter_eq_right.mpr (sub x hx), sum_const,
        nsmul_eq_mul, mul_one]
      unfold score
      ring
    rw [he, exp_add, exp_sum]
    congr 1
    calc
      _ = ∏ i ∈ s, if i ∈ S x then u i else 1-u i :=
        prod_congr rfl fun i hi => item_exp _ (pos i hi) (small i hi) _
      _ = _ := by
        rw [← prod_sdiff (sub x hx), mul_comm]
        exact congrArg₂ (· * ·) (prod_congr rfl fun i hi => if_pos hi)
          (prod_congr rfl fun i hi => if_neg (mem_sdiff.mp hi).2)
  have hupper : ∑ x ∈ w, exp (score x) ≤ (w.card : ℝ) := by
    calc
      _ = ∑ x ∈ w, ∑ t ∈ s.powerset,
          (if S x = t then exp ((gap x - t.card) * log 2) else 0) * mass t := by
        refine sum_congr rfl fun x hx => ?_
        simp only [ite_mul, zero_mul, sum_ite_eq, mem_powerset, sub x hx, if_true]
        exact hh x hx
      _ ≤ ∑ t ∈ s.powerset, (w.card : ℝ) * mass t := by
        rw [sum_comm]
        refine sum_le_sum fun t ht => ?_
        rw [← sum_mul]
        refine mul_le_mul_of_nonneg_right (cap t ht) ?_
        exact mul_nonneg (prod_nonneg fun i hi => (pos i (mem_powerset.mp ht hi)).le)
          (prod_nonneg fun i hi => by linarith [small i (mem_sdiff.mp hi).1])
      _ = _ := by
        unfold mass
        rw [← mul_sum, ← prod_add u (fun i => 1-u i)]
        simp
  have htotal : ∑ x ∈ w, score x ≤ 0 := by
    have h := le_trans (sum_le_sum (s := w) (fun x _ => add_one_le_exp (score x))) hupper
    rw [sum_add_distrib, sum_const, nsmul_eq_mul, mul_one] at h
    linarith
  unfold score at htotal
  rw [sum_add_distrib, ← sum_mul, sum_comm (s := w)] at htotal
  have hlower := sum_le_sum (fun i hi => marginal w S i (u i) (pos i hi) (small i hi) (freq i hi))
  rw [sum_neg_distrib, ← mul_sum] at hlower
  linarith

#print axioms MixedEntropy.support
end MixedEntropy
