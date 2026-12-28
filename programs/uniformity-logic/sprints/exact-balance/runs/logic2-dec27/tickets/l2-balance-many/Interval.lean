import Mathlib.Data.Nat.ModEq

/-! A conditional certificate using only three small divisors of the actual
stretch. It also rules out the two endpoints of the count interval. -/
namespace BalanceMany

abbrev absent (m a r : ℕ) := ∀ w : Fin m, (w.val*(w.val+a)+49)%m ≠ r%m

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1500000 in
theorem table : ∀ r : Fin 14, ∀ a : Fin 3,
    absent 5 a.val r.val ∨ absent 7 a.val r.val ∨ absent 31 a.val r.val := by
  decide

variable {L g f c B x s a w r m : ℕ}

private theorem present (h : w*(w+a)+49 ≡ r [MOD L]) (hd : m ∣ L)
    (hm : 0 < m) : ¬ absent m a r := by
  intro reject
  have e := Nat.mod_modEq w m
  exact reject ⟨w%m, Nat.mod_lt w hm⟩
    (((e.mul (e.add_right a)).add_right 49).trans (h.of_dvd hd))

/-- h = x, t = c - 50. No upper hit with any shape or affordable count. -/
theorem interval (hc : c = 2*B+1) (big : 53 ≤ c) (hx : B < x) (low : x ≤ B+7)
    (div : 1085 ∣ L) (modulus : L ∣ g) (base : f ≡ 1 [MOD L])
    (ha : a ≤ 2) (lo : 2*(c-x) ≤ s) (hi : s ≤ x+(c-x)) :
    ¬ (s*f+w*(w+a) ≡ (c-50)*f+1 [MOD g]) := by
  intro hit
  have eq := ((base.mul_left s).symm.add_right (w*(w+a))).trans
    ((hit.of_dvd modulus).trans ((base.mul_left (c-50)).add_right 1))
  simp only [mul_one] at eq
  have eq' : w*(w+a)+49 ≡ c-s [MOD L] := by
    apply Nat.ModEq.add_left_cancel' s
    rw [← Nat.add_assoc, show s+(c-s) = c by omega]
    have e := eq.add_right 49
    rwa [show c-50+1+49 = c by omega] at e
  rcases table ⟨c-s,by omega⟩ ⟨a,by omega⟩ with bad | bad | bad
  · exact present eq' (dvd_trans (by decide : 5 ∣ 1085) div) (by decide) bad
  · exact present eq' (dvd_trans (by decide : 7 ∣ 1085) div) (by decide) bad
  · exact present eq' (dvd_trans (by decide : 31 ∣ 1085) div) (by decide) bad

#print axioms table
#print axioms interval
end BalanceMany
