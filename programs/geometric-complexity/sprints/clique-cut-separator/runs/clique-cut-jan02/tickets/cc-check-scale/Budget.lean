import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Two independent checks of the scale. No expansion of the integer
is needed. q is the ambient word count, K is k₀ in the statement. -/
namespace ScaleBudget
open Finset

def K (q : ℕ) := q^2 + 2
def T (q N : ℕ) := N * (q^2 + 1) + 1
def C (q N : ℕ) := q^2 * (q + 1 + N)^2 + (K q + T q N)^2
def A (q N : ℕ) := 11 + 8 * C q N
def L (q : ℕ) := 8 * K q + 1
def M (q : ℕ) := 9 ^ K q
def G (q N : ℕ) := 2^q * Nat.factorial (M q) * (2 * A q N ^ L q) ^ M q

/-- Row, column and width bounds for disjoint subsets. -/
theorem slots (q r c w : ℕ) (cut : r + c ≤ q) (rw : w ≤ r) (cw : w ≤ c) :
    2 * ((r+c)*w + 2) ≤ q^2 + 4 ∧
    (r+c)*w + 1 ≤ K q ∧ r*c + 2*((r+c)*w + 1) ≤ 3 * K q := by
  have b : 2 * ((r+c)*w + 2) ≤ q^2 + 4 := by
    nlinarith [Nat.mul_le_mul cut (show 2*w ≤ q by omega)]
  have area := Nat.mul_le_mul (show r ≤ q by omega) (show c ≤ q by omega)
  unfold K
  rw [pow_two] at b ⊢
  omega

/-- A convenient bound for either determinant. -/
theorem determinant (q N B e : ℕ) (base : B ≤ 2 * A q N ^ L q) (ex : e ≤ M q) :
    Nat.factorial e * B ^ e ≤ G q N := by
  have pos : 0 < A q N := by unfold A; omega
  unfold G
  refine Nat.mul_le_mul ((Nat.factorial_le ex).trans
    (Nat.le_mul_of_pos_left _ (Nat.pow_pos (by decide)))) ?_
  calc
    _ ≤ (2 * A q N ^ L q) ^ e := Nat.pow_le_pow_left base _
    _ ≤ (2 * A q N ^ L q) ^ M q :=
      Nat.pow_le_pow_right (Nat.mul_pos (by decide) (Nat.pow_pos pos)) ex

/-- Reciprocal budget for the degree-two component bound. This statement
only checks the arithmetic after invoking the external theorem. -/
theorem quadratic (q N k m : ℕ) (vars : k ≤ K q) (constraints : m ≤ 3 * K q) :
    (16 * max N (2*k + 2*m) * 2^k) ^ (k * 4^k) ≤ G q N := by
  have hk : K q ≥ 2 := by unfold K; omega
  have ht : N ≤ T q N := by
    unfold T
    rw [Nat.mul_add, Nat.mul_one]
    omega
  have hc : K q + T q N ≤ C q N := by
    unfold C
    exact (Nat.le_self_pow (by decide : 2 ≠ 0) _).trans (Nat.le_add_left _ _)
  have ha : 2 ≤ A q N := by unfold A; omega
  have hm : max N (2*k+2*m) ≤ A q N := by unfold A; omega
  refine (Nat.le_mul_of_pos_left _ (Nat.factorial_pos (k * 4^k))).trans ?_
  apply determinant
  · calc
      _ = 2^(k+4) * max N (2*k+2*m) := by rw [pow_add]; ring
      _ ≤ A q N ^ (8 * K q) * A q N := by
        exact Nat.mul_le_mul ((Nat.pow_le_pow_left ha _).trans
          (Nat.pow_le_pow_right (by omega) (by omega))) hm
      _ = A q N ^ L q := (pow_succ _ _).symm
      _ ≤ _ := Nat.le_mul_of_pos_left _ (by decide)
  · calc
      _ ≤ 2^k * 4^k := Nat.mul_le_mul_right _ (show k < 2^k from Nat.lt_two_pow_self).le
      _ = 8^k := (mul_pow 2 4 k).symm
      _ ≤ 9^k := Nat.pow_le_pow_left (by decide) _
      _ ≤ M q := Nat.pow_le_pow_right (by decide) vars

/-- Keep every monomial through total degree 8k+1 and still fit the
original number of determinant rows. Here q ≥ 4; N = 1 is direct. -/
theorem rows (q k : ℕ) (hq : 4 ≤ q) (hk : 1 ≤ k) (n : 2*k ≤ q^2+4) :
    Nat.choose (9*k+1) k ≤ M q := by
  have h : Nat.choose (10*k) k ≤ 32^k := by
    have term : (1:ℕ)^k * 8^(10*k-k) * Nat.choose (10*k) k ≤ (1+8)^(10*k) := by
      rw [add_pow]
      exact single_le_sum (f := fun i => 1^i * 8^(10*k-i) * Nat.choose (10*k) i)
        (fun _ _ => Nat.zero_le _) (mem_range.mpr (by omega))
    rw [one_pow, one_mul, show 10*k-k = 9*k by omega, pow_mul, pow_mul] at term
    apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (by decide : 0 < 8^9) (n := k))
    rw [mul_comm (Nat.choose _ _), ← mul_pow]
    exact term.trans (Nat.pow_le_pow_left (by decide) _)
  have hsq := Nat.pow_le_pow_left hq 2
  calc
    _ ≤ Nat.choose (10*k) k := Nat.choose_le_choose _ (by omega)
    _ ≤ 32^k := h
    _ = 2^(5*k) := (pow_mul 2 5 k).symm
    _ ≤ 2^(3 * K q) := Nat.pow_le_pow_right (by decide) (by unfold K; omega)
    _ = 8^K q := pow_mul _ _ _
    _ ≤ M q := Nat.pow_le_pow_left (by decide) _

#print axioms slots
#print axioms determinant
#print axioms quadratic
#print axioms rows
end ScaleBudget
