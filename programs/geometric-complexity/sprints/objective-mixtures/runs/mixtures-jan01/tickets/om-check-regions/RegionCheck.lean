import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local steps in the independent pivot construction and the fixed-point extension. -/
namespace RegionCheck
open Finset

variable {I : Type*} [Fintype I]

/-- At the reference row all the normalized columns of this block are one.
    Later words cost at most one hundredth of the present value in total
    after the absolute coefficient bound. -/
theorem reference (r S later : ℝ) (hr : 0 < r)
    (eq : r = r*S + later) (hi : later ≤ r/100) : 1/2 ≤ S := by
  by_contra! bad
  linarith [mul_lt_mul_of_pos_left bad hr]

/-- There are j-1 nonpivot columns. The remaining coefficient belongs
    to the pivot. The hypothesis on c uses the unscaled integer bound
    and the increasing order of reference values. -/
theorem weights (K S j : ℝ) (c w : I → ℝ)
    (card : (Fintype.card I : ℝ) + 1 = j) (hj : 0 < j) (hk : 0 < K)
    (hs : 1/2 ≤ S) (lo : ∀ i, -K ≤ c i) (hi : ∀ i, c i ≤ K)
    (weightsEq : ∀ i, w i * (4*j*K) = c i + 2*K*S) :
    (∀ i, 0 ≤ w i) ∧ 0 ≤ S - ∑ i, w i := by
  have hb : 0 < 4*j*K := mul_pos (mul_pos (by norm_num) hj) hk
  have big : K ≤ 2*K*S := by linarith [mul_le_mul_of_nonneg_left hs hk.le]
  constructor
  · intro i
    by_contra! bad
    linarith [lo i, weightsEq i, mul_lt_mul_of_pos_right bad hb]
  · have per : ∀ i, w i * j ≤ S := by
      intro i
      by_contra! bad
      linarith [weightsEq i, hi i, mul_lt_mul_of_pos_right bad hk]
    have total := Finset.sum_le_sum (s := univ) (fun i _ => per i)
    rw [← sum_mul, sum_const, nsmul_eq_mul, card_univ] at total
    apply sub_nonneg.mpr
    by_contra! bad
    have hcard : ((Fintype.card I : ℝ) + 1)*S = j*S := by rw [card]
    linarith [mul_lt_mul_of_pos_right bad hj]

/-- A single identity for the shifted pivot and every other new generator.
    D is the list of normalized differences from the pivot z.
    L is the shared charge reserved for the later columns. -/
theorem reconstruct (K S j z L : ℝ) (c w D : I → ℝ)
    (hw : ∀ i, w i * (4*j*K) = c i + 2*K*S) :
    let v := z - 2*K*(∑ i, D i) - L
    (S - ∑ i, w i)*v + (∑ i, w i * (v + 4*j*K * D i)) =
      S*z + (∑ i, c i * D i) - S*L := by
  intro v
  have step (i : I) : w i * (v + 4*j*K * D i) =
      w i * v + (c i * D i + 2*K*S * D i) := by
    rw [mul_add, ← mul_assoc, hw, add_mul]
  simp only [step, sum_add_distrib, ← sum_mul, ← mul_sum]
  dsimp [v]
  ring

/-- u is the relative tolerance times the row scale s. Use a zero
    displacement for the pivot or one normalized difference otherwise. -/
theorem generator (K j s u z L total move : ℝ)
    (hk : 0 ≤ K) (hj : 0 ≤ j) (hs : 0 ≤ s)
    (small : u ≤ s/100) (budget : j*K*u ≤ s/100)
    (base : s-4*u ≤ z) (tail : L ≤ s/25)
    (sumUpper : total ≤ 9*j*u) (moveLower : -9*u ≤ move) :
    0 ≤ z - 2*K*total - L + 4*j*K*move := by
  linarith [mul_le_mul_of_nonneg_left sumUpper hk,
    mul_le_mul_of_nonneg_left moveLower (mul_nonneg hj hk)]

/-- The correction is large enough for every signed later coefficient. -/
theorem correction (b K S r rmin : ℝ) (hb : -K ≤ b) (hk : 0 ≤ K)
    (hs : 1/2 ≤ S) (hr : 0 < rmin) (larger : rmin ≤ r) :
    0 ≤ b + 2*K*(r/rmin)*S := by
  have one : 1 ≤ r/rmin := (one_le_div hr).mpr larger
  have useScale : K ≤ K*(r/rmin) := by linarith [mul_le_mul_of_nonneg_left one hk]
  linarith [mul_le_mul_of_nonneg_right hs (hk.trans useScale)]

/-- For a vertex v, let gap i be the reading at i minus the reading at v.
    The representation of c is the affine inequality certificate on its
    winning cell. One witness with weight h in the chosen decomposition
    of the translated point supplies h*Tv ≤ Tp at every price. -/
theorem absorb (β gap : I → ℝ) (a c Tv Tp h H γ : ℝ)
    (hb : ∀ i, 0 ≤ β i) (ha : 0 ≤ a) (bound : ∀ i, gap i ≤ Tv)
    (cert : c = a - ∑ i, β i * gap i)
    (ht : 0 ≤ Tv) (hp : h*Tv ≤ Tp) (hh : 0 < H) (hg : 0 ≤ γ)
    (bill : H * (∑ i, β i) ≤ γ*h) :
    0 ≤ c + γ*Tp/H := by
  have s := Finset.sum_le_sum (s := univ)
    (fun i _ => mul_le_mul_of_nonneg_left (bound i) (hb i))
  rw [← sum_mul] at s
  have paid : (∑ i, β i)*Tv ≤ γ*Tp/H := by
    apply (le_div_iff₀ hh).mpr
    linarith [mul_le_mul_of_nonneg_right bill ht, mul_le_mul_of_nonneg_left hp hg]
  linarith

/-- A single fixed complement column pays any nonnegative row surcharge
    in units q, provided the displayed shifted coefficients are nonnegative. -/
theorem oneMore (c f : I → ℝ) (q H : ℝ) (hq : 0 ≤ q)
    (hc : ∀ i, 0 ≤ c i + q) (hf : ∀ i, 0 ≤ f i) (hs : (∑ i, f i) ≤ H) :
    (∀ i, 0 ≤ (c i + q)*f i) ∧ 0 ≤ q*(H - ∑ i, f i) ∧
    (∑ i, (c i + q)*f i) + q*(H - ∑ i, f i) = (∑ i, c i*f i) + q*H := by
  refine ⟨fun i => mul_nonneg (hc i) (hf i), mul_nonneg hq (sub_nonneg.mpr hs), ?_⟩
  simp only [add_mul, sum_add_distrib, ← mul_sum]
  ring

#print axioms reference
#print axioms weights
#print axioms reconstruct
#print axioms generator
#print axioms correction
#print axioms absorb
#print axioms oneMore
end RegionCheck
