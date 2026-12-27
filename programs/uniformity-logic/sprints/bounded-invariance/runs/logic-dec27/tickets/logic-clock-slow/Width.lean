import Std

namespace SlowWidth

/-- Retain every second active slot. The incoming bit represents the
    virtual token on the first sweep, or carry across a cut in one row. -/
def sweep (odd : Bool) : List Bool → List Bool × Bool
  | [] => ([], odd)
  | false :: xs => let z := sweep odd xs; (false :: z.1, z.2)
  | true :: xs => let z := sweep (!odd) xs; (odd :: z.1, z.2)

theorem balance (odd : Bool) (xs : List Bool) :
    (sweep odd xs).1.length = xs.length ∧
    2 * (sweep odd xs).1.count true + (sweep odd xs).2.toNat =
      xs.count true + odd.toNat := by
  induction xs generalizing odd with
  | nil => simp [sweep]
  | cons a xs ih =>
    have hf := ih false
    have ht := ih true
    simp only [Bool.toNat_true, Bool.toNat_false] at hf ht
    cases a <;> cases odd <;> simp [sweep, List.count_cons, hf.1, ht.1] <;> omega

theorem halving (odd : Bool) (xs : List Bool) :
    (sweep odd xs).1.count true = (xs.count true + odd.toNat) / 2 ∧
    (sweep odd xs).2.toNat = (xs.count true + odd.toNat) % 2 := by
  have h := (balance odd xs).2
  cases e : (sweep odd xs).2 <;> rw [e] at h <;> simp at h ⊢ <;> omega

def bits (n : Nat) := if n = 0 then 0 else n.log2 + 1

theorem step {n : Nat} (hn : 0 < n) : bits n = bits (n/2) + 1 := by
  by_cases h : 2 ≤ n
  · have ht : n/2 ≠ 0 := by omega
    simp only [bits, if_neg ht, if_neg (Nat.ne_of_gt hn)]
    rw [Nat.log2, if_pos h]
  · have : n = 1 := by omega
    subst n
    simp [bits, Nat.log2]

theorem bits_pos {n : Nat} (h : 0 < n) : 0 < bits n := by
  rw [step h]
  omega

theorem bits_small (n : Nat) : bits n ≤ n := by
  by_cases h : n = 0
  · simp [bits, h]
  have := Nat.log2_self_le h
  have := Nat.lt_two_pow_self (n := n.log2)
  simp only [bits, if_neg h]
  omega

/-- Arguments are incoming token count, number of sweeps and rise flag.
    The final odd bit is ignored. -/
inductive Pass : Nat → Nat → Nat → Prop
  | last : Pass 1 1 1
  | more {n a d} (h : 2 ≤ n) (rest : Pass (n/2) a d) :
      Pass n (a+1) (if n % 2 = 0 then d else 0)

theorem completes (n : Nat) (h : 0 < n) : ∃ a d, Pass n a d := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases e : 2 ≤ n
    · obtain ⟨a,d,sub⟩ := ih (n/2) (by omega) (by omega)
      exact ⟨_,_,Pass.more e sub⟩
    have : n = 1 := by omega
    subst n
    exact ⟨_,_,Pass.last⟩

theorem pass_counts {n a d : Nat} (x : Pass n a d) :
    a = bits n ∧ bits (n-1) + d = a ∧ d ≤ 1 := by
  induction x with
  | last => simp [bits, Nat.log2]
  | @more n a d h _ ih =>
    rw [step (by omega : 0 < n), step (by omega : 0 < n-1)]
    split
    · rw [show (n-1)/2 = n/2-1 by omega]
      omega
    · rw [show (n-1)/2 = n/2 by omega]
      omega

def factor : Nat → Nat → Nat
  | 0, n => n
  | r+1, n => bits (factor r n)

theorem factor_bounds (r : Nat) {n : Nat} (h : 2 ≤ n) :
    2 ≤ factor r n ∧ factor r n ≤ n := by
  induction r with
  | zero => simpa only [factor, and_true, Nat.le_refl] using h
  | succ r ih =>
    rw [factor]
    have hs := bits_small (factor r n)
    have hp := bits_pos (by omega : 0 < factor r n / 2)
    have he := step (by omega : 0 < factor r n)
    omega

/-- A new pass takes the preceding output and combines its rise with
    the prior flag by conjunction (multiplication on zero and one). -/
inductive Chain (n : Nat) : Nat → Nat → Nat → Prop
  | start : Chain n 0 n 1
  | next {r x d y e} (prev : Chain n r x d) (p : Pass x y e) :
      Chain n (r+1) y (d*e)

theorem iter_counts {n r y e : Nat} (run : Chain n r y e) (hn : 2 ≤ n) :
    y = factor r n ∧ factor r (n-1) + e = y ∧ e ≤ 1 := by
  induction run with
  | start => exact ⟨rfl, show n-1+1=n by omega, Nat.le_refl _⟩
  | @next r x d y e _ p ih =>
    have h := pass_counts p
    rw [factor, factor, ← ih.1]
    by_cases hd : d = 0
    · rw [show factor r (n-1) = x by omega, hd, Nat.zero_mul]
      omega
    · rw [show factor r (n-1) = x-1 by omega, show d = 1 by omega, Nat.one_mul]
      omega

theorem chain_exists {n : Nat} (hn : 2 ≤ n) (r : Nat) :
    ∃ y e, Chain n r y e := by
  induction r with
  | zero => exact ⟨_,_,.start⟩
  | succ r ih =>
    obtain ⟨x,d,sub⟩ := ih
    have := iter_counts sub hn
    have := factor_bounds r hn
    obtain ⟨y,e,p⟩ := completes x (by omega)
    exact ⟨_,_,.next sub p⟩

def width (r j : Nat) := j * factor r j

theorem insertion {r j y e : Nat} (hj : 1 ≤ j) (run : Chain (j+1) r y e) :
    2 ≤ y ∧ y-1 ≤ j ∧ e ≤ 1 ∧
    width r j + (j*e + (y-2) + 2) = width r (j+1) := by
  have h := iter_counts run (by omega)
  have bounds := factor_bounds r (by omega : 2 ≤ j+1)
  rw [Nat.add_sub_cancel] at h
  refine ⟨by omega, by omega, h.2.2, ?_⟩
  unfold width
  rw [Nat.add_mul, Nat.one_mul, ← h.1]
  have eq := congrArg (j * ·) h.2.1
  dsimp at eq
  rw [Nat.mul_add] at eq
  omega

#print axioms halving
#print axioms pass_counts
#print axioms chain_exists
#print axioms insertion
end SlowWidth

namespace SlowWidth

theorem bits_mono {m n : Nat} (h : m ≤ n) : bits m ≤ bits n := by
  by_cases hm : m = 0
  · simp [hm, bits]
  have hn : n ≠ 0 := by omega
  simp only [bits, if_neg hm, if_neg hn]
  exact Nat.succ_le_succ ((Nat.le_log2 hn).2 (Nat.le_trans (Nat.log2_self_le hm) h))

theorem factor_mono (a : Nat) {m n : Nat} (h : m ≤ n) : factor a m ≤ factor a n := by
  induction a with
  | zero => exact h
  | succ a ih => exact bits_mono ih

def level (m : Nat) := bits (m+1)

/-- Timer slots at level j, including all j history slots. -/
def slots (r j : Nat) := j + (j-1)/r

theorem slot_budget {r b₀ p j : Nat} (hr : 1 ≤ r) (hp : r*b₀ ≤ p) (hj : 1 ≤ j) :
    (b₀+p)*j ≤ p*(slots r (j-1)+3) := by
  let q := (j-1-1)/r
  have c : j ≤ r*(q+2) := by
    have e := Nat.div_add_mod (j-1-1) r
    have d := Nat.mod_lt (j-1-1) hr
    dsimp [q]
    rw [Nat.mul_add, Nat.mul_two]
    omega
  have target : slots r (j-1)+3 = q+2+j := by unfold slots q; omega
  rw [target, Nat.mul_add, Nat.add_mul]
  apply Nat.add_le_add_right
  calc
    b₀*j ≤ b₀*(r*(q+2)) := Nat.mul_le_mul_left _ c
    _ = r*b₀*(q+2) := by rw [← Nat.mul_assoc, Nat.mul_comm b₀ r]
    _ ≤ p*(q+2) := Nat.mul_le_mul_right _ hp

/-- Before growth, count just the rows of the preceding phase (or
    synchronous header at j=1), even if the new codeword is incomplete. -/
theorem earned {r b₀ p j m : Nat} (hr : 1 ≤ r) (hp : r*b₀ ≤ p) (hj : 1 ≤ j)
    (paid : (2^p)^(slots r (j-1)+3) ≤ m) :
    (b₀+p)*j ≤ level m := by
  rw [← Nat.pow_mul] at paid
  have u := (Nat.le_log2 (by omega : m+1 ≠ 0)).2 (Nat.le_trans paid (by omega))
  have := slot_budget hr hp hj
  simp only [level, bits, Nat.succ_ne_zero, if_false]
  omega

theorem lag_slow {b j m g : Nat} (a : Nat) (hb : 0 < b)
    (budget : b*j ≤ level m) (maxgap : g ≤ b * width a j) :
    g ≤ width a (level m) := by
  have hm := Nat.le_trans (Nat.le_mul_of_pos_left j hb) budget
  unfold width at *
  rw [← Nat.mul_assoc] at maxgap
  exact Nat.le_trans maxgap (Nat.mul_le_mul budget (factor_mono a hm))

theorem lag_linear {b j m g r : Nat} (hr : 1 ≤ r) (hb : 0 < b)
    (budget : b*j ≤ level m) (maxgap : g ≤ b * slots r j) :
    g ≤ slots r (level m) := by
  have d : b*((j-1)/r) ≤ (level m - 1)/r := by
    apply (Nat.le_div_iff_mul_le hr).2
    rw [Nat.mul_assoc, Nat.mul_comm _ r]
    apply Nat.le_trans (Nat.mul_le_mul_left b (Nat.mul_div_le (j-1) r))
    rw [Nat.mul_sub, Nat.mul_one]
    omega
  unfold slots at *
  rw [Nat.mul_add] at maxgap
  exact Nat.le_trans maxgap (Nat.add_le_add budget d)

#print axioms earned
#print axioms lag_slow
#print axioms lag_linear
end SlowWidth
