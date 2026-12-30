import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Finite record entropy in bits, and the numerical conclusion. -/
namespace ColumnEstimate
open Real Finset
noncomputable section
variable {U R : Type*} [Fintype U] [DecidableEq R]

def cell (s : U → R) (u : U) := univ.filter (fun v => s v = s u)

/-- Mean surprise in bits under the uniform law on U.
This form of the finite sum visits only records of positive mass. -/
def entropy (s : U → R) : ℝ :=
  (∑ u, log ((Fintype.card U : ℝ) / (cell s u).card)) /
    ((Fintype.card U : ℝ) * log 2)

theorem largest [Nonempty U] (s : U → R) :
    ∃ u, (Fintype.card U : ℝ) * (2:ℝ) ^ (-entropy s) ≤ (cell s u).card := by
  obtain ⟨u, _, hu⟩ := exists_max_image univ (fun u => (cell s u).card) univ_nonempty
  have n : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have c (v : U) : 0 < ((cell s v).card : ℝ) := by
    exact_mod_cast card_pos.mpr (show (cell s v).Nonempty from
      ⟨v, mem_filter.mpr ⟨mem_univ v, rfl⟩⟩)
  have av : (Fintype.card U : ℝ) * log ((Fintype.card U : ℝ) / (cell s u).card)
      ≤ ∑ v, log ((Fintype.card U : ℝ) / (cell s v).card) := by
    rw [← nsmul_eq_mul, ← card_univ, ← sum_const]
    apply sum_le_sum
    intro v hv
    exact log_le_log (div_pos n (c u)) (div_le_div_of_nonneg_left n.le (c v)
      (by exact_mod_cast hu v hv))
  have l : 0 < log 2 := log_pos (by norm_num)
  have h : log ((Fintype.card U : ℝ) / (cell s u).card) ≤ log 2 * entropy s := by
    apply le_of_mul_le_mul_left _ n
    unfold entropy
    rw [← mul_assoc, mul_div_cancel₀ _ (mul_pos n l).ne']
    exact av
  refine ⟨u, ?_⟩
  rw [rpow_neg (by norm_num : (0:ℝ) ≤ 2), ← div_eq_mul_inv, rpow_def_of_pos (by norm_num)]
  rw [div_le_iff₀ (exp_pos _), mul_comm, ← div_le_iff₀ (c u)]
  exact (log_le_iff_le_exp (div_pos n (c u))).mp h

theorem small (a d : ℕ) (ha : 0 < (a:ℝ)) (hd : d ≤ a) :
    (2:ℝ)^(2*d) ≤ (1+8*(d:ℝ)/a)^a := by
  have h : (d:ℝ)/a ≤ 1 := (div_le_one ha).mpr (by exact_mod_cast hd)
  have v := convexOn_exp.2 (Set.mem_univ (log 4)) (Set.mem_univ 0)
    (show 0 ≤ (d:ℝ)/a by positivity) (sub_nonneg.mpr h)
    (show (d:ℝ)/a + (1-(d:ℝ)/a) = 1 by ring)
  simp only [smul_eq_mul, mul_zero, add_zero, exp_zero, exp_log (by norm_num : (0:ℝ) < 4),
    mul_one] at v
  have bound : exp ((d:ℝ)/a * log 4) ≤ 1+8*(d:ℝ)/a := by
    rw [mul_div_assoc]
    linarith [show 0 ≤ (d:ℝ)/a by positivity]
  have t := pow_le_pow_left₀ (exp_pos _).le bound a
  rw [← exp_nat_mul, ← mul_assoc, mul_div_cancel₀ _ ha.ne', exp_nat_mul,
    exp_log (by norm_num : (0:ℝ) < 4)] at t
  rw [pow_mul, show (2:ℝ)^2 = 4 by norm_num]
  exact t

theorem large (a d : ℕ) (ha : 0 < (a:ℝ)) (hd : a ≤ d) :
    ((a+2*d).choose a : ℝ) ≤ (1+8*(d:ℝ)/a)^a := by
  have l : (a:ℝ) ≤ d := by exact_mod_cast hd
  have z : exp 1 ≤ 3 := by linarith [exp_one_lt_d9]
  have b : ((a:ℝ)+2*d)/a * exp 1 ≤ 1+8*(d:ℝ)/a := by
    apply le_trans (mul_le_mul_of_nonneg_left z (show 0 ≤ ((a:ℝ)+2*d)/a by positivity))
    field_simp
    apply div_le_div_of_nonneg_right _ ha.le
    linarith
  have t := pow_div_factorial_le_exp (a:ℝ) ha.le a
  rw [← mul_one (a:ℝ), exp_nat_mul, mul_one] at t
  calc
    _ ≤ ((↑(a+2*d : ℕ) : ℝ)^a) / a.factorial := Nat.choose_le_pow_div _ _
    _ = (((a:ℝ)+2*d)/a)^a * ((a:ℝ)^a / a.factorial) := by
      push_cast
      rw [div_pow]
      field_simp
    _ ≤ (((a:ℝ)+2*d)/a)^a * exp 1 ^ a := mul_le_mul_of_nonneg_left t (by positivity)
    _ ≤ _ := by rw [← mul_pow]; exact pow_le_pow_left₀ (by positivity) b a

theorem conclusion (a q d m : ℕ) (h : ℝ) (ha : 0 < a)
    (mass : ((q:ℝ)+1)^a * (2:ℝ)^(-h) ≤ m)
    (bits : m ≤ 2^(2*d)) (stars : m ≤ (a+2*d).choose a) :
    (a:ℝ) * (((q:ℝ)+1)*2^(-h/a)-1) ≤ 8*d := by
  have pa : 0 < (a:ℝ) := by exact_mod_cast ha
  have size : (m:ℝ) ≤ (1+8*(d:ℝ)/a)^a := by
    rcases le_total d a with hda|hda
    · exact le_trans (by exact_mod_cast bits) (small a d pa hda)
    · exact le_trans (by exact_mod_cast stars) (large a d pa hda)
  have cmp : ((q:ℝ)+1)*2^(-h/a) ≤ 1+8*(d:ℝ)/a := by
    apply le_of_pow_le_pow_left₀ ha.ne' (by positivity)
    rw [mul_pow, ← rpow_mul_natCast (by norm_num : (0:ℝ) ≤ 2), div_mul_cancel₀ _ pa.ne']
    exact mass.trans size
  rw [mul_comm, ← le_div_iff₀ pa]
  linarith

#print axioms largest
#print axioms small
#print axioms large
#print axioms conclusion
end
end ColumnEstimate
