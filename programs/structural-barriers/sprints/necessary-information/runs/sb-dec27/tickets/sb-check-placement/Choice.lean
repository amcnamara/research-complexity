import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Centered scores under an arbitrary choice of message, for independent
uniform alphabet symbols. Applies to both maximizations in paired.md. -/
namespace Choice
open Finset Real
noncomputable section
variable {I R B : Type*} [Fintype I] [Fintype R] [Nonempty R] [Fintype B]

def mean (g : R → ℝ) := (∑ r, g r) / Fintype.card R

/-- The derivative of the tilted mean is at most one. Integrate twice. -/
theorem one (g : R → ℝ) (hg : ∀ r, g r ^ 2 ≤ 1) (h : ℝ) (hh : 0 ≤ h) :
    ∑ r, exp (h * (g r - mean g)) ≤ Fintype.card R * exp (h^2 / 2) := by
  let z (x : ℝ) := ∑ r, exp (x * g r)
  let y (x : ℝ) := ∑ r, exp (x * g r) * g r
  let v (x : ℝ) := ∑ r, exp (x * g r) * g r * g r
  have pos (x : ℝ) : 0 < z x :=
    sum_pos (fun _ _ => exp_pos _) univ_nonempty
  have zero : z 0 = Fintype.card R := by simp [z]
  have start : y 0 / z 0 = mean g := by simp [y, zero, mean]
  have row (r : R) (x : ℝ) :
      HasDerivAt (fun s => exp (s * g r)) (exp (x * g r) * g r) x := by
    simpa using ((hasDerivAt_id' x).mul_const (g r)).exp
  have dz (x : ℝ) : HasDerivAt z (y x) x :=
    HasDerivAt.sum (A := fun r s => exp (s * g r)) (fun r _ => row r x)
  have dy (x : ℝ) : HasDerivAt y (v x) x :=
    HasDerivAt.sum (A := fun r s => exp (s * g r) * g r)
      (fun r _ => (row r x).mul_const (g r))
  have upper (x : ℝ) : v x ≤ z x := by
    refine sum_le_sum fun r _ => ?_
    rw [mul_assoc, ← sq]
    exact mul_le_of_le_one_right (exp_pos _).le (hg r)
  have first : Monotone (fun x => x - y x / z x) := by
    apply monotone_of_hasDerivAt_nonneg
      (fun x => (hasDerivAt_id' x).sub ((dy x).div (dz x) (pos x).ne'))
    intro x
    change 0 ≤ 1 - (v x * z x - y x * y x) / z x ^ 2
    rw [sub_nonneg, div_le_iff₀ (pow_pos (pos x) 2)]
    linarith only [mul_le_mul_of_nonneg_right (upper x) (pos x).le, sq_nonneg (y x)]
  let f (x : ℝ) := x * mean g + x^2 / 2 - log (z x)
  have df (x : ℝ) : HasDerivAt f (mean g + x - y x / z x) x := by
    unfold f
    simpa using (((hasDerivAt_id' x).mul_const (mean g)).add
      ((hasDerivAt_pow 2 x).div_const 2)).sub ((dz x).log (pos x).ne')
  have inc : MonotoneOn f (Set.Ici 0) := by
    apply monotoneOn_of_hasDerivWithinAt_nonneg (convex_Ici _)
      (fun x _ => (df x).continuousAt.continuousWithinAt)
      (fun x _ => (df x).hasDerivWithinAt)
    intro x hx
    have hx' : 0 ≤ x := interior_subset hx
    have e := first hx'
    change 0 - y 0 / z 0 ≤ x - y x / z x at e
    rw [start] at e
    linarith only [e]
  have result := inc (Set.left_mem_Ici : (0:ℝ) ∈ Set.Ici 0) hh hh
  simp only [f, zero_mul, zero_pow (by decide : 2 ≠ 0), zero_div, zero_add] at result
  have b : log (z h) ≤ log (z 0) + h^2 / 2 + h * mean g := by linarith only [result]
  rw [log_le_iff_le_exp (pos h), exp_add, exp_add, exp_log (pos 0), zero] at b
  simp_rw [mul_sub, exp_sub]
  conv_lhs => simp only [div_eq_mul_inv, ← sum_mul]
  rw [← div_eq_mul_inv]
  exact (div_le_iff₀ (exp_pos _)).mpr b

def score (g : I → R → ℝ) (x : I → R) := ∑ i, (g i (x i) - mean (g i))

theorem product_bound [DecidableEq I] (g : I → R → ℝ)
    (hg : ∀ i r, g i r ^ 2 ≤ 1) (h : ℝ) (hh : 0 ≤ h) :
    ∑ x, exp (h * score g x) ≤ Fintype.card (I → R) *
      exp (Fintype.card I * (h^2 / 2)) := by
  let f (i : I) (r : R) := exp (h * (g i r - mean (g i)))
  have equal (x : I → R) : exp (h * score g x) = ∏ i, f i (x i) := by
    rw [score, mul_sum, exp_sum]
  simp_rw [equal]
  rw [← Fintype.prod_sum (κ := fun _ : I => R) f]
  have nz (i : I) : 0 ≤ ∑ r, f i r := sum_nonneg (fun _ _ => (exp_pos _).le)
  have b := prod_le_prod (s := univ) (fun i _ => nz i)
    (fun i _ => one (g i) (hg i) h hh)
  simpa only [prod_const, card_univ, mul_pow, Fintype.card_fun, Nat.cast_pow, exp_nat_mul] using b

/-- The selector can depend on the entire input. The sum is unnormalized. -/
theorem adaptive [DecidableEq I] (g : B → I → R → ℝ)
    (hg : ∀ b i r, g b i r ^ 2 ≤ 1) (select : (I → R) → B)
    (p : ℕ) (count : Fintype.card B ≤ 2^p) (h : ℝ) (hh : 0 ≤ h) :
    h * (∑ x, score (g (select x)) x) ≤
      Fintype.card (I → R) * (p * log 2 + Fintype.card I * (h^2/2)) := by
  let N := (Fintype.card (I → R) : ℝ)
  let b := (Fintype.card I : ℝ) * (h^2/2)
  let c := p * log 2 + b
  let u (x : I → R) := score (g (select x)) x
  have bound : ∑ x, exp (h * u x) ≤ N * exp c := by
    calc
      _ ≤ ∑ x, ∑ j, exp (h * score (g j) x) := by
        refine sum_le_sum fun x _ => ?_
        exact single_le_sum (f := fun j => exp (h * score (g j) x))
          (fun _ _ => (exp_pos _).le) (mem_univ (select x))
      _ = ∑ j, ∑ x, exp (h * score (g j) x) := sum_comm
      _ ≤ ∑ _j : B, N * exp b := sum_le_sum fun j _ => product_bound (g j) (hg j) h hh
      _ ≤ N * exp c := by
        dsimp only [c]
        rw [sum_const, card_univ, nsmul_eq_mul, exp_add, exp_nat_mul (log 2) p,
          exp_log (by norm_num : (0:ℝ) < 2)]
        have cnt : (Fintype.card B : ℝ) ≤ 2^p := by exact_mod_cast count
        rw [← mul_assoc, mul_comm _ N, mul_assoc]
        exact mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_right cnt (exp_pos b).le) (Nat.cast_nonneg _)
  have tangent (x : I → R) : exp c * (h * u x - c + 1) ≤ exp (h * u x) := by
    refine le_trans (mul_le_mul_of_nonneg_left (add_one_le_exp _) (exp_pos c).le) ?_
    rw [← exp_add, add_sub_cancel]
  have t := (sum_le_sum (s := univ) (fun x _ => tangent x)).trans bound
  rw [← mul_sum, mul_comm N] at t
  have le := le_of_mul_le_mul_left t (exp_pos c)
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, sum_const, sum_const,
    card_univ, nsmul_eq_mul, nsmul_eq_mul, mul_one] at le
  change h * (∑ x, u x) ≤ N * c
  change h * (∑ x, u x) - N * c + N ≤ N at le
  linarith only [le]

/-- Expected sum for a selected table, including the one-table case. -/
theorem centered [DecidableEq I] [Nonempty I] (g : B → I → R → ℝ)
    (hg : ∀ b i r, g b i r ^ 2 ≤ 1) (select : (I → R) → B)
    (p : ℕ) (count : Fintype.card B ≤ 2^p) :
    mean (fun x => score (g (select x)) x) ≤ √(2 * Fintype.card I * (p * log 2)) := by
  let x := mean (fun x => score (g (select x)) x)
  let n := (Fintype.card I : ℝ)
  let a := (p : ℝ) * log 2
  have np : 0 < n := Nat.cast_pos.mpr (Fintype.card_pos (α := I))
  have ap : 0 ≤ a := mul_nonneg (Nat.cast_nonneg _) (log_nonneg (by norm_num))
  change x ≤ √(2 * n * a)
  by_cases nx : x ≤ 0
  · exact nx.trans (Real.sqrt_nonneg _)
  obtain ⟨h, hh, eh⟩ : ∃ h, 0 ≤ h ∧ x = n * h :=
    ⟨x / n, div_nonneg (le_of_not_ge nx) np.le, (mul_div_cancel₀ x np.ne').symm⟩
  have s : h * x ≤ a + n * (h^2/2) := by
    unfold x mean
    rw [← mul_div_assoc, div_le_iff₀ (Nat.cast_pos.mpr Fintype.card_pos),
      mul_comm _ (↑(Fintype.card (I → R)) : ℝ)]
    exact adaptive g hg select p count h hh
  refine le_of_sq_le_sq ?_ (Real.sqrt_nonneg _)
  rw [sq_sqrt (mul_nonneg (mul_nonneg (by norm_num) np.le) ap), eh]
  rw [eh] at s
  linarith only [mul_le_mul_of_nonneg_left s np.le]

/-- In a pair of opposite labels, the mask is the xor of a fair label bit
and the target rank bit. Integrating out the label gives these two scores. -/
def pairScore (reply : B → I → Bool → ℝ) (b : B) (i : I) (r : Bool) : ℝ :=
  (reply b i r - reply b i (!r)) / 2

omit [Fintype I] [Fintype B] in
theorem pairMean (reply : B → I → Bool → ℝ) (b : B) (i : I) :
    mean (pairScore reply b i) = 0 := by
  simp [mean, Fintype.sum_bool, pairScore]
  ring

/-- Arbitrary deterministic replies, even with the other rows, the
requested pair and the bit index visible. The selector depends on all ranks. -/
theorem paired [DecidableEq I] [Nonempty I] (reply : B → I → Bool → ℝ)
    (bounded : ∀ b i d, |reply b i d| ≤ 1) (select : (I → Bool) → B)
    (q : ℕ) (count : Fintype.card B ≤ 2^q) :
    mean (fun x => ∑ i, pairScore reply (select x) i (x i)) ≤
      √(2 * Fintype.card I * (q * log 2)) := by
  have bound (b : B) (i : I) (r : Bool) : pairScore reply b i r ^ 2 ≤ 1 := by
    have h : |pairScore reply b i r| ≤ 1 := by
      rw [pairScore, abs_div, abs_of_pos (by norm_num : (0:ℝ) < 2), div_le_iff₀ (by norm_num)]
      linarith only [abs_sub (reply b i r) (reply b i (!r)), bounded b i r, bounded b i (!r)]
    nlinarith only [mul_self_le_mul_self (abs_nonneg _) h, sq_abs (pairScore reply b i r)]
  simpa only [score, pairMean, sub_zero] using centered (pairScore reply) bound select q count

#print axioms one
#print axioms product_bound
#print axioms adaptive
#print axioms centered
#print axioms paired
end
end Choice
