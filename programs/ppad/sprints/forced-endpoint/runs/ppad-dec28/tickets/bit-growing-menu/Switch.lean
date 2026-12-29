import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- The final stage can afford M + q bits for q output indices in [M],
since they appear in nondecreasing order and may repeat. -/
namespace EndpointSwitch
open Finset
open scoped Classical
variable {q M : ℕ}

abbrev Schedule (q M : ℕ) := {f : Fin q → Fin M // Monotone f}

noncomputable def code (f : Schedule q M) (a : Fin (M + q)) : Bool :=
  decide (∃ j : Fin q, j.val + (f.val j).val = a.val)

theorem recoverStep (f g : Schedule q M) (hc : code f = code g)
    (i : Fin q) (prev : ∀ j < i, f.val j = g.val j) :
    g.val i ≤ f.val i := by
  let a : Fin (M + q) := ⟨i.val + (f.val i).val, by omega⟩
  have bit : code g a = true := by
    rw [← hc]
    exact decide_eq_true (show ∃ j : Fin q, j.val + (f.val j).val = a.val from ⟨i, rfl⟩)
  obtain ⟨j, hj⟩ := of_decide_eq_true bit
  change j.val + (g.val j).val = i.val + (f.val i).val at hj
  rcases lt_or_ge j i with hji | hij
  · rw [← prev j hji] at hj
    have hle := f.property hji.le
    omega
  · have hle := g.property hij
    omega

theorem recover : Function.Injective (code (q := q) (M := M)) := by
  intro f g hc
  apply Subtype.ext
  funext i
  induction i using WellFoundedLT.induction with
  | ind i prev =>
    exact le_antisymm (recoverStep g f hc.symm i (fun j hj => (prev j hj).symm))
      (recoverStep f g hc i prev)

theorem scheduleCount : Fintype.card (Schedule q M) ≤ 2 ^ (M + q) := by
  simpa only [Fintype.card_pi_const, Fintype.card_bool] using
    Fintype.card_le_of_injective (code (q := q) (M := M)) recover

/-- Extend the disjoint pairs by fixing each uncovered vertex.
Every covered vertex and its mate contribute at least one error. -/
theorem matchedError {X D : Type} [Fintype X]
    (mate : Equiv.Perm X) (bad : X → Bool) (label : X → Bool)
    (replies : X → D) (decode : D → Bool)
    (good : ∀ x, bad x = false →
      replies x = replies (mate x) ∧ label x ≠ label (mate x)) :
    Fintype.card X ≤ (univ.filter (fun x => bad x = true)).card +
      2 * (∑ x, if decode (replies x) = label x then 0 else 1) := by
  let err (x : X) : ℕ := if decode (replies x) = label x then 0 else 1
  have pay (x : X) :
      1 ≤ (if bad x = true then 1 else 0) + err x + err (mate x) := by
    cases h : bad x with
    | true => simp only [if_true]; omega
    | false =>
      obtain ⟨he, hn⟩ := good x h
      have ne : ¬(decode (replies x) = label x ∧
          decode (replies (mate x)) = label (mate x)) :=
        fun ⟨hx, hy⟩ => hn (hx.symm.trans ((congrArg decode he).trans hy))
      simp only [err]
      split <;> split <;> split <;> first | omega | tauto
  have bound := sum_le_sum (s := univ) (fun x _ => pay x)
  rw [sum_add_distrib, sum_add_distrib, Equiv.sum_comp mate err,
      sum_boole, add_assoc, ← two_mul] at bound
  simpa only [sum_const, card_univ, nsmul_eq_mul, mul_one, Nat.cast_id] using bound

/-- A test at a node is an arbitrary Boolean function on the restricted cube X. -/
inductive Tree (X : Type)
  | stop
  | query (test : X → Bool) (children : Bool → Tree X)

namespace Tree
variable {X : Type}

def run : Tree X → X → List Bool
  | stop, _ => []
  | query test children, x => test x :: run (children (test x)) x

/-- Ask the fixed questions along a guessed transcript, returning their actual replies.
A guess that stops too early receives one extra reply, so it cannot match. -/
def along : Tree X → List Bool → X → List Bool
  | stop, _, _ => []
  | query test _, [], x => [test x]
  | query test children, b :: bs, x => test x :: along (children b) bs x

theorem consistent (tree : Tree X) (bs : List Bool) (x : X) :
    along tree bs x = bs ↔ run tree x = bs := by
  induction tree generalizing bs with
  | stop => simp [along, run]
  | query test children ih =>
    cases bs with
    | nil => simp [along, run]
    | cons b bs =>
      by_cases he : test x = b <;> simp [along, run, he, ih]

/-- Each fixed list has a pairing inside its own leaves. Choose the pairing
by actual transcript. It stays in that transcript and remains an involution. -/
theorem glue (tree : Tree X) (edge : X → X → Prop)
    (pair : List Bool → X → X)
    (retain : ∀ bs x, along tree bs x = bs →
      pair bs (pair bs x) = x ∧ edge x (pair bs x) ∧ along tree bs (pair bs x) = bs) :
    ∃ p : Equiv.Perm X, Function.Involutive p ∧
      ∀ x, edge x (p x) ∧ run tree (p x) = run tree x := by
  let mate (x : X) := pair (run tree x) x
  have hr (x : X) := retain (run tree x) x ((consistent tree (run tree x) x).mpr rfl)
  have stays (x : X) : run tree (mate x) = run tree x :=
    (consistent tree (run tree x) (mate x)).mp (hr x).2.2
  have twice : Function.Involutive mate := by
    intro x
    change pair (run tree (mate x)) (mate x) = x
    rw [stays]
    exact (hr x).1
  exact ⟨⟨mate, mate, twice, twice⟩, twice, fun x => ⟨(hr x).2.1, stays x⟩⟩

#print axioms consistent
#print axioms glue
end Tree

#print axioms recoverStep
#print axioms recover
#print axioms scheduleCount
#print axioms matchedError
end EndpointSwitch
