import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Group.Defs

namespace TableCancellation

/-- Any a selected projections of a q^a table admit a common signed
    cancellation on at most four cells. x has a strictly positive coefficient.
    The output test can be any function on one color. -/
theorem trade {I Q : Type*} [Fintype I] [Fintype Q] {i j : I} (hij : i ≠ j)
    {u v : Q} (huv : u ≠ v) (g : (I → Q) → (I → Q)) :
    ∃ x y z w, x ≠ y ∧ x ≠ z ∧
      ∀ k, (g x k = g y k ∧ g w k = g z k) ∨ (g x k = g z k ∧ g w k = g y k) := by
  classical
  by_cases h : Function.Injective g
  · have onto := Finite.surjective_of_injective h
    obtain ⟨x, hx⟩ := onto (fun _ => u)
    obtain ⟨y, hy⟩ := onto (fun k => if k = i then v else u)
    obtain ⟨z, hz⟩ := onto (fun k => if k = j then v else u)
    obtain ⟨w, hw⟩ := onto (fun k => if k = i ∨ k = j then v else u)
    refine ⟨x, y, z, w, ?_, ?_, ?_⟩
    · intro e
      have eq := congrFun (hx.symm.trans ((congrArg g e).trans hy)) i
      exact huv (by simpa using eq)
    · intro e
      have eq := congrFun (hx.symm.trans ((congrArg g e).trans hz)) j
      exact huv (by simpa using eq)
    · intro k
      rw [hx, hy, hz, hw]
      by_cases hki : k = i
      · right
        simp [hki, hij]
      · left
        simp [hki]
  · unfold Function.Injective at h
    push_neg at h
    obtain ⟨x, y, he, hn⟩ := h
    exact ⟨x, y, y, x, hn, hn, fun k => Or.inl ⟨congrFun he k, congrFun he k⟩⟩

#print axioms trade

end TableCancellation
