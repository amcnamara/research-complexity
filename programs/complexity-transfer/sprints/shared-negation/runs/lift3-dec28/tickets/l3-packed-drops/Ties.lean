import Mathlib.Data.Nat.Basic

/-! A second-factor positive must pay in one of two ways.
A non-top trial loses at least as many fields as any prescribed jump.
A top trial either remains unchanged or pays the whole control jump. -/
namespace Drops

theorem broadcast {u M B b d missing lower : ℕ}
    (hb : b < B) (hm : lower ≤ missing)
    (hcopies : u * (1+(B-1)*M) ≤ d*lower) :
    (4*u)*(1+b*M) ≤ 4*d*missing := by
  have hv := Nat.mul_le_mul_right M (show b ≤ B - 1 by omega)
  have hv' := Nat.mul_le_mul_left u (show 1+b*M ≤ 1+(B-1)*M by omega)
  rw [Nat.mul_assoc, Nat.mul_assoc]
  exact Nat.mul_le_mul_left _ (Nat.le_trans hv' (Nat.le_trans hcopies
    (Nat.mul_le_mul_left _ hm)))

/-- Price the ceiling without losing a second full block of n positions. -/
theorem sharp_cost {u M B d n lower : ℕ}
    (h : n ≤ 2*lower) (hmin : (d-1)*lower ≤ u*(1+(B-1)*M)) :
    n*d ≤ 2*u*(1+(B-1)*M) + n := by
  have hnd := Nat.mul_le_mul_right (d-1) h
  rw [Nat.mul_assoc, Nat.mul_comm lower] at hnd
  have hstep := Nat.mul_le_mul_left n (show d ≤ d-1+1 by omega)
  rw [Nat.mul_succ] at hstep
  rw [Nat.mul_assoc]
  omega

theorem highest {w jump R neg a residue : ℕ}
    (hw : 0 < w) (hj : 0 < jump) (hr : residue < w)
    (hR : R = residue + w*(a + jump)) (htie : neg = R/w)
    (ℒ : ℕ → Prop) (attained : ℒ (w*jump))
    (losses : ∀ r, ℒ r → r = 0 ∨ w*jump ≤ r) :
    ℒ (w*jump) ∧ (R-w*jump)/w = a ∧ a + jump = neg ∧ a < neg ∧
    ∀ r, ℒ r → (R-r)/w < neg → (R-r)/w ≤ a := by
  have htop : neg = a + jump := by
    rw [htie, hR, Nat.add_mul_div_left _ _ hw, Nat.div_eq_of_lt hr, Nat.zero_add]
  have hprice : R - w*jump = residue + w*a := by
    rw [Nat.mul_add] at hR
    omega
  have hnext : (R-w*jump) / w = a := by
    rw [hprice, Nat.add_mul_div_left _ _ hw, Nat.div_eq_of_lt hr, Nat.zero_add]
  refine ⟨attained, hnext, htop.symm, by omega, ?_⟩
  intro r h hwin
  rcases losses r h with he | he
  · subst r
    rw [Nat.sub_zero, ← htie] at hwin
    exact False.elim (Nat.lt_irrefl _ hwin)
  · exact hnext ▸ Nat.div_le_div_right (Nat.sub_le_sub_left he R)

#print axioms broadcast
#print axioms sharp_cost
#print axioms highest
end Drops
