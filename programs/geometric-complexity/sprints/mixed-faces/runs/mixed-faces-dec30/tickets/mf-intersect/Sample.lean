import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset Real
namespace FiberSample

variable {ι Ω : Type*} [DecidableEq ι]

/-- Product measure on subsets of a fixed finite set. -/
def mass (s : Finset ι) (p : ι → ℝ) (r : Finset ι) : ℝ :=
  (∏ i ∈ r, p i) * ∏ i ∈ s \ r, (1 - p i)

theorem covers (s d : Finset ι) (p : ι → ℝ) (hd : d ⊆ s) :
    ∑ r ∈ s.powerset, mass s p r * (if d ⊆ r then (1 : ℝ) else 0) =
      ∏ i ∈ d, p i := by
  let q := fun i => if i ∈ d then 0 else 1 - p i
  calc
    _ = ∑ r ∈ s.powerset, (∏ i ∈ r, p i) * ∏ i ∈ s \ r, q i := by
      refine sum_congr rfl fun r _ => ?_
      by_cases hr : d ⊆ r
      · rw [if_pos hr, mul_one]
        unfold mass
        congr 1
        exact prod_congr rfl fun i hi => (if_neg fun h => (mem_sdiff.mp hi).2 (hr h)).symm
      · rw [if_neg hr, mul_zero]
        obtain ⟨i, hi, hir⟩ := not_subset.mp hr
        rw [prod_eq_zero (mem_sdiff.mpr ⟨hd hi, hir⟩) (show q i = 0 from if_pos hi), mul_zero]
    _ = ∏ i ∈ s, (p i + q i) := (prod_add p q s).symm
    _ = ∏ i ∈ d, p i := by
      rw [← prod_sdiff hd]
      rw [show ∏ i ∈ s \ d, (p i + q i) = (1 : ℝ) from
        prod_eq_one fun i hi => by simp [q, (mem_sdiff.mp hi).2], one_mul]
      exact prod_congr rfl fun i hi => by simp [q, hi]

theorem moment (s : Finset ι) (p : ι → ℝ) (v : ℝ) :
    ∑ r ∈ s.powerset, mass s p r * (1 + v)^r.card =
      ∏ i ∈ s, (1 + v * p i) := by
  calc
    _ = ∑ r ∈ s.powerset, (∏ i ∈ r, ((1+v)*p i)) * ∏ i ∈ s \ r, (1-p i) := by
      refine sum_congr rfl fun r _ => ?_
      rw [prod_mul_distrib, prod_const]
      unfold mass
      ring
    _ = ∏ i ∈ s, ((1+v)*p i + (1-p i)) := (prod_add _ _ _).symm
    _ = _ := prod_congr rfl fun i _ => by ring

/-- Exponential Jensen bound for uniform draws, in unnormalized form. -/
theorem lower (w : Finset Ω) (loss : Ω → ℝ) (a : ℝ)
    (mean : ∑ x ∈ w, loss x = w.card * a) :
    w.card * exp (-a) ≤ ∑ x ∈ w, exp (-loss x) := by
  calc
    _ = ∑ x ∈ w, exp (-a) * (a - loss x + 1) := by
      rw [← mul_sum, sum_add_distrib, sum_sub_distrib, mean]
      simp [mul_comm]
    _ ≤ _ := by
      refine sum_le_sum fun x _ => ?_
      apply le_trans (mul_le_mul_of_nonneg_left (add_one_le_exp _) (exp_pos (-a)).le)
      rw [← exp_add, sub_eq_add_neg, neg_add_cancel_left]

theorem price {v c : ℝ} (hv : 0 < v) (hc : 0 < c) :
    c * √(v / c) = √(v * c) ∧ v * exp (-√(v / c)) ≤ √(v * c) := by
  let u := √(v / c)
  have hu : 0 < u := sqrt_pos.mpr (div_pos hv hc)
  have eq : c * u = √(v * c) := by
    apply (sq_eq_sq₀ (mul_pos hc hu).le (sqrt_nonneg _)).mp
    unfold u
    rw [mul_pow, sq_sqrt (div_pos hv hc).le, sq_sqrt (mul_pos hv hc).le]
    field_simp
    ring
  refine ⟨eq, ?_⟩
  rw [← eq, exp_neg, ← div_eq_mul_inv]
  apply (div_le_iff₀ (exp_pos _)).mpr
  calc
    _ = c * u * u := by
      rw [mul_assoc, ← sq, show u^2 = v/c from sq_sqrt (div_pos hv hc).le]
      field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (le_trans (le_add_of_nonneg_right zero_le_one)
      (add_one_le_exp u)) (mul_pos hc hu).le

/-- If small subsets capture few words then the sum of square roots of
slot frequencies is large. The geometric estimate enters only in cap. -/
theorem weightedSampling (w : Finset Ω) (hw : w.Nonempty) (s : Finset ι)
    (need : Ω → Finset ι) (hs : ∀ x ∈ w, need x ⊆ s)
    (c : ι → ℝ) (hc : ∀ i ∈ s, 0 < c i)
    (freq : ∀ i ∈ s, (∑ x ∈ w, if i ∈ need x then (1 : ℝ) else 0) = w.card * c i)
    (v b : ℝ) (hv : 0 < v)
    (cap : ∀ r ∈ s.powerset,
      (∑ x ∈ w, if need x ⊆ r then (1 : ℝ) else 0) ≤
        w.card * exp (-b) * (1+v)^r.card) :
    b ≤ 2 * ∑ i ∈ s, √(v * c i) := by
  let u := fun i => √(v / c i)
  let p := fun i => exp (-u i)
  let loss := fun x => ∑ i ∈ need x, u i
  let a := ∑ i ∈ s, √(v * c i)
  have mean : ∑ x ∈ w, loss x = w.card * a := by
    calc
      _ = ∑ x ∈ w, ∑ i ∈ s, if i ∈ need x then u i else 0 := by
        refine sum_congr rfl fun x hx => ?_
        rw [sum_ite_mem, inter_eq_right.mpr (hs x hx)]
      _ = _ := by
        rw [sum_comm]
        unfold a
        rw [mul_sum]
        refine sum_congr rfl fun i hi => ?_
        rw [← (price hv (hc i hi)).1, ← mul_assoc, ← freq i hi, sum_mul]
        exact sum_congr rfl fun x _ => by simp [ite_mul, u]
  have hp : ∀ r, 0 ≤ mass s p r := by
    intro r
    apply mul_nonneg (prod_nonneg fun i _ => (exp_pos _).le)
    refine prod_nonneg fun i _ => sub_nonneg.mpr ?_
    exact exp_le_one_iff.mpr (neg_nonpos.mpr (sqrt_nonneg _))
  have hbound : w.card * exp (-a) ≤ w.card * exp (-b) * exp a := by
    calc
      _ ≤ ∑ x ∈ w, exp (-loss x) := lower w loss a mean
      _ = ∑ x ∈ w, ∑ r ∈ s.powerset, mass s p r *
          (if need x ⊆ r then (1 : ℝ) else 0) := by
        refine sum_congr rfl fun x hx => ?_
        rw [covers _ _ _ (hs x hx)]
        unfold loss
        rw [← sum_neg_distrib, exp_sum]
      _ ≤ ∑ r ∈ s.powerset, mass s p r * (w.card * exp (-b) * (1+v)^r.card) := by
        rw [sum_comm]
        refine sum_le_sum fun r hr => ?_
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (cap r hr) (hp r)
      _ = w.card * exp (-b) * ∏ i ∈ s, (1 + v * p i) := by
        rw [← moment s p v, mul_sum]
        exact sum_congr rfl fun r _ => by ring
      _ ≤ _ := by
        apply mul_le_mul_of_nonneg_left _ (mul_nonneg (Nat.cast_nonneg _) (exp_pos _).le)
        unfold a
        rw [exp_sum]
        refine prod_le_prod (fun i _ => add_nonneg zero_le_one (mul_pos hv (exp_pos _)).le)
          fun i hi => ?_
        rw [add_comm]
        exact le_trans (add_one_le_exp _) (exp_le_exp.mpr (price hv (hc i hi)).2)
  rw [mul_assoc, ← exp_add] at hbound
  have hw' : 0 < (w.card : ℝ) := Nat.cast_pos.mpr (card_pos.mpr hw)
  have h := exp_le_exp.mp (le_of_mul_le_mul_left hbound hw')
  change b ≤ 2 * a
  linarith

#print axioms FiberSample.weightedSampling
end FiberSample
