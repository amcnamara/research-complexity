import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-! Finite calculations for the vertical window argument. A fixed
conditioning history gives a finite distribution μ. The tower identity
in factorization is an input, with no independence assumption. -/

namespace Rare
open Finset Real
noncomputable section

variable {Ω I : Type*} [Fintype Ω] [DecidableEq I]

def mean (μ f : Ω → ℝ) : ℝ := ∑ x, μ x * f x

lemma gap (μ f g z : Ω → ℝ) (pos : ∀ x, 0 ≤ μ x) (hz : ∀ x, |z x| ≤ 1) :
    |mean μ (fun x => f x * z x) - mean μ (fun x => g x * z x)| ≤
    mean μ (fun x => |f x - g x|) := by
  unfold mean
  rw [← sum_sub_distrib]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum fun x _ => ?_
  dsimp only
  rw [← mul_sub, ← sub_mul, abs_mul, abs_of_nonneg (pos x), abs_mul]
  exact mul_le_mul_of_nonneg_left
    (mul_le_of_le_one_right (abs_nonneg _) (hz x)) (pos x)

lemma bounded_prod (s : Finset I) (f : I → ℝ) (hf : ∀ i, |f i| ≤ 1) :
    |∏ i ∈ s, f i| ≤ 1 := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i t ht ih =>
    rw [prod_insert ht, abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) ih).trans (hf i)

lemma change (a b c d : ℝ) (hc : |c| ≤ 1) (hb : |b| ≤ 1) :
    |a*c-b*d| ≤ |a-b|+|c-d| := by
  rw [show a*c-b*d = (a-b)*c+b*(c-d) by ring]
  apply (abs_add_le _ _).trans
  rw [abs_mul, abs_mul]
  exact add_le_add (mul_le_of_le_one_right (abs_nonneg _) hc)
    (mul_le_of_le_one_left (abs_nonneg _) hb)

lemma change_all (s : Finset I) (f g : I → ℝ) (hf : ∀ i, |f i| ≤ 1)
    (hg : ∀ i, |g i| ≤ 1) :
    |(∏ i ∈ s, f i) - ∏ i ∈ s, g i| ≤ ∑ i ∈ s, |f i-g i| := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i t ht ih =>
    rw [prod_insert ht, prod_insert ht, sum_insert ht]
    exact (change _ _ _ _ (bounded_prod t f hf) (hg i)).trans (add_le_add le_rfl ih)

/-- The cost of replacing all joint predictions by strip predictions. -/
theorem replace_all (s : Finset I) (μ : Ω → ℝ) (q u : I → Ω → ℝ)
    (pos : ∀ x, 0 ≤ μ x) (hq : ∀ i x, |q i x| ≤ 1) (hu : ∀ i x, |u i x| ≤ 1) :
    |mean μ (fun x => ∏ i ∈ s, q i x) - mean μ (fun x => ∏ i ∈ s, u i x)| ≤
    ∑ i ∈ s, mean μ (fun x => |q i x-u i x|) := by
  unfold mean
  rw [← sum_sub_distrib, sum_comm (s := s)]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum fun x _ => ?_
  dsimp only
  rw [← mul_sub, abs_mul, abs_of_nonneg (pos x), ← mul_sum]
  exact mul_le_mul_of_nonneg_left
    (change_all s _ _ (fun i => hq i x) (fun i => hu i x)) (pos x)

/-- Conditional expectation of the joint prediction or the prediction
using all other strips agrees when tested against the remaining strip
predictions. Use this identity to remove one strip at a time. -/
theorem remove_all (s : Finset I) (μ : Ω → ℝ) (q u n : I → Ω → ℝ) (h : I → ℝ)
    (pos : ∀ x, 0 ≤ μ x) (mass : ∑ x, μ x = 1)
    (hu : ∀ i x, |u i x| ≤ 1) (hh : ∀ i, |h i| ≤ 1)
    (tower : ∀ i (t : Finset I), i ∉ t →
      mean μ (fun x => q i x * ∏ j ∈ t, u j x) =
      mean μ (fun x => n i x * ∏ j ∈ t, u j x)) :
    |mean μ (fun x => ∏ i ∈ s, u i x) - ∏ i ∈ s, h i| ≤
      ∑ i ∈ s, (mean μ (fun x => |q i x-u i x|) + mean μ (fun x => |n i x-h i|)) := by
  induction s using Finset.induction_on with
  | empty => simp [mean, mass]
  | @insert i t ht ih =>
    simp only [prod_insert ht, sum_insert ht]
    let z : Ω → ℝ := fun x => ∏ j ∈ t, u j x
    have hz (x : Ω) : |z x| ≤ 1 := bounded_prod t _ fun j => hu j x
    have left := gap μ (q i) (u i) z pos hz
    rw [abs_sub_comm] at left
    have right := gap μ (n i) (fun _ => h i) z pos hz
    have pull : mean μ (fun x => h i*z x) = h i * mean μ z := by
      unfold mean
      rw [mul_sum]
      exact sum_congr rfl fun _ _ => by ring
    dsimp only at right
    rw [pull] at right
    have joint := abs_sub_le (mean μ (fun x => u i x*z x))
        (mean μ (fun x => q i x*z x)) (h i * mean μ z)
    have bridge : mean μ (fun x => q i x*z x) = mean μ (fun x => n i x*z x) := tower i t ht
    rw [← bridge] at right
    have one := joint.trans (add_le_add left right)
    refine (abs_sub_le _ (h i * mean μ z) _).trans (add_le_add one ?_)
    rw [← mul_sub, abs_mul]
    exact (mul_le_of_le_one_left (abs_nonneg _) (hh i)).trans ih

/-- (12) at a fixed observed history. The two errors are exactly the
mean absolute prediction changes in (11). -/
theorem factorization (s : Finset I) (μ : Ω → ℝ) (q u n : I → Ω → ℝ) (h : I → ℝ)
    (pos : ∀ x, 0 ≤ μ x) (mass : ∑ x, μ x = 1)
    (hq : ∀ i x, |q i x| ≤ 1) (hu : ∀ i x, |u i x| ≤ 1) (hh : ∀ i, |h i| ≤ 1)
    (tower : ∀ i (t : Finset I), i ∉ t →
      mean μ (fun x => q i x * ∏ j ∈ t, u j x) =
      mean μ (fun x => n i x * ∏ j ∈ t, u j x)) :
    |mean μ (fun x => ∏ i ∈ s, q i x) - ∏ i ∈ s, h i| ≤
      ∑ i ∈ s, (2 * mean μ (fun x => |q i x-u i x|) + mean μ (fun x => |n i x-h i|)) := by
  refine (abs_sub_le _ (mean μ (fun x => ∏ i ∈ s, u i x)) _).trans ?_
  refine (add_le_add (replace_all s μ q u pos hq hu)
      (remove_all s μ q u n h pos mass hu hh tower)).trans_eq ?_
  rw [← sum_add_distrib]
  exact sum_congr rfl fun _ _ => by ring

omit [DecidableEq I] in
/-- Upper bound for the sampled second moment in (4). The factors f
already include the sampling weight and normalization by the number of
points. K bounds their pair moments. Signs can vary with the history. -/
theorem second_moment (s : Finset I) (μ : Ω → ℝ) (σ f : I → Ω → ℝ) (K : I → I → ℝ)
    (pos : ∀ x, 0 ≤ μ x) (hf : ∀ i x, 0 ≤ f i x) (hs : ∀ i x, |σ i x| ≤ 1)
    (pair : ∀ i ∈ s, ∀ j ∈ s, mean μ (fun x => f i x * f j x) ≤ K i j) :
    mean μ (fun x => (∑ i ∈ s, σ i x * f i x)^2) ≤ ∑ i ∈ s, ∑ j ∈ s, K i j := by
  have step (x : Ω) : (∑ i ∈ s, σ i x * f i x)^2 ≤ (∑ i ∈ s, f i x)^2 := by
    rw [← sq_abs]
    apply pow_le_pow_left₀ (abs_nonneg _)
    apply (abs_sum_le_sum_abs _ _).trans
    refine sum_le_sum fun i _ => ?_
    rw [abs_mul, abs_of_nonneg (hf i x)]
    exact mul_le_of_le_one_left (hf i x) (hs i x)
  have expand (x : Ω) :
      μ x * (∑ i ∈ s, f i x)^2 = ∑ i ∈ s, ∑ j ∈ s, μ x * (f i x*f j x) := by
    rw [sq, sum_mul, mul_sum]
    exact sum_congr rfl fun _ _ => by rw [mul_sum, mul_sum]
  unfold mean
  refine (sum_le_sum (s := univ) (fun x _ =>
    (mul_le_mul_of_nonneg_left (step x) (pos x)).trans_eq (expand x))).trans ?_
  rw [sum_comm]
  refine sum_le_sum fun i hi => ?_
  rw [sum_comm]
  exact sum_le_sum fun j hj => pair i hi j hj

/-- (4) in squared form for the finite joint law of the experiment.
The sign identity, the sampled second moment and the prediction increment
budget are the three inputs. The time index is part of the finite law. -/
theorem projection (μ inc W : Ω → ℝ) (shift M T : ℝ)
    (pos : ∀ x, 0 ≤ μ x)
    (identity : shift = mean μ (fun x => inc x * W x))
    (increment : mean μ (fun x => inc x ^ 2) ≤ 1/T)
    (moment : mean μ (fun x => W x ^ 2) ≤ M) :
    shift ^ 2 ≤ M/T := by
  let a := fun x => √(μ x) * inc x
  let b := fun x => √(μ x) * W x
  have rep : shift = ∑ x, a x*b x := by
    rw [identity]
    unfold mean
    refine sum_congr rfl fun x _ => ?_
    dsimp [a,b]
    rw [mul_mul_mul_comm (√(μ x)) (inc x), mul_self_sqrt (pos x)]
  have ra : ∑ x, a x ^ 2 ≤ 1/T := by
    simpa only [mean, a, mul_pow, sq_sqrt (pos _)] using increment
  have rb : ∑ x, b x ^ 2 ≤ M := by
    simpa only [mean, b, mul_pow, sq_sqrt (pos _)] using moment
  have pa : 0 ≤ ∑ x, a x ^ 2 := by positivity
  have pb : 0 ≤ ∑ x, b x ^ 2 := by positivity
  rw [rep]
  exact (sum_mul_sq_le_sq_mul_sq univ a b).trans
    ((mul_le_mul ra rb pb (pa.trans ra)).trans_eq (by ring))

/-- (8) given the two overlap probabilities. Here d = p^3 and z = p^J.
The second term uses the large cost only for pairs touching a foreign strip. -/
theorem overlap (d z J low high : ℝ) (hd : 0 < d) (hz : 0 < z) (hj : 0 < J)
    (hl : low ≤ 3*d) (hh : high ≤ 4*J*(d*z/J)/d) :
    1 + low / d + high / z ≤ 8 := by
  have first := (div_le_iff₀ hd).mpr hl
  have second : high / z ≤ 4 := by
    apply (div_le_iff₀ hz).mpr
    exact hh.trans_eq (by
      field_simp
      ring)
  linarith

/-- A row carries three times its vertical credit in a and six times
its list weight in the result. -/
def weight (j a e : ℕ) : ℕ :=
  if j = 3 ∧ a = 3 ∧ e = 0 then 12
  else if j ≥ 2 ∧ a > 0 then (if j = 3 then 10 else 9)
  else if j+a = 0 then 0 else 6

theorem point (j a e : ℕ) (hj : j ≤ 3) (ha : a ≤ 3) :
    3*j + 2*a ≤ 3 + weight j a e + 6*e := by
  unfold weight
  split_ifs <;> omega

/-- Common coverage error b and mean exceptional fraction e. -/
theorem charge (j a w e b θ : ℝ)
    (hh : 3*(2/3-b) ≤ j) (hv : 2/3-θ/3-b ≤ a)
    (rows : j+2*a ≤ 1+2*(w+e)) :
    7/6-θ/3-(5/2)*b-e ≤ w := by linarith

/-- At fixed sampled information, v is the law μ restricted to the known
vertical event. g is the conditional probability of joint horizontal
membership. The r inputs are the corresponding one-line probabilities. -/
lemma second (v g : Ω → ℝ) (hv : ∀ x, 0 ≤ v x) :
    (mean v g)^2 ≤ (∑ x, v x) * mean v (fun x => g x^2) := by
  unfold mean
  exact sum_sq_le_sum_mul_sum_of_sq_eq_mul univ (fun x _ => hv x)
    (fun x _ => mul_nonneg (hv x) (sq_nonneg _)) (fun x _ => by ring)

/-- Powered form of the two-horizontal comparison before (13). -/
theorem joint_pair (μ v g r s : Ω → ℝ)
    (hv : ∀ x, 0 ≤ v x) (hvμ : ∀ x, v x ≤ μ x) (hg : ∀ x, 0 ≤ g x)
    (hr : ∀ x, g x ≤ r x) (hs : ∀ x, g x ≤ s x) :
    (mean v g)^2 ≤ (∑ x, v x) * mean μ (fun x => r x * s x) := by
  refine (second v g hv).trans (mul_le_mul_of_nonneg_left ?_ (sum_nonneg fun x _ => hv x))
  unfold mean
  refine sum_le_sum fun x _ => ?_
  exact mul_le_mul (hvμ x)
    (by
      dsimp only
      rw [sq]
      exact mul_le_mul (hr x) (hs x) (hg x) ((hg x).trans (hr x)))
    (sq_nonneg _) ((hv x).trans (hvμ x))

/-- Powered form of the three-horizontal comparison before (13).
Two Cauchy inequalities give the needed cubic exponent. -/
theorem joint_triple (μ v g r s t : Ω → ℝ)
    (hv : ∀ x, 0 ≤ v x) (hvμ : ∀ x, v x ≤ μ x) (hg : ∀ x, 0 ≤ g x)
    (hr : ∀ x, g x ≤ r x) (hs : ∀ x, g x ≤ s x) (ht : ∀ x, g x ≤ t x) :
    (mean v g)^3 ≤ (∑ x, v x)^2 * mean μ (fun x => r x * s x * t x) := by
  have hc : (mean v (fun x => g x^2))^2 ≤ mean v g * mean v (fun x => g x^3) := by
    unfold mean
    exact sum_sq_le_sum_mul_sum_of_sq_eq_mul univ
      (fun x _ => mul_nonneg (hv x) (hg x))
      (fun x _ => mul_nonneg (hv x) (pow_nonneg (hg x) _)) (fun x _ => by ring)
  have lift : mean v (fun x => g x^3) ≤ mean μ (fun x => r x * s x * t x) := by
    unfold mean
    refine sum_le_sum fun x _ => ?_
    have h := mul_le_mul (hr x) (hs x) (hg x) ((hg x).trans (hr x))
    refine mul_le_mul (hvμ x) ?_ (pow_nonneg (hg x) _) ((hv x).trans (hvμ x))
    dsimp only
    rw [pow_succ, sq]
    exact mul_le_mul h (ht x) (hg x) ((mul_nonneg (hg x) (hg x)).trans h)
  have nonneg : 0 ≤ mean v g := sum_nonneg fun x _ => mul_nonneg (hv x) (hg x)
  refine le_trans ?_ (mul_le_mul_of_nonneg_left lift (sq_nonneg _))
  rcases nonneg.eq_or_lt with hz | hp
  · rw [← hz, zero_pow (by decide : 3 ≠ 0)]
    exact mul_nonneg (sq_nonneg _) (sum_nonneg fun x _ =>
      mul_nonneg (hv x) (pow_nonneg (hg x) _))
  apply le_of_mul_le_mul_left _ hp
  calc
    _ = ((mean v g)^2)^2 := by ring
    _ ≤ ((∑ x, v x) * mean v (fun x => g x^2))^2 :=
      pow_le_pow_left₀ (sq_nonneg _) (second v g hv) _
    _ = (∑ x, v x)^2 * (mean v (fun x => g x^2))^2 := mul_pow _ _ _
    _ ≤ (∑ x, v x)^2 * (mean v g * mean v (fun x => g x^3)) :=
      mul_le_mul_of_nonneg_left hc (sq_nonneg _)
    _ = _ := by ring

#print axioms joint_pair
#print axioms joint_triple
#print axioms second_moment
#print axioms projection
#print axioms factorization
#print axioms overlap
#print axioms point
#print axioms charge

end
end Rare
