import Std

/- A time exponent must avoid the maxima of all ordered pairs of names.
   We do not assume that the same pair stays extreme. -/
namespace ProbeCost

def Far (d h : Nat) (m : Int) :=
  (d : Int) + h < m ∨ m + h < (d : Int)

theorem avoid (peaks : List Int) (lo h : Nat) :
    ∃ d : Nat, lo ≤ d ∧ d ≤ lo + peaks.length * (2*h+1) ∧
      ∀ m ∈ peaks, Far d h m := by
  generalize hlen : peaks.length = n
  induction n generalizing peaks lo with
  | zero =>
    have : peaks = [] := List.eq_nil_of_length_eq_zero hlen
    exact ⟨lo, Nat.le_refl _, by simp, by simp [this]⟩
  | succ n ih =>
    by_cases bad : ∃ m ∈ peaks, ¬ Far lo h m
    · obtain ⟨m, hm, trouble⟩ := bad
      have len : (peaks.erase m).length = n := by
        rw [List.length_erase_of_mem hm, hlen, Nat.succ_sub_one]
      obtain ⟨d, lower, upper, clear⟩ := ih (peaks.erase m) (lo + (2*h+1)) len
      refine ⟨d, by omega, ?_, ?_⟩
      · rw [Nat.succ_mul]
        omega
      · intro a ha
        by_cases eq : a = m
        · unfold Far at trouble ⊢
          omega
        · exact clear a ((List.mem_erase_of_ne eq).mpr ha)
    · exact ⟨lo, Nat.le_refl _, Nat.le_add_right _ _, fun a ha =>
        Classical.byContradiction (fun hbad => bad ⟨a, ha, hbad⟩)⟩

def bits (n : Nat) := n.log2 + 1

theorem within (n : Nat) (hn : 0 < n) :
    bits n ≤ n ∧ n ≤ 2 ^ bits n ∧ 2 ^ bits n ≤ 2 * n := by
  have hn' : n ≠ 0 := by omega
  have e := Nat.log2_self_le hn'
  have f : n < 2 ^ n := Nat.lt_pow_self (by decide)
  have g := (Nat.log2_lt hn').mpr f
  unfold bits
  refine ⟨g, Nat.le_of_lt Nat.lt_log2_self, ?_⟩
  rw [Nat.pow_succ]
  omega

/- If an old entry and distant maxima cannot coexist at one large
   dyadic scale, a whole stretch ends by a constant times n log n.
   Here n is the entry time plus one. -/
def Exclusion (n e h : Nat) (peaks : List Int) :=
  ∀ d : Nat, h ≤ d → h*n*d ≤ 2^d → 4*2^d ≤ e →
    (∀ m ∈ peaks, Far d h m) → False

theorem stretch {n e h k : Nat} {peaks : List Int}
    (hn : 0 < n) (six : peaks.length ≤ 6) (avoidance : Exclusion n e h peaks)
    (start : h ≤ k) (cost : h*(2+k+6*(2*h+1)) ≤ 2^k) :
    e < 16 * 2^(k+6*(2*h+1)) * n * bits n := by
  let a := bits n
  let b := bits a
  let B := 6*(2*h+1)
  have ha : 1 ≤ a := Nat.le_add_left _ _
  obtain ⟨_, n1, n2⟩ := within n hn
  obtain ⟨ba, a1, a2⟩ := within a ha
  obtain ⟨d, lo, high, clear⟩ := avoid peaks (a+b+k) h
  have upper : d ≤ a+b+(k+B) := by
    have := Nat.mul_le_mul_right (2*h+1) six
    unfold B
    omega
  have da : d ≤ a * (2+k+B) := by
    have := Nat.mul_le_mul_right (k+B) ha
    rw [Nat.one_mul] at this
    rw [Nat.add_assoc, Nat.mul_add]
    omega
  have pay : h*n*d ≤ 2^d := by
    calc
      _ ≤ h*n*(a*(2+k+B)) := Nat.mul_le_mul_left _ da
      _ = n*a*(h*(2+k+B)) := by ac_rfl
      _ ≤ (2^a * 2^b) * 2^k := Nat.mul_le_mul (Nat.mul_le_mul n1 a1) cost
      _ = 2^(a+b+k) := by rw [Nat.pow_add, Nat.pow_add]
      _ ≤ _ := Nat.pow_le_pow_right (by decide) lo
  have stop : e < 4*2^d := by
    apply Nat.lt_of_not_le
    intro contra
    exact avoidance d (by omega) pay contra clear
  apply Nat.lt_of_lt_of_le stop
  calc
    _ ≤ 4 * 2^(a+b+(k+B)) := Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) upper)
    _ = 4 * ((2^a*2^b)*2^(k+B)) := by rw [Nat.pow_add, Nat.pow_add]
    _ ≤ 4 * ((2*n*(2*a))*2^(k+B)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (Nat.mul_le_mul n2 a2))
    _ = 16 * 2^(k+B) * n * a := by
      rw [show (16:Nat) = 4*2*2 by rfl]
      ac_rfl

/- Decompose the cost into cut intervals. The first counter pays for
   component stretches and the second for request instructions. -/
inductive Parts (initial factor : Nat) : Nat → Nat → Nat → Prop where
  | start {a} : a ≤ initial → Parts initial factor 0 0 a
  | segment {k r a b} : Parts initial factor k r a → b ≤ a * factor →
      Parts initial factor (k+1) r b
  | request {k r a b} : Parts initial factor k r a → b ≤ a * 2 →
      Parts initial factor k (r+1) b

theorem compose {initial factor k r value : Nat} (p : Parts initial factor k r value) :
    value ≤ initial * factor^k * 2^r := by
  induction p with
  | start bound => simpa using bound
  | @segment k r a b _ bound ih =>
    apply Nat.le_trans bound
    rw [Nat.pow_succ]
    exact Nat.le_trans (Nat.mul_le_mul_right factor ih) (Nat.le_of_eq (by ac_rfl))
  | request _ bound ih =>
    apply Nat.le_trans bound
    rw [Nat.pow_succ, ← Nat.mul_assoc]
    exact Nat.mul_le_mul_right 2 ih

theorem budget {initial factor k r N q : Nat}
    (p : Parts initial factor k r (N+1)) (pos : 0 < factor)
    (components : k ≤ 8*q*(r+1)) :
    N+1 ≤ initial * factor^(8*q*(r+1)) * 2^r :=
  Nat.le_trans (compose p) (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _
    (Nat.pow_le_pow_right pos components)))

#print axioms budget
#print axioms avoid
#print axioms stretch

end ProbeCost
