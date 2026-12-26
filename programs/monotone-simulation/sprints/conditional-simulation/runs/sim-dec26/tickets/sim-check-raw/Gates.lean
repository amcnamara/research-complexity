import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- On the planted test compare actual ≤ approximate. On the noise test
   compare approximate ≤ actual. Use the exact gate operation for both
   arrays, with one-sided local inequalities evaluated on their respective
   inputs. These inputs may share an arbitrary sub-DAG. -/
namespace AnchoredDAG
open Finset
open scoped Classical

variable {n : ℕ} {Ω : Type}

def Ordered (step : Fin n → (Fin n → Prop) → Prop) :=
  ∀ i a b, (∀ j, j < i → a j → b j) → step i a → step i b

theorem propagate (step : Fin n → (Fin n → Prop) → Prop)
    (lo hi bad : Fin n → Prop) (inc : Ordered step)
    (ok : ∀ i, ¬bad i → (lo i → step i lo) ∧ (step i hi → hi i))
    (out : Fin n) (yes : lo out) (no : ¬hi out) :
    ∃ i, bad i := by
  by_contra! clean
  have allGates : ∀ i, lo i → hi i := by
    intro i
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      exact fun a => (ok i (clean i)).2 (inc i lo hi ih ((ok i (clean i)).1 a))
  exact no (allGates out yes)

noncomputable def charge (event : Prop) : ℝ := if event then 1 else 0

-- Weighted bound over the entire input space with one sum over gates.
theorem weighted [Fintype Ω] (mass : Ω → ℝ) (mn : ∀ x, 0 ≤ mass x)
    (step : Ω → Fin n → (Fin n → Prop) → Prop)
    (lo hi bad : Ω → Fin n → Prop) (inc : ∀ x, Ordered (step x))
    (ok : ∀ x i, ¬bad x i →
      (lo x i → step x i (lo x)) ∧ (step x i (hi x) → hi x i))
    (out : Fin n) :
    (∑ x, mass x * charge (lo x out)) ≤
      (∑ x, mass x * charge (hi x out)) +
      ∑ i, ∑ x, mass x * charge (bad x i) := by
  rw [sum_comm (s := univ) (t := univ)
    (f := fun (i : Fin n) (x : Ω) => mass x * charge (bad x i)),
    ← sum_add_distrib]
  apply sum_le_sum
  intro x _
  rw [← mul_sum, ← mul_add]
  apply mul_le_mul_of_nonneg_left _ (mn x)
  have pos (i : Fin n) (_ : i ∈ (univ : Finset (Fin n))) :
      0 ≤ charge (bad x i) := by unfold charge; split <;> norm_num
  have nn := sum_nonneg pos
  by_cases a : lo x out
  · by_cases b : hi x out
    · simp only [charge, if_pos a, if_pos b, le_add_iff_nonneg_right]
      exact nn
    · obtain ⟨i, mem⟩ := propagate (step x) (lo x) (hi x) (bad x)
        (inc x) (ok x) out a b
      have one := single_le_sum pos (mem_univ i)
      simpa [charge, a, b, mem] using one
  · have h : 0 ≤ charge (hi x out) := by unfold charge; split <;> norm_num
    simpa [charge,a] using add_nonneg h nn

#print axioms propagate
#print axioms weighted
end AnchoredDAG
