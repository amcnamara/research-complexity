import Mathlib.Order.Monotone.Basic
import Mathlib.Order.WellFounded
import Mathlib.Data.Fin.Basic

/-! One common restriction and a feedback collision in the cut circuit. -/
namespace RowFeedback

/-- A step can pin any batch costing at most r. Its transcript is ordered as
a natural number. The terminal state works for every available next step. -/
theorem stabilize {X : Type} (step : X → X → Prop) (score cost : X → ℕ) (r : ℕ)
    (ant : ∀ x y, step x y → score y ≤ score x)
    (price : ∀ x y, step x y → cost y ≤ cost x + r) (x : X) :
    ∃ z, cost z + score z * r ≤ cost x + score x * r ∧
      ∀ y, step z y → score y = score z := by
  suffices aux : ∀ n : ℕ, ∀ a, score a ≤ n →
      ∃ z, cost z + score z * r ≤ cost a + score a * r ∧
        ∀ y, step z y → score y = score z from aux (score x) x le_rfl
  intro n
  induction n with
  | zero =>
    intro a h
    exact ⟨a, le_rfl, fun y hy => le_antisymm (ant a y hy)
      (le_trans h (Nat.zero_le _))⟩
  | succ n ih =>
    intro a h
    by_cases stable : ∀ y, step a y → score y = score a
    · exact ⟨a, le_rfl, stable⟩
    have ex : ∃ y, step a y ∧ score y < score a := by
      by_contra bad
      exact stable (fun y hy => le_antisymm (ant a y hy)
        (le_of_not_gt (fun lt => bad ⟨y, hy, lt⟩)))
    obtain ⟨y, hy, lt⟩ := ex
    obtain ⟨z, hz, hstop⟩ := ih y (by omega)
    refine ⟨z, le_trans hz ?_, hstop⟩
    have ht := Nat.mul_le_mul_right r (show score y + 1 ≤ score a from lt)
    rw [Nat.add_mul, Nat.one_mul] at ht
    have hp := price a y hy
    omega

variable {X W F : Type} [Preorder X] [Preorder F] {n : ℕ}
abbrev Back (n : ℕ) := Fin n → Prop

/-- Cut NOT outputs are fixed. The left and right checks include the
respective guessed-one producers. The right check includes the output.
Causality is required only for the composed map on return wires. -/
theorem separates
    (send : X → Back n → F) (reply : W → F → Back n) (actual : X → W → Back n)
    (left : X → Back n → Prop) (right : W → F → Prop)
    (agree : ∀ x w, actual x w = reply w (send x (actual x w)))
    (causal : ∀ x w (u v : Back n) i, (∀ j, j < i → u j → v j) →
      reply w (send x u) i → reply w (send x v) i)
    (monoSend : ∀ x, Monotone (send x)) (monoReply : ∀ w, Monotone (reply w))
    (monoLeft : ∀ x y u v, x ≤ y → u ≤ v → left x u → left y v)
    (monoRight : ∀ w, Monotone (right w))
    (p q y : X) (a b : W)
    (same : actual q b = actual p a)
    (goodLeft : left q (actual q b))
    (goodRight : right a (send p (actual p a)))
    (reject : ¬ (left y (actual y a) ∧ right a (send y (actual y a))))
    (inc : q ≤ y) :
    ¬ send p (actual p a) ≤ send y (actual p a) := by
  intro ordered
  have seed : actual p a ≤ reply a (send y (actual p a)) :=
    (agree p a).le.trans (monoReply a ordered)
  have more : actual p a ≤ actual y a := by
    intro i
    change actual p a i → actual y a i
    have wf : WellFounded ((· < ·) : Fin n → Fin n → Prop) :=
      InvImage.wf Fin.val Nat.lt_wfRel.wf
    induction i using wf.induction with
    | h i ih =>
      intro hi
      have ans := causal y a (actual p a) (actual y a) i ih (seed i hi)
      exact (congrFun (agree y a) i).mpr ans
  exact reject ⟨monoLeft q y _ _ inc (same.le.trans more) goodLeft,
    monoRight a (ordered.trans (monoSend y more)) goodRight⟩

#print axioms stabilize
#print axioms separates
end RowFeedback
