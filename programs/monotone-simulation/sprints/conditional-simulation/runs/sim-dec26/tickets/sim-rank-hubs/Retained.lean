import Std

/-! Retained ranks count only true flags, whereas the resource invariant
and the weight advance on every step. -/
namespace HubRetained

def index (keep : Nat → Bool) : Nat → Nat
  | 0 => 0
  | i+1 => index keep i + if keep i then 1 else 0

variable {X : Type}

theorem obstruction (K W L : Nat) (keep : Nat → Bool)
    (rank weight : X → Nat) (ok : Nat → X → Prop)
    (bound : ∀ x, rank x < index keep K)
    (start : ∃ x, ok 0 x ∧ weight x = W)
    (fill : ∀ i < K, ∀ x, ok i x → weight x = W + L*i →
      ∃ z, ok (i+1) z ∧ weight z = weight x + L ∧ rank x ≤ rank z)
    (hit : ∀ i < K, keep i → ∀ x, ok i x → weight x = W + L*i →
      rank x = index keep i →
      ∃ z, ok (i+1) z ∧ weight z = weight x + L ∧ rank x < rank z) :
    False := by
  have inv : ∀ i ≤ K, ∃ x, ok i x ∧ weight x = W + L*i ∧ index keep i ≤ rank x := by
    intro i
    induction i with
    | zero =>
      intro _
      obtain ⟨x, hx, hw⟩ := start
      exact ⟨x, hx, by simpa using hw, Nat.zero_le _⟩
    | succ i ih =>
      intro le
      obtain ⟨x, hx, hw, hr⟩ := ih (by omega)
      rw [index]
      split
      · rename_i yes
        rcases Nat.eq_or_lt_of_le hr with eq | lt
        · obtain ⟨z, hz, wz, rz⟩ := hit i le yes x hx hw eq.symm
          exact ⟨z, hz, by rw [wz, hw, Nat.mul_succ, Nat.add_assoc], by omega⟩
        · obtain ⟨z, hz, wz, rz⟩ := fill i le x hx hw
          exact ⟨z, hz, by rw [wz, hw, Nat.mul_succ, Nat.add_assoc], by omega⟩
      · obtain ⟨z, hz, wz, rz⟩ := fill i le x hx hw
        exact ⟨z, hz, by rw [wz, hw, Nat.mul_succ, Nat.add_assoc], by omega⟩
  obtain ⟨x, _, _, high⟩ := inv K (Nat.le_refl _)
  exact Nat.not_lt_of_ge high (bound x)

#print axioms obstruction
end HubRetained
