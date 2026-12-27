import Std

namespace Shorter

def bound (q k : Nat) :=
  let s := 2*k
  let u := s*q
  let g := 2^(q+1)
  (1+u)*(s^2*g^2) + 3*u*g^s

theorem envelope (q k : Nat) (pos : 0 < k) :
    bound q k ≤ 2^((10*q+6)*k) := by
  let s := 2*k
  let u := s*q
  let g := 2^(q+1)
  have hs : 2 ≤ s := by unfold s; omega
  have hg : 0 < g := Nat.pow_pos (by decide)
  have first := Nat.mul_le_mul_left (1+u)
    (Nat.mul_le_mul_left (s^2) (Nat.pow_le_pow_right hg hs))
  have second : 3*u*g^s ≤ 3*u*(s^2*g^s) := by
    apply Nat.mul_le_mul_left
    rw [Nat.mul_comm (s^2)]
    exact Nat.le_mul_of_pos_right _ (Nat.pow_pos (by omega))
  have ex : 4*u + (s*2 + (q+1)*s) = (10*q+6)*k := by
    unfold u s
    simp only [Nat.add_mul, Nat.one_mul]
    rw [show 4*(2*k*q) = 8*(q*k) from by
      rw [show 8 = 4*2 by decide]; ac_rfl]
    rw [show 2*k*2 = 4*k from by rw [show 4 = 2*2 by decide]; ac_rfl]
    rw [Nat.mul_assoc 10, show q*(2*k) = 2*(q*k) from by ac_rfl]
    omega
  have exp : (1+4*u)*(s^2*g^s) ≤ 2^(4*u)*((2^s)^2*g^s) := by
    apply Nat.mul_le_mul
    · have h := Nat.lt_two_pow_self (n := 4*u)
      omega
    · apply Nat.mul_le_mul_right
      have h := Nat.le_of_lt (Nat.lt_two_pow_self (n := s))
      rw [Nat.pow_two, Nat.pow_two]
      exact Nat.mul_le_mul h h
  have h := Nat.add_le_add first second
  rw [← Nat.add_mul, show 1+u+3*u = 1+4*u by omega] at h
  have final : bound q k ≤ 2^(4*u)*((2^s)^2*g^s) := Nat.le_trans h exp
  unfold g at final
  rw [← Nat.pow_mul, ← Nat.pow_mul, ← Nat.pow_add, ← Nat.pow_add, ex] at final
  exact final

theorem block (n k : Nat) (pos : n ≠ 0) :
    ((k-1)^2 < n.log2+1 ∧ n.log2+1 ≤ k^2) ↔
    (2^((k-1)^2) ≤ n ∧ n < 2^(k^2)) := by
  have below := Nat.log2_lt (k := (k-1)^2) pos
  have above := Nat.log2_lt (k := k^2) pos
  omega

theorem bottom (q k : Nat) (late : 10*q+8 ≤ k) :
    bound q k < 2^((k-1)^2) := by
  have h := Nat.mul_le_mul_right k (show 10*q+6 ≤ k-2 by omega)
  have id : (k-1)^2 = (k-2)*k + 1 := by
    obtain ⟨j, eq⟩ : ∃ j, k = j + 2 := ⟨k-2, by omega⟩
    rw [eq, show j+2-1 = j+1 by omega, Nat.add_sub_cancel, Nat.pow_two,
        Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one, Nat.mul_add]
    omega
  have lt : 2^((10*q+6)*k) < 2^((k-1)^2) := by
    apply Nat.lt_of_not_ge
    intro back
    have := (Nat.pow_le_pow_iff_right (a := 2) (by decide)).mp back
    omega
  exact Nat.lt_of_le_of_lt (envelope q k (by omega)) lt

-- The test is sufficient at every count. It need only be complete on
-- descriptions for which all counts are possible.
theorem decision (A U : Nat → Prop)
    (sound : ∀ k, 0 < k → A k → U k)
    (decrease : ∀ j k, 0 < j → j ≤ k → U k → U j)
    (k : Nat) (pos : 0 < k) :
    (A k ∨ ∀ j, 0 < j → j ≤ k → U j) ↔ U k := by
  constructor
  · rintro (ok | all)
    · exact sound k pos ok
    · exact all k pos (Nat.le_refl k)
  · exact fun yes => Or.inr fun j hj le => decrease j k hj le yes

-- The bound is existential. The stopping rule has no input for this bound.
theorem fallback (A U : Nat → Prop)
    (complete : (∀ j, 0 < j → U j) → ∀ k, 0 < k → A k) :
    ∃ cap, ∀ k, 0 < k → ¬ A k → ∀ j, 0 < j → j ≤ k →
      (∀ h, 0 < h → h < j → U h) → j ≤ cap := by
  classical
  by_cases all : ∀ j, 0 < j → U j
  · exact ⟨0, fun k pos fail => (fail (complete all k pos)).elim⟩
  obtain ⟨b, missing⟩ := Classical.not_forall.mp all
  refine ⟨b, ?_⟩
  intro k _ _ j _ _ prior
  exact Nat.le_of_not_gt fun big => missing fun pos => prior b pos big

#print axioms envelope
#print axioms block
#print axioms bottom
#print axioms decision
#print axioms fallback
end Shorter
