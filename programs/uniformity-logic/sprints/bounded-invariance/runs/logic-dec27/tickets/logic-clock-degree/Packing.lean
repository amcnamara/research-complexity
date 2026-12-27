import Std

namespace PackedClock

/-- s is the digit count minus one. Each digit carries q source bits. -/
def level (q t : Nat) := (t+1).log2 / q + 1
def residual (q t : Nat) := (t+1).log2 % q + 1
def bits (t : Nat) := (t+1).log2 + 1

/-- The highest digit has exactly r significant bits. -/
def terminal (q t s r : Nat) : Prop :=
  1 ≤ r ∧ r ≤ q ∧ 2^(q*s+(r-1)) ≤ t+1 ∧ t+1 < 2^(q*s+r)

theorem identify {q : Nat} (hq : 1 ≤ q) (t s r : Nat) :
    terminal q t s r ↔ s+1 = level q t ∧ r = residual q t := by
  have hn : t+1 ≠ 0 := by omega
  unfold terminal level residual
  rw [← Nat.le_log2 hn, ← Nat.log2_lt hn]
  have hd := Nat.div_add_mod (t+1).log2 q
  have hm := Nat.mod_lt (t+1).log2 hq
  constructor
  · rintro ⟨hr, hw, hl, hu⟩
    have a : s ≤ (t+1).log2 / q := by
      apply (Nat.le_div_iff_mul_le hq).2
      rw [Nat.mul_comm]
      omega
    have b : (t+1).log2 / q < s+1 := by
      apply (Nat.div_lt_iff_lt_mul hq).2
      rw [Nat.mul_comm, Nat.mul_add, Nat.mul_one]
      omega
    have hs : s = (t+1).log2 / q := by omega
    subst s
    omega
  · rintro ⟨hs, rfl⟩
    have h : s = (t+1).log2 / q := by omega
    subst s
    omega

/-- At level s+1 there are s^2 old blocks, 2s fresh side blocks
    and the fresh corner. The common tape multiplier is c. -/
def cells (c q s r : Nat) :=
  c * (s^2 * q^2 + 2*s*(q*r) + r^2)

theorem area (c q s r : Nat) : cells c q s r = c*(q*s+r)^2 := by
  have a : s^2 * q^2 = q*s*(q*s) := by
    rw [← Nat.mul_pow, Nat.pow_two, Nat.mul_comm s q]
  have d : s*(q*r) = q*s*r := by rw [← Nat.mul_assoc, Nat.mul_comm s q]
  unfold cells
  congr 1
  rw [a, Nat.mul_assoc 2, d, Nat.pow_two, Nat.pow_two, Nat.mul_add (q*s+r),
    Nat.add_mul, Nat.add_mul, Nat.mul_comm r (q*s)]
  omega

theorem exact_cells {c q t s r : Nat} (h : terminal q t s r) :
    cells c q s r = c*(bits t)^2 := by
  have hn : t+1 ≠ 0 := by omega
  unfold terminal at h
  rw [← Nat.le_log2 hn, ← Nat.log2_lt hn] at h
  rw [area, show q*s+r = bits t by unfold bits; omega]

theorem level_mono {q t u : Nat} (hq : 0 < q) (h : t ≤ u) :
    level q t ≤ level q u := by
  apply Nat.succ_le_succ
  apply (Nat.le_div_iff_mul_le hq).2
  rw [Nat.mul_comm]
  apply Nat.le_trans (Nat.mul_div_le _ _)
  apply (Nat.le_log2 (by omega : u+1 ≠ 0)).2
  exact Nat.le_trans (Nat.log2_self_le (by omega)) (by omega)

/-- D header bits, then the first h complete phases of D^(j+1) rows. -/
def paid (b D : Nat) : Nat → Nat
  | 0 => D
  | h+1 => paid b D h + b*(h+1)^2 * D^(h+2)

def size (b p q t : Nat) :=
  paid b (2^p) (level q t) + b*(level q t)^2*(t+1)

theorem paid_mono (b D : Nat) {s h : Nat} (a : s ≤ h) :
    paid b D s ≤ paid b D h := by
  induction a with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    rw [paid]
    exact Nat.le_trans ih (Nat.le_add_right _ _)

theorem strict {b q : Nat} (hb : 0 < b) (hq : 0 < q) (p : Nat) {t u : Nat}
    (h : t < u) : size b p q t < size b p q u := by
  have a := level_mono hq (Nat.le_of_lt h)
  apply Nat.add_lt_add_of_le_of_lt (paid_mono _ _ a)
  have w : 0 < level q t := Nat.succ_pos _
  exact Nat.lt_of_lt_of_le
    (Nat.mul_lt_mul_of_pos_left (Nat.succ_lt_succ h) (Nat.mul_pos hb (Nat.pow_pos w)))
    (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left b (Nat.pow_le_pow_left a 2)))

theorem prepaid {b p s m gap : Nat} (hb : 0 < b) (hp : b ≤ p^2)
    (prefixSize : paid b (2^p) s ≤ m) (moves : gap ≤ b*(s+1)^2) :
    gap ≤ (bits m)^2 := by
  have credit : 2^(p*(s+1)) ≤ paid b (2^p) s := by
    cases s with
    | zero => simp [paid]
    | succ i =>
      rw [paid, Nat.pow_mul]
      exact Nat.le_trans
        (Nat.le_mul_of_pos_left _ (Nat.mul_pos hb (Nat.pow_pos (Nat.succ_pos i))))
        (Nat.le_add_left _ _)
  have h : p*(s+1) ≤ (m+1).log2 :=
    (Nat.le_log2 (by omega : m+1 ≠ 0)).2 (Nat.le_trans credit (by omega))
  apply Nat.le_trans moves
  apply Nat.le_trans (Nat.mul_le_mul_right _ hp)
  rw [← Nat.mul_pow]
  exact Nat.pow_le_pow_left (by unfold bits; omega) _

#print axioms identify
#print axioms exact_cells
#print axioms strict
#print axioms prepaid
end PackedClock

namespace PackedClock

/-- A geometric bound, with no factor polynomial in the unary time. -/
theorem phase_bound (b D h : Nat) (hD : 2 ≤ D) :
    paid b D h ≤ (1+2*(b*h^2)) * D^(h+1) := by
  induction h with
  | zero => simp [paid]
  | succ i ih =>
    have a := Nat.mul_le_mul_left b (Nat.pow_le_pow_left (show i ≤ i+1 by omega) 2)
    have c : 1+2*(b*i^2) ≤ (1+b*(i+1)^2)*D := by
      have := Nat.mul_le_mul_left (1+b*(i+1)^2) hD
      omega
    have f : paid b D i ≤ (1+b*(i+1)^2) * D^(i+2) := by
      apply Nat.le_trans ih
      apply Nat.le_trans (Nat.mul_le_mul_right _ c)
      rw [Nat.mul_assoc, ← Nat.pow_succ']
      exact Nat.le_refl _
    rw [paid]
    have eq : 1+2*(b*(i+1)^2) = 1+b*(i+1)^2 + b*(i+1)^2 := by omega
    rw [eq, Nat.add_mul (1+b*(i+1)^2)]
    exact Nat.add_le_add_right f _

theorem within {q p : Nat} (hq : 0 < q) (hp : q ≤ p) (t : Nat) :
    t+1 ≤ (2^p)^(level q t + 1) := by
  have a := Nat.div_add_mod (t+1).log2 q
  have d := Nat.mod_lt (t+1).log2 hq
  have c : (t+1).log2 + 1 ≤ q * level q t := by
    rw [level, Nat.mul_add, Nat.mul_one]
    omega
  rw [← Nat.pow_mul]
  exact Nat.le_trans (Nat.le_of_lt Nat.lt_log2_self)
    (Nat.pow_le_pow_right (by decide) (Nat.le_trans c (Nat.mul_le_mul hp (Nat.le_succ _))))

theorem grouped_power (q p t : Nat) :
    ((2^p)^(level q t + 1))^q ≤ ((2^p)^2)^q * (t+1)^p := by
  have a : 2^(q*((t+1).log2/q)) ≤ t+1 := by
    exact (Nat.le_log2 (by omega : t+1 ≠ 0)).1 (Nat.mul_div_le _ _)
  have e {k : Nat} : ((2^p)^k)^q = (2^(q*k))^p := by
    rw [← Nat.pow_mul, ← Nat.pow_mul, ← Nat.pow_mul]
    congr 1
    ac_rfl
  rw [level, show (t+1).log2 / q + 1 + 1 = 2 + (t+1).log2/q by omega,
      Nat.pow_add, Nat.mul_pow, e (k := (t+1).log2/q)]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left a p)

/-- Extract p/q rather than p as the exponent, with a polylog factor. -/
theorem unary_bound (b : Nat) {p q : Nat} (hq : 0 < q) (hp : q ≤ p) (t : Nat) :
    (size b p q t)^q ≤ ((1+3*(b*(level q t)^2)) * (2^p)^2)^q * (t+1)^p := by
  have hD : 2 ≤ 2^p := by
    simpa using Nat.pow_le_pow_right (n := 2) (by decide) (show 1 ≤ p by omega)
  have bound : size b p q t ≤ (1+3*(b*(level q t)^2)) * (2^p)^(level q t+1) := by
    let a := b*(level q t)^2
    rw [show 1+3*(b*(level q t)^2) = (1+2*a)+a by unfold a; omega,
      Nat.add_mul (1+2*a)]
    exact Nat.add_le_add (phase_bound b _ _ hD) (Nat.mul_le_mul_left a (within hq hp t))
  apply Nat.le_trans (Nat.pow_le_pow_left bound q)
  rw [Nat.mul_pow, Nat.mul_pow, Nat.mul_assoc]
  exact Nat.mul_le_mul_left _ (grouped_power q p t)

#print axioms phase_bound
#print axioms grouped_power
#print axioms unary_bound
end PackedClock
