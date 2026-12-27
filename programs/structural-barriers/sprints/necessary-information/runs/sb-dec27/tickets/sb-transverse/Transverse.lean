import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The averaging and product estimates in the transverse converse.
All functions can be chosen together, before summing over the plane. -/

namespace Transverse
open Finset
noncomputable section

section Plane
variable {F : Type*} [Field F]

def offset (t : F) (v : F × F) : F := v.2 - t * v.1

/-- Two distinct slopes label every point by two independent offsets. -/
def offsets (s t : F) (ne : s ≠ t) : (F × F) ≃ (F × F) where
  toFun v := (offset s v, offset t v)
  invFun p := ((p.2 - p.1) / (s-t), p.1 + s * ((p.2 - p.1) / (s-t)))
  left_inv v := by
    have hn := sub_ne_zero.mpr ne
    ext <;> simp only [offset] <;> field_simp <;> ring
  right_inv p := by
    have hn := sub_ne_zero.mpr ne
    ext <;> simp only [offset] <;> field_simp
    ring

variable [Fintype F]

lemma cross_sum (s t : F) (ne : s ≠ t) (f g : F → ℝ) :
    (∑ v, f (offset s v) * g (offset t v)) = (∑ i, f i) * ∑ j, g j := by
  calc
    _ = ∑ p : F × F, f p.1 * g p.2 :=
      Fintype.sum_equiv (offsets s t ne) _ _ (fun _ => rfl)
    _ = _ := by
      rw [Fintype.sum_prod_type, sum_mul]
      simp only [mul_sum]

/-- Variance calculation for any set of slopes, in unnormalized sums. -/
lemma affine_energy (T : Finset F) (f : F → F → ℝ)
    (zero : ∀ t ∈ T, ∑ i, f t i = 0) :
    (∑ v, (∑ t ∈ T, f t (offset t v)) ^ 2) =
      ∑ t ∈ T, ∑ v, f t (offset t v) ^ 2 := by
  classical
  simp only [pow_two, sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro t ht
  simp only [mul_sum]
  rw [sum_comm]
  apply sum_eq_single_of_mem t ht
  intro s _ ne
  rw [cross_sum t s ne.symm (f t) (f s), zero t ht, zero_mul]

/-- Equation (7) for centered line functions. The function G on the
whole plane can be arbitrary. Square and clear the denominators, so
the loss 1 / sqrt(card T) appears as a single factor of card T. -/
theorem affine_mixing (T : Finset F) (f : F → F → ℝ) (G : F × F → ℝ) (M : ℝ)
    (zero : ∀ t ∈ T, ∑ i, f t i = 0)
    (fb : ∀ t ∈ T, ∀ j, (f t j)^2 ≤ M^2) (gb : ∀ v, (G v)^2 ≤ M^2) :
    (∑ v, G v * (∑ t ∈ T, f t (offset t v)))^2 ≤
      T.card * ((Fintype.card (F × F) : ℝ) * M^2)^2 := by
  let N := (Fintype.card (F × F) : ℝ) * M^2
  have bound (a : F × F → ℝ) (ha : ∀ v, (a v)^2 ≤ M^2) :
      (∑ v, a v ^ 2) ≤ N := by
    calc
      _ ≤ ∑ _v : F × F, M^2 := sum_le_sum fun v _ => ha v
      _ = _ := by simp [N, nsmul_eq_mul]
  have en : (∑ v, (∑ t ∈ T, f t (offset t v))^2) ≤ T.card * N := by
    rw [affine_energy T f zero]
    calc
      _ ≤ ∑ _t ∈ T, N :=
        sum_le_sum fun t ht => bound (fun v => f t (offset t v)) (fun _ => fb t ht _)
      _ = _ := by simp [nsmul_eq_mul]
  calc
    _ ≤ (∑ v, G v ^ 2) * (∑ v, (∑ t ∈ T, f t (offset t v))^2) :=
      sum_mul_sq_le_sq_mul_sq univ G (fun v => ∑ t ∈ T, f t (offset t v))
    _ ≤ N * (T.card * N) :=
      mul_le_mul (bound G gb) en (by positivity) (by unfold N; positivity)
    _ = _ := by unfold N; ring

end Plane

section Columns
variable {I : Type*} [Fintype I]

/-- Product bound at a prescribed mean. -/
lemma shifted_product (a : I → ℝ) (s : ℝ) (hs : 0 ≤ s)
    (ha : ∀ i, 0 ≤ a i) (mean : ∑ i, a i = (Fintype.card I : ℝ)) :
    ∏ i, (a i + s) ≤ (1+s)^Fintype.card I := by
  have pos : 0 < 1+s := by positivity
  have point (i : I) : a i + s ≤ Real.exp ((a i - 1)/(1+s)) * (1+s) := by
    calc
      _ = ((a i - 1)/(1+s) + 1) * (1+s) := by
        rw [add_mul, div_mul_cancel₀ _ pos.ne']
        ring
      _ ≤ _ := mul_le_mul_of_nonneg_right (Real.add_one_le_exp _) pos.le
  calc
    _ ≤ ∏ i, (Real.exp ((a i - 1)/(1+s)) * (1+s)) :=
      prod_le_prod (fun i _ => add_nonneg (ha i) hs) (fun i _ => point i)
    _ = _ := by
      rw [prod_mul_distrib, ← Real.exp_sum]
      simp only [div_eq_mul_inv, ← sum_mul, sum_sub_distrib, mean]
      simp

/-- The last two bounds of (9), s = sqrt(η). No independence or
uncorrelatedness over letters is used. -/
theorem separate_means (a b z : I → ℝ) (s : ℝ) (hs : 0 ≤ s)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i) (hz : ∀ i, 0 ≤ z i)
    (ma : ∑ i, a i = (Fintype.card I : ℝ)) (mb : ∑ i, b i = (Fintype.card I : ℝ))
    (col : ∀ i, z i ≤ a i * b i + s^2) :
    ∏ i, z i ≤ (1+s)^(2 * Fintype.card I) := by
  calc
    _ ≤ ∏ i, ((a i + s)*(b i + s)) := by
      apply prod_le_prod (fun i _ => hz i)
      intro i _
      linarith only [col i, mul_nonneg (ha i) hs, mul_nonneg (hb i) hs]
    _ ≤ (1+s)^Fintype.card I * (1+s)^Fintype.card I := by
      rw [prod_mul_distrib]
      exact mul_le_mul (shifted_product a s hs ha ma) (shifted_product b s hs hb mb)
        (prod_nonneg fun i _ => add_nonneg (hb i) hs) (by positivity)
    _ = _ := by rw [← pow_add, two_mul]

end Columns

section Hits
variable {U S : Type*} [Fintype U] [Fintype S]

/-- AM-GM in the form used at the actual letter. -/
lemma along_row [Nonempty S] (f : S → ℝ) (hf : ∀ i, 0 < f i) :
    ∏ i, f i ≤ ((∑ i, f i) / Fintype.card S)^Fintype.card S := by
  let m := (∑ i, f i) / (Fintype.card S : ℝ)
  have pos : 0 < ∑ i, f i := sum_pos (fun i _ => hf i) univ_nonempty
  have mp : 0 < m := by unfold m; positivity
  have mean : (∑ i, f i / m) = Fintype.card S := by
    simp only [div_eq_mul_inv, ← sum_mul]
    unfold m
    field_simp
  have h := shifted_product (fun i => f i / m) 0 le_rfl
    (fun i => (div_pos (hf i) mp).le) mean
  simp only [add_zero, one_pow, prod_div_distrib, prod_const, card_univ] at h
  exact (div_le_one (by positivity : 0 < m ^ Fintype.card S)).mp h

/-- Equation (5) with both exact counts of active unmarked occurrences,
after raising the whole product to the number of tested slopes.
No relation between the two given hit families is required. -/
theorem both_charges [Nonempty S] [DecidableEq U] [DecidableEq S]
    (V : Finset U) (H : U → Finset S) (r : ℝ) (hr : 0 < r)
    (g : U → ℝ) (f : U → S → ℝ)
    (gv : ∀ u, g u = if u ∈ V then r else 1)
    (fh : ∀ u i, f u i = if i ∈ H u then r else 1) :
    r^(V.card * Fintype.card S + ∑ u, (H u).card) ≤
      (∏ u, g u * ((∑ i, f u i) / Fintype.card S))^Fintype.card S := by
  have vert : (∏ u, g u) = r^V.card := by
    simp_rw [gv]
    rw [Fintype.prod_ite_mem V (fun _ => r), prod_const]
  have horiz (u : U) : (∏ i, f u i) = r^(H u).card := by
    simp_rw [fh]
    rw [Fintype.prod_ite_mem (H u) (fun _ => r), prod_const]
  have pos (u : U) (i : S) : 0 < f u i := by
    rw [fh]
    split <;> positivity
  rw [pow_add, pow_mul, prod_mul_distrib, vert, mul_pow]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [← prod_pow_eq_pow_sum, ← prod_pow]
  apply prod_le_prod (fun _ _ => by positivity)
  intro u _
  rw [← horiz]
  exact along_row (f u) (pos u)

end Hits

#print axioms offsets
#print axioms cross_sum
#print axioms affine_energy
#print axioms affine_mixing
#print axioms both_charges
#print axioms separate_means

end
end Transverse
