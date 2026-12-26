import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- E is the set of relabellings of a fixed final no graph passing a
positive test. Each current no graph x that passes it lies in the same
number c of relabellings. All these relabellings must belong to E.
The mass m is restricted to the passing outcomes of the current no law. -/
open Finset
namespace OrbitCover

private theorem multiply {c e α β d : ℝ}
    (c0 : 0 ≤ c) (e0 : 0 ≤ e) (bp : 0 < β) (ad : d < α)
    (one : β*c ≤ d*e)
    (two : β*c ≤ (d+β-α)*e) : α*c ≤ d*e := by
  have ce : c ≤ e := by
    apply le_of_mul_le_mul_left _ bp
    exact two.trans (mul_le_mul_of_nonneg_right (by linarith) e0)
  rcases le_total α β with le | le
  · exact (mul_le_mul_of_nonneg_right le c0).trans one
  · linarith [mul_le_mul_of_nonneg_left ce (sub_nonneg.mpr le)]

/-- The two upper bounds on passing mass contained in each final graph
come respectively from the outside-edge OR and its AND with the test. -/
theorem step {X L : Type} [DecidableEq L] (S : Finset X) (E : Finset L)
    (m : X → ℝ) (hits : X → Finset L) (c : ℕ)
    (α d : ℝ) (ad : d < α)
    (pass : α - (∑ x ∈ S, m x) ≤ d)
    (lies : ∀ x ∈ S, hits x ⊆ E)
    (uniform : ∀ x ∈ S, (hits x).card = c)
    (cut : ∀ l ∈ E, (∑ x ∈ S, if l ∈ hits x then m x else 0) ≤ d)
    (both : ∀ l ∈ E, α - (∑ x ∈ S, if l ∈ hits x then 0 else m x) ≤ d) :
    α*c ≤ d*E.card := by
  classical
  let β := ∑ x ∈ S, m x
  let a (l : L) := ∑ x ∈ S, if l ∈ hits x then m x else 0
  have exactSum : ∑ l ∈ E, a l = β*c := by
    unfold a β
    rw [sum_comm,sum_mul]
    refine sum_congr rfl fun x hx => ?_
    have sub : E.filter (fun l => l ∈ hits x) = hits x := by
      ext l
      exact mem_filter.trans ⟨fun h => h.2, fun h => ⟨lies x hx h,h⟩⟩
    rw [← sum_filter,sub,sum_const,uniform x hx,nsmul_eq_mul,mul_comm]
  have one : β*c ≤ d*E.card := by
    rw [← exactSum]
    calc
      _ ≤ ∑ _ ∈ E, d := sum_le_sum cut
      _ = _ := by rw [sum_const,nsmul_eq_mul,mul_comm]
  have two : β*c ≤ (d+β-α)*E.card := by
    rw [← exactSum]
    calc
      _ ≤ ∑ _ ∈ E, (d+β-α) := by
        refine sum_le_sum fun l hl => ?_
        have split : a l + (∑ x ∈ S, if l ∈ hits x then 0 else m x) = β := by
          unfold a β
          rw [← sum_add_distrib]
          refine sum_congr rfl fun x _ => ?_
          split <;> simp
        linarith [both l hl]
      _ = _ := by rw [sum_const,nsmul_eq_mul,mul_comm]
  have bp : 0 < β := by unfold β; linarith
  exact multiply (Nat.cast_nonneg _) (Nat.cast_nonneg _) bp ad one two

/-- Product loss for a different price ratio at each step. -/
theorem chain (n : ℕ) (a c : ℕ → ℝ) (pos : ∀ i, 0 ≤ a i)
    (trans : ∀ i < n, a i * c (i+1) ≤ c i) :
    (∏ i ∈ range n, a i) * c n ≤ c 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [prod_range_succ, mul_assoc]
    exact (mul_le_mul_of_nonneg_left (trans n (by omega))
      (prod_nonneg fun i _ => pos i)).trans (ih fun i hi => trans i (by omega))

#print axioms step
#print axioms chain
end OrbitCover
