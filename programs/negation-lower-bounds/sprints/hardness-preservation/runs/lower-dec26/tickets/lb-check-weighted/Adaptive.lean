import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Independent finite estimates for the comparison with separate orders.
   The distribution p on backgrounds may be nonuniform. -/
namespace OrderedReview
open Finset

/-- Coordinates start at zero. The final weight is a boundary term. -/
theorem parts (a b : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ range n, a i * b i =
      (∑ i ∈ range n, (a i - a (i+1)) * ∑ j ∈ range (i+1), b j) +
      a n * ∑ j ∈ range n, b j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, sum_range_succ (fun i =>
      (a i - a (i+1)) * ∑ j ∈ range (i+1), b j), sum_range_succ b]
    ring

theorem quota (a b c : ℕ → ℝ) (n : ℕ) (s : ℝ)
    (last : a n = 0) (dec : ∀ i < n, a (i+1) ≤ a i)
    (dom : ∀ i < n, (∑ j ∈ range (i+1), b j) ≤ ∑ j ∈ range (i+1), c j)
    (yes : s ≤ ∑ i ∈ range n, a i * b i) :
    s ≤ ∑ i ∈ range n, a i * c i := by
  rw [parts, last, zero_mul, add_zero] at yes ⊢
  exact yes.trans (sum_le_sum fun i hi =>
    mul_le_mul_of_nonneg_left (dom i (mem_range.mp hi))
      (sub_nonneg.mpr (dec i (mem_range.mp hi))))

/-- The reference point p must be removed from the prefix s.
    Each ordered pair of remaining ranks specifies at most one y'
    whose test support meets that of y. -/
theorem overlap {F : Type} [Field F] [DecidableEq F] (s T : Finset F)
    (p x z y : F) (ne : x ≠ p) (hp : p ∉ s)
    (meet : ∀ y' ∈ T, ∃ v ∈ s, ∃ w ∈ s,
      z + (v-p)/(x-p)*(y-z) = z + (w-p)/(x-p)*(y'-z)) :
    T.card ≤ s.card^2 := by
  let other := fun vw : F × F =>
    z + ((vw.1-p)/(x-p)*(y-z))/((vw.2-p)/(x-p))
  have sub : T ⊆ (s ×ˢ s).image other := by
    intro y' hy'
    obtain ⟨v, hv, w, hw, eq⟩ := meet y' hy'
    refine mem_image.mpr ⟨(v,w), mem_product.mpr ⟨hv,hw⟩, ?_⟩
    have wp : w ≠ p := by rintro rfl; exact hp hw
    have nz := div_ne_zero (sub_ne_zero.mpr wp) (sub_ne_zero.mpr ne)
    have h : ((v-p)/(x-p)*(y-z))/((w-p)/(x-p)) = y'-z := by
      rw [div_eq_iff nz, mul_comm (y'-z)]
      exact add_left_cancel eq
    dsimp [other]
    rw [h, add_sub_cancel]
  exact (card_le_card sub).trans (card_image_le.trans (by rw [card_product, pow_two]))

variable {Ω Z I : Type} [Fintype Ω] [Fintype Z]

/-- Centered indicators. Only pairs with intersecting supports contribute
    to the upper bound. The diagonal belongs to its own neighborhood. -/
theorem energy (p : Ω → ℝ) (s : Finset I) (B : I → Ω → ℝ)
    (nb : I → Finset I) (k D q : ℝ) (hq : 0 ≤ q) (hd : 0 ≤ D)
    (rows : (s.card : ℝ) ≤ k)
    (deg : ∀ i ∈ s, ((nb i).card : ℝ) ≤ D)
    (near : ∀ i ∈ s, ∀ j ∈ s, j ∈ nb i →
      ∑ w, p w * (B i w * B j w) ≤ q)
    (far : ∀ i ∈ s, ∀ j ∈ s, j ∉ nb i →
      ∑ w, p w * (B i w * B j w) ≤ 0) :
    ∑ w, p w * (∑ i ∈ s, B i w)^2 ≤ k * D * q := by
  classical
  calc
    _ = ∑ i ∈ s, ∑ j ∈ s, ∑ w, p w * (B i w * B j w) := by
      simp only [pow_two, sum_mul_sum]
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_comm
    _ ≤ ∑ _i ∈ s, D * q := by
      refine sum_le_sum fun i hi => ?_
      calc
        _ ≤ ∑ j ∈ s, if j ∈ nb i then q else 0 := by
          refine sum_le_sum fun j hj => ?_
          split
          · exact near i hi j hj ‹_›
          · exact far i hi j hj ‹_›
        _ = ((s.filter (· ∈ nb i)).card : ℝ) * q := by
          rw [← sum_filter, sum_const, nsmul_eq_mul]
        _ ≤ D * q := by
          apply mul_le_mul_of_nonneg_right _ hq
          refine le_trans ?_ (deg i hi)
          exact Nat.cast_le.mpr (card_le_card fun x hx => (mem_filter.mp hx).2)
    _ ≤ _ := by
      rw [sum_const, nsmul_eq_mul, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right rows hd) hq

/-- Select up to k columns after seeing all entries. No independence
    between the selector and the entries is assumed. -/
theorem selected (S : Finset Z) (a μ : Z → ℝ) (k M r : ℝ)
    (size : (S.card : ℝ) ≤ k) (bound : ∀ z, μ z ≤ M)
    (hm : 0 ≤ M) (hr : 0 ≤ r) :
    2*r * ∑ z ∈ S, a z ≤ k * (2*r*M + r^2) + ∑ z, (a z - μ z)^2 := by
  rw [mul_sum]
  calc
    _ ≤ ∑ z ∈ S, ((2*r*M + r^2) + (a z - μ z)^2) := by
      refine sum_le_sum fun z _ => ?_
      nlinarith [sq_nonneg (a z - μ z - r), mul_le_mul_of_nonneg_left (bound z) hr]
    _ ≤ _ := by
      rw [sum_add_distrib, sum_const, nsmul_eq_mul]
      exact add_le_add (mul_le_mul_of_nonneg_right size
        (add_nonneg (mul_nonneg (mul_nonneg (by norm_num) hr) hm) (sq_nonneg _)))
        (sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => sq_nonneg _)

/-- For a fixed order, prefix and second hit, take a to count deficient
    inverse images, μ its mean, and τ² a bound on a single deficit.
    With m comparable to k² this costs O(k²(τ² + d τ)). -/
theorem adaptive (p : Ω → ℝ) (hp : ∀ w, 0 ≤ p w) (one : ∑ w, p w = 1)
    (a : Ω → Z → ℝ) (μ : Z → ℝ) (S : Ω → Finset Z)
    (k d τ : ℝ) (hk : 0 < k) (hd : 0 < d) (ht : 0 < τ)
    (size : ∀ w, ((S w).card : ℝ) ≤ k)
    (mean : ∀ z, μ z ≤ k*τ^2)
    (var : ∀ z, ∑ w, p w * (a w z - μ z)^2 ≤ k*d^2*τ^2) :
    ∑ w, p w * (∑ z ∈ S w, a w z) ≤
      k^2*τ^2 + (k^2 + Fintype.card Z)*(d*τ)/2 := by
  let r := k*d*τ
  have hr : 0 < r := mul_pos (mul_pos hk hd) ht
  apply le_of_mul_le_mul_left _ (mul_pos (show (0:ℝ) < 2 by norm_num) hr)
  calc
    _ = ∑ w, p w * (2*r * ∑ z ∈ S w, a w z) := by
      rw [mul_sum]
      exact sum_congr rfl fun w _ => mul_left_comm _ _ _
    _ ≤ ∑ w, p w * (k*(2*r*(k*τ^2) + r^2) + ∑ z, (a w z - μ z)^2) :=
      sum_le_sum fun w _ => mul_le_mul_of_nonneg_left
        (selected (S w) (a w) μ _ _ r (size w) mean
          (mul_nonneg hk.le (sq_nonneg _)) hr.le) (hp w)
    _ = k*(2*r*(k*τ^2)+r^2) + ∑ z, ∑ w, p w * (a w z - μ z)^2 := by
      simp only [mul_add, sum_add_distrib, mul_sum, ← sum_mul, one, one_mul]
      exact congrArg (_ + ·) sum_comm
    _ ≤ k*(2*r*(k*τ^2)+r^2) + ∑ _z : Z, k*d^2*τ^2 :=
      add_le_add le_rfl (sum_le_sum fun z _ => var z)
    _ = _ := by
      rw [sum_const, card_univ, nsmul_eq_mul]
      dsimp [r]
      ring

#print axioms parts
#print axioms quota
#print axioms overlap
#print axioms energy
#print axioms selected
#print axioms adaptive
end OrderedReview
