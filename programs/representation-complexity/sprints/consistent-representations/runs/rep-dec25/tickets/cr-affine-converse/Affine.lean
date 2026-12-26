import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The coefficient bound and full-mass multiplication in planes.md (4)-(5).
The finite sum is over ordered pairs, so its diagonal and off-diagonal
contributions both carry a factor two relative to the hand proof. -/
namespace AffineConverse
open Finset
noncomputable section

theorem singletonSplit {h x y : ℝ} (htri : h+x+y ≤ 4) :
    x+y ≤ 2*((4-h)/2) := by linarith

/-- Every other pair in a fixed direction must pay the positive pair's excess. -/
theorem pairCharge {a b x y : ℝ} (h : a+b+x+y ≤ 4) :
    x+y-2 ≤ -(a+b-2) := by linarith

/-- Any triple of other cells carries enough truncated coefficient. -/
theorem triple {w a b c : ℝ} (hw : 0 ≤ w) (h : w ≤ 2)
    (ha : a ≤ 2) (hb : b ≤ 2) (hc : c ≤ 2) (hs : a+b+c ≤ 4) :
    w ≤ min w (2-a) + min w (2-b) + min w (2-c) := by
  simp only [min_def]
  split_ifs <;> linarith

variable {ι : Type*} [DecidableEq ι]

/-- The set T of the three smallest coefficients has already been chosen.
The x-masses are the cell totals truncated at u, omitting the tested cell. -/
theorem cheapest (I T : Finset ι) (c f x : ι → ℝ) {u t w : ℝ}
    (hs : T ⊆ I) (hn : T.card = 3) (hu : 0 ≤ u) (ht : 0 ≤ t)
    (hf : ∀ i ∈ I, 0 ≤ x i ∧ x i ≤ f i ∧ x i ≤ u)
    (hc : ∀ i ∈ I, 0 ≤ c i)
    (lo : ∀ i ∈ T, c i ≤ t) (hi : ∀ i ∈ I, i ∉ T → t ≤ c i)
    (hm : 3*u ≤ ∑ i ∈ I, x i) (hw : w ≤ ∑ i ∈ T, c i) :
    w*u ≤ ∑ i ∈ I, c i*f i := by
  have term (i : ι) (h : i ∈ I) :
      t*x i + (if i ∈ T then (c i-t)*u else 0) ≤ c i*f i := by
    obtain ⟨hx, hxf, hxu⟩ := hf i h
    apply le_trans _ (mul_le_mul_of_nonneg_left hxf (hc i h))
    by_cases m : i ∈ T
    · rw [if_pos m]
      linarith [mul_nonneg (sub_nonneg.mpr (lo i m)) (sub_nonneg.mpr hxu)]
    · rw [if_neg m, add_zero]
      exact mul_le_mul_of_nonneg_right (hi i h m) hx
  have sub : I.filter (fun i => i ∈ T) = T := by
    ext i
    simp only [mem_filter, and_iff_right_iff_imp]
    exact fun h => hs h
  have z := sum_le_sum term
  rw [sum_add_distrib, ← mul_sum, ← sum_filter, sub, ← sum_mul,
      sum_sub_distrib, sum_const, nsmul_eq_mul, hn] at z
  norm_num at z
  linarith only [z, mul_le_mul_of_nonneg_left hm ht, mul_le_mul_of_nonneg_right hw hu]

def coeff (w : ι → ℝ) (i j : ι) : ℝ :=
  if i = j then 0 else min (w i) (2 - w j)

/-- Local coefficient estimate given the cutoff and weighted charge. -/
theorem cell (I : Finset ι) (w f a : ι → ℝ) (i : ι) {u m : ℝ}
    (hw : 0 ≤ w i) (hclip : a i ≤ u+m)
    (hc : w i*u ≤ ∑ j ∈ I, coeff w i j * f j) :
    w i*a i ≤ (∑ j ∈ I, coeff w i j * f j) + w i*m := by
  linarith [mul_le_mul_of_nonneg_left hclip hw]

def gap (w f a : ι → ℝ) (i j : ι) : ℝ :=
  (if i = j then w i*a i else 0) - coeff w i j * f j

def raw (w f a : ι → ℝ) (i j : ι) : ℝ :=
  (w i*a i-f i)*f j - (f i-a i)*gap w f a i j

/-- On different cells only the positive coefficient multiplies a capped product. -/
def folded (w f a : ι → ℝ) (i j : ι) : ℝ :=
  if i = j then 2*(w i*(a i)^2-(f i)^2)
  else (w i+w j-2)*f i*f j -
    max 0 (w i+w j-2)*(f i*f j-a i*a j)

theorem coeffEq (a b : ℝ) : min a (2-b) = a - max 0 (a+b-2) := by
  simp only [min_def, max_def]
  split_ifs <;> linarith

theorem twoCells (w f a : ι → ℝ) (i j : ι) (hi : a i ≤ f i) (hj : a j ≤ f j) :
    raw w f a i j + raw w f a j i ≤ folded w f a i j := by
  by_cases h : i = j
  · subst j
    simp only [raw, gap, coeff, folded, if_true, zero_mul, sub_zero]
    exact le_of_eq (by ring)
  · simp only [raw, gap, coeff, folded, if_neg h, if_neg (Ne.symm h), coeffEq,
      add_comm (w j) (w i)]
    have pos := mul_nonneg (le_max_left (0:ℝ) (w i+w j-2))
      (mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr hj))
    linarith only [pos]

/-- Equation (5), through the stage just before grouping different pairs into
directions. Assumes (4). Does not require a bound on the number of heavy atoms. -/
theorem multiply (I : Finset ι) (w f a : ι → ℝ) {m : ℝ}
    (hm : 0 ≤ m) (hw : ∀ i ∈ I, w i ≤ 2)
    (ha : ∀ i ∈ I, 0 ≤ a i ∧ a i ≤ f i)
    (hc : ∀ i ∈ I, w i*a i ≤ (∑ j ∈ I, coeff w i j * f j) + w i*m) :
    2*((∑ i ∈ I, (w i*a i-f i)) - 2*m)*(∑ i ∈ I, f i) ≤
      ∑ i ∈ I, ∑ j ∈ I, folded w f a i j := by
  have row (i : ι) (hi : i ∈ I) :
      (w i*a i-f i)*(∑ j ∈ I, f j) - 2*m*f i ≤ ∑ j ∈ I, raw w f a i j := by
    have hg : (∑ j ∈ I, gap w f a i j) ≤ 2*m := by
      unfold gap
      rw [sum_sub_distrib, sum_ite_eq_of_mem I i (fun _ => w i*a i) hi]
      linarith [hc i hi, mul_le_mul_of_nonneg_right (hw i hi) hm]
    unfold raw
    rw [sum_sub_distrib, ← mul_sum, ← mul_sum]
    have x := (ha i hi).1
    linarith only [mul_le_mul_of_nonneg_left hg (sub_nonneg.mpr (ha i hi).2),
      mul_nonneg hm x]
  have low := sum_le_sum row
  rw [sum_sub_distrib, ← sum_mul, ← mul_sum] at low
  have high := sum_le_sum (s := I) fun i hi =>
    sum_le_sum (s := I) fun j hj =>
      twoCells w f a i j (ha i hi).2 (ha j hj).2
  simp_rw [sum_add_distrib] at high
  have swap : (∑ i ∈ I, ∑ j ∈ I, raw w f a j i) =
      ∑ i ∈ I, ∑ j ∈ I, raw w f a i j := sum_comm
  rw [swap] at high
  linarith only [low, high]

/-- Group the off-diagonal terms once the unordered pairs of difference d
are indexed by I. The two masses are products, with caps only in a. -/
theorem direction (I : Finset ι) (z : ι) (c f a : ι → ℝ)
    (hz : z ∈ I) (hp : 0 < c z) (hf : ∀ i ∈ I, 0 ≤ f i)
    (hc : ∀ i ∈ I, i ≠ z → c i ≤ -c z) :
    (∑ i ∈ I, (c i*f i-max 0 (c i)*(f i-a i))) ≤
      c z*(a z - ∑ i ∈ I.erase z, f i) := by
  have h : (∑ i ∈ I.erase z, (c i*f i-max 0 (c i)*(f i-a i))) ≤
      (-c z)*(∑ i ∈ I.erase z, f i) := by
    rw [mul_sum]
    apply sum_le_sum
    intro i hi
    obtain ⟨hi, hi'⟩ := mem_erase.mp hi
    have hx := hc i hi' hi
    rw [max_eq_left (show c i ≤ 0 by linarith), zero_mul, sub_zero]
    exact mul_le_mul_of_nonneg_right hx (hf i hi')
  rw [← add_sum_erase _ _ hz, max_eq_right hp.le]
  linarith only [h]

/-- After the dominant cell is lowered to half, the clipped cells fit four
caps. Here T has the four highest scores, t is the fourth highest. -/
theorem highest (I T : Finset ι) (w x : ι → ℝ) {v t : ℝ}
    (hs : T ⊆ I) (hn : T.card = 4) (hv : 0 ≤ v) (ht : 0 ≤ t)
    (hx : ∀ i ∈ I, 0 ≤ x i ∧ x i ≤ v)
    (hi : ∀ i ∈ T, t ≤ w i) (lo : ∀ i ∈ I, i ∉ T → w i ≤ t)
    (hm : ∑ i ∈ I, x i ≤ 4*v) (hw : ∑ i ∈ T, w i ≤ 16/3) :
    ∑ i ∈ I, w i*x i ≤ 16/3*v := by
  have term (i : ι) (h : i ∈ I) :
      w i*x i ≤ t*x i + (if i ∈ T then (w i-t)*v else 0) := by
    by_cases hT : i ∈ T
    · rw [if_pos hT]
      linarith [mul_nonneg (sub_nonneg.mpr (hi i hT)) (sub_nonneg.mpr (hx i h).2)]
    · rw [if_neg hT, add_zero]
      exact mul_le_mul_of_nonneg_right (lo i h hT) (hx i h).1
  have sub : I.filter (fun i => i ∈ T) = T := by
    ext i
    simp only [mem_filter, and_iff_right_iff_imp]
    exact fun h => hs h
  have z := sum_le_sum term
  rw [sum_add_distrib, ← mul_sum, ← sum_filter, sub, ← sum_mul,
      sum_sub_distrib, sum_const, nsmul_eq_mul, hn] at z
  norm_num at z
  linarith only [z, mul_le_mul_of_nonneg_left hm ht, mul_le_mul_of_nonneg_right hw hv]

theorem contradiction {L g : ℝ} (hg : 8 ≤ g) (hl : g < L)
    (hs : L*(L-2) ≤ (3*L+16)/2 + 2*(g-1)) : False := by
  have h : 8 ≤ L := hg.trans hl.le
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ L by linarith)]

end
end AffineConverse

#print axioms AffineConverse.singletonSplit
#print axioms AffineConverse.pairCharge
#print axioms AffineConverse.triple
#print axioms AffineConverse.cheapest
#print axioms AffineConverse.cell
#print axioms AffineConverse.coeffEq
#print axioms AffineConverse.twoCells
#print axioms AffineConverse.multiply
#print axioms AffineConverse.direction
#print axioms AffineConverse.highest
#print axioms AffineConverse.contradiction
