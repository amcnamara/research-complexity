import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The list of slice dimensions d is nonincreasing. Its transposed diagram
    has heights cut. Each horizontal layer gives a permutation of 0,...,m-1. -/
namespace Sharp
open Finset

def rot (m k i : ℕ) := if i < k then m - k + i else i - k

lemma rotate {m k : ℕ} (hk : k ≤ m) (f : ℕ → ℝ) :
    ∑ i ∈ range m, f (rot m k i) = ∑ i ∈ range m, f i := by
  refine sum_bij (fun i _ => rot m k i) ?_ ?_ ?_ (fun _ _ => rfl)
  · simp only [mem_range, rot]
    intro i hi
    split <;> omega
  · simp only [mem_range, rot]
    intro i hi j hj
    split_ifs <;> omega
  · simp only [mem_range, rot]
    intro b hb
    refine ⟨if b < m - k then b + k else b - (m - k), ?_, ?_⟩ <;>
      split_ifs <;> omega

lemma layer {m x : ℕ} (hx : x ≤ m) (a : ℝ) :
    (∑ i ∈ range m, if i < x then a else 0) = x * a := by
  have h : (range m).filter (fun i => i < x) = range x := by
    ext i
    simp only [mem_filter, mem_range]
    omega
  rw [← sum_filter, h, sum_const, card_range, nsmul_eq_mul]

lemma mean_exp {m : ℕ} (x : ℝ) (y : ℕ → ℝ) (mean : ∑ t ∈ range m, y t = m*x) :
    m * Real.exp x ≤ ∑ t ∈ range m, Real.exp (y t) := by
  have h (t : ℕ) : (y t - x + 1) * Real.exp x ≤ Real.exp (y t) := by
    have hb := mul_le_mul_of_nonneg_right (Real.add_one_le_exp (y t - x)) (Real.exp_pos x).le
    rwa [← Real.exp_add, sub_add_cancel] at hb
  have hb := sum_le_sum (s := range m) fun t _ => h t
  rw [← sum_mul, sum_add_distrib, sum_sub_distrib, mean, sum_const, sum_const,
    card_range, nsmul_eq_mul, nsmul_eq_mul, sub_self, zero_add, mul_one] at hb
  exact hb

/-- The critical slice estimate. The sum of d is bounded by the rank
    because the chosen nonzero left words are linearly independent. -/
theorem slices {m : ℕ} (pos : 0 < m) (d cut : ℕ → ℕ)
    (hd : ∀ i < m, d i ≤ m) (hc : ∀ t < m, cut t ≤ m)
    (shape : ∀ i < m, ∀ t < m, i < cut t ↔ t < d i) :
    ∑ i ∈ range m, (2 : ℝ)^(i + d i) ≤
      Real.exp (((∑ i ∈ range m, (d i : ℝ)) / m) * Real.log 2) *
        ∑ i ∈ range m, (2 : ℝ)^i := by
  let a : ℝ := (∑ i ∈ range m, (d i : ℝ)) / m
  have mp : (0 : ℝ) < m := by exact_mod_cast pos
  have area : ∑ t ∈ range m, (cut t : ℝ) = m*a := by
    calc
      _ = ∑ t ∈ range m, ∑ i ∈ range m, if i < cut t then (1 : ℝ) else 0 := by
        refine sum_congr rfl fun t ht => ?_
        rw [layer (hc t (mem_range.mp ht)), mul_one]
      _ = ∑ i ∈ range m, ∑ t ∈ range m, if t < d i then (1 : ℝ) else 0 := by
        rw [sum_comm]
        refine sum_congr rfl fun i hi => sum_congr rfl fun t ht => ?_
        simp only [shape i (mem_range.mp hi) t (mem_range.mp ht)]
      _ = ∑ i ∈ range m, (d i : ℝ) := by
        refine sum_congr rfl fun i hi => ?_
        rw [layer (hd i (mem_range.mp hi)), mul_one]
      _ = _ := (mul_div_cancel₀ _ mp.ne').symm
  let g (i : ℕ) := ((i : ℝ) + d i - a) * Real.log 2
  have row (i : ℕ) (hi : i ∈ range m) :
      m * Real.exp (g i) ≤ ∑ t ∈ range m, (2 : ℝ)^(rot m (cut t) i) := by
    let y (t : ℕ) := (rot m (cut t) i : ℝ) * Real.log 2
    have mean : ∑ t ∈ range m, y t = m * g i := by
      unfold y g
      rw [← sum_mul, ← mul_assoc]
      congr 1
      calc
        _ = ∑ t ∈ range m, ((i : ℝ) + (if t < d i then (m : ℝ) else 0) - cut t) := by
          refine sum_congr rfl fun t ht => ?_
          simp only [← shape i (mem_range.mp hi) t (mem_range.mp ht)]
          unfold rot
          split
          · rw [Nat.cast_add, Nat.cast_sub (hc t (mem_range.mp ht))]
            ring
          · next h =>
            rw [Nat.cast_sub (le_of_not_gt h)]
            ring
        _ = _ := by
          rw [sum_sub_distrib, sum_add_distrib, layer (hd i (mem_range.mp hi)),
            sum_const, card_range, nsmul_eq_mul, area]
          ring
    apply (mean_exp _ y mean).trans
    exact sum_le_sum fun t _ => le_of_eq (by
      unfold y
      rw [Real.exp_nat_mul, Real.exp_log (by norm_num : (0 : ℝ) < 2)])
  have all : ∑ i ∈ range m, Real.exp (g i) ≤ ∑ i ∈ range m, (2 : ℝ)^i := by
    have h := sum_le_sum row
    rw [← mul_sum, sum_comm (s := range m) (t := range m)
      (f := fun i t => (2 : ℝ)^(rot m (cut t) i))] at h
    apply le_of_mul_le_mul_left (h.trans_eq ?_) mp
    calc
      _ = ∑ _t ∈ range m, ∑ i ∈ range m, (2 : ℝ)^i :=
        sum_congr rfl fun t ht => rotate (hc t (mem_range.mp ht)) (fun i => (2 : ℝ)^i)
      _ = _ := by rw [sum_const, card_range, nsmul_eq_mul]
  apply le_trans _ (mul_le_mul_of_nonneg_left all (Real.exp_pos (a * Real.log 2)).le)
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  apply le_of_eq
  rw [← Real.exp_add, show a * Real.log 2 + g i = ((i + d i : ℕ) : ℝ) * Real.log 2 by
    unfold g; push_cast; ring, Real.exp_nat_mul, Real.exp_log (by norm_num : (0 : ℝ) < 2)]

#print axioms slices
end Sharp
