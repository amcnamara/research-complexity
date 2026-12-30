import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Identified

/-- Index zero is the output. Larger indices are earlier maximum consumers.
    A producer with i later maxima has potential consumers i, ..., 0. -/
def noSkip (a : ℕ → ℕ) (i : ℕ) : Prop :=
  ∀ k, k ≤ i → (∀ j, k < j → j ≤ i → a j < 2) → 1 ≤ a k

/-- Suffix paths, summed by their first use of the producer. -/
def routes (a w : ℕ → ℕ) : ℕ → ℕ
  | 0 => a 0 * w 0
  | i+1 => a (i+1) * w (i+1) + routes a w i

theorem rowBound (a w : ℕ → ℕ) (i : ℕ) (hs : noSkip a i)
    (hw : w 0 = 1) (hl : ∀ j, j < i → 2^j ≤ w (j+1)) :
    2^i ≤ routes a w i := by
  induction i with
  | zero =>
    simp only [routes, hw, Nat.mul_one, pow_zero]
    exact hs 0 le_rfl (by intros; omega)
  | succ i ih =>
    have hpos := hs (i+1) le_rfl (by intros; omega)
    have lower := hl i (Nat.lt_succ_self i)
    rw [routes, pow_succ]
    by_cases two : 2 ≤ a (i+1)
    · have h := Nat.mul_le_mul two lower
      omega
    · have tail : noSkip a i := by
        intro k hk au
        apply hs k (by omega)
        intro j hj hji
        by_cases hj' : j ≤ i
        · exact au j hj hj'
        · have : j = i+1 := by omega
          rw [this]
          exact Nat.lt_of_not_ge two
      have h := ih tail (fun j hj => hl j (by omega))
      have h1 : a (i+1) = 1 := by omega
      rw [h1, Nat.one_mul]
      omega

/-- w (i+1) is the number of uses after unfolding the producer with
    i later maxima. w 0 is the unique output sink. -/
theorem pathBound (p : ℕ) (a : ℕ → ℕ → ℕ) (w : ℕ → ℕ) (base : w 0 = 1)
    (skip : ∀ i, i < p → noSkip (a i) i)
    (decomp : ∀ i, i < p → w (i+1) = routes (a i) w i) :
    ∀ i, i < p → 2^i ≤ w (i+1) := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hp
    rw [decomp i hp]
    exact rowBound (a i) w i (skip i hp) base (fun j hj => ih j hj (by omega))

def copies (w : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => w (n+1) + copies w n

theorem totalBound (w : ℕ → ℕ) (p : ℕ) (h : ∀ i, i < p → 2^i ≤ w (i+1)) :
    2^p ≤ copies w p + 1 := by
  induction p with
  | zero => simp [copies]
  | succ n ih =>
    have h1 := h n (Nat.lt_succ_self n)
    have h2 := ih (fun j hj => h j (by omega))
    rw [copies, pow_succ]
    omega

/-- If two observed values have unit error on a six-unit chord of
    true slope j, its observed slope is within one third of j. -/
theorem chord (j x y u v a : ℝ) (linear : y-x = 6*j) (observed : v-u = 6*a)
    (hx : |u-x| ≤ 1) (hy : |v-y| ≤ 1) : |a-j| ≤ 1/3 := by
  rw [abs_le] at hx hy ⊢
  constructor <;> linarith

#print axioms rowBound
#print axioms pathBound
#print axioms totalBound
#print axioms chord

end Identified
