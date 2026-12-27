import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Charge a branch in the integer triangular size, then bound the number
of leaves. A triangular sequence has a legal diagonal and zeros above it. -/

namespace OrderedPairs
open Real Finset
open scoped Classical

variable {X Z : Type} (P : X → Z → Prop)

def triangle (F : X → Prop) (s : List (X × Z)) : Prop :=
  (∀ v ∈ s, F v.1 ∧ P v.1 v.2) ∧ s.Pairwise fun u v => ¬ P u.1 v.2

/-- The order is important. The child's sequence goes first. Its rows
reject the deleted questions, even if the removed rows support child
questions. -/
theorem append_bound {F G : X → Prop} {s t : List (X × Z)} {n : ℕ}
    (cap : ∀ u, triangle P F u → u.length ≤ n) (inc : ∀ x, G x → F x)
    (child : triangle P G s) (lost : triangle P F t)
    (reject : ∀ x, G x → ∀ v ∈ t, ¬ P x v.2) :
    s.length + t.length ≤ n := by
  rw [← List.length_append]
  apply cap
  constructor
  · intro v hv
    rcases List.mem_append.mp hv with hs|ht
    · exact ⟨inc _ (child.1 _ hs).1, (child.1 _ hs).2⟩
    · exact lost.1 _ ht
  · rw [List.pairwise_append]
    exact ⟨child.2, lost.2, fun u hu v hv => reject _ (child.1 _ hu).1 v hv⟩

/-- Each rectangle can pay for at most one diagonal entry, irrespective
of all positive weights or of the cardinality of the support. -/
theorem root_bound {I : Type} [Fintype I] (L : I → X → Prop) (R : I → Z → Prop)
    (w : I → ℝ) (nn : ∀ i, 0 ≤ w i)
    (complete : ∀ i x z, L i x → R i z → P x z)
    (cover : ∀ x z, P x z → 1 ≤ ∑ i, if L i x ∧ R i z then w i else 0)
    {F : X → Prop} {s : List (X × Z)} (hs : triangle P F s) :
    (s.length : ℝ) ≤ ∑ i, w i := by
  let hit (i : I) (j : Fin s.length) := L i (s.get j).1 ∧ R i (s.get j).2
  have unique (i : I) (j k : Fin s.length) (h : j < k) (p : hit i j) (q : hit i k) :
      False := List.pairwise_iff_get.mp hs.2 j k h (complete i _ _ p.1 q.2)
  have bound (i : I) : (∑ j, if hit i j then w i else 0) ≤ w i := by
    have card : #(univ.filter (hit i)) ≤ 1 := by
      apply card_le_one.mpr
      intro j hj k hk
      have p := (mem_filter.mp hj).2
      have q := (mem_filter.mp hk).2
      exact le_antisymm (le_of_not_gt (fun h => unique i k j h q p))
        (le_of_not_gt (fun h => unique i j k h p q))
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    exact mul_le_of_le_one_left (nn i) (by exact_mod_cast card)
  calc
    (s.length : ℝ) = ∑ _j : Fin s.length, (1:ℝ) := by simp
    _ ≤ ∑ j : Fin s.length, ∑ i, if hit i j then w i else 0 :=
      sum_le_sum fun j _ => cover _ _ (hs.1 _ (List.get_mem s j)).2
    _ ≤ _ := by rw [sum_comm]; exact sum_le_sum fun i _ => bound i

/-- A finite branching calculation. n bounds the triangular size at
this node and L counts its nonempty terminal cells. Empty branches
may be omitted from the sum. -/
inductive Budget (r : ℝ) : ℕ → ℕ → Prop
  | leaf (n : ℕ) : Budget r n 1
  | split {n : ℕ} {I : Type} [Fintype I] (child lost leaves : I → ℕ)
      (debit : ∀ i, child i + lost i ≤ n)
      (test : ∑ i, exp (-(r * lost i)) ≤ 1)
      (sub : ∀ i, Budget r (child i) (leaves i)) :
      Budget r n (∑ i, leaves i)

theorem leaves {r : ℝ} {n L : ℕ} (hr : 0 ≤ r) (t : Budget r n L) :
    (L : ℝ) ≤ exp (r*n) := by
  induction t with
  | leaf n =>
    rw [Nat.cast_one]
    exact one_le_exp (by positivity)
  | @split n I _ child lost counts debit test _ ih =>
    rw [Nat.cast_sum]
    calc
      (∑ i, (counts i : ℝ)) ≤ ∑ i, exp (r*n) * exp (-(r * lost i)) := by
        refine sum_le_sum fun i _ => (ih i).trans ?_
        rw [← exp_add, exp_le_exp]
        have h : (child i:ℝ) + lost i ≤ n := by exact_mod_cast debit i
        linarith only [mul_le_mul_of_nonneg_left h hr]
      _ ≤ _ := by rw [← mul_sum]; exact mul_le_of_le_one_right (exp_pos _).le test

theorem header {b k n L : ℕ} (hk : 0 < k) (cap : n ≤ k^2)
    (t : Budget (b * log 2 / k) n L) : L ≤ 2^(b*k) := by
  have a : 0 ≤ (b:ℝ) * log 2 := mul_nonneg (Nat.cast_nonneg _) (log_nonneg (by norm_num))
  have pos : (0:ℝ) < k := by exact_mod_cast hk
  have v : (n:ℝ) ≤ (k:ℝ)^2 := by exact_mod_cast cap
  have e : (b:ℝ) * log 2 / k * k^2 = ((↑(b*k : ℕ)) : ℝ) * log 2 := by
    push_cast
    rw [sq, ← mul_assoc, div_mul_cancel₀ _ pos.ne']
    ring
  have g := (leaves (div_nonneg a pos.le) t).trans
    (exp_le_exp.mpr (mul_le_mul_of_nonneg_left v (div_nonneg a pos.le)))
  rw [e, exp_nat_mul, exp_log (show (0:ℝ) < 2 by norm_num)] at g
  exact_mod_cast g

#print axioms root_bound
#print axioms append_bound
#print axioms leaves
#print axioms header

end OrderedPairs
