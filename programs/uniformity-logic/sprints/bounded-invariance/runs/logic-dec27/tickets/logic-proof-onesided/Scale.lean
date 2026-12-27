import Std

namespace OracleScale

-- The trial width factor D is fixed by the target and translator clocks.
-- Set the multiplier only afterwards. No factor program enters the inequality.
theorem room {a v B D w : Nat} (ha : 0 < a) (hv : B*D^3 + 7 ≤ v)
    (hw : w ≤ B*(D*a)^3) : w + 6*a^2 < a^2*(v*a) := by
  have p := Nat.mul_le_mul_right (a^3) hv
  rw [Nat.add_mul, Nat.mul_assoc B, ← Nat.mul_pow] at p
  have q : a^2 < 7*a^3 - 5*a^2 := by
    have pos : 0 < a^2 := by exact Nat.pow_pos ha
    have h : a^2 ≤ a^3 := Nat.pow_le_pow_right ha (by decide)
    omega
  have e : a^2 * (v*a) = v * a^3 := by
    rw [Nat.pow_succ a 2]
    ac_rfl
  omega

theorem trials {s r : Nat} (h : 2*(r+2)+4 ≤ s) :
    let p := 2^r
    let j := 2*p^3
    let k := 2^(2*s)
    p*j < k ∧ 2*j+p < k := by
  dsimp
  have high : (2:Nat)^(4*r+3) ≤ 2^(2*s) :=
    Nat.pow_le_pow_right (by decide) (by omega)
  have nz : 0 < (2:Nat)^(4*r) := Nat.pow_pos (by decide)
  have e : (2:Nat)^r * (2*(2^r)^3) = 2*2^(4*r) := by
    rw [Nat.mul_comm 4 r, show r*4 = r+r*3 by omega, Nat.pow_add, Nat.pow_mul]
    ac_rfl
  have a : (2:Nat)^r ≤ 2^(4*r) := Nat.pow_le_pow_right (by decide) (by omega)
  have b : ((2:Nat)^r)^3 ≤ 2^(4*r) := by
    rw [← Nat.pow_mul]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  rw [Nat.pow_add, show (2:Nat)^3 = 8 by decide] at high
  omega

-- Suppose the stage supply is cofinal for each fixed pair and multiplier.
-- A single scale works after the factor reaches that multiplier.
theorem eventual {f : Nat → Nat} {v : Nat} (grow : ∀ u, ∃ n, u ≤ f n)
    (mono : ∀ i j, i ≤ j → f i ≤ f j)
    (served : Nat → Prop) (cofinal : ∀ n, ∃ a, n ≤ a ∧ served a) :
    ∃ a, served a ∧ v ≤ a ∧ v ≤ f a := by
  obtain ⟨n, hn⟩ := grow v
  obtain ⟨a, ha, h⟩ := cofinal (max v n)
  exact ⟨a, h, by omega, Nat.le_trans hn (mono n a (by omega))⟩

#print axioms room
#print axioms trials
#print axioms eventual
end OracleScale
