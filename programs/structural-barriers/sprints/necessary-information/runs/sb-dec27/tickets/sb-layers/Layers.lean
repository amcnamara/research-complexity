import Deadline
import Mathlib.Algebra.BigOperators.Field

/-!
The score and aggregation steps in layers.md. Deadline is the pinned
module from sb-deadline. See README.md for the clean build commands.
-/

namespace Layers

open Real Finset

variable {J T W I : Type} [Fintype J] [Fintype T] [Fintype W] [Fintype I]

/-- The fixed-weight moment premise holds on the whole layer. Restricting
its nonnegative summands to T gives the premise below, with x/4 a lower
bound on relative density within that layer. Leaf predictions may vary
arbitrarily, but their signs are fixed before the table is summed. -/
theorem centered [Nonempty T] (x μ d : ℝ) (hx : 0 < x) (hm : |μ| ≤ d)
    (S : T → J → ℝ) (b : W → J → ℝ) (pick : T → W) (g : J → ℝ)
    (sign : ∀ w i, |b w i| = 1)
    (bias : ∀ i, (Fintype.card T : ℝ) * g i = ∑ t, b (pick t) i * S t i)
    (moment : ∀ a : J → ℝ, x/4 * ∑ t, exp (∑ i, a i * (S t i - μ)) ≤
      (Fintype.card T : ℝ) * exp (∑ i, (a i)^2)) :
    ∑ i, (max 0 (g i - d))^2 ≤ 4 * log (4 * (Fintype.card W : ℝ) / x) := by
  classical
  let u := fun i => max 0 (g i - d)
  let U := ∑ i, (u i)^2
  let a := fun w i => (u i * b w i) / 2
  let Z := fun t w => ∑ i, a w i * (S t i - μ)
  let m := (Fintype.card T : ℝ)
  have pos : 0 < m := by unfold m; exact_mod_cast Fintype.card_pos
  have hmean (i : J) :
      m * (u i)^2 / 2 ≤ ∑ t, a (pick t) i * (S t i - μ) := by
    have hh (t : T) : b (pick t) i * μ ≤ d := by
      apply le_trans (le_abs_self _)
      rw [abs_mul, sign, one_mul]
      exact hm
    have hl (t : T) : u i / 2 * (b (pick t) i * S t i - d) ≤
        a (pick t) i * (S t i - μ) := by
      have hu : 0 ≤ u i := le_max_left _ _
      unfold a
      linarith only [mul_le_mul_of_nonneg_left (hh t) hu]
    have lower := sum_le_sum (s := univ) (fun t _ => hl t)
    rw [← mul_sum, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, ← bias] at lower
    have id : (u i)^2 = u i * (g i - d) := by
      unfold u
      rcases le_total 0 (g i - d) with h|h
      · rw [max_eq_right h, pow_two]
      · rw [max_eq_left h]; ring
    rw [id]
    unfold m
    linarith only [lower]
  have mu : m * (U/2) ≤ ∑ t, Z t (pick t) := by
    have s := sum_le_sum (s := univ) (fun i _ => hmean i)
    rw [← sum_div, ← mul_sum, sum_comm] at s
    unfold Z U
    linarith only [s]
  have small (w : W) : (∑ i, (a w i)^2) = U/4 := by
    unfold U
    rw [Finset.sum_div]
    refine sum_congr rfl fun i _ => ?_
    have e : (b w i)^2 = 1 := by rw [← sq_abs, sign]; norm_num
    unfold a
    rw [div_pow, mul_pow, e]
    ring
  have low : m * exp (U/2) ≤ ∑ t, exp (Z t (pick t)) := by
    have line (t : T) : (Z t (pick t) - U/2 + 1) * exp (U/2) ≤
        exp (Z t (pick t)) := by
      apply le_trans (mul_le_mul_of_nonneg_right (add_one_le_exp _) (exp_pos _).le)
      rw [← exp_add, sub_add_cancel]
    have ls := sum_le_sum (s := univ) (fun t _ => line t)
    rw [← sum_mul, sum_add_distrib, sum_sub_distrib, sum_const, sum_const,
      card_univ, nsmul_eq_mul, nsmul_eq_mul] at ls
    apply le_trans _ ls
    apply mul_le_mul_of_nonneg_right _ (exp_pos _).le
    unfold m at *
    linarith only [mu]
  have high : x/4 * (m * exp (U/2)) ≤ (Fintype.card W : ℝ) * (m * exp (U/4)) := by
    have extra : ∑ t, exp (Z t (pick t)) ≤ ∑ t, ∑ w, exp (Z t w) := by
      exact sum_le_sum fun t _ => single_le_sum (f := fun w => exp (Z t w))
        (fun w _ => (exp_pos _).le) (mem_univ (pick t))
    apply le_trans (mul_le_mul_of_nonneg_left (low.trans extra) (by positivity))
    rw [sum_comm, mul_sum]
    have cap (w : W) : x/4 * ∑ t, exp (Z t w) ≤ m * exp (U/4) := by
      rw [← small w]
      exact moment (a w)
    simpa only [sum_const, card_univ, nsmul_eq_mul] using
      (sum_le_sum (s := univ) fun w _ => cap w)
  have bound : exp (U/4) ≤ 4 * (Fintype.card W : ℝ) / x := by
    apply (le_div_iff₀ hx).mpr
    apply le_of_mul_le_mul_right _ (show 0 < m * exp (U/4) by positivity)
    rw [show U/2 = U/4 + U/4 by ring, exp_add] at high
    linarith only [high]
  have r := log_le_log (exp_pos _) bound
  rw [log_exp] at r
  change U ≤ _
  linarith only [r]


/-- Rescale the earlier budget theorem to handle the layer normalization.
The side count R can differ from the number h of addresses. -/
lemma cost {h R B : ℝ} (hh : 0 < h) (hr : 0 < R) (hb : 0 < B)
    (logB : 1 ≤ log (4*B))
    (A x N : I → ℝ) (ha : ∀ i, 0 ≤ A i) (hx : ∀ i, 0 < x i) (hn : ∀ i, 0 < N i)
    (mass : ∑ i, x i * A i = h^2) (reader : ∑ i, x i ≤ R)
    (observer : ∑ i, N i * A i ≤ B*h^2) (leaves : ∑ i, N i ≤ B*R) :
    ∑ i, x i * √(A i) * log (4*N i/x i) ≤ h*√R*log (4*B) := by
  let k := R/h
  have hk : 0 < k := div_pos hr hh
  have eq : k*h = R := div_mul_cancel₀ _ hh.ne'
  have k2 : k^2*h^2 = R^2 := by rw [← mul_pow, eq]
  let area := fun i => k^2 * A i
  have weighted : ∑ i, x i * area i = R^2 := by
    have e (i : I) : x i * area i = k^2 * (x i * A i) := by unfold area; ring
    simp_rw [e, ← mul_sum, mass, k2]
  have script : ∑ i, 2*N i * area i ≤ 2*B*R^2 := by
    have e (i : I) : 2*N i * area i = (2*k^2) * (N i * A i) := by unfold area; ring
    simp_rw [e, ← mul_sum]
    apply le_trans (mul_le_mul_of_nonneg_left observer (show 0 ≤ 2*k^2 by positivity))
    rw [← k2]
    exact le_of_eq (by ring)
  have count : ∑ i, 2*N i ≤ 2*B*R := by
    rw [← mul_sum, mul_assoc]
    exact mul_le_mul_of_nonneg_left leaves (by norm_num)
  have b := Deadline.budget R (2*B) hr (by positivity)
    (by rw [show 2*(2*B) = 4*B by ring]; exact logB)
    area x (fun i => 2*N i)
    (fun i => mul_nonneg (sq_nonneg _) (ha i)) hx (fun i => mul_pos (by norm_num) (hn i))
    weighted reader script count
  have e (i : I) : x i * √(area i) * log (2*(2*N i)/x i) =
      k * (x i * √(A i) * log (4*N i/x i)) := by
    unfold area
    rw [Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hk.le, show 2*(2*N i) = 4*N i by ring]
    ring
  simp_rw [e, ← mul_sum, show 2*(2*B) = 4*B by ring] at b
  apply le_of_mul_le_mul_left _ hk
  simpa only [← mul_assoc, eq] using b

/-- From (4), (6) and the score inequality in (7) to the error on one
changing step. The cap B is the number of padded observer strings. -/
theorem step {h R B d p : ℝ} (hh : 0 < h) (hr : 0 < R) (hb : 0 < B)
    (logB : 1 ≤ log (4*B)) (Y : I → Finset (J × J))
    (x N : I → ℝ) (g f : I → J → ℝ)
    (hx : ∀ i, 0 < x i) (hn : ∀ i, 0 < N i)
    (mass : ∑ i, x i * (Y i).card = h^2) (reader : ∑ i, x i ≤ R)
    (observer : ∑ i, N i * (Y i).card ≤ B*h^2) (leaves : ∑ i, N i ≤ B*R)
    (hg : ∀ i j, g i j ≤ 1) (hf : ∀ i j, f i j ≤ 1)
    (ge : ∀ i, ∑ j, (g i j)^2 ≤ 4*log (4*N i/x i))
    (fe : ∀ i, ∑ j, (f i j)^2 ≤ 4*log (4*N i/x i))
    (score : h^2 * (4*p-3-2*d) ≤ ∑ i, x i *
      ∑ z ∈ Y i, (g i z.1 + f i z.2 - 1)) :
    p ≤ 3/4 + d/2 + √R * log (4*B) / h := by
  have budget := cost hh hr hb logB (fun i => ((Y i).card:ℝ)) x N
    (fun i => Nat.cast_nonneg _) hx hn mass reader observer leaves
  have each (i : I) : x i * (∑ z ∈ Y i, (g i z.1 + f i z.2 - 1)) ≤
      4 * (x i * √((Y i).card:ℝ) * log (4*N i/x i)) := by
    apply le_trans (mul_le_mul_of_nonneg_left
      (Deadline.product_bound (Y i) (g i) (f i) _ (hg i) (hf i) (ge i) (fe i)) (hx i).le)
    exact le_of_eq (by ring)
  have total := score.trans (sum_le_sum (s := univ) fun i _ => each i)
  rw [← mul_sum] at total
  have last := total.trans (mul_le_mul_of_nonneg_left budget (by norm_num))
  rw [← sub_le_iff_le_add', le_div_iff₀ hh]
  apply le_of_mul_le_mul_left _ hh
  linarith only [last]


/-- The two incident weights use a common distribution over public seeds.
a and b are the fractions in (3), e and f the conditional errors. The
last premise counts disjoint events in the uniform mixture of layers. -/
theorem longest {p d C : ℝ} (hd : 0 ≤ d) (hd' : d ≤ 1) (hc : 0 ≤ C)
    (a b e f : I → ℝ)
    (ha : ∀ i, (1-d)/2 ≤ a i) (hb : ∀ i, (1-d)/2 ≤ b i)
    (he : ∀ i, 0 ≤ e i) (hf : ∀ i, 0 ≤ f i)
    (pair : ∀ i, 1 - (e i + f i)/2 ≤ 3/4 + d/2 + C)
    (split : ∑ i, (a i * e i + b i * f i) ≤ ((Fintype.card I:ℝ)+1)*(1-p)) :
    p ≤ 1 - (Fintype.card I:ℝ)/(4*(Fintype.card I+1:ℝ)) + 3*d/4 + C := by
  let L := (Fintype.card I:ℝ)
  have lp : 0 ≤ L := Nat.cast_nonneg _
  have each (i : I) : 1/4 - 3*d/4 - C ≤ a i * e i + b i * f i := by
    have x := mul_le_mul_of_nonneg_right (ha i) (he i)
    have y := mul_le_mul_of_nonneg_right (hb i) (hf i)
    have z := mul_le_mul_of_nonneg_left (pair i) (sub_nonneg.mpr hd')
    linarith only [x, y, z, sq_nonneg d, mul_nonneg hd hc]
  have bound := (sum_le_sum (s := univ) fun i _ => each i).trans split
  rw [sum_const, card_univ, nsmul_eq_mul] at bound
  change L * _ ≤ (L+1)*(1-p) at bound
  change p ≤ 1 - L/(4*(L+1)) + 3*d/4 + C
  have cancel : (L/(4*(L+1)))*(4*(L+1)) = L := div_mul_cancel₀ _ (by positivity)
  apply le_of_mul_le_mul_right _ (show 0 < 4*(L+1) by positivity)
  linarith only [bound, hd, hc, cancel]

/-- Error at one vertex of a maximal run. The endpoints i = 0 and i = m
use the same formula because one of the two wrong-request shares is zero. -/
theorem request {i m L : ℕ} (hi : i ≤ m) (hm : m ≤ L) {a b d : ℝ}
    (hd : 0 ≤ d) (ha : a ≤ (1+d)/2) (hb : b ≤ (1+d)/2) :
    (a * (((m:ℝ)-i)/(m+1)) + b * ((i:ℝ)/(m+1))) / 2 ≤
    (L:ℝ)/(4*(L+1:ℝ)) + d/4 := by
  have hi' : (i:ℝ) ≤ m := by exact_mod_cast hi
  have hm' : (m:ℝ) ≤ L := by exact_mod_cast hm
  have inc : (m:ℝ)/(m+1) ≤ (L:ℝ)/(L+1) := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    linarith only [hm']
  have cap : (m:ℝ)/(m+1) ≤ 1 := by rw [div_le_iff₀ (by positivity)]; linarith
  have split : ((m:ℝ)-i)/(m+1) + (i:ℝ)/(m+1) = (m:ℝ)/(m+1) := by
    rw [← add_div, sub_add_cancel]
  have x := mul_le_mul_of_nonneg_right ha
    (div_nonneg (sub_nonneg.mpr hi') (by positivity : 0 ≤ (m:ℝ)+1))
  have y := mul_le_mul_of_nonneg_right hb (show 0 ≤ (i:ℝ)/(m+1) by positivity)
  have scale : (L:ℝ)/(4*(L+1:ℝ)) = (L:ℝ)/(L+1)/4 := by
    rw [div_div, mul_comm ((L:ℝ)+1)]
  rw [scale]
  linarith only [x, y, split, congrArg (fun t => d*t) split, inc,
    mul_le_mul_of_nonneg_left cap hd]



#print axioms centered
#print axioms step
#print axioms longest
#print axioms request

end Layers
