import Mathlib.Tactic

namespace LiftThree.Guard.Weak

/-- The only two legal words at an endpoint carry zero or its selected vector.
    The desired first bit chooses the word, even at demand zero. -/
theorem oneHot (need bit out : Bool) :
    ((need = false ∧ out = false) ∨ (need = true ∧ out = bit)) ↔
      out = (need && bit) := by
  cases need <;> cases bit <;> cases out <;> decide

/-- Local multiplication at a receiving socket. -/
theorem product (send receive : Bool) :
    ∃! out, (send = false ∧ out = false) ∨ (send = true ∧ out = receive) := by
  simp_rw [oneHot]
  exact ⟨send && receive, rfl, fun _ hx => hx⟩

/-- Retry at a median: l,r are the probabilities of strict sides of the
    left value and s,t are those for the right value. -/
theorem retry (l r s t : ℝ) (hl : l ≤ 1/2) (hr : r ≤ 1/2)
    (hs : 0 ≤ s) (ht : 0 ≤ t) (h : s+t ≤ 1) :
    l*s + r*t ≤ 1/2 := by
  linarith [mul_le_mul_of_nonneg_right hl hs, mul_le_mul_of_nonneg_right hr ht]

/-- A completed comparison earns half the remaining potential. -/
theorem decay (p z : ℝ) (hp : p ≤ 1/2) (hz : 0 ≤ z) :
    p*z + (1-p)*(z/2) ≤ (3/4)*z := by
  nlinarith

/-- Cheap hits are paid for by the parity test. Sweep failures pay for
    unrestricted hits, with no symmetry hypothesis on either pair. -/
theorem joint (all cheap sweep parity e h : ℝ)
    (hs : 0 ≤ sweep) (hp : 0 ≤ parity)
    (step : all - sweep ≤ h) (cross : cheap - parity ≤ e) :
    all - 2*((sweep + parity)/2) ≤ min h (all - cheap + e) := by
  exact le_min (by linarith) (by linarith)

/-- With zero hits on the whole negative promise, summing over a list of
    separate cut choices controls the probability of any cheap hit. -/
theorem cover {ι : Type} (s : Finset ι) (mass : ι → ℝ) (e : ℝ)
    (h : ∀ i ∈ s, mass i ≤ e) :
    ∑ i ∈ s, mass i ≤ s.card * e := by
  have hx := Finset.sum_le_sum (s := s) (f := mass) (g := fun _ => e) h
  simpa using hx

/-- One actual veto for two overflows. -/
theorem bin (left right exactLo binLo data small pins : Bool) :
    let B := left || right
    let A := B || (exactLo && binLo && data && small && pins)
    (A && !B) = (!left && !right && exactLo && binLo && data && small && pins) := by
  cases left <;> cases right <;> simp

#print axioms oneHot
#print axioms product
#print axioms retry
#print axioms decay
#print axioms joint
#print axioms cover
#print axioms bin

end LiftThree.Guard.Weak
