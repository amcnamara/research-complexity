import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Split

theorem mixed (x y a b c : ℝ) (h : x + y ≤ 1 + 2*c) :
    a+b+(x-a-c)+(y-b-c) ≤ 1 := by linarith

theorem competitor (t v u r : ℝ) (ht : 0 < t) (hone : t ≤ 1)
    (hv : v ≤ 1) (win : (1-t)*1+t*r ≤ (1-t)*v+t*u) : r ≤ u := by
  apply le_of_mul_le_mul_left _ ht
  linarith [mul_le_mul_of_nonneg_left hv (show 0 ≤ 1-t by linarith)]

theorem cross (w mi mj hi hj H t M : ℝ)
    (hw : w ≤ mi + mj) (hi' : |hi-mi| ≤ M) (hj' : |hj-mj| ≤ M)
    (hh : hi+hj ≤ H) (ht : H ≤ t*M) :
    w ≤ (2+t)*M := by
  linarith [abs_le.mp hi', abs_le.mp hj']

theorem paired (a b c : ℝ) (hc : 0 ≤ c) (hs : 0 ≤ a*b) :
    ∃ z, |z| ≤ c ∧ c * |a| ≤ z*a + z*b := by
  rcases lt_trichotomy a 0 with h|h|h
  · have hb : b ≤ 0 := le_of_not_gt fun pos => (not_lt.mpr hs) (mul_neg_of_neg_of_pos h pos)
    refine ⟨-c, by rw [abs_neg, abs_of_nonneg hc], ?_⟩
    rw [abs_of_neg h]
    nlinarith
  · exact ⟨0, by simpa, by simp [h]⟩
  · have hb : 0 ≤ b := le_of_not_gt fun neg => (not_lt.mpr hs) (mul_neg_of_pos_of_neg h neg)
    refine ⟨c, by rw [abs_of_nonneg hc], ?_⟩
    rw [abs_of_pos h]
    linarith [mul_nonneg hc hb]

theorem total {I : Type} [Fintype I] (z d : I → ℝ) (c M : ℝ)
    (hz : ∑ i, |z i| ≤ c) (hm : 0 ≤ M) (hd : ∀ i, |d i| ≤ M) :
    ∑ i, d i * z i ≤ M*c := by
  calc
    _ ≤ ∑ i, M * |z i| := by
      apply Finset.sum_le_sum
      intro i _
      exact (le_abs_self _).trans (by rw [abs_mul]
                                      exact mul_le_mul_of_nonneg_right (hd i) (abs_nonneg _))
    _ ≤ _ := by rw [← Finset.mul_sum]; exact mul_le_mul_of_nonneg_left hz hm

theorem dual (x u v : ℝ) :
    let d := x+u+v
    (d/2-u)+(d/2-v) = x ∧ ((d/2-u)+u)*2 = d := by
  dsimp
  constructor <;> ring

theorem degrees {I : Type} [Fintype I] (a b : I → ℝ) (m f g : ℝ)
    (ha : ∑ i, a i = 2*f) (hb : ∑ i, b i = 2*g)
    (hn : ∀ i, 0 ≤ a i + b i) (hd : ∀ i, a i + b i ≤ m-1) :
    2 * ∑ i, a i * b i ≤ (m-1)*(f+g) := by
  have each : ∀ i, 4*(a i * b i) ≤ (m-1)*(a i + b i) := by
    intro i
    nlinarith [sq_nonneg (a i-b i), mul_le_mul_of_nonneg_right (hd i) (hn i)]
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ => each i
  rw [← Finset.mul_sum, ← Finset.mul_sum, Finset.sum_add_distrib, ha, hb] at h
  linarith

theorem count (m f g B C K S : ℝ) (hm : 1 ≤ m) (hs : 0 ≤ S)
    (hf : 2*f ≤ m*(m-1)) (ht : (m-2)*f-C ≤ 3*B)
    (hc : 2*C ≤ (m-1)*(f+g))
    (hk : 2*S*(m*(m-1)/2-f+g) ≤ K) :
    2*S*((m-1)*(m*(m-1)/2-m)-6*B) ≤ (m-1)*K := by
  have h : (m-1)*(f-g) ≤ 6*B + m*(m-1) := by linarith
  linarith [mul_le_mul_of_nonneg_left h hs,
    mul_le_mul_of_nonneg_left hk (show 0 ≤ m-1 by linarith)]

theorem forest_bound (s k : ℝ) (hk : 1 ≤ k) (hs : 4*k ≤ s) :
    2*k*(2*s-1) < s*s := by
  nlinarith

theorem two_forests (x y : ℝ) (hx : 4 ≤ x) (hy : 4 ≤ y) :
    2*(x+y-1) < x*y := by
  nlinarith

#print axioms mixed
#print axioms competitor
#print axioms cross
#print axioms paired
#print axioms total
#print axioms dual
#print axioms degrees
#print axioms count
#print axioms forest_bound
#print axioms two_forests
end DenseCover.Split
