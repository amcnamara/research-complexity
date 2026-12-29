import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring

/-!
A cut walk can toggle the same vertex many times. For each remaining set,
the sizes of its intersections with the walk can increase by at most one.
Pay for each extracted piece using the remaining cut on undeleted edges
and the number of deleted edge endpoints that remain.
-/
namespace CutWalk
open Finset
variable {V E : Type*} [DecidableEq V] [DecidableEq E]

def hit (x : V) (A : Finset V) : ℕ := if x ∈ A then 1 else 0

variable (l r : E → V) (D : Finset E)

def cut (e : E) (A : Finset V) : ℕ :=
  if hit (l e) A = hit (r e) A then 0 else 1

def live (e : E) (A : Finset V) : ℕ :=
  if e ∈ D then 0 else cut l r e A

def potential (e : E) (A : Finset V) : ℕ :=
  if e ∈ D then hit (l e) A + hit (r e) A else cut l r e A

theorem edge (e : E) (T W : Finset V) :
    cut l r e (T ∩ W) + potential l r D e (W \ (T ∩ W)) ≤
      potential l r D e W + 2 * live l r D e T := by
  by_cases d : e ∈ D <;> by_cases a : l e ∈ W <;> by_cases b : r e ∈ W <;>
    by_cases c : l e ∈ T <;> by_cases f : r e ∈ T <;>
    simp [potential, live, cut, hit, a, b, c, d, f]

theorem sizes (f : ℕ → ℕ) (zero : f 0 = 0) (step : ∀ i, f (i+1) ≤ f i + 1)
    (s n : ℕ) (h : s ≤ f n) : ∃ i, f i = s := by
  induction n with
  | zero => exact ⟨0, by omega⟩
  | succ n ih =>
    by_cases prev : s ≤ f n
    · exact ih prev
    · have := step n
      exact ⟨n+1, by omega⟩

theorem deletionBound [Fintype V] [Fintype E] (T : ℕ → Finset V) (n s w j : ℕ)
    (start : T 0 = ∅) (stop : T n = univ)
    (step : ∀ W : Finset V, ∀ i, (T (i+1) ∩ W).card ≤ (T i ∩ W).card + 1)
    (small : ∀ i, ∑ e, live l r D e (T i) ≤ w)
    (large : ∀ A : Finset V, A.card = s → 8*w ≤ ∑ e, cut l r e A)
    (enough : j*s ≤ Fintype.card V) : 3*w*j ≤ D.card := by
  have pieces (k : ℕ) (W : Finset V) (room : k*s ≤ W.card) :
      6*w*k ≤ ∑ e, potential l r D e W := by
    induction k generalizing W with
    | zero => simp
    | succ k ih =>
      rw [Nat.succ_mul] at room
      obtain ⟨i, hi⟩ := sizes (fun i => (T i ∩ W).card) (by simp [start]) (step W)
        s n (by simp [stop]; omega)
      have next := ih (W \ (T i ∩ W)) (by
        rw [card_sdiff inter_subset_right, hi]; omega)
      have bound := Finset.sum_le_sum (s := univ) (fun e _ => edge l r D e (T i) W)
      rw [sum_add_distrib, sum_add_distrib, ← Finset.mul_sum] at bound
      have b := large (T i ∩ W) hi
      have c := small i
      rw [Nat.mul_succ]
      omega
  have initial := pieces j univ (by simpa using enough)
  have value : (∑ e, potential l r D e univ) = D.card*2 := by
    simp [potential, hit, cut, ← Finset.sum_filter]
  rw [value, show 6*w*j = 2*(3*w*j) by ring] at initial
  omega

#print axioms edge
#print axioms deletionBound
end CutWalk
