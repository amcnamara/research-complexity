import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Range
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Two adaptive passes on a single digit. Positions increase from the
most significant bit. The two sides false and true denote x and i. -/
namespace Threshold

structure Input where
  bit : ℕ → Bool → Bool
  table : ℕ → Bool

abbrev Trace := List (ℕ × Bool)

def side (p flip : Bool) := p ^^ flip

def gain (b : Bool) (d : ℕ) : ℕ := if b then 2^d else 0

namespace Input
variable (y : Input)

def agree (s d : ℕ) := ∀ j, s ≤ j → j < s + d → y.bit j false = y.bit j true

def index (s : ℕ) : ℕ → ℕ
  | 0 => 0
  | d+1 => gain (y.bit s true) d + index (s+1) d

def digit (s : ℕ) (p flip : Bool) : ℕ → ℕ
  | 0 => 0
  | d+1 =>
    let b := y.bit s (side p flip)
    gain b d + digit (s+1) (p ^^ b) flip d

def parity (s : ℕ) (p flip : Bool) : ℕ → Bool
  | 0 => p
  | d+1 => parity (s+1) (p ^^ y.bit s (side p flip)) flip d

def probes (s : ℕ) (p flip both : Bool) : ℕ → Trace
  | 0 => []
  | d+1 =>
    let c := side p flip
    (s,c) :: ((if both then [(s,!c)] else []) ++
      probes (s+1) (p ^^ y.bit s c) flip both d)

lemma agree_cons (s d : ℕ) : y.agree s (d+1) ↔
    y.bit s false = y.bit s true ∧ y.agree (s+1) d := by
  unfold agree
  constructor
  · intro h
    exact ⟨h s le_rfl (by omega),fun j lo hi => h j (by omega) (by omega)⟩
  rintro ⟨h,k⟩ j lo hi
  by_cases e : j = s
  · exact e ▸ h
  exact k j (by omega) (by omega)

lemma agree_split (s d t : ℕ) :
    y.agree s (d+t) ↔ y.agree s d ∧ y.agree (s+d) t := by
  unfold agree
  constructor
  · intro h
    exact ⟨fun j lo hi => h j lo (by omega),fun j lo hi => h j (by omega) (by omega)⟩
  rintro ⟨a,b⟩ j lo hi
  by_cases lt : j < s+d
  · exact a j lo lt
  exact b j (by omega) (by omega)

lemma index_split (s d t : ℕ) :
    y.index s (d+t) = y.index s d * 2^t + y.index (s+d) t := by
  induction d generalizing s with
  | zero => simp [index]
  | succ d ih =>
    rw [Nat.succ_add,index,index,ih]
    rw [show s + (d+1) = s+1+d by omega]
    cases h : y.bit s true <;> simp [gain,pow_add]
    ring

lemma digit_lt (s d : ℕ) (p f : Bool) : y.digit s p f d < 2^d := by
  induction d generalizing s p with
  | zero => simp [digit]
  | succ d ih =>
    have h := ih (s+1) (p ^^ y.bit s (side p f))
    rw [digit,pow_succ]
    unfold gain
    split <;> omega

/-- After the first disagreement the two passes use the same wire on
every remaining step. The two running parities stay opposite. -/
theorem locked (s d : ℕ) (p : Bool) :
    y.parity s (!p) true d = !(y.parity s p false d) ∧
    y.digit s (!p) true d = y.digit s p false d := by
  induction d generalizing s p with
  | zero => exact ⟨rfl,rfl⟩
  | succ d ih =>
    have eq : (!p ^^ y.bit s p) = !(p ^^ y.bit s p) := by
      cases y.bit s p <;> cases p <;> rfl
    have h := ih (s+1) (p ^^ y.bit s p)
    simp only [parity,digit,side,Bool.xor_true,Bool.not_not,Bool.xor_false,eq,h.1,h.2,
      and_self]

theorem detect (s d : ℕ) (p : Bool) :
    y.parity s p false d = y.parity s p true d ↔ y.agree s d := by
  induction d generalizing s p with
  | zero =>
    simp [parity,agree]
    intros
    omega
  | succ d ih =>
    rw [parity,parity,agree_cons]
    simp only [side,Bool.xor_false,Bool.xor_true]
    by_cases h : y.bit s false = y.bit s true
    · have e : y.bit s (!p) = y.bit s p := by cases p <;> simp [h]
      simp only [e,ih,h,true_and]
    have e : (p ^^ y.bit s (!p)) = !(p ^^ y.bit s p) := by
      cases p <;> cases a : y.bit s false <;> cases b : y.bit s true <;> simp_all
    rw [e,(y.locked (s+1) d _).1]
    simp [h]

theorem recover (s d : ℕ) (p f : Bool) (a : y.agree s d) :
    y.digit s p f d = y.index s d := by
  induction d generalizing s p with
  | zero => rfl
  | succ d ih =>
    obtain ⟨h,t⟩ := (y.agree_cons _ _).mp a
    have e : y.bit s (side p f) = y.bit s true := by cases side p f <;> simp [h]
    rw [digit,index]
    rw [ih _ _ t,e]

lemma probe_length (s d : ℕ) (p f both : Bool) :
    (y.probes s p f both d).length = if both then 2*d else d := by
  induction d generalizing s p with
  | zero => simp [probes]
  | succ d ih =>
    cases both <;> simp [probes,ih]
    omega

def covers (a : Trace) (s d : ℕ) :=
  ∀ j, s ≤ j → j < s+d → ∀ b, (j,b) ∈ a

lemma cover_replay (s d : ℕ) (p : Bool) :
    covers (y.probes s p false true d) s d := by
  induction d generalizing s p with
  | zero => intro j lo hi; omega
  | succ d ih =>
    intro j lo hi b
    simp only [probes,side,Bool.xor_false,if_true,List.cons_append,List.nil_append,
      List.mem_cons]
    by_cases e : j = s
    · subst j
      cases b <;> cases p <;> simp
    exact Or.inr (Or.inr (ih (s+1) _ j (by omega) (by omega) b))

theorem cover_success (s d : ℕ) (p : Bool) (a : y.agree s d) :
    covers (y.probes s p false false d ++ y.probes s p true false d) s d := by
  induction d generalizing s p with
  | zero => intro j lo hi; omega
  | succ d ih =>
    obtain ⟨h,t⟩ := (y.agree_cons _ _).mp a
    have e : y.bit s (!p) = y.bit s p := by cases p <;> simp [h]
    intro j lo hi b
    simp only [List.mem_append,probes,side,Bool.xor_false,Bool.xor_true,e,
      Bool.false_eq_true,if_false,List.nil_append,List.mem_cons]
    by_cases eq : j = s
    · subst j
      cases b <;> cases p <;> simp
    rcases List.mem_append.mp (ih _ (p ^^ y.bit s p) t j (by omega) (by omega) b) with h'|h'
    · exact Or.inl (Or.inr h')
    exact Or.inr (Or.inr h')

#print axioms locked
#print axioms detect
#print axioms recover
#print axioms cover_success
end Input
end Threshold
