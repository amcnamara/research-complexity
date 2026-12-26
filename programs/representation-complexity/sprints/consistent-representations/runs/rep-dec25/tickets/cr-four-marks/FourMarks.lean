import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Numerical steps of quarter.md. Nonnegative masses are arbitrary reals. -/
namespace FourMarks
open Finset

/-- Each pair of matches pays twice the smaller matched mass. -/
theorem crossed {a b c d z : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hz : 0 ≤ z)
    (h1 : z ≤ a*c) (h2 : z ≤ b*d) : 2*z ≤ a*d+b*c := by
  have h3 := mul_le_mul h1 h2 hz (mul_nonneg ha hc)
  have h4 : (2*z)^2 ≤ (a*d+b*c)^2 := by
    nlinarith [sq_nonneg (a*d-b*c)]
  have h5 := add_nonneg (mul_nonneg ha hd) (mul_nonneg hb hc)
  nlinarith

/-- The three matches have capped contributions x,y,z each at most B.
Weights u,v,w are zero or the reciprocal of the comparison denominator.
The hypothesis on their sum expresses that the three off-target cells are
distinct, with at most two omitted. -/
theorem threeMatches {a b c d e f u v w x y z B : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (he : 0 ≤ e) (hf : 0 ≤ f)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w) (hs : 1 ≤ u+v+w)
    (hx : x ≤ a*d) (hy : y ≤ b*e) (hz : z ≤ c*f)
    (hxB : x ≤ B) (hyB : y ≤ B) (hzB : z ≤ B) :
    x+y+z - (u*(a*e+b*d)+v*(b*f+c*e)+w*(a*f+c*d)) ≤ 2*B := by
  let m := min (a*d) (min (b*e) (c*f))
  have m1 : m ≤ a*d := min_le_left _ _
  have m2 : m ≤ b*e := (min_le_right _ _).trans (min_le_left _ _)
  have m3 : m ≤ c*f := (min_le_right _ _).trans (min_le_right _ _)
  have m0 : 0 ≤ m := le_min (mul_nonneg ha hd) (le_min (mul_nonneg hb he) (mul_nonneg hc hf))
  have cap : x+y+z-2*B ≤ m := by
    apply le_min
    · linarith
    apply le_min <;> linarith
  have p := mul_le_mul_of_nonneg_left (crossed ha hb hd he m0 m1 m2) hu
  have q := mul_le_mul_of_nonneg_left (crossed hb hc he hf m0 m2 m3) hv
  have r := mul_le_mul_of_nonneg_left (crossed ha hc hd hf m0 m1 m3) hw
  linarith [mul_le_mul_of_nonneg_right hs m0]

/-- Equation (5), writing h for the average comparison mass and c for
the reciprocal of the denominator. The selected masses are at most h. -/
theorem compareSquares {X : Type*} (I : Finset X) (p : X → ℝ) (a h c : ℝ)
    (hc : 0 ≤ c) (ha : h ≤ a)
    (hn : ∀ i ∈ I, 0 ≤ p i) (hu : ∀ i ∈ I, p i ≤ h)
    (he : c * (∑ i ∈ I, p i) = h) :
    (a-h)^2 ≤ a^2 - c * (∑ i ∈ I, (p i)^2) := by
  have h0 : 0 ≤ h := he ▸ mul_nonneg hc (sum_nonneg hn)
  have ham : (∑ i ∈ I, (p i)^2) ≤ (∑ i ∈ I, p i) * h := by
    rw [sum_mul]
    apply sum_le_sum
    intro i hi
    rw [sq]
    exact mul_le_mul_of_nonneg_left (hu i hi) (hn i hi)
  have aux := mul_le_mul_of_nonneg_left ham hc
  rw [← mul_assoc, he] at aux
  nlinarith [mul_nonneg h0 (sub_nonneg.mpr ha)]

/-- Equation (7). Variables u,v are the two child values of H. -/
theorem scale {j k : ℕ} (h : 5 ≤ j+k) {u v : ℝ}
    (hu : u^2 = ↑(max 1 (j-1))) (hv : v^2 = ↑(max 1 (k-1))) :
    2*u*v ≤ (↑(j+k-1) : ℝ) := by
  by_cases hj : j = 0
  · subst j
    simp only [Nat.zero_add, Nat.zero_sub, max_eq_left (Nat.zero_le _), Nat.cast_one] at *
    rw [max_eq_right (by omega : 1 ≤ k-1)] at hv
    have bound : (4 : ℝ) ≤ ↑(k-1) := by exact_mod_cast (show 4 ≤ k-1 by omega)
    nlinarith [sq_nonneg (v-2*u)]
  by_cases hk : k = 0
  · subst k
    simp only [Nat.add_zero, Nat.zero_sub, max_eq_left (Nat.zero_le _), Nat.cast_one] at *
    rw [max_eq_right (by omega : 1 ≤ j-1)] at hu
    have bound : (4 : ℝ) ≤ ↑(j-1) := by exact_mod_cast (show 4 ≤ j-1 by omega)
    nlinarith [sq_nonneg (u-2*v)]
  have bound : (↑(max 1 (j-1)) : ℝ) + ↑(max 1 (k-1)) ≤ ↑(j+k-1) := by
    exact_mod_cast (show max 1 (j-1) + max 1 (k-1) ≤ j+k-1 by omega)
  nlinarith [sq_nonneg (u-v)]

/-- One induction step using (4), (6) and (7). The comparison assumption
allows either one self factor or two strictly smaller factors per cut.
B and H are parent factors, w is the product of child binomial factors. -/
theorem closeCuts {X : Type*} (I : Finset X) (R B H : ℝ)
    (c w u v : X → ℝ) (hm : 0 < B*H)
    (recur : R^2 ≤ 2 * ∑ i ∈ I, c i)
    (count : (∑ i ∈ I, w i) = B^2)
    (hw : ∀ i ∈ I, 0 ≤ w i)
    (child : B*H < R → ∀ i ∈ I, c i * (B*H) ≤ R * w i * (u i * v i))
    (budget : ∀ i ∈ I, 2 * u i * v i ≤ H^2) :
    R ≤ B*H := by
  by_contra! bad
  have hr := hm.trans bad
  have upper : R^2 * (B*H) ≤ R*(B*H)^2 := by
    calc
      _ ≤ (2 * ∑ i ∈ I, c i)*(B*H) := mul_le_mul_of_nonneg_right recur hm.le
      _ = ∑ i ∈ I, 2 * (c i * (B*H)) := by rw [← mul_sum, ← sum_mul, mul_assoc]
      _ ≤ ∑ i ∈ I, R * w i * H^2 := by
        apply sum_le_sum
        intro i hi
        have t := mul_le_mul_of_nonneg_left (budget i hi) (mul_nonneg hr.le (hw i hi))
        linarith [child bad i hi]
      _ = _ := by rw [← sum_mul, ← mul_sum, count]; ring
  nlinarith [mul_pos (mul_pos hr hm) (sub_pos.mpr bad)]

#print axioms crossed
#print axioms threeMatches
#print axioms compareSquares
#print axioms scale
#print axioms closeCuts
end FourMarks
