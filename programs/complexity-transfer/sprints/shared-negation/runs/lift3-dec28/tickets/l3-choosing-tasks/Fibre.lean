import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Ring

namespace Fibre

/-- Conditioning on the other rows fixes the entire response map. -/
theorem contains {A I : Type} (f : A → I → ℕ) (x : A) (c : ℕ)
    (constant : ∀ i, f x i = c) : x ∈ {y : A | ∀ i, f y i = c} := constant

/-- Only the reference history is to be reached. No off-history optimality
    of the distinguished donor is needed. -/
theorem choose {A : Type} (p : A → ℕ) (x top : A) (G : A → Prop)
    (mem : G x) (c : ℕ) (down : ∀ y, G y → p y ≤ p top)
    (common : ∀ y, G y → p top - p y = c)
    (strict : ∃ y, G y ∧ p y < p top) :
    p x < p top ∧ ∀ y, (y = top ∨ G y) → p x ≤ p y := by
  obtain ⟨z, hz, drop⟩ := strict
  have dx := down x mem
  have hx := common x mem
  have he := common z hz
  constructor
  · omega
  · intro y hy
    rcases hy with rfl | hy
    · exact dx
    · have dy := down y hy
      have cy := common y hy
      omega

/-- Common constant marginal on a history gives a history-free total loss. -/
theorem update (top before after loss c : ℕ)
    (descending : after ≤ before) (history : top = before + loss)
    (now : before-after = c) : top = after + (loss+c) := by omega

theorem uniform_cut (good loss d : ℕ)
    (first : 2*good ≥ d) (discarded : 4*loss ≤ d) :
    4*(good-loss) ≥ d := by omega

/-- The coefficient comparison in the fourth-moment induction. -/
theorem fourth (u v : ℕ) :
    u^2+6*u*v+v^2 ≤ (u+3*v)^2 := by
  have h : u^2+6*u*v+v^2+8*v^2 = (u+3*v)^2 := by ring
  omega

#print axioms contains
#print axioms choose
#print axioms update
#print axioms uniform_cut
#print axioms fourth
end Fibre
