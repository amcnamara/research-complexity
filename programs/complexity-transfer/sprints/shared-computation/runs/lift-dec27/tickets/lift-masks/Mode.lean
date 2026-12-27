import Costs
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Lower bound for the probability of the exact number of constants.
All parameters of the finite inequality can be taken rational. -/
namespace Masks
open Finset
variable {q : ℚ} {n t j : ℕ}

def bin (q : ℚ) (n j : ℕ) := q^j * (1-q)^(n-j) * n.choose j

lemma bin0 (lo : 0 < q) (hi : q < 1) (n j : ℕ) : 0 ≤ bin q n j := by
  unfold bin
  have h := sub_pos.mpr hi
  positivity

lemma nextBin (q : ℚ) (hj : j < n) :
    bin q n (j+1) * ((j+1:ℚ)*(1-q)) = bin q n j * ((n-(j:ℚ))*q) := by
  have choose : (n.choose (j+1):ℚ) * (j+1:ℚ) = (n.choose j:ℚ)*(n-(j:ℚ)) := by
    have h := congrArg (fun x : ℕ => (x:ℚ)) (Nat.choose_succ_right_eq n j)
    simpa only [Nat.cast_mul,Nat.cast_add,Nat.cast_one,Nat.cast_sub hj.le] using h
  unfold bin
  rw [pow_succ, show n-j = (n-(j+1))+1 by omega, pow_succ]
  linarith only [congrArg (fun x => x * q^j * q * (1-q)^(n-(j+1)) * (1-q)) choose]

lemma peak (lo : 0 < q) (hi : q < 1) (h : (n:ℚ)*q = (t:ℚ)) (ht : t ≤ n) (hj : j ≤ n) :
    bin q n j ≤ bin q n t := by
  have den (i : ℕ) : 0 < (i+1:ℚ)*(1-q) :=
    mul_pos (by positivity) (sub_pos.mpr hi)
  rcases le_total j t with hle|hle
  · have step (i : ℕ) (hi' : i < t) : bin q n i ≤ bin q n (i+1) := by
      apply le_of_mul_le_mul_right _ (den i)
      rw [nextBin q (hi'.trans_le ht)]
      apply mul_le_mul_of_nonneg_left _ (bin0 lo hi n i)
      have ht' : (i:ℚ)+1 ≤ t := by exact_mod_cast hi'
      linarith
    have chain (i : ℕ) (lower : j ≤ i) (upper : i ≤ t) : bin q n j ≤ bin q n i := by
      induction i, lower using Nat.le_induction with
      | base => exact le_rfl
      | succ i _ ih => exact (ih (by omega)).trans (step _ upper)
    exact chain t hle le_rfl
  · induction j, hle using Nat.le_induction with
    | base => exact le_rfl
    | succ i hti ih =>
      apply le_trans _ (ih (by omega))
      apply le_of_mul_le_mul_right _ (den i)
      rw [nextBin q hj]
      apply mul_le_mul_of_nonneg_left _ (bin0 lo hi n i)
      have ht' : (t:ℚ) ≤ i := by exact_mod_cast hti
      linarith

theorem mode (lo : 0 < q) (hi : q < 1) (h : (n:ℚ)*q = (t:ℚ)) (ht : t ≤ n) :
    1 ≤ ((n:ℚ)+1) * bin q n t := by
  calc
    (1:ℚ) = (q + (1-q))^n := by rw [show q + (1-q) = 1 by ring, one_pow]
    _ = ∑ j ∈ range (n+1), bin q n j := add_pow _ _ _
    _ ≤ ∑ _j ∈ range (n+1), bin q n t :=
      sum_le_sum (fun _ hj => peak lo hi h ht (Nat.le_of_lt_succ (mem_range.mp hj)))
    _ = _ := by simp

end Masks
