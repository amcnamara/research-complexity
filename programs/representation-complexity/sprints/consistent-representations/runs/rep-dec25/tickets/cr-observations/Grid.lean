import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ObservationGrid

open Finset

/-- A singleton test of two real unit vectors. The entries later used
    here are the two nonnegative probability roots. -/
theorem singleton {Ω : Type*} (s : Finset Ω) (u v : Ω → ℝ)
    (hu : ∑ j ∈ s, u j ^ 2 = 1) (hv : ∑ j ∈ s, v j ^ 2 = 1)
    (i : Ω) (hi : i ∈ s) :
    (u i ^ 2 - v i ^ 2) ^ 2 ≤ 1 - (∑ j ∈ s, u j * v j)^2 := by
  let D := fun j => u j ^ 2 - v j ^ 2
  have hsum : ∑ j ∈ s, D j = 0 := by
    unfold D
    rw [sum_sub_distrib, hu, hv, sub_self]
  have htwo : 2 * |D i| ≤ ∑ j ∈ s, |D j| := by
    have hpos := single_le_sum (f := fun j => |D j| + D j)
      (fun j _ => by change 0 ≤ |D j| + D j; linarith only [neg_le_abs (D j)]) hi
    have hneg := single_le_sum (f := fun j => |D j| - D j)
      (fun j _ => sub_nonneg.mpr (le_abs_self (D j))) hi
    rw [sum_add_distrib, hsum] at hpos
    rw [sum_sub_distrib, hsum] at hneg
    dsimp only at hpos hneg
    rcases le_total 0 (D i) with h|h
    · rw [abs_of_nonneg h] at hpos ⊢
      linarith only [hpos]
    · rw [abs_of_nonpos h] at hneg ⊢
      linarith only [hneg]
  have hcs := sum_mul_sq_le_sq_mul_sq s (fun j => |u j + v j|) (fun j => |u j - v j|)
  have e1 (j : Ω) : |u j + v j| * |u j - v j| = |D j| := by
    rw [← abs_mul, ← sq_sub_sq]
  have e2 (j : Ω) : |u j + v j|^2 = u j^2 + v j^2 + 2 * (u j*v j) := by
    rw [sq_abs]; ring
  have e3 (j : Ω) : |u j - v j|^2 = u j^2 + v j^2 - 2 * (u j*v j) := by
    rw [sq_abs]; ring
  simp_rw [e1, e2, e3, sum_sub_distrib, sum_add_distrib, hu, hv, ← mul_sum] at hcs
  have hs := pow_le_pow_left₀ (by positivity) htwo 2
  rw [mul_pow, sq_abs] at hs
  change D i ^ 2 ≤ _
  linarith only [hs,hcs]

/-- The joint point mass after pinning the control, including its cost. -/
theorem rare {Ω : Type*} (s : Finset Ω) (u v : Ω → ℝ)
    (hu : ∑ j ∈ s, u j ^ 2 = 1) (hv : ∑ j ∈ s, v j ^ 2 = 1)
    (p ξ ε R : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1) (hx : 0 < ξ)
    (i : Ω) (hi : i ∈ s) (heval : p * u i ^ 2 = ξ * R)
    (hgap : p * (1 - (∑ j ∈ s, u j * v j)^2) ≤ ξ^2 * ε^4) :
    |ξ * R - p * v i ^ 2| ≤ ξ * ε^2 := by
  rw [← heval, ← mul_sub]
  have h := singleton s u v hu hv i hi
  have hpp : p^2 ≤ p := by nlinarith only [hp,hp']
  have h1 := mul_le_mul_of_nonneg_right hpp (sq_nonneg (u i^2 - v i^2))
  have h2 := mul_le_mul_of_nonneg_left h hp
  apply le_of_sq_le_sq _ (by positivity)
  rw [sq_abs, mul_pow]
  linarith only [h1, h2, hgap]

/-- Normalize the two tables on the label set. The second one may have
    been obtained by repeatedly evaluating the same physical word. -/
theorem normalize {ι : Type*} (s : Finset ι) (F G : ι → ℝ) (ε : ℝ)
    (hG : ∀ i ∈ s, 0 ≤ G i)
    (hε : ε < 1)
    (hsmall : (∑ i ∈ s, |F i - G i|) < ε * (∑ i ∈ s, F i))
    (hf : 0 < ∑ i ∈ s, F i) :
    0 < (∑ i ∈ s, G i) ∧
    (∑ i ∈ s, |F i / (∑ j ∈ s, F j) - G i / (∑ j ∈ s, G j)|) / 2 < ε := by
  set x := ∑ i ∈ s, F i
  set y := ∑ i ∈ s, G i
  have hdiff : |x-y| ≤ ∑ i ∈ s, |F i - G i| := by
    rw [show x-y = ∑ i ∈ s, (F i - G i) by rw [sum_sub_distrib]]
    exact abs_sum_le_sum_abs _ _
  have hy : 0 < y := by
    have hlt := mul_lt_mul_of_pos_right hε hf
    linarith only [hlt, le_abs_self (x-y), hdiff, hsmall]
  refine ⟨hy, ?_⟩
  have bound : (∑ i ∈ s, |F i / x - G i / y|) * x ≤
      (∑ i ∈ s, |F i - G i|) + |x-y| := by
    calc
      _ ≤ ∑ i ∈ s, (|F i - G i| + (G i / y) * |x-y|) := by
        rw [sum_mul]
        apply sum_le_sum
        intro i hi
        rw [← abs_of_pos hf, ← abs_mul, abs_of_pos hf]
        rw [show (F i / x - G i / y) * x =
                  (F i - G i) - (G i / y) * (x-y) by field_simp; ring]
        have hn := div_nonneg (hG i hi) hy.le
        simpa only [abs_mul, abs_of_nonneg hn] using
          abs_sub (F i - G i) ((G i / y) * (x-y))
      _ = _ := by
        have total : (∑ i ∈ s, G i / y) = 1 := by
          simp_rw [div_eq_mul_inv]
          rw [← sum_mul, show ∑ i ∈ s, G i = y from rfl, mul_inv_cancel₀ hy.ne']
        rw [sum_add_distrib, ← sum_mul, total, one_mul]
  apply (div_lt_iff₀ (by norm_num : (0:ℝ) < 2)).2
  apply lt_of_mul_lt_mul_right _ hf.le
  linarith only [bound, hdiff, hsmall]

/-- Pointwise certification and rounding suffice for the uniform label law.
    No injectivity or surjectivity is required of the encoding. -/
theorem certificate {ι Ω : Type*} (s : Finset ι) (encode : ι → Ω)
    (F R : ι → ℝ) (Q : Ω → ℝ) (p ξ ε : ℝ)
    (hp : 0 ≤ p) (hx : 0 < ξ) (he : 0 < ε) (he' : ε < 1)
    (hq : ∀ y, 0 ≤ Q y)
    (hz : (s.card : ℝ) * (2*ε) < ∑ i ∈ s, F i)
    (rounding : ∀ i ∈ s, |F i - R i| ≤ ε^2)
    (pin : ∀ i ∈ s, |ξ * R i - p * Q (encode i)| ≤ ξ * ε^2) :
    let G := fun i => p * Q (encode i) / ξ
    0 < (∑ i ∈ s, G i) ∧
    (∑ i ∈ s, |F i / (∑ j ∈ s, F j) - G i / (∑ j ∈ s, G j)|) / 2 < ε := by
  let G := fun i => p * Q (encode i) / ξ
  have hpoint (i : ι) (hi : i ∈ s) : |F i - G i| ≤ 2*ε^2 := by
    have h : |R i - G i| ≤ ε^2 := by
      apply le_of_mul_le_mul_left _ hx
      rw [← abs_of_pos hx, ← abs_mul, abs_of_pos hx, mul_sub]
      rw [show ξ * G i = p * Q (encode i) by unfold G; field_simp]
      exact pin i hi
    linarith only [abs_sub_le (F i) (R i) (G i), h, rounding i hi]
  apply normalize s F G ε (fun i _ => div_nonneg (mul_nonneg hp (hq _)) hx.le) he'
  · calc
      _ ≤ ∑ _i ∈ s, 2*ε^2 := sum_le_sum hpoint
      _ = ε * ((s.card : ℝ) * (2*ε)) := by rw [sum_const, nsmul_eq_mul]; ring
      _ < _ := mul_lt_mul_of_pos_left hz he
  · exact lt_of_le_of_lt (by positivity) hz

#print axioms singleton
#print axioms rare
#print axioms normalize
#print axioms certificate

end ObservationGrid
