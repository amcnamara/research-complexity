import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace OrderingLocal

/-- Use f starting at the first active size. The middle entries can have
arbitrary signs. Both (7) and (26) use this shift identity. -/
theorem shift (f : ℕ → ℝ) (G a : ℕ)
    (start : ∀ j < a, f j = 1) (finish : ∀ j < a, f (G+j) = 0) :
    ∑ i ∈ range G, (f i - f (a+i)) = (a : ℝ) := by
  have left : ∑ j ∈ range a, f j = (a : ℝ) := by
    calc
      _ = ∑ _j ∈ range a, (1 : ℝ) :=
        sum_congr rfl fun j hj => start j (mem_range.mp hj)
      _ = _ := by simp
  have right : ∑ j ∈ range a, f (G+j) = 0 :=
    sum_eq_zero fun j hj => finish j (mem_range.mp hj)
  have eq := sum_range_add f G a
  rw [Nat.add_comm G a, sum_range_add f a G, left, right] at eq
  rw [sum_sub_distrib]
  linarith

/-- Once (23) holds, no size bound on the inserted free entry is needed.
Here later is the old contribution with u ahead of v and all new
contributions include the sum over possible winners. -/
theorem pairTest (a g raw later newRaw newOrdered f next : ℝ)
    (old : a*g*raw = f)
    (group : a*(g+a)*later = next)
    (balance : (a+g)*newOrdered = a*newRaw) :
    a*((a+g)*(raw-later-newOrdered)-a*(raw-newRaw)) = f-next := by
  rw [← old, ← group, mul_sub (a+g), balance]
  ring

/-- Averaging the observable count in (27) at a fixed internal assignment.
The weight law and mean count are explicit hypotheses. -/
theorem centered {V : Type*} (s : Finset V) (weight tail : V → ℝ)
    (internal average : ℝ) (mass : ∑ i ∈ s, weight i = 1)
    (mean : ∑ i ∈ s, weight i * tail i = average) :
    ∑ i ∈ s, weight i * (internal + tail i - average) = internal := by
  simp_rw [mul_sub, mul_add]
  rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, mass, mean]
  ring

/-- With capacity zero on the empty set, the inequalities in (29) may
also be imposed there. -/
def passes {V : Type*} (size : V → ℕ) (cap : ℕ → ℕ) (S : Finset V) : Prop :=
  ∀ J ⊆ S, ∑ j ∈ J, size j ≤ cap J.card

/-- An eligible group cannot break the subset rule. The step bound
is the minimum capacity increment through the original level. -/
theorem stable {V : Type*} [DecidableEq V] (size : V → ℕ) (cap : ℕ → ℕ)
    (S : Finset V) (x : V)
    (step : ∀ j ≤ S.card, cap j + size x ≤ cap (j+1)) :
    passes size cap (insert x S) ↔ passes size cap S := by
  constructor
  · intro h J hJ
    exact h J (hJ.trans (subset_insert x S))
  · intro h J hJ
    by_cases hx : x ∈ J
    · have rest : J.erase x ⊆ S := by
        intro j hj
        obtain ⟨hne, hin⟩ := mem_erase.mp hj
        exact (mem_insert.mp (hJ hin)).resolve_left hne
      calc
        _ = ∑ j ∈ J.erase x, size j + size x := (sum_erase_add J size hx).symm
        _ ≤ cap (J.erase x).card + size x := Nat.add_le_add_right (h _ rest) _
        _ ≤ cap ((J.erase x).card+1) := step _ (card_le_card rest)
        _ = _ := by rw [card_erase_add_one hx]
    · apply h
      intro j hj
      rcases mem_insert.mp (hJ hj) with eq | mem
      · exact (hx (eq ▸ hj)).elim
      · exact mem

/-- The worst per-label factor after source correction in (21). -/
theorem forcedRate (a : ℕ) : 4*(2*a+1) ≤ 3*2^(a+1) := by
  induction a with
  | zero => decide
  | succ a ih =>
    by_cases h : a = 0
    · subst a
      decide
    · rw [pow_succ 2 (a+1)]
      omega

#print axioms shift
#print axioms pairTest
#print axioms centered
#print axioms stable
#print axioms forcedRate
end OrderingLocal
