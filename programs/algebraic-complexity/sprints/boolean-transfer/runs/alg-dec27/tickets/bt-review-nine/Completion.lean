import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Work in units of Q^2. The column norm and nearest integer hypotheses
   suffice. In particular, no irrational coefficient remains in a factor. -/
namespace CompletionCheck
open Finset
noncomputable section

private theorem mixed {m a b v : ℝ} (hm : 1 ≤ m) (hv : |v - 32*m*b| ≤ 1/2) :
    |32*m*a * (v - 32*m*b)| ≤ 8*m*(a^2+1) := by
  have h0 : 0 ≤ m := by linarith
  have sq := sq_nonneg (|a| - 1)
  rw [sub_sq, sq_abs] at sq
  calc
    _ = 32*m*|a| * |v - 32*m*b| := by
      rw [abs_mul, abs_mul (32*m), abs_of_nonneg (by positivity : 0 ≤ 32*m)]
    _ ≤ 32*m*|a| * (1/2) := mul_le_mul_of_nonneg_left hv (by positivity)
    _ ≤ _ := by linarith [mul_nonneg h0 sq]

theorem entry {m a b u v : ℝ} (hm : 1 ≤ m)
    (hu : |u - 32*m*a| ≤ 1/2) (hv : |v - 32*m*b| ≤ 1/2) :
    |u*v - (32*m)^2*a*b| ≤ 8*m*(a^2+b^2+2) + 1/4 := by
  have h : |(u - 32*m*a) * (v - 32*m*b)| ≤ 1/4 := by
    rw [abs_mul]
    exact (mul_le_mul hu hv (abs_nonneg _) (by norm_num)).trans (by norm_num)
  rw [show u*v - (32*m)^2*a*b =
    (32*m*a * (v-32*m*b) + 32*m*b * (u-32*m*a)) +
    (u-32*m*a) * (v-32*m*b) by ring]
  refine (abs_add_le _ _).trans ?_
  refine (add_le_add (abs_add_le _ _) h).trans ?_
  linarith [mixed (a := a) hm hv, mixed (a := b) hm hu]

variable {I : Type} [Fintype I] [DecidableEq I]

def error (m : ℝ) (C U : I → I → ℝ) (i j : I) : ℝ :=
  ∑ k, (U k i * U k j - (32*m)^2 * C k i * C k j)

def residue (m : ℝ) (C U : I → I → ℝ) (i j : I) : ℝ :=
  (if i = j then 128*m^3 else 0) - error m C U i j

variable {m : ℝ} {C U : I → I → ℝ}

omit [DecidableEq I] in
theorem gram (hm : 1 ≤ m) (hn : (Fintype.card I : ℝ) ≤ m)
    (hc : ∀ i, ∑ k, (C k i)^2 ≤ m)
    (near : ∀ k i, |U k i - 32*m*C k i| ≤ 1/2) (i j : I) :
    |error m C U i j| ≤ 33*m^2 := by
  have h0 : 0 ≤ m := by linarith
  unfold error
  refine (abs_sum_le_sum_abs _ _).trans ?_
  refine (sum_le_sum (fun k _ => entry hm (near k i) (near k j))).trans ?_
  simp only [sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul]
  have hc' : (∑ k, C k i ^ 2) + (∑ k, C k j ^ 2) + (Fintype.card I : ℝ)*2 ≤ 4*m :=
    by linarith [hc i, hc j]
  nlinarith [mul_le_mul_of_nonneg_left hc' h0]

theorem dominant (hm : 1 ≤ m) (hn : (Fintype.card I : ℝ) ≤ m)
    (hc : ∀ i, ∑ k, (C k i)^2 ≤ m)
    (near : ∀ k i, |U k i - 32*m*C k i| ≤ 1/2) (i : I) :
    (∑ j ∈ univ.erase i, |residue m C U i j|) ≤ residue m C U i i ∧
    residue m C U i i ≤ 161*m^3 := by
  have total : (∑ j, |error m C U i j|) ≤ 33*m^3 := by
    calc
      _ ≤ ∑ _j : I, 33*m^2 := sum_le_sum fun j _ => gram hm hn hc near i j
      _ = (Fintype.card I : ℝ) * (33*m^2) := by simp
      _ ≤ m * (33*m^2) := mul_le_mul_of_nonneg_right hn (by positivity)
      _ = _ := by ring
  rw [← sum_erase_add _ _ (mem_univ i)] at total
  have off : (∑ j ∈ univ.erase i, |residue m C U i j|) =
      ∑ j ∈ univ.erase i, |error m C U i j| := by
    refine sum_congr rfl fun j hj => ?_
    simp [residue, (mem_erase.mp hj).1.symm]
  rw [off]
  simp only [residue, if_true]
  have nn : 0 ≤ (∑ j ∈ univ.erase i, |error m C U i j|) :=
    sum_nonneg fun _ _ => abs_nonneg _
  have h0 : 0 ≤ m := by linarith
  constructor <;> linarith [le_abs_self (error m C U i i),
    neg_le_abs (error m C U i i), pow_nonneg h0 3]

/-- A single scaled factor, obtained by subtracting all positive off-diagonal
    coefficients. Its absolute value is bounded by the diagonal itself. -/
theorem factorBound (M : I → I → ℝ) (i : I) (x : I → ℝ)
    (bit : ∀ j, x j = 0 ∨ x j = 1)
    (dd : (∑ j ∈ univ.erase i, |M i j|) ≤ M i i) :
    |(∑ j, M i j * x j) - ∑ j ∈ univ.erase i, max (M i j) 0| ≤ M i i := by
  let off := fun j => M i j * x j - max (M i j) 0
  have ends (j : I) : -|M i j| ≤ off j ∧ off j ≤ 0 := by
    have h := le_abs_self (M i j)
    have k := neg_le_abs (M i j)
    unfold off
    rcases bit j with hx|hx <;> rw [hx, max_def] <;>
      split <;> constructor <;> linarith
  have lo : -M i i ≤ ∑ j ∈ univ.erase i, off j := by
    apply (neg_le_neg dd).trans
    rw [← sum_neg_distrib]
    exact sum_le_sum fun j _ => (ends j).1
  have hi : (∑ j ∈ univ.erase i, off j) ≤ 0 := sum_nonpos fun j _ => (ends j).2
  rw [← sum_erase_add _ _ (mem_univ i), add_sub_right_comm, ← sum_sub_distrib]
  change |(∑ j ∈ univ.erase i, off j) + M i i * x i| ≤ M i i
  rw [abs_le]
  rcases bit i with hx|hx <;> rw [hx] <;> constructor <;> linarith

#print axioms factorBound
#print axioms entry
#print axioms gram
#print axioms dominant
end
end CompletionCheck
