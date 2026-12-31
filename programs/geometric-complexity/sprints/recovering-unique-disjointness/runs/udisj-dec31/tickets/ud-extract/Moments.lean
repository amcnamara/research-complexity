import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace UdisjExtract
open Finset

variable {I Ω : Type} [Fintype I] [Fintype Ω]

/-- Apply to z indexed by unordered pairs and z(ω,ij) = ωᵢωⱼ.
    The hypotheses are the two elementary cancellation identities. -/
theorem squareMoment [DecidableEq I] (z : Ω → I → ℝ)
    (center : ∀ i, ∑ w, z w i = 0)
    (orth : ∀ i j, ∑ w, z w i * z w j =
        if i = j then (Fintype.card Ω : ℝ) else 0)
    (t : ℝ) (c : I → ℝ) :
    ∑ w, (t + ∑ i, c i * z w i) ^ 2 =
       (Fintype.card Ω : ℝ) * (t ^ 2 + ∑ i, c i ^ 2) := by
  let u (w : Ω) := ∑ i, c i * z w i
  have h0 : ∑ w, u w = 0 := by
    unfold u
    rw [sum_comm]
    simp [← mul_sum, center]
  have h1 (i : I) : ∑ w, z w i * u w = c i * (Fintype.card Ω : ℝ) := by
    unfold u
    simp_rw [mul_sum, mul_left_comm (z _ i) (c _)]
    rw [sum_comm]
    simp [← mul_sum, orth]
  have h2 : ∑ w, u w ^ 2 = (Fintype.card Ω : ℝ) * ∑ i, c i ^ 2 := by
    calc
      _ = ∑ w, ∑ i, c i * (z w i * u w) := by
        refine sum_congr rfl fun w _ => ?_
        simp_rw [← mul_assoc, ← sum_mul]
        exact sq (u w)
      _ = _ := by
        rw [sum_comm]
        simp_rw [← mul_sum, h1]
        rw [mul_sum]
        exact sum_congr rfl fun i _ => by ring
  change ∑ w, (t + u w) ^ 2 = _
  simp only [add_sq, sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul, h0, h2]
  ring

/-- Ordered eigenvalue comparison, with no upper bound on the large eigenvalues. -/
theorem clip (x y : I → ℝ) (M : ℝ) (hM : 0 < M) (ord : ∀ i, y i ≤ x i) :
    4*M*(∑ i, y i) - (∑ i, y i^2) ≤ 4*M*∑ i, min (x i) M := by
  rw [mul_sum, mul_sum, ← sum_sub_distrib]
  refine sum_le_sum fun i _ => ?_
  rcases le_total (x i) M with h | h
  · rw [min_eq_left h]
    nlinarith [ord i, mul_le_mul_of_nonneg_left (ord i) hM.le]
  · rw [min_eq_right h]
    nlinarith [sq_nonneg (y i - 2*M)]

/-- The averaged clipping step in the notation M = 16 sqrt(r). -/
theorem word [Nonempty Ω] (M r : ℝ) (hM : 0 < M) (hr : 0 < r)
    (mass one two : Ω → ℝ)
    (bound : ∀ w, 4*M*one w - two w ≤ 4*M*mass w)
    (first : (Fintype.card Ω : ℝ) * (3*r/4) ≤ ∑ w, one w)
    (second : ∑ w, two w ≤ (Fintype.card Ω : ℝ) * (20*r*(M/16))) :
    ∃ w, 3*r/8 ≤ mass w := by
  by_contra! h
  have hs := sum_lt_sum_of_nonempty univ_nonempty (fun i _ => h i)
  rw [sum_const, card_univ, nsmul_eq_mul] at hs
  have ha := sum_le_sum (s := univ) (fun i _ => bound i)
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum] at ha
  have hn : (0 : ℝ) < Fintype.card Ω := by positivity
  linarith only [ha, second, mul_le_mul_of_nonneg_left first hM.le,
    mul_lt_mul_of_pos_left hs hM, mul_pos (mul_pos hn hr) hM]

/-- A single event controls the off-diagonal Gram and both pair errors.
    Input estimates are written after clearing the band mass R. -/
theorem joint [Nonempty Ω] (m R M : ℝ) (hm : 0 < m) (hR : 0 < R)
    (big : 32*m^2*M ≤ R) (bigger : 8192*m^4 ≤ R)
    (F B C : Ω → ℝ)
    (f : R * ∑ i, F i ≤ (Fintype.card Ω : ℝ) * (2*m^2*M))
    (b : R * ∑ i, B i ≤ (Fintype.card Ω : ℝ) * (2*m^2))
    (c : R^2 * ∑ i, C i ≤ (Fintype.card Ω : ℝ) * (2*m^3*M)) :
    ∃ i, F i + 256*m^2*B i + 256*m^3*C i ≤ 1/4 := by
  let n : ℝ := Fintype.card Ω
  have hn : 0 < n := by unfold n; positivity
  have hf : ∑ i, F i ≤ n/16 := by
    apply le_of_mul_le_mul_left _ hR
    linarith only [f, mul_le_mul_of_nonneg_left big hn.le]
  have hb : 256*m^2*(∑ i, B i) ≤ n/16 := by
    apply le_of_mul_le_mul_left _ hR
    linarith only [mul_le_mul_of_nonneg_left b (sq_nonneg m),
      mul_le_mul_of_nonneg_left bigger hn.le]
  have hc : 256*m^3*(∑ i, C i) ≤ n/512 := by
    apply le_of_mul_le_mul_left _ (pow_pos hR 2)
    linarith only [mul_le_mul_of_nonneg_left c (pow_nonneg hm.le 3),
      mul_le_mul_of_nonneg_left big (show 0 ≤ n*m^4 by positivity),
      mul_le_mul_of_nonneg_left bigger (mul_pos hn hR).le]
  by_contra! h
  have hs := sum_lt_sum_of_nonempty univ_nonempty (fun i _ => h i)
  rw [sum_const, card_univ, nsmul_eq_mul, sum_add_distrib, sum_add_distrib,
      ← mul_sum, ← mul_sum] at hs
  change n * (1/4) < _ at hs
  linarith only [hs, hn, hf, hb, hc]

#print axioms squareMoment
#print axioms clip
#print axioms word
#print axioms joint
end UdisjExtract
