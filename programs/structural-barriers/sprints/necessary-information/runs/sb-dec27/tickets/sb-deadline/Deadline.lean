import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
The finite bound for the grouped leaves in deadline.md. The grouping
is indexed by I, the two addresses range over J, and both projections
may refer to the same table locations. The sums use natural logarithms.
-/

namespace Deadline

open Finset Real

variable {J : Type} [Fintype J]

/-- A group may be any subset of the full address square. -/
theorem product_bound (Y : Finset (J × J)) (g f : J → ℝ) (E : ℝ)
    (hg : ∀ i, g i ≤ 1) (hf : ∀ i, f i ≤ 1)
    (ge : ∑ i, (g i)^2 ≤ E) (fe : ∑ i, (f i)^2 ≤ E) :
    ∑ z ∈ Y, (g z.1 + f z.2 - 1) ≤ √(Y.card : ℝ) * E := by
  classical
  have ex : ∑ z ∈ Y, (g z.1 + f z.2 - 1) ≤ ∑ z ∈ Y, g z.1 * f z.2 := by
    apply sum_le_sum
    intro z _
    linarith only [mul_nonneg (sub_nonneg.mpr (hg z.1)) (sub_nonneg.mpr (hf z.2))]
  have ng : 0 ≤ ∑ i, (g i)^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  have nf : 0 ≤ ∑ i, (f i)^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  have ne := ng.trans ge
  have square : ∑ z ∈ Y, (g z.1 * f z.2)^2 ≤ E^2 := by
    calc
      _ ≤ ∑ z : J × J, (g z.1 * f z.2)^2 :=
        sum_le_sum_of_subset_of_nonneg (subset_univ Y) (fun _ _ _ => sq_nonneg _)
      _ = (∑ i, (g i)^2) * (∑ i, (f i)^2) := by
        rw [Fintype.sum_prod_type, sum_mul]
        simp_rw [mul_sum, mul_pow]
      _ ≤ E^2 := by rw [pow_two]; exact mul_le_mul ge fe nf ne
  have cauchy : (∑ z ∈ Y, g z.1 * f z.2)^2 ≤
      (Y.card : ℝ) * ∑ z ∈ Y, (g z.1 * f z.2)^2 := by
    simpa using sum_mul_sq_le_sq_mul_sq Y (fun _ => (1:ℝ)) (fun z => g z.1 * f z.2)
  have sq := cauchy.trans (mul_le_mul_of_nonneg_left square (Nat.cast_nonneg _))
  rw [← sq_sqrt (Nat.cast_nonneg Y.card), ← mul_pow] at sq
  exact ex.trans (le_of_sq_le_sq sq (by positivity))

variable {I : Type} [Fintype I]

/-- The two weighted root sums in (6), proved using the same support
line for both the table fractions and the leaf counts. -/
lemma roots (h b : ℝ) (hh : 0 < h) (u a : I → ℝ)
    (hu : ∀ i, 0 ≤ u i) (ha : ∀ i, 0 ≤ a i)
    (m : ∑ i, u i ≤ b*h) (s : ∑ i, u i * a i ≤ b*h^2) :
    ∑ i, u i * √(a i) ≤ b*h*√h := by
  have each (i : I) : 2*√h * (u i * √(a i)) ≤ h*u i + u i * a i := by
    have root : 2 * √h * √(a i) ≤ h + a i := by
      nlinarith only [sq_sqrt hh.le, sq_sqrt (ha i), sq_nonneg (√h - √(a i))]
    linarith only [mul_le_mul_of_nonneg_left root (hu i)]
  have line := sum_le_sum (s := univ) (fun i _ => each i)
  rw [← mul_sum, sum_add_distrib, ← mul_sum] at line
  apply le_of_mul_le_mul_left _ (show 0 < 2 * √h by positivity)
  linarith only [line, s, mul_le_mul_of_nonneg_left m hh.le,
    congrArg (fun v : ℝ => 2*b*h*v) (sq_sqrt hh.le)]

lemma charge {x N B : ℝ} (hx : 0 < x) (hn : 0 < N) (hb : 0 < B) :
    x * log (2*N/x) ≤ (log (2*B) - 1)*x + N/B := by
  have h := log_le_sub_one_of_pos (show 0 < (2*N/x)/(2*B) by positivity)
  rw [log_div (by positivity) (by positivity)] at h
  have e : x * ((2*N/x)/(2*B)) = N/B := by field_simp; ring
  linarith only [mul_le_mul_of_nonneg_left h hx.le, e]


/-- Aggregating the local logarithmic losses. Each of the four bounds on
sums is an unnormalized count from (3). -/
theorem budget (h B : ℝ) (hh : 0 < h) (hb : 0 < B) (hb' : 1 ≤ log (2*B))
    (a x N : I → ℝ) (ha : ∀ i, 0 ≤ a i) (hx : ∀ i, 0 < x i) (hn : ∀ i, 0 < N i)
    (mass : ∑ i, x i * a i = h^2) (reader : ∑ i, x i ≤ h)
    (observer : ∑ i, N i * a i ≤ B*h^2) (leaves : ∑ i, N i ≤ B*h) :
    ∑ i, x i * √(a i) * log (2*N i/x i) ≤ h * √h * log (2*B) := by
  have r : ∑ i, x i * √(a i) ≤ h * √h := by
    simpa using roots h 1 hh x a (fun i => (hx i).le) ha (by simpa using reader)
      (by simp [mass])
  have o := roots h B hh N a (fun i => (hn i).le) ha leaves observer
  have each (i : I) : x i * √(a i) * log (2*N i/x i) ≤
      (log (2*B) - 1)*(x i * √(a i)) + B⁻¹*(N i * √(a i)) := by
    have p := mul_le_mul_of_nonneg_right (charge (hx i) (hn i) hb) (sqrt_nonneg (a i))
    rw [div_eq_mul_inv (N i) B] at p
    linarith only [p]
  have t := sum_le_sum (s := univ) (fun i _ => each i)
  rw [sum_add_distrib, ← mul_sum, ← mul_sum] at t
  have r' := mul_le_mul_of_nonneg_left r (sub_nonneg.mpr hb')
  have o' := mul_le_mul_of_nonneg_left o (inv_pos.mpr hb).le
  rw [← mul_assoc, ← mul_assoc, inv_mul_cancel₀ hb.ne'] at o'
  linarith only [t, r', o']

lemma log_budget (q : ℕ) (hq : 1 ≤ q) :
    log (2*(2:ℝ)^q) = (q+1:ℝ) * log 2 ∧ 1 ≤ log (2*(2:ℝ)^q) := by
  have low := log_le_sub_one_of_pos (show (0:ℝ) < 2⁻¹ by norm_num)
  rw [log_inv] at low
  have h₂ : (1:ℝ)/2 ≤ log 2 := by linarith only [low]
  have hq' : (1:ℝ) ≤ q := by exact_mod_cast hq
  rw [log_mul (by norm_num) (by positivity), log_pow]
  constructor
  · ring
  · nlinarith only [h₂, hq']

/-- Inputs: one reader set per group, its table fraction and leaf count,
the two parity scores, the replay bounds, the score energies, and the
success inequality from the balanced product law. The conclusion includes
the exact constant in (1). -/
theorem success (h p : ℝ) (hh : 0 < h) (q : ℕ) (hq : 1 ≤ q)
    (Y : I → Finset (J × J)) (x N : I → ℝ) (g f : I → J → ℝ)
    (hx : ∀ i, 0 < x i) (hn : ∀ i, 0 < N i)
    (mass : ∑ i, x i * (Y i).card = h^2) (reader : ∑ i, x i ≤ h)
    (observer : ∑ i, N i * (Y i).card ≤ 2^q*h^2) (leaves : ∑ i, N i ≤ 2^q*h)
    (hg : ∀ i j, g i j ≤ 1) (hf : ∀ i j, f i j ≤ 1)
    (ge : ∀ i, ∑ j, (g i j)^2 ≤ 2*log (2*N i/x i))
    (fe : ∀ i, ∑ j, (f i j)^2 ≤ 2*log (2*N i/x i))
    (score : h^2 * (4*p-3) ≤ ∑ i, x i *
      ∑ z ∈ Y i, (g i z.1 + f i z.2 - 1)) :
    p ≤ 3/4 + (q+1:ℝ) * log 2 / (2*√h) := by
  have lm := log_budget q hq
  have b := budget h (2^q) hh (by positivity) lm.2 (fun i => ((Y i).card:ℝ))
    x N (fun i => Nat.cast_nonneg _) hx hn mass reader observer leaves
  rw [lm.1] at b
  have each (i : I) : x i * (∑ z ∈ Y i, (g i z.1 + f i z.2 - 1)) ≤
      2 * (x i * √((Y i).card:ℝ) * log (2*N i/x i)) := by
    apply le_trans (mul_le_mul_of_nonneg_left
      (product_bound (Y i) (g i) (f i) _ (hg i) (hf i) (ge i) (fe i)) (hx i).le)
    exact le_of_eq (by ring)
  have all := score.trans (sum_le_sum (s := univ) fun i _ => each i)
  rw [← mul_sum] at all
  have last := all.trans (mul_le_mul_of_nonneg_left b (by norm_num))
  rw [← sub_le_iff_le_add', le_div_iff₀ (by positivity : 0 < 2 * √h)]
  apply le_of_mul_le_mul_left _ (show 0 < 2*h*√h by positivity)
  have e : ((p-3/4) * (2*√h)) * (2*h*√h) = h^2 * (4*p-3) := by
    calc
      _ = (4*p-3)*h*(√h)^2 := by ring
      _ = _ := by rw [sq_sqrt hh.le]; ring
  linarith only [last,e]

#print axioms product_bound
#print axioms budget
#print axioms success



end Deadline
