import Mathlib.Data.Nat.Basic

/-! Positive thresholds, rank recovery and the packing argument for grid.md. -/
namespace Drops

def localRank (N n w J : ℕ) (D : Bool) : ℕ :=
  if D then J else (N-n) / w

theorem localCut {N n w J i : ℕ} (hi : 1 ≤ i) (hu : i ≤ J) (hw : 0 < w)
    (D : Bool) :
    i ≤ localRank N n w J D ↔ D = true ∨ n + i*w ≤ N := by
  have : 0 < i*w := Nat.mul_pos hi hw
  cases D with
  | true => simp [localRank, hu]
  | false =>
    simp only [localRank, Bool.false_eq_true, if_false, false_or,
      Nat.le_div_iff_mul_le hw]
    omega

theorem commonTop {N n w J : ℕ} (small : (N-n)/w < J) (D : Bool) :
    localRank N n w J D = J ↔ D = true := by
  cases D <;> simp [localRank, Nat.ne_of_lt small]

/-- A true individual rank is known from the simultaneous sum and two
    weak cuts. Truncated subtraction is intentional for an excessive guess. -/
theorem recover {r s a t : ℕ} (e : r+s=t) :
    a ≤ r ∧ t-a ≤ s ↔ r=a := by
  omega

def word (base J i : ℕ) := base + J*i

theorem ordinaryStep {base J i : ℕ} (hJ : 0 < J) :
    word base J i < word base J (i+1) ∧
    word base J (i+1) - word base J i = J := by
  simp only [word, Nat.mul_succ]
  omega

/-- Closed upper ends of distinct trial intervals cannot collide. -/
theorem uniqueIndex {base J i j e : ℕ}
    (a : word base J i < e ∧ e ≤ word base J (i+1))
    (b : word base J j < e ∧ e ≤ word base J (j+1)) : i = j := by
  have aux (u v : ℕ) (h : u < v) : word base J (u+1) ≤ word base J v :=
    Nat.add_le_add_left (Nat.mul_le_mul_left J h) base
  rcases Nat.lt_trichotomy i j with h | h | h
  · have := aux i j h
    omega
  · exact h
  · have := aux j i h
    omega

#print axioms localCut
#print axioms commonTop
#print axioms recover
#print axioms ordinaryStep
#print axioms uniqueIndex
end Drops
