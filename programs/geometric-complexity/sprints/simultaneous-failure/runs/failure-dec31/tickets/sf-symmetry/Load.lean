import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Local identities and the load on one product for the mixed rank test.
No choice of a formulation or of representatives is made here.
-/
namespace MixedLoad
open Finset

/-- Row constants, single deletions and joint deletion on two groups. -/
theorem lost (s t x y : ℝ) :
    t*(1-x)*(1-y) + s = (s+t) - t*x - t*y + t*x*y := by ring

theorem cancel_legs (s l l' r r' z z' u u' : ℝ) :
    (s+l+r+z) - (s+l+r'+z') - (s+l'+r+u) + (s+l'+r'+u') = z-z'-u+u' := by
  ring

/-- Only the other missing group contributes when the source of the
chosen bit is known. The diagonal parameter is zero. -/
theorem one_end (x y t diag : ℝ) (hd : diag = 0) :
    x * (diag * (1-(1-x)) + t * (1-(1-y))) = t*x*y := by rw [hd]; ring

/-- One known endpoint reads the full coefficient. Two read it twice. -/
theorem residual (t x y : ℝ) (a b : Bool) :
    (if a then t*x*y else 0) + (if b then t*x*y else 0) +
    (if a then (if b then -t else 0) else (if b then 0 else t))*x*y = t*x*y := by
  cases a <;> cases b <;> simp

/-- If two assignments differ at both places, there are only two
possible ordered pairs that meet each of them in some coordinate. -/
theorem corners {G : Type*} {i j k l u v : G} (hi : i ≠ k) (hj : j ≠ l)
    (h1 : u = i ∨ v = j) (h2 : u = k ∨ v = l) :
    (u = i ∧ v = l) ∨ (u = k ∧ v = j) := by
  rcases h1 with a | b <;> rcases h2 with c | d
  · exact (hi (a.symm.trans c)).elim
  · exact Or.inl ⟨a,d⟩
  · exact Or.inr ⟨c,b⟩
  · exact (hj (b.symm.trans d)).elim

/-- At a shared grouping, a deleted label is visible among the differences
if the other participant either left it unused or sent it to another group. -/
theorem visible {A G : Type*} (P Q : A → G) (empty : G) (a b : A)
    (ha : P a ≠ Q a) (hb : P b ≠ empty ∧ (Q b = empty ∨ P b ≠ Q b)) :
    P a ≠ Q a ∧ P b ≠ Q b := by
  refine ⟨ha, ?_⟩
  rcases hb.2 with h | h
  · rw [h]; exact hb.1
  · exact h

/-- Subadditivity alone now requires high load on a single test product.
The finite family represented by hcap supplies the separate comparisons. -/
theorem load {I V : Type*} [AddCommMonoid V] (s : Finset I) (v : I → V)
    (score : V → ℝ) (h0 : score 0 = 0)
    (add : ∀ x y, score (x + y) ≤ score x + score y)
    (C : ℝ) (hcap : ∀ i ∈ s, score (v i) ≤ C) :
    score (∑ i ∈ s, v i) ≤ (s.card : ℝ) * C := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [h0]
  | @insert i s hi ih =>
    rw [sum_insert hi, card_insert_of_not_mem hi, Nat.cast_add, Nat.cast_one]
    have h := ih (fun j hj => hcap j (mem_insert_of_mem hj))
    have hc := hcap i (mem_insert_self _ _)
    exact (add _ _).trans (by linarith)

/-- Once direct types inject into witnessing pairs, up to two further
types per nonempty class leave at most two excess charges per pair. -/
theorem excess {I : Type*} (s : Finset I) (types pairs : I → ℕ)
    (hp : ∀ i ∈ s, 1 ≤ pairs i)
    (ht : ∀ i ∈ s, types i ≤ pairs i + 2) :
    ∑ i ∈ s, (types i - 1) ≤ 2 * ∑ i ∈ s, pairs i := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  have := hp i hi
  have := ht i hi
  omega

#print axioms lost
#print axioms cancel_legs
#print axioms one_end
#print axioms residual
#print axioms corners
#print axioms visible
#print axioms load
#print axioms excess
end MixedLoad
