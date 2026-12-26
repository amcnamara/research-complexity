import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

/- Truncate the subset expansion when the evaluation depends only on H.
   The function and its support H may vary from tournament to tournament. -/
namespace Leading
open Finset
variable {V : Type*} [DecidableEq V]

def diff (f : Finset V → ℤ) (r : Finset V) : ℤ :=
  ∑ s ∈ r.powerset, (-1 : ℤ)^(#r - #s) * f s

lemma step (f : Finset V → ℤ) (a : V) (r : Finset V) (ha : a ∉ r) :
    diff f (insert a r) = diff (fun s => f (insert a s)) r - diff f r := by
  unfold diff
  rw [sum_powerset_insert ha, card_insert_of_not_mem ha, add_comm, sub_eq_add_neg,
      ← sum_neg_distrib]
  apply congrArg₂ (· + ·)
  · refine sum_congr rfl fun s hs => ?_
    have h : a ∉ s := not_mem_mono (mem_powerset.mp hs) ha
    rw [card_insert_of_not_mem h, Nat.add_sub_add_right]
  · refine sum_congr rfl fun s hs => ?_
    have h := card_le_card (mem_powerset.mp hs)
    rw [show #r + 1 - #s = #r - #s + 1 by omega, pow_succ]
    ring

lemma recover (f : Finset V → ℤ) (v : Finset V) :
    ∑ r ∈ v.powerset, diff f r = f v := by
  induction v using Finset.induction_on generalizing f with
  | empty => simp [diff]
  | @insert a v ha ih =>
    rw [sum_powerset_insert ha]
    have h : (∑ r ∈ v.powerset, diff f (insert a r)) =
        ∑ r ∈ v.powerset, (diff (fun s => f (insert a s)) r - diff f r) :=
      sum_congr rfl fun _ hr => step _ _ _ (not_mem_mono (mem_powerset.mp hr) ha)
    rw [h, sum_sub_distrib, ih, ih]
    ring

lemma vanishes {v h r : Finset V} (f : Finset V → ℤ)
    (locality : ∀ s ⊆ v, f s = f (s ∩ h)) (hr : r ⊆ v) (outside : ¬ r ⊆ h) :
    diff f r = 0 := by
  obtain ⟨a, ha, no⟩ := not_subset.mp outside
  have same : diff (fun s => f (insert a s)) (r.erase a) = diff f (r.erase a) := by
    apply sum_congr rfl
    intro s hs
    have sub : s ⊆ v := (mem_powerset.mp hs).trans ((erase_subset a r).trans hr)
    have eq : insert a s ∩ h = s ∩ h := by
      ext x
      by_cases e : x = a
      · subst x
        simp [no]
      · simp [e]
    dsimp only
    rw [locality _ (insert_subset (hr ha) sub), eq, ← locality _ sub]
  have cut := step f a (r.erase a) (not_mem_erase a r)
  rw [insert_erase ha, same, sub_self] at cut
  exact cut

theorem truncate {v h : Finset V} (f : Finset V → ℤ)
    (locality : ∀ s ⊆ v, f s = f (s ∩ h)) (allowed : Finset (Finset V))
    (small : ∀ r ∈ v.powerset, r ⊆ h → r ∈ allowed) :
    (∑ r ∈ v.powerset.filter (· ∈ allowed), diff f r) = f v := by
  refine (sum_subset (filter_subset _ _) ?_).trans (recover f v)
  intro r hr no
  exact vanishes f locality (mem_powerset.mp hr)
    (fun sub => no (mem_filter.mpr ⟨hr, small r hr sub⟩))

#print axioms step
#print axioms recover
#print axioms truncate
end Leading
