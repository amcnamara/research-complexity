import Std

/-! Packing successive tests along the chosen increasing true chain. -/
namespace Alternation.Chain

theorem chain (r : Nat → Nat) (blocks width : Nat)
    (inc : ∀ i, i < blocks → r (i * width) < r ((i+1)*width)) :
    blocks + r 0 ≤ r (blocks * width) := by
  induction blocks with
  | zero => simp
  | succ b ih =>
    have h := ih (fun i hi => inc i (by omega))
    have h' := inc b (by omega)
    omega

/-- To bound the span it suffices to cover a long equal-rank pair
at either endpoint by a large test. ok records this coverage. -/
theorem progress (r : Nat → Nat) (blocks width : Nat) (ok : Nat → Prop)
    (miss : ∀ j, j ≤ blocks → ¬ok (j*width))
    (weak : ∀ i, i < blocks → r (i*width) ≤ r ((i+1)*width))
    (cover : ∀ i, i < blocks → r (i*width) = r ((i+1)*width) →
      ok (i*width) ∨ ok ((i+1)*width)) :
    blocks + r 0 ≤ r (blocks * width) := by
  apply chain
  intro i hit
  apply Nat.lt_of_le_of_ne (weak i hit)
  intro tie
  rcases cover i hit tie with a|a
  · exact miss i (by omega) a
  · exact miss (i+1) (by omega) a

#print axioms chain
#print axioms progress
end Alternation.Chain
