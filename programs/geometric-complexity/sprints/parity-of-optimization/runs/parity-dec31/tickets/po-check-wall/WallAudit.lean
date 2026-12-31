import Std

/- Independent checks for the terminal-wall assertion. The coefficient tests
   are exact integer statements. Agreement of formal choices works in any
   additive type, without any realizability or order assumptions. -/
namespace WallAudit

/- Signed digits in the argument may be negative. Unique representation
   of arbitrary numbers with these digits is not needed. -/
def packed (base : Int) : List Int → Int
  | [] => 0
  | a :: rest => a + base * packed base rest

theorem zeroDigits (base : Int) (hb : 0 < base) (row : List Int)
    (small : ∀ a ∈ row, a.natAbs < base.natAbs) :
    packed base row = 0 ↔ ∀ a ∈ row, a = 0 := by
  induction row with
  | nil => simp [packed]
  | cons a tail ih =>
    have hs := small a (by simp)
    have step := ih (fun z hz => small z (List.mem_cons_of_mem _ hz))
    rw [packed, List.forall_mem_cons, ← step]
    constructor
    · intro h
      have dvd : base ∣ a := by
        refine ⟨-packed base tail, ?_⟩
        rw [Int.mul_neg]
        omega
      have ha := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs dvd hs
      have hz : base * packed base tail = 0 := by omega
      exact ⟨ha, (Int.mul_eq_zero.mp hz).resolve_left (by omega)⟩
    · rintro ⟨rfl, h⟩
      simp [h]

private theorem radix {d a b j k : Nat} (ha : a < d) (hb : b < d)
    (h : a + d*j = b + d*k) : a = b ∧ j = k := by
  have e := congrArg (fun i => i % d) h
  simp only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at e
  refine ⟨e, Nat.mul_left_cancel (show 0 < d by omega) ?_⟩
  omega

/-- A minor from a different row or ordered coordinate pair cannot occupy
    the same exponent. The row indices themselves need no upper bound. -/
theorem distinctExponents {d a b i x y j : Nat}
    (ha : a < d) (hb : b < d) (hx : x < d) (hy : y < d)
    (eq : a + d*(b + d*i) = x + d*(y + d*j)) :
    a = x ∧ b = y ∧ i = j := by
  obtain ⟨h, e⟩ := radix ha hx eq
  exact ⟨h, radix hb hy e⟩

/-- An absolute third reading with any nonzero digit exhausts the trial
    allowance. Here r is an integer scale and z is the sum of magnitudes. -/
theorem reject (base : Int) (hb : 0 < base) (row : List Int)
    (small : ∀ a ∈ row, a.natAbs < base.natAbs)
    (witness : ∃ a ∈ row, a ≠ 0)
    (r z : Nat) (readout : r * (packed base row).natAbs ≤ z) : r ≤ z := by
  obtain ⟨a, ha, hn⟩ := witness
  have nz : packed base row ≠ 0 := fun h => hn ((zeroDigits base hb row small).mp h a ha)
  have pos := Int.natAbs_pos.mpr nz
  exact Nat.le_trans (Nat.le_mul_of_pos_right _ pos) readout

/- Off-pattern choices. Evaluate two different formal masks on the same
   vector in the common kernel of the frozen small rows. A large slot is
   fixed, while a small slot may change even at an unreachable comparison. -/
inductive Pattern {A : Type} [Add A] (f g : Nat → A) (i : Nat) : Prop where
  | leaf (e : f i = g i)
  | add (j k : Nat) (lj : j < i) (lk : k < i)
      (a : f i = f j + f k) (b : g i = g j + g k)
  | fixed (j : Nat) (lj : j < i) (a : f i = f j) (b : g i = g j)
  | small (j k : Nat) (lj : j < i) (lk : k < i)
      (tie : f j = f k) (a : f i = f k) (b : g i = g j ∨ g i = g k)

theorem kernelAgreement {A : Type} [Add A] (f g : Nat → A) (count : Nat)
    (rule : ∀ i, i < count → Pattern f g i) :
    ∀ i, i < count → f i = g i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    cases rule i hi with
    | leaf h => exact h
    | add j k lj lk a b =>
      rw [a, b, ih j lj (by omega), ih k lk (by omega)]
    | fixed j lj a b => rw [a, b, ih j lj (by omega)]
    | small j k lj lk tie a b =>
      have hj := ih j lj (by omega)
      have hk := ih k lk (by omega)
      rcases b with b|b
      · rw [a, b, ← tie, hj]
      · rw [a, b, hk]

/- The two saturations in the frozen probe under a passing gap test. -/
def clip (w z : Int) := max (-w) (min w z)

private theorem clipOff (z : Int) : clip 0 z = 0 := by
  simp only [clip, Int.max_def, Int.min_def]
  split <;> split <;> omega

private theorem clipOn {w z m r : Int} (hm : 0 ≤ m) (hw : r ≤ w)
    (h : -(m*r) ≤ z ∧ z ≤ m*r) : clip (m*w) z = z := by
  have bound := Int.mul_le_mul_of_nonneg_left hw hm
  simp only [clip, Int.max_def, Int.min_def]
  split <;> split <;> omega

theorem probeMasks (r q m l t : Int) (hr : 0 < r) (hm : 0 ≤ m)
    (gap : 0 < max 0 (max (r - max q (-q)) (max q (-q) - 2*r)))
    (bound : -(m*r) ≤ l - t ∧ l - t ≤ m*r) :
    t + clip (m * max 0 (q-r)) (l-t) = (if 2*r < q then l else t) ∧
    clip (m * max 0 (2*r - max q (-q))) (l-t) =
      (if max q (-q) < r then l-t else 0) := by
  have sep : max q (-q) < r ∨ 2*r < max q (-q) := by omega
  constructor
  · split
    · rw [clipOn hm (show r ≤ max 0 (q-r) by omega) bound]
      omega
    · rw [show max 0 (q-r) = 0 by omega, Int.mul_zero, clipOff, Int.add_zero]
  · split
    · exact clipOn hm (by omega) bound
    · rw [show max 0 (2*r - max q (-q)) = 0 by omega, Int.mul_zero, clipOff]

/-- Exact bound after clearing the positive denominator K. -/
theorem strictBudget (h r : Int) (hr : 0 < r) :
    12*h*r < (12*h+1)*r := by
  rw [Int.add_mul, Int.one_mul]
  omega

theorem strictSign (q v r : Int) (hr : 0 < r) (large : 2*r < max q (-q))
    (change : -r < v - q ∧ v - q < r) :
    (q < 0 ∧ v < 0) ∨ (0 < q ∧ 0 < v) := by omega

/-- Check the strict switch directly from the exposed intervals of the two
    tied slots and the output. This also applies after extending the local
    face sets to a point generic only for the resulting graph. -/
theorem strictSwitch (a b c d : Int) (width : b - a = d - c)
    (even : (b - a) % 2 = 0)
    (odd : (max b d - min a c) % 2 = 1) :
    c - a = d - b ∧ (c - a) % 2 = 1 ∧
    ((a < c ∧ b < d) ∨ (c < a ∧ d < b)) ∧
    max b d - min a c = b - a + max (c-a) (a-c) := by
  rw [Int.max_def, Int.min_def] at odd
  split at odd <;> split at odd <;> omega

/- Bit count. The three families of powers use exponents at most L³.
   The maximum direction entry bounds both v and w. -/
theorem basePower {s k L : Nat} (hs : s + 2 ≤ L) (hk : k ≤ L^3) :
    ((2^(s+2))^3)^k ≤ 2^(3*L^4) := by
  rw [← Nat.pow_mul, ← Nat.pow_mul, ← Nat.mul_assoc]
  apply Nat.pow_le_pow_right (by decide)
  calc
    (s+2)*3*k ≤ L*3*L^3 := Nat.mul_le_mul (Nat.mul_le_mul_right _ hs) hk
    _ = 3*L^4 := by
      rw [Nat.mul_comm L 3, Nat.mul_assoc, Nat.mul_comm L (L^3), ← Nat.pow_succ]

theorem constants (d m b v a x : Nat)
    (large : 13 ≤ x) (dim : d+1 ≤ x) (comp : m ≤ x)
    (hb : 0 < b ∧ b ≤ x) (hv : 0 < v ∧ v ≤ x) (ha : a ≤ x) :
    let j := 1+d*b*v
    j ≤ x^3 ∧ 12*j+1 ≤ x^4 ∧ 2*m*a*j^2 ≤ x^9 := by
  let j := 1+d*b*v
  have hj : j ≤ x^3 := by
    calc
      j ≤ (d+1)*b*v := by
        have h := Nat.mul_pos hb.1 hv.1
        unfold j
        rw [Nat.add_mul, Nat.one_mul, Nat.add_mul]
        omega
      _ ≤ x*x*x := Nat.mul_le_mul (Nat.mul_le_mul dim hb.2) hv.2
      _ = x^3 := by simp [Nat.pow_succ]
  refine ⟨hj, ?_, ?_⟩
  · change 12*j+1 ≤ _
    have jp : 1 ≤ j := by unfold j; omega
    calc
      12*j+1 ≤ j*13 := by omega
      _ ≤ x^3*x := Nat.mul_le_mul hj large
      _ = x^4 := by rw [← Nat.pow_succ]
  · change 2*m*a*j^2 ≤ _
    calc
      2*m*a*j^2 ≤ x*x*x*(x^3)^2 :=
        Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul (by omega) comp) ha)
          (Nat.pow_le_pow_left hj 2)
      _ = x^9 := by
        rw [show x*x*x = x^3 by simp [Nat.pow_succ], ← Nat.pow_mul, ← Nat.pow_add]

#print axioms zeroDigits
#print axioms distinctExponents
#print axioms reject
#print axioms kernelAgreement
#print axioms probeMasks
#print axioms strictBudget
#print axioms strictSign
#print axioms strictSwitch
#print axioms basePower
#print axioms constants

end WallAudit
