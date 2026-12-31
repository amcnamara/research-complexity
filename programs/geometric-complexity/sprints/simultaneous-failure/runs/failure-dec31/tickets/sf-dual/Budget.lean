import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Linarith

/-! Numerical part of the obstruction to adding rank losses.
The flag and face interpretations are given in the note. -/

namespace TranslationBudget
open Finset

/-- The binomial sum including the empty subset. -/
def ball (n d : ℕ) : ℕ := ∑ i ∈ range (d+1), n.choose i

lemma truncated (n d : ℕ) : 2 ^ min n d ≤ ball n d := by
  rw [← Nat.sum_range_choose]
  refine le_trans ?_ (sum_le_sum_of_subset (f := fun i => n.choose i)
    (range_mono (Nat.succ_le_succ (min_le_right n d))))
  exact sum_le_sum fun i _ => Nat.choose_le_choose _ (min_le_left n d)

/-- Convolution of the two independent counts before the last extra row. -/
lemma convolution (a l d : ℕ) :
    (∑ t ∈ range (d+1), a.choose t * ball l (d-t)) = ball (a+l) d := by
  induction d with
  | zero => simp [ball]
  | succ d ih =>
    rw [sum_range_succ]
    have hsplit : ∀ t ∈ range (d+1),
        a.choose t * ball l (d+1-t) =
        a.choose t * ball l (d-t) + a.choose t * l.choose (d+1-t) := by
      intro t ht
      have ht' : t ≤ d := Nat.le_of_lt_succ (mem_range.mp ht)
      rw [show d+1-t = d-t+1 by omega]
      unfold ball
      rw [sum_range_succ (fun i => l.choose i) (d-t+1), mul_add]
    rw [sum_congr rfl hsplit, sum_add_distrib, ih, add_assoc]
    have hv : (a+l).choose (d+1) =
        ∑ t ∈ range (d+1+1), a.choose t * l.choose (d+1-t) := by
      rw [Nat.add_choose_eq]
      exact Finset.Nat.sum_antidiagonal_eq_sum_range_succ
        (fun i j => a.choose i * l.choose j) (d+1)
    unfold ball
    rw [sum_range_succ (fun i => (a+l).choose i) (d+1), hv,
        sum_range_succ (fun t => a.choose t * l.choose (d+1-t)) (d+1)]
    simp

/-- Even the opportunistic union over all children and all threshold values
fits the local number of available nonempty labels. -/
theorem numerical (a l d m : ℕ) (hm : a+l+1 ≤ m)
    (counts : ℕ → ℕ)
    (h : ∀ t ≤ d, counts t ≤ a.choose t * 2 ^ min l (d-t)) :
    (∑ t ∈ range (d+1), counts t) ≤ ∑ i ∈ range (d+1), m.choose (i+1) := by
  calc
    _ ≤ ∑ t ∈ range (d+1), a.choose t * ball l (d-t) := by
      apply sum_le_sum
      intro t ht
      exact (h t (Nat.le_of_lt_succ (mem_range.mp ht))).trans
        (Nat.mul_le_mul_left _ (truncated l (d-t)))
    _ = ball (a+l) d := convolution a l d
    _ ≤ _ := by
      unfold ball
      apply sum_le_sum
      intro i _
      refine le_trans ?_ (Nat.choose_le_choose (i+1) hm)
      rw [Nat.choose_succ_succ']
      exact Nat.le_add_right _ _

/-- Scalar flag estimate at all proper ranks simultaneously. -/
theorem allRanks (f l d p : ℕ) (flag : 4^d * f < 2 * 2^l)
    (proper : p ≤ ∑ i ∈ range d, 4^i * f) : 3*p < 2 * 2^l := by
  have geo : 3 * (∑ i ∈ range d, 4^i * f) + f = 4^d * f := by
    clear flag proper
    induction d with
    | zero => simp
    | succ d ih =>
      rw [sum_range_succ, pow_succ]
      nlinarith
  omega

#print axioms truncated
#print axioms convolution
#print axioms numerical
#print axioms allRanks
end TranslationBudget
