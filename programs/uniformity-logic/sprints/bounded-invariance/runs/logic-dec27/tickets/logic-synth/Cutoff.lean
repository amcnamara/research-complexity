import Std

/- Arithmetic of a final guard for a checked lag bound. The assumption
   'shape' concerns the uncapped encodings and the check on their peak.
   No automaton or complexity theorem is formalized here. -/
namespace GuardedLag

def prefixLen (b t : Nat) := b * ((t+1)*(t+2) + 8)
def peak (b t : Nat) := b * (2*t + 10)
def cutoff (b d t : Nat) := (peak b t - 1)^d

theorem prefix_fits {b d : Nat} (hb : 0 < b) (hd : 2 ≤ d) (t : Nat) :
    prefixLen b t ≤ cutoff b d t := by
  have hc : 2*t+9 ≤ peak b t - 1 := by
    unfold peak
    have h := Nat.le_mul_of_pos_left (2*t+10) hb
    omega
  have ha : b*(t+9) ≤ peak b t - 1 := by
    have h := Nat.mul_le_mul_left b (show t+9+1 ≤ 2*t+10 by omega)
    rw [Nat.mul_add b (t+9) 1, Nat.mul_one] at h
    unfold peak
    omega
  have hx : (t+1)*(t+2)+8 ≤ (t+9)*(t+2) := by
    rw [show t+9 = t+1+8 by omega, Nat.add_mul (t+1) 8 (t+2)]
    omega
  calc
    prefixLen b t ≤ b*((t+9)*(t+2)) := Nat.mul_le_mul_left b hx
    _ = b*(t+9)*(t+2) := (Nat.mul_assoc ..).symm
    _ ≤ (peak b t-1)*(peak b t-1) := Nat.mul_le_mul ha (by omega)
    _ = (peak b t - 1)^2 := (Nat.pow_two _).symm
    _ ≤ cutoff b d t := Nat.pow_le_pow_right (by omega) hd

theorem cutoff_strict {b d t u : Nat} (hb : 0 < b) (hd : 2 ≤ d)
    (h : t < u) : cutoff b d t < cutoff b d u := by
  have a := Nat.mul_lt_mul_of_pos_left (show 2*t+10 < 2*u+10 by omega) hb
  have z := Nat.le_mul_of_pos_left (2*t+10) hb
  unfold cutoff peak
  exact Nat.pow_lt_pow_left (by omega) (by omega)

-- For positive peak, (peak-1)^d < l+1 is the integer root test.
theorem bounded_iff {b d : Nat} (hb : 0 < b) (hd : 2 ≤ d)
    (runs : Nat → Prop) (words : Nat → Nat → Prop)
    (shape : ∀ t l, words t l ↔
      runs t ∧ prefixLen b t ≤ l ∧ (peak b t - 1)^d < l+1) (n : Nat) :
    (∃ t l, l ≤ cutoff b d n ∧ words t l) ↔ ∃ t, t ≤ n ∧ runs t := by
  constructor
  · rintro ⟨t, l, hl, hw⟩
    obtain ⟨hr, _, hlag⟩ := (shape t l).mp hw
    have hle : cutoff b d t ≤ l := Nat.le_of_lt_succ hlag
    refine ⟨t, ?_, hr⟩
    by_cases ht : n < t
    · have := cutoff_strict hb hd ht
      omega
    · omega
  · rintro ⟨t, ht, hr⟩
    refine ⟨t, cutoff b d t, ?_, (shape _ _).mpr ⟨hr, prefix_fits hb hd t, Nat.lt_succ_self _⟩⟩
    rcases Nat.eq_or_lt_of_le ht with h|h
    · rw [h]
      exact Nat.le_refl _
    · exact Nat.le_of_lt (cutoff_strict hb hd h)

-- A common first legal length forces a jump bigger than the peak increment.
theorem collision_jump {B D g : Nat → Nat} {t u l : Nat}
    (hB : B t < B u) (hD : D t ≤ D u) (hu : B u ≤ l) (hg : D u ≤ g l)
    (first : ∀ k, B t ≤ k → k < l → g k < D t) :
    g (l-1) + (D u - D t) < g l := by
  have := first (l-1) (by omega) (by omega)
  omega

#print axioms bounded_iff
#print axioms collision_jump
end GuardedLag
