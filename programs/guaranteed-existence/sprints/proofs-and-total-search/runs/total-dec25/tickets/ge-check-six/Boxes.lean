import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The partial matching coefficient identity and the conversion to absolute
coefficient cost, with all masses scaled by D^m. -/

namespace Collision

open Finset

variable {I H : Type*} [Fintype H] [DecidableEq H]

/-- The signed sum after leaving a hole out of the centered slots.
Each term w already contains its sign for the full set of n holes. -/
def omitHole (s : Finset I) (used : I → Finset H) (w : I → ℝ) (j : H) : ℝ :=
  ∑ i ∈ s, if j ∈ used i then 0 else -w i

theorem omittedSum (s : Finset I) (used : I → Finset H) (w : I → ℝ) :
    ∑ j, omitHole s used w j =
      ∑ i ∈ s, -((Fintype.card H : ℝ) - (used i).card) * w i := by
  unfold omitHole
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  calc
    _ = ∑ _j ∈ (used i)ᶜ, -w i := by
      rw [show (used i)ᶜ = univ.filter (· ∉ used i) by ext; simp, sum_filter]
      simp
    _ = _ := by
      rw [sum_const, nsmul_eq_mul, card_compl, Nat.cast_sub (card_le_univ _)]
      ring

/-- N outside rows, n holes and t = d - 1. The first summand uses neither
pin. The second uses one of the two pins at the distinguished hole j. -/
theorem pinned (s : Finset I) (used : I → Finset H) (w : I → ℝ) (j : H)
    (D t N Z : ℝ) (counts : N+1 = (Fintype.card H : ℝ) + t)
    (full : t = 0 ∨ Z = ∑ i ∈ s, w i) :
    (∑ i ∈ s, ((N+1-(used i).card) * w i -
      if j ∈ used i then 0 else 2*D*w i)) =
    2*D*omitHole s used w j + t*Z - ∑ h, omitHole s used w h := by
  have he : t*Z = t*∑ i ∈ s, w i := by
    rcases full with rfl | rfl <;> simp
  rw [omittedSum, he, omitHole, mul_sum, mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro i _
  rw [counts]
  by_cases h : j ∈ used i <;> simp only [h, if_true, if_false] <;> ring

/-- The row norm before deleting slots. h is the allowed set size. -/
theorem energy {n m h : ℝ} (hn : 0 ≤ n) (hm : n ≤ m) (hh : 0 ≤ h) (hu : h ≤ n) :
    let D := min m (2*n)
    4*(h*(D-h)^2 + (m-h)*h^2) ≤ m*D^2 := by
  dsimp only
  rcases le_total m (2*n) with hl | hl
  · rw [min_eq_left hl]
    nlinarith only [mul_nonneg (hn.trans hm) (sq_nonneg (m-2*h))]
  · rw [min_eq_right hl]
    have hp : 0 ≤ m*(n+h)-4*n*h := by
      nlinarith only [mul_nonneg (sub_nonneg.mpr hl) (add_nonneg hn hh),
        mul_nonneg hn (sub_nonneg.mpr hu)]
    nlinarith only [mul_nonneg (sub_nonneg.mpr hu) hp]

omit [DecidableEq H] in
/-- Convert the common absolute bound for all deleted-slot permanents to
a bound for any forced collision. t=0 does not require a full permanent. -/
theorem price {D t M K Z : ℝ} (z : H → ℝ) (j : H) (hd : 0 ≤ D) (ht : 0 ≤ t)
    (hM : M = (Fintype.card H : ℝ) + t)
    (hz : ∀ i, |z i| ≤ K) (hZ : t = 0 ∨ |Z| ≤ K) :
    |2*D*z j + t*Z - ∑ i, z i| ≤ (2*D+M)*K := by
  have h1 : |2*D*z j| ≤ 2*D*K := by
    rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ 2*D)]
    exact mul_le_mul_of_nonneg_left (hz j) (by positivity)
  have h2 : |t*Z| ≤ t*K := by
    rcases hZ with h | h
    · simp [h]
    rw [abs_mul, abs_of_nonneg ht]
    exact mul_le_mul_of_nonneg_left h ht
  have h3 : |∑ i, z i| ≤ (Fintype.card H : ℝ)*K := by
    refine (abs_sum_le_sum_abs _ _).trans ?_
    simpa using sum_le_sum (s := (univ : Finset H)) (fun i _ => hz i)
  refine (abs_sub _ _).trans ((add_le_add ((abs_add_le _ _).trans
    (add_le_add h1 h2)) h3).trans ?_)
  rw [hM]
  exact le_of_eq (by ring)

/-- M=m-1. Keeping the factor M gives 12e in the denominator. -/
theorem constant {n D M : ℝ} (hn : 0 ≤ n) (hd : n ≤ D) (hm : n ≤ M) :
    n^2*(2*D+M) ≤ 3*M*D^2 := by
  have hd0 := hn.trans hd
  have hm0 := hn.trans hm
  have h1 := mul_le_mul hm hd hn hm0
  have h2 := mul_le_mul_of_nonneg_right h1 hd0
  have h3 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hn hd 2) hm0
  nlinarith only [h2, h3]

/-- No condition on the signs or magnitudes of the coefficients. Here
C = (m-2)! (D/2)^(m-2), J = m I, E = exp(1) and M = m-1. -/
theorem lower (s : Finset I) (coeff value : I → ℝ) {C D n M J E : ℝ}
    (hC : 0 < C) (hn : 0 < n) (hd : n ≤ D) (hm : n ≤ M)
    (hE : 0 < E)
    (mass : J*M*D^2*C/4 ≤ ∑ i ∈ s, coeff i * value i)
    (caps : ∀ i ∈ s, |value i| ≤ (2*D+M)*(E*C)) :
    n^2*J ≤ 12*E * ∑ i ∈ s, |coeff i| := by
  let B := ∑ i ∈ s, |coeff i|
  have hb : 0 ≤ B := sum_nonneg fun _ _ => abs_nonneg _
  have h0 : J*M*D^2*C/4 ≤ B * ((2*D+M)*(E*C)) := by
    refine mass.trans ((le_abs_self _).trans ((abs_sum_le_sum_abs _ _).trans ?_))
    unfold B
    rw [sum_mul]
    refine sum_le_sum ?_
    intro i hi
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (caps i hi) (abs_nonneg _)
  have hm0 := hn.trans_le hm
  have hd0 := hn.trans_le hd
  apply le_of_mul_le_mul_left _ (show 0 < M*D^2*C by positivity)
  change M*D^2*C*(n^2*J) ≤ M*D^2*C*(12*E*B)
  have h1 := mul_le_mul_of_nonneg_left h0 (sq_nonneg n)
  have h2 := mul_le_mul_of_nonneg_right (constant hn.le hd hm)
    (show 0 ≤ B*E*C by positivity)
  linarith only [h1, h2]

#print axioms pinned
#print axioms energy
#print axioms price
#print axioms lower

end Collision
