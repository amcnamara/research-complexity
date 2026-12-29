import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LayerGap
open Finset

/-- First powers suffice when the wrong weights have either sign.
The terms u, v, w may have any orientations induced by the decoder. -/
theorem fourBranch {a b u v w : ℝ} (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hu : -(207/500)*(a*b) ≤ u) (hv : -(207/500)*(a*b) ≤ v)
    (hw : -(207/500)^2*(a*b) ≤ w) :
    151/250000 ≤ a*b + u + v + w := by
  have h : 1 ≤ a*b := one_le_mul_of_one_le_of_one_le ha hb
  linarith

/-- Rational inequalities for the two pairs of factors, with w = x + 23/x. -/
theorem fourScales {w r s : ℝ} (h : 9591/1000 ≤ w) (hu : w ≤ 24)
    (hr : r*(24+w) = 24-w) (hs : s*(12168+23*w) = 12168-23*w) :
    r*s ≤ 207/500 := by
  have hs0 : 0 ≤ s := by
    by_contra! hn
    have := mul_neg_of_neg_of_pos hn (show 0 < 12168+23*w by linarith)
    linarith
  have hr1 : r ≤ 429/1000 := by
    by_contra! hn
    have := mul_lt_mul_of_pos_right hn (show 0 < 24+w by linarith)
    linarith
  have hs1 : s ≤ 965/1000 := by
    by_contra! hn
    have := mul_lt_mul_of_pos_right hn (show 0 < 12168+23*w by linarith)
    linarith
  have := mul_le_mul hr1 hs1 hs0 (by norm_num)
  linarith

/-- One coarse scale on the second answer can have almost unit wrong ratio. -/
theorem coarse {x u v a b : ℝ} (hx : 1 ≤ x)
    (hu : 0 ≤ u) (hxu : x*u ≤ 2/3) (hv : (1+x)*v ≤ x-1)
    (ha : 1 ≤ a) (hb : 1+x ≤ b) :
    2/3 ≤ a*b*(1-u-v-u*v) := by
  have hv' := mul_le_mul_of_nonneg_right hv hu
  have h : 2/3 ≤ (1+x)*(1-u-v-u*v) := by linarith
  have hp : 0 ≤ 1-u-v-u*v := by
    by_contra! hn
    have := mul_neg_of_pos_of_neg (show 0 < 1+x by linarith) hn
    linarith
  have hm := mul_le_mul ha hb (by linarith) (by linarith)
  exact h.trans (mul_le_mul_of_nonneg_right (by linarith) hp)

/-- The two polynomials never have simultaneous positive signs,
including the offset introduced by normalizing a signed count. -/
def center (z : ℝ) := 8*z^2-z^4-2

theorem reject (z v : ℝ) (hv : 1 ≤ v) :
    2*((center z + 16*z)*v)+1 < 0 ∨ 2*((center z - 16*z)*v)+1 < 0 := by
  have h : center z - 16*|z| ≤ -2 := by
    unfold center
    rcases le_total |z| 2 with hi|hi
    · have hm := mul_le_mul_of_nonneg_left hi (abs_nonneg z)
      rw [← sq, sq_abs] at hm
      nlinarith [sq_nonneg (z^2)]
    · nlinarith [sq_nonneg (z^2-4)]
  have hm := mul_le_mul_of_nonneg_right h (show 0 ≤ v by linarith)
  rcases le_total 0 z with hz|hz
  · rw [abs_of_nonneg hz] at hm
    right
    linarith
  · rw [abs_of_nonpos hz] at hm
    left
    linarith

theorem mixedIdentity (z : ℝ) :
    (center z + 16*z)*(center z - 16*z) =
      z^8-16*z^6+68*z^4-288*z^2+4 := by
  unfold center
  ring

/-- At the largest interpolation coefficient, a dominant diagonal of
weight one bounds all the coefficients. Here J omits the diagonal. -/
theorem reflectionBound {ι : Type} (J : Finset ι) (w c : ι → ℝ) (x s : ℝ)
    (hw : ∀ i ∈ J, 0 ≤ w i) (ht : ∑ i ∈ J, w i ≤ 1/4)
    (hc : ∀ i ∈ J, |c i| ≤ |x|) (hs : |s| = 1)
    (he : x + ∑ i ∈ J, w i * c i = s*(1 + ∑ i ∈ J, w i)) :
    |x| ≤ 5/3 := by
  have ht0 := sum_nonneg hw
  have bound : |∑ i ∈ J, w i*c i| ≤ (1/4)*|x| := by
    apply (abs_sum_le_sum_abs _ J).trans
    apply le_trans _ (mul_le_mul_of_nonneg_right ht (abs_nonneg x))
    rw [sum_mul]
    apply sum_le_sum
    intro i hi
    rw [abs_mul, abs_of_nonneg (hw i hi)]
    exact mul_le_mul_of_nonneg_left (hc i hi) (hw i hi)
  have eq : x = s*(1 + ∑ i ∈ J, w i) - ∑ i ∈ J, w i*c i := by linarith
  have hx := (congrArg abs eq).le.trans (abs_sub _ _)
  rw [abs_mul, hs, abs_of_nonneg (by linarith : 0 ≤ 1 + ∑ i ∈ J, w i)] at hx
  linarith

theorem cellPositive {v w : ℝ} (hv : |v| ≤ 5/3) (hw : |w| ≤ 5/3) :
    1/54 ≤ (3+v+w+v*w)/12 := by
  obtain ⟨vl, vu⟩ := abs_le.mp hv
  obtain ⟨wl, wu⟩ := abs_le.mp hw
  rcases le_total 0 (1+w) with h|h
  · have := mul_le_mul_of_nonneg_right vl h
    linarith
  · have := mul_le_mul_of_nonpos_right vu h
    linarith

/-- The weights A and B include the prior and absolute powers.
cell is twelve times a single sign cell's unnormalized tilted mass. -/
def cell {ι : Type} (I : Finset ι) (A B c : ι → ℝ) (s t : ℝ) :=
  ∑ i ∈ I, A i * ∑ j ∈ I,
    B j * (3 + s*c j + t*c i + s*t*c i*c j)

theorem tilt {ι : Type} (I : Finset ι) (A B c : ι → ℝ) (l r s t : ℝ)
    (hA : ∑ i ∈ I, A i*c i = l * ∑ i ∈ I, A i)
    (hB : ∑ i ∈ I, B i*c i = r * ∑ i ∈ I, B i) :
    cell I A B c s t =
      (∑ i ∈ I, A i)*(∑ j ∈ I, B j)*(3+s*r+t*l+s*t*l*r) := by
  have inner (i : ι) : (∑ j ∈ I, B j * (3+s*c j+t*c i+s*t*c i*c j)) =
      (∑ j ∈ I, B j)*(3+t*c i)+(∑ j ∈ I, B j*c j)*(s+s*t*c i) := by
    rw [sum_mul, sum_mul, ← sum_add_distrib]
    exact sum_congr rfl (fun _ _ => by ring)
  unfold cell
  simp_rw [inner, hB]
  have outer : (∑ i ∈ I, A i * ((∑ j ∈ I, B j)*(3+t*c i) +
      (r * ∑ j ∈ I, B j)*(s+s*t*c i))) =
      (∑ i ∈ I, A i)*((∑ j ∈ I, B j)*(3+r*s)) +
      (∑ i ∈ I, A i*c i)*((∑ j ∈ I, B j)*(t+r*s*t)) := by
    rw [sum_mul I A, sum_mul I (fun i => A i*c i), ← sum_add_distrib]
    exact sum_congr rfl (fun _ _ => by ring)
  rw [outer, hA]
  ring

/-- Exact cancellation for every pair of powers satisfying (1),
including the zero powers that normalize the two answer classes. -/
theorem matched {ι : Type} (I : Finset ι) (A B c : ι → ℝ) (l r : ℝ)
    (hl : l = 1 ∨ l = -1) (hr : r = 1 ∨ r = -1)
    (hA : ∑ i ∈ I, A i*c i = l * ∑ i ∈ I, A i)
    (hB : ∑ i ∈ I, B i*c i = r * ∑ i ∈ I, B i) :
    cell I A B c 1 1 - r * cell I A B c 1 (-1) -
      l * cell I A B c (-1) 1 - l*r*cell I A B c (-1) (-1) = 0 := by
  simp_rw [fun s t => tilt I A B c l r s t hA hB]
  rcases hl with h|h <;> rcases hr with h'|h' <;> rw [h, h'] <;> ring

/-- Probabilities at one corner of the exponent square for the four
different cells. The diagonal uses two edges. -/
theorem variation {a b c d t : ℝ} (total : a+b+c+d=1)
    (ha : 4/9 ≤ a) (hb : 4/9 ≤ b+t) (hc : 4/9 ≤ c+t)
    (hd : 4/9 ≤ d+2*t) : 1/6 ≤ t := by
  linarith

theorem curvatureRow (g : ℕ → ℝ) (m : ℕ) :
    (∑ i ∈ range m, ((i : ℝ)+1)*(2*g (i+1)-g i-g (i+2))) =
      g m - g 0 - (m : ℝ)*(g (m+1)-g m) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    ring

theorem rowBound (g : ℕ → ℝ) (m : ℕ) (d : ℝ) (h0 : 0 ≤ g 0)
    (hm : -(g m) ≤ (m : ℝ)*(g (m+1)-g m)) (hc : g m ≤ 2*d) :
    (∑ i ∈ range m, ((i : ℝ)+1)*(2*g (i+1)-g i-g (i+2))) ≤ 4*d := by
  rw [curvatureRow]
  linarith

theorem centeredGap {m d : ℝ} (hm : 0 ≤ m)
    (h : m*(m+1)*(2*m+1)/60 ≤ 16*(m+1)*d) : m^2/480 ≤ d := by
  apply le_of_mul_le_mul_left _ (by linarith : 0 < 16*(m+1))
  linarith [mul_nonneg hm (show 0 ≤ m+1 by linarith)]

/-- With a Farey pair of determinant one the chord factor simplifies.
Variables x and y stand for the two slopes p/q and r/s. -/
theorem chord {x y p q r s m : ℝ}
    (h : q*r-s*p=1) (hx : q*x=p) (hy : s*y=r) :
    m*q*s*(y-x) = m := by
  have hh : q*s*(y-x) = 1 := by
    calc
      _ = q*(s*y)-s*(q*x) := by ring
      _ = 1 := by rw [hx, hy, h]
  rw [show m*q*s*(y-x) = m*(q*s*(y-x)) by ring, hh, mul_one]

theorem radial {m h k l d angular radial : ℝ}
    (hm : 0 ≤ m) (hh : 0 < h)
    (hsize : k ≤ 8*h*m) (hangle : 61440*l ≤ h^2*k)
    (hd : m^2/480 ≤ d) (ha : angular*h^3 ≤ 8*m*l)
    (hs : d = angular+radial) : m^2/960 ≤ radial := by
  have ht := mul_le_mul_of_nonneg_left hsize (sq_nonneg h)
  have hu := mul_le_mul_of_nonneg_left (hangle.trans ht) hm
  have hv : angular ≤ m^2/960 := by
    apply le_of_mul_le_mul_right _ (pow_pos hh 3)
    linarith
  linarith

#print axioms fourBranch
#print axioms fourScales
#print axioms coarse
#print axioms reject
#print axioms mixedIdentity
#print axioms reflectionBound
#print axioms cellPositive
#print axioms tilt
#print axioms matched
#print axioms variation
#print axioms curvatureRow
#print axioms rowBound
#print axioms centeredGap
#print axioms chord
#print axioms radial

end LayerGap
