import Mathlib.Tactic.Linarith

/- U and V are sums of the positive and negative excess over the seeds.
   Q counts seeds of strictly positive excess.  D is the positive part
   of the net excess, in the same unnormalised units. -/
namespace Quota

theorem crossing (U V Q k : ℕ) (lo : Q ≤ U) (hi : U ≤ k * Q) :
    Q ≤ (U - V) + min U V ∧ (U - V) + min U V ≤ k * Q := by
  have recover : U - V + min U V = U := by omega
  rw [recover]
  exact ⟨lo, hi⟩

/- After remultiplication the upper loss and the actual observation
   give the same lower bound on retained mass. -/
theorem capture (pred actual retained tail err threshold : ℚ)
    (observed : actual ≤ retained + tail + err)
    (fitted : pred ≤ retained + tail + err)
    (small : tail + err ≤ threshold / 2)
    (large : threshold ≤ pred ∨ threshold ≤ actual) :
    threshold / 2 ≤ retained := by
  rcases large with h | h <;> linarith

#print axioms crossing
#print axioms capture
end Quota
