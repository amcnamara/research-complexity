import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card

namespace RepairFailures

/-- A position is a win only if a negative before the pins beats
    the repaired word after them. Even a sublist has at most K-1 wins. -/
theorem perRepair (x y : ℕ → ℕ) (ordered : Antitone x) (repair : ∀ i, y i ≤ x i)
    (K : ℕ) (size : x 0 < K) (S : Finset ℕ) :
    (S.filter (fun i => x (i+1) < y i)).card ≤ K-1 := by
  let W := S.filter (fun i => x (i+1) < y i)
  have descend (i j : ℕ) (hj : j ∈ W) (lt : i < j) : x (j+1) < x (i+1) :=
    lt_of_lt_of_le (Finset.mem_filter.mp hj).2 ((repair j).trans (ordered lt))
  suffices W.card ≤ (Finset.range (K-1)).card by simpa [W] using this
  apply Finset.card_le_card_of_injOn (fun i => x (i+1))
  · intro i hi
    have a := (Finset.mem_filter.mp hi).2
    have b := repair i
    have c := ordered (Nat.zero_le i)
    exact Finset.mem_range.mpr (by omega)
  · intro i hi j hj eq
    rcases lt_trichotomy i j with lt | same | gt
    · exact ((descend i j hj lt).ne eq.symm).elim
    · exact same
    · exact ((descend j i hi gt).ne eq).elim

/-- Conditional on a common surviving column, take L repairs.
    If each easy position has at least a winning repairs then
    a * (number of easy positions) ≤ L * (K - 1). -/
theorem easyPositions {L K a : ℕ} (x y : Fin L → ℕ → ℕ)
    (ordered : ∀ j, Antitone (x j)) (repair : ∀ j i, y j i ≤ x j i)
    (size : ∀ j, x j 0 < K) (S : Finset ℕ)
    (wins : ∀ i ∈ S, a ≤ ∑ j : Fin L, if x j (i+1) < y j i then 1 else 0) :
    S.card * a ≤ L * (K-1) := by
  calc
    _ = ∑ _i ∈ S, a := by simp
    _ ≤ ∑ i ∈ S, ∑ j : Fin L, if x j (i+1) < y j i then 1 else 0 :=
      Finset.sum_le_sum wins
    _ = ∑ j : Fin L, ∑ i ∈ S, if x j (i+1) < y j i then 1 else 0 := Finset.sum_comm
    _ ≤ ∑ _j : Fin L, (K-1) := by
      apply Finset.sum_le_sum
      intro j _
      simpa [← Finset.sum_filter] using
        (perRepair (x j) (y j) (ordered j) (repair j) K (size j) S)
    _ = L * (K-1) := by simp

/-- One conjunction missing a specified port on each of q distinct pieces
    blocks q repairs only if all q choices match. -/
theorem tag (L q : ℕ) (two : 2 ≤ L) (pos : 0 < q) : q * L ≤ L^q := by
  induction q with
  | zero => omega
  | succ n ih =>
    by_cases h : n = 0
    · simp [h]
    have b := ih (by omega)
    rw [pow_succ]
    apply le_trans _ (Nat.mul_le_mul_right L b)
    apply Nat.mul_le_mul_right
    have := Nat.mul_le_mul_left n two
    omega

#print axioms perRepair
#print axioms easyPositions
#print axioms tag

end RepairFailures
