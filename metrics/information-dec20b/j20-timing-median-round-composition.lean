import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace RoundComposition

-- Chronological stack records at removal time, or when the session ends.
structure Node where
  weight : ℕ
  votes : ℕ
  failedAdvance : ℕ
  failedVotes : ℕ
  gray : ℕ
  severe : Bool

def tally (f : Node → ℕ) : List Node → ℕ
  | [] => 0
  | a :: l => f a + tally f l

-- A severe birth makes every advance in the suffix faulty.
-- A nonsevere birth attracts only faulty votes or gray records.
def legal : List Node → Prop
  | [] => True
  | a :: l =>
      tally Node.votes (a :: l) ≤ 2 * tally Node.weight (a :: l) ∧
      (a.severe = true →
        tally Node.weight (a :: l) = tally Node.failedAdvance (a :: l)) ∧
      (a.severe = false → a.votes ≤ a.failedVotes + a.gray) ∧ legal l

theorem group_bound (s : List Node) (h : legal s) :
    tally Node.votes s ≤ 2 * tally Node.failedAdvance s +
      tally Node.failedVotes s + tally Node.gray s := by
  induction s with
  | nil => simp [tally]
  | cons a l ih =>
    obtain ⟨cap, bad, small, tail⟩ := h
    cases hs : a.severe with
    | true =>
      rw [bad hs] at cap
      exact cap.trans ((Nat.le_add_right _ _).trans (Nat.le_add_right _ _))
    | false =>
      have hx := small hs
      have ht := ih tail
      simp only [tally]
      omega

theorem keep_prefix (allCost allVotes popCost popVotes remCost remVotes : ℕ)
    (hc : allCost = remCost + popCost) (hv : allVotes = remVotes + popVotes)
    (hp : popCost ≤ popVotes) (hlong : allVotes < allCost) :
    remVotes < remCost := by omega

theorem session (P V F E G L : ℕ)
    (budget : 64 * L ≤ P + V + F) (stack : P ≤ V + 6 * L)
    (votes : V ≤ 3 * E + G) (errors : E ≤ L) :
    2 * E < F ∨ L ≤ G := by omega

-- Cut trimming. The sum of weights on records losing any one rank
-- is bounded by gap. The total population mass is one.
open Finset in
theorem trim {ι κ : Type*} (I : Finset ι) (J : Finset κ)
    (w : ι → ℝ) (loss : ι → κ → ℝ) (p : κ → ℝ)
    (hp : ∀ j ∈ J, 0 ≤ p j) (norm : ∑ j ∈ J, p j = 1)
    (gap : ℝ) (cover : ∀ j ∈ J, ∑ i ∈ I, w i * loss i j ≤ gap) :
    ∑ i ∈ I, w i * (∑ j ∈ J, loss i j * p j) ≤ gap := by
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  calc
    _ ≤ ∑ j ∈ J, gap * p j := by
      apply sum_le_sum
      intro j hj
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (cover j hj) (hp j hj)
    _ = gap := by rw [← mul_sum, norm, mul_one]

#print axioms group_bound
#print axioms keep_prefix
#print axioms session
#print axioms trim
end RoundComposition
