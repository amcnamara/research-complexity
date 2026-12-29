import Mathlib.Data.Finset.Card

/- A mask is the set of positive answers to a parallel batch.
The oracle construction and the freshness of each change are external
to these lemmas. No bound on the number of distinct witnesses is used. -/
namespace Alignment11
open Finset

theorem strictStep {α : Type} {a b : Finset α} (kept : a ⊆ b)
    (dec : Finset α → Bool) (changed : dec a ≠ dec b) :
    a.card < b.card := by
  exact card_lt_card ⟨kept, fun h => changed (congrArg dec (Subset.antisymm kept h))⟩

theorem growth (c : ℕ → ℕ) (n : ℕ) (inc : ∀ i < n, c i < c (i+1))
    (i j : ℕ) (lo : i ≤ j) (hi : j ≤ n) : c i + j ≤ c j + i := by
  induction j with
  | zero =>
    have h : i = 0 := by omega
    subst i
    simp
  | succ j ih =>
    by_cases e : i = j + 1
    · subst i
      exact le_rfl
    have h := ih (by omega) (by omega)
    have step := inc j hi
    omega

/-- n+1 questions, n further changes after the first marked table. -/
theorem adjacent (a b : ℕ → ℕ) (n : ℕ)
    (incA : ∀ i < n, a i < a (i+1)) (incB : ∀ i < n, b i < b (i+1))
    (wrongFull : a n ≠ n+1) (capA : a n ≤ n+1)
    (wrongEmpty : b 0 ≠ 0) (capB : b n ≤ n+1)
    (i : ℕ) (hi : i ≤ n) : a i = i ∧ b i = i+1 := by
  have a0 := growth a n incA 0 i (Nat.zero_le i) hi
  have a1 := growth a n incA i n hi le_rfl
  have b0 := growth b n incB 0 i (Nat.zero_le i) hi
  have b1 := growth b n incB i n hi le_rfl
  omega

/-- Monotone no-loss masks on all n+1 changes of a single path
have to start empty and end full. -/
theorem extreme (c : ℕ → ℕ) (k : ℕ) (inc : ∀ i < k, c i < c (i+1))
    (last : c k ≤ k) : c 0 = 0 ∧ c k = k := by
  have h := growth c k inc 0 k (Nat.zero_le k) le_rfl
  omega

theorem constantStatistic {α : Type} (h : ℕ → α) (n : ℕ)
    (agree : ∀ i ≤ n, h i = h (i+1)) :
    ∀ j ≤ n+1, h j = h 0 := by
  intro j hj
  induction j with
  | zero => rfl
  | succ j ih => exact (agree j (by omega)).symm.trans (ih (by omega))

/-- Given an override, select a batch of weight i or i+1,
according to whether the preliminary bit agrees. -/
theorem decode (reply mark odd : Bool) :
    (reply ^^ (if reply = mark then odd else !odd)) = (mark ^^ odd) := by
  cases reply <;> cases mark <;> cases odd <;> decide

/-- Extra independent question: an arbitrary graph may also have bit one
on a mark in bank zero. -/
theorem independentQuestions (one bank0 bank1 : Bool)
    (disjoint : ¬(bank0 = true ∧ bank1 = true)) :
    ((one || bank1) && !bank0) =
      (if bank0 then false else if bank1 then true else one) := by
  cases one <;> cases bank0 <;> cases bank1 <;> simp_all

#print axioms strictStep
#print axioms growth
#print axioms adjacent
#print axioms extreme
#print axioms constantStatistic
#print axioms decode
#print axioms independentQuestions
end Alignment11
