import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace SwitchBlocks

/-- Triple masks in binary, with label weights one, two and four.
    Each of the seven terms is an indicator product. -/
def rectangle (a v : Fin 8) (rows cols : List (Fin 8)) : ℕ :=
  (if a ∈ rows then 1 else 0) * (if v ∈ cols then 1 else 0)

def seven (a v : Fin 8) : ℕ :=
  rectangle a v [0,7] [0,7] +
  rectangle a v [6,2] [0,1] +
  rectangle a v [5,4] [0,2] +
  rectangle a v [3,1] [0,4] +
  rectangle a v [0,4] [1,3] +
  rectangle a v [0,1] [2,6] +
  rectangle a v [0,2] [4,5]

set_option maxRecDepth 4000 in
set_option maxHeartbeats 1000000 in
theorem entries : ∀ a v : Fin 8,
    seven a v = if (a.val &&& v.val) = 0 ∨ (a.val &&& v.val) = 7 then 1 else 0 := by
  decide +kernel

noncomputable def pairs (u : ℝ) := u * (u-1) / 2
noncomputable def loss (u : ℝ) := 1 - u + pairs u

/-- Separate the exact loss, including all hits beyond two. -/
theorem split (j s : ℝ) (hj : j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3) :
    loss (j+s) = loss j * loss s + (1-loss j) * pairs s + pairs j * s := by
  rcases hj with h|h|h|h <;> rw [h] <;> unfold loss pairs <;> ring

/-- The other part of a word already contributes a hit. -/
theorem positive_hits (j s : ℝ) (hj : 1 ≤ j) :
    0 ≤ j-1 ∧ loss (j+s) = loss j + (j-1)*s + pairs s := by
  exact ⟨sub_nonneg.mpr hj, by unfold loss pairs; ring⟩

/-- The binomial bound fits the improved cost even on the whole label set. -/
theorem count (m N Z : ℕ) (h : 8*m ≤ N)
    (hz : Z*8^N ≤ 8^m * 9^N) : Z^16 ≤ 2^(9*N) := by
  have a := Nat.pow_le_pow_left hz 16
  rw [mul_pow, mul_pow] at a
  have h1 : (8^m)^16 ≤ (8^2)^N := by
    rw [← pow_mul, ← pow_mul]
    apply Nat.pow_le_pow_right (by decide)
    omega
  have h2 : (9^N)^16 ≤ (8*8^16)^N := by
    rw [← pow_mul, Nat.mul_comm N, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) N
  apply Nat.le_of_mul_le_mul_right _ (show 0 < (8^N)^16 by positivity)
  refine a.trans ((Nat.mul_le_mul h1 h2).trans ?_)
  rw [← mul_pow, ← pow_mul, Nat.mul_comm N, pow_mul, pow_mul, ← mul_pow]
  norm_num

#print axioms entries
#print axioms split
#print axioms positive_hits
#print axioms count
end SwitchBlocks
