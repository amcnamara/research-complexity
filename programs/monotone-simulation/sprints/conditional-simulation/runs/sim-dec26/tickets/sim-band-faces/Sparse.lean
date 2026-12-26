import Std

namespace BandFaces

/-- A good prefix fits both the actual next mask and every test image.
    c is an upper bound on either cost. -/
theorem prefixRoom (cost : Nat → Nat) (c k H g i : Nat)
    (cap : g*c ≤ H) (hi : i < g) (hk : k ≤ c)
    (empty : cost 0 = 0)
    (step : ∀ j, j < g → cost (j+1) ≤ cost j + c) :
    cost i + k ≤ H ∧ cost (i+1) ≤ H := by
  have bound : ∀ j, j ≤ g → cost j ≤ j*c := by
    intro j
    induction j with
    | zero => simp [empty]
    | succ j ih =>
      intro hj
      have earlier := ih (by omega)
      have cur := step j hj
      rw [Nat.succ_mul]
      omega
  have here := bound i (by omega)
  have next := step i hi
  have hmul := Nat.mul_le_mul_right c hi
  rw [Nat.succ_mul] at hmul
  omega

/-- At a negative endpoint, monotonicity makes each accepted odd cut
    pay for a separate strict step. No regular spacing of ranks. -/
theorem ascent (r f : Nat → Nat) (g M : Nat)
    (ordered : ∀ i, i < g → f i ≤ f (i+1))
    (neg : f g = 0)
    (accepted : ∀ i, i < g → 2*r i + 1 ≤ 2*r (i+1) + f (i+1))
    (last : r g < M) : r 0 + g < M := by
  induction g generalizing M with
  | zero => exact last
  | succ g ih =>
    have inc := accepted g (by omega)
    have bit := ordered g (by omega)
    have h := ih (fun i hi => ordered i (by omega)) (by omega)
      (fun i hi => accepted i (by omega)) (M := r (g+1)) (by omega)
    omega

#print axioms prefixRoom
#print axioms ascent
end BandFaces
