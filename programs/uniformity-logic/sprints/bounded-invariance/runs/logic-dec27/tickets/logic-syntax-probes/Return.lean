import Std

/- Base-a sweeps in the clock. Blocks arrive least significant first.
   X and Y are values of rows before and after a sweep. -/
namespace ProbeReturn

inductive Serial (a : Nat) : Nat → Nat → Nat → Nat → Nat → Nat → Prop where
  | nil (u) : Serial a 0 0 0 u 0 u
  | cons {r B X u v z Y b x y}
      (low : x + b + u = y + a * z) (high : Serial a r B X z Y v) :
      Serial a (r+1) (b+a*B) (x+a*X) u (y+a*Y) v

theorem sweep {a r B X u Y v : Nat} (s : Serial a r B X u Y v) :
    X + B + u = Y + a^r * v := by
  induction s with
  | nil => simp
  | @cons r B X u v z Y b x y low _ ih =>
    calc
      _ = a*(X+B) + (x+b+u) := by rw [Nat.mul_add]; omega
      _ = y + a*(X+B+z) := by rw [low, Nat.mul_add a (X+B)]; omega
      _ = _ := by rw [ih, Nat.mul_add, Nat.pow_succ', Nat.mul_assoc a (a^r)]; omega

/- Only the carry-out and row bounds are required in addition to the
   digit equations. The chain starts at carry zero. -/
inductive Laps (a r B X : Nat) : Nat → Nat → Nat → Prop where
  | zero : X < a^r → Laps a r B X 0 X 0
  | succ {n Z w Y v} (prev : Laps a r B X n Z w)
      (s : Serial a r B Z w Y v) (carry : v ≤ 1) (digits : Y < a^r) :
      Laps a r B X (n+1) Y v

variable {a r M B X n Y v : Nat}

theorem sum (s : Laps a r B X n Y v) (base : a^r = M+1) :
    ∃ q : Nat, X + B*n = Y+v + M*q := by
  induction s with
  | zero => exact ⟨0, by simp⟩
  | @succ n Z w Y v _ sweep₀ _ _ ih =>
    obtain ⟨q, e⟩ := ih
    have step := sweep sweep₀
    rw [base, Nat.add_mul, Nat.one_mul] at step
    exact ⟨q+v, by rw [Nat.mul_succ, Nat.mul_add M]; omega⟩

theorem bounded (s : Laps a r B X n Y v) :
    Y < a^r ∧ v ≤ 1 := by
  cases s with
  | zero h => exact ⟨h, by decide⟩
  | succ _ _ cv d => exact ⟨d, cv⟩

theorem small (s : Laps a r B X n Y v) (carry : v ≠ 0) :
    Y+v ≤ B+1 := by
  cases s with
  | zero => contradiction
  | @succ _ Z w Y v prev last cv _ =>
    have hv : v = 1 := by omega
    have bound := bounded prev
    have e := sweep last
    rw [hv, Nat.mul_one] at e
    omega

theorem period (hm : 0 < M) :
    M ∣ B*n ↔ M / B.gcd M ∣ n := by
  have hg := Nat.gcd_pos_of_pos_right B hm
  have div := Nat.mul_div_cancel' (Nat.gcd_dvd_right B M)
  constructor
  · intro h
    have both := Nat.dvd_gcd h (Nat.dvd_mul_right M n)
    rw [Nat.gcd_mul_right] at both
    apply Nat.dvd_of_mul_dvd_mul_left hg
    rw [div]
    exact both
  · rintro ⟨j, rfl⟩
    obtain ⟨k, eq⟩ := Nat.gcd_dvd_left B M
    refine ⟨k*j, ?_⟩
    calc
      _ = (B.gcd M * k) * (M / B.gcd M * j) :=
        congrArg (fun x => x * (M / B.gcd M * j)) eq
      _ = B.gcd M * (M / B.gcd M) * (k*j) := by ac_rfl
      _ = _ := by rw [div]

theorem recover (s : Laps a r B X n Y v) (base : a^r = M+1)
    (lo : B+1 < X) (hi : X < M) :
    Y = X ∧ v = 0 ↔ M / B.gcd M ∣ n := by
  obtain ⟨q, e⟩ := sum s base
  rw [← period (by omega : 0 < M)]
  constructor
  · rintro ⟨eq, zero⟩
    exact ⟨q, by omega⟩
  · rintro ⟨j, h⟩
    have congr := congrArg (fun i => i % M) e
    change (X+B*n) % M = (Y+v+M*q) % M at congr
    rw [h, Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt hi] at congr
    have bnd := bounded s
    have hlt : Y+v < M := by
      apply Nat.lt_of_not_le
      intro large
      rw [Nat.mod_eq_sub_mod large, Nat.mod_eq_of_lt (by omega)] at congr
      omega
    rw [Nat.mod_eq_of_lt hlt] at congr
    by_cases zero : v = 0
    · exact ⟨by omega, zero⟩
    · have := small s zero
      omega

/- Multiplying by a complementary place value undoes the shift
   modulo every common divisor H. No requirement that H be greatest. -/
theorem residue {j j' K C H : Nat}
    (s : Laps a r B (C + a^K*j) n (C + a^K*j') 0)
    (base : a^r = M+1) (place : K ≤ r)
    (db : H ∣ B) (dm : H ∣ M) :
    j' % H = j % H := by
  obtain ⟨q, e⟩ := sum s base
  have short : a^K*j+B*n = a^K*j'+M*q := by omega
  have scaled := congrArg (fun i => a^(r-K)*i) short
  dsimp only at scaled
  rw [Nat.mul_add, Nat.mul_add, ← Nat.mul_assoc _ (a^K), ← Nat.mul_assoc _ (a^K),
    ← Nat.pow_add, Nat.sub_add_cancel place, base, Nat.add_mul, Nat.one_mul,
    Nat.add_mul, Nat.one_mul] at scaled
  have one : H ∣ M*j + a^(r-K)*(B*n) :=
    Nat.dvd_add (Nat.dvd_trans dm (Nat.dvd_mul_right _ _))
      (Nat.dvd_trans (Nat.dvd_trans db (Nat.dvd_mul_right _ _)) (Nat.dvd_mul_left _ _))
  have two : H ∣ M*j' + a^(r-K)*(M*q) :=
    Nat.dvd_add (Nat.dvd_trans dm (Nat.dvd_mul_right _ _))
      (Nat.dvd_trans (Nat.dvd_trans dm (Nat.dvd_mul_right _ _)) (Nat.dvd_mul_left _ _))
  obtain ⟨c, ec⟩ := one
  obtain ⟨d, ed⟩ := two
  have eq : j+H*c = j'+H*d := by omega
  have reduced := congrArg (fun i => i % H) eq
  dsimp only at reduced
  rw [Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left] at reduced
  exact reduced.symm

theorem label {j j' K C H : Nat}
    (s : Laps a r B (C + a^K*j) n (C + a^K*j') 0)
    (base : a^r = M+1) (place : K ≤ r)
    (db : H ∣ B) (dm : H ∣ M) (first : j < H) (second : j' < H) :
    j' = j := by
  have e := residue s base place db dm
  rwa [Nat.mod_eq_of_lt first, Nat.mod_eq_of_lt second] at e

#print axioms sweep
#print axioms residue
#print axioms label
#print axioms recover

end ProbeReturn
