import Mathlib.Data.Nat.Log

/-! Alternating requested bits on a chain. The premise on producer i is only
monotonicity when the earlier NOT inputs agree. The output premise excludes
an unchanged word on a step where a required bit falls. -/
namespace Alternation

def code (x : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | n+1 => 2 * code x n + (x n).toNat

theorem rangeCode (x : ℕ → Bool) (n : ℕ) : code x n < 2^n := by
  induction n with
  | zero => simp [code]
  | succ n ih =>
    rw [code, Nat.pow_succ]
    have := (x n).toNat_le
    omega

def Agree (x y : ℕ → Bool) (n : ℕ) := ∀ i < n, x i = y i

def Serial (x y : ℕ → Bool) (n : ℕ) :=
  ∀ i < n, Agree x y i → (x i).toNat ≤ (y i).toNat

theorem lex {x y : ℕ → Bool} {n : ℕ} (h : Serial x y n) :
    code x n < code y n ∨ (code x n = code y n ∧ Agree x y n) := by
  induction n with
  | zero => exact .inr ⟨rfl, fun i hi => by omega⟩
  | succ n ih =>
    rw [code, code]
    rcases ih (fun i hi => h i (by omega)) with lt | ⟨eq, same⟩
    · have := (x n).toNat_le
      left
      omega
    · have le := h n (by omega) same
      by_cases e : x n = y n
      · right
        refine ⟨by rw [eq, e], ?_⟩
        intro i hi
        rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with il | rfl
        · exact same i il
        · exact e
      · left
        cases ex : x n <;> cases ey : y n <;> simp [ex, ey] at e le ⊢
        omega

/-- A is the even-block circuit, B the odd-block circuit. At the start
of an even block the outputs are (0,1), so B drops on the next step. -/
def due (A B : Bool) (i : ℕ) : ℕ :=
  if i % 2 = 0 then B.toNat else A.toNat

def count (both : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | t+1 => count both t + (both t).toNat

/-- For the pair, an unchanged word forces double rejection on the source
of this step. This permits arbitrary answers on the unassigned piece. -/
theorem overlap (d j : ℕ) (x : ℕ → ℕ → Bool) (both : ℕ → Bool)
    (mono : ∀ i < d, Serial (x i) (x (i+1)) j)
    (flat : ∀ i < d, Agree (x i) (x (i+1)) j → both i = true) :
    d + 1 ≤ 2^j + count both d := by
  have growth (t : ℕ) (ht : t ≤ d) :
      t ≤ code (x t) j + count both t := by
    induction t with
    | zero => exact Nat.zero_le _
    | succ t ih =>
      specialize ih (by omega)
      rw [count]
      rcases lex (mono t ht) with lt | ⟨eq, same⟩
      · omega
      · rw [flat t ht same]
        simp only [Bool.toNat_true]
        omega
  have := growth d le_rfl
  have := rangeCode (x d) j
  omega

theorem necessary (m j : ℕ) (A B : Bool) (x : ℕ → ℕ → Bool)
    (mono : ∀ i < 2*m, Serial (x i) (x (i+1)) j)
    (drops : ∀ i < 2*m, Agree (x i) (x (i+1)) j → due A B i = 0) :
    (A.toNat + B.toNat)*m + 1 ≤ 2^j := by
  have step (i : ℕ) (hi : i < 2*m) :
      code (x i) j + due A B i ≤ code (x (i+1)) j := by
    rcases lex (mono i hi) with h | ⟨h, he⟩
    · have bound : due A B i ≤ 1 := by
        unfold due
        split
        · exact B.toNat_le
        · exact A.toNat_le
      omega
    · rw [drops i hi he, Nat.add_zero, h]
  have pairs (t : ℕ) (ht : t ≤ m) :
      (A.toNat + B.toNat)*t ≤ code (x (2*t)) j := by
    induction t with
    | zero => simp
    | succ t ih =>
      have a := step (2*t) (by omega)
      have b := step (2*t+1) (by omega)
      rw [due, if_pos (by omega)] at a
      rw [due, if_neg (by omega)] at b
      rw [Nat.mul_succ, show 2*(t+1) = 2*t+1+1 by omega]
      specialize ih (by omega)
      omega
  have := pairs m le_rfl
  have := rangeCode (x (2*m)) j
  omega

theorem clogUpper {n t : ℕ} (h : n ≤ 2^t) : Nat.clog 2 n ≤ t := by
  have c := Nat.clog_mono_right 2 h
  rwa [Nat.clog_pow 2 t (by decide)] at c

theorem extra (m : ℕ) (hm : 1 ≤ m) :
    Nat.clog 2 (2*m+1) = Nat.clog 2 (m+1) + 1 := by
  have up := Nat.le_pow_clog (b := 2) (by decide) (m+1)
  apply Nat.le_antisymm
  · apply clogUpper
    rw [Nat.pow_succ]
    omega
  · have lo := Nat.le_pow_clog (b := 2) (by decide) (2*m+1)
    cases e : Nat.clog 2 (2*m+1) with
    | zero =>
      rw [e, Nat.pow_zero] at lo
      omega
    | succ n =>
      rw [e, Nat.pow_succ] at lo
      exact Nat.succ_le_succ (clogUpper (by omega))

theorem splitCap (v D : ℕ) (hv : 1000000 ≤ v) (hd : 10000*D ≤ 9*v) :
    Nat.clog 2 (2*((D+2)/8)+1) + 16 ≤ Nat.clog 2 (16*v) := by
  have n : 2^16 ≤ 16*v := by omega
  have hn := clogUpper (t := Nat.clog 2 (16*v))
      (n.trans (Nat.le_pow_clog (b := 2) (by decide) (16*v)))
  rw [Nat.clog_pow 2 16 (by decide)] at hn
  have cap := Nat.le_pow_clog (b := 2) (by decide) (16*v)
  have decomp : 2 ^ Nat.clog 2 (16*v) =
      2 ^ (Nat.clog 2 (16*v)-16) * 2 ^ 16 := by
    rw [← Nat.pow_add, Nat.sub_add_cancel hn]
  rw [decomp] at cap
  have h : 2*((D+2)/8)+1 ≤ 2 ^ (Nat.clog 2 (16*v)-16) := by omega
  have := clogUpper h
  omega

#print axioms necessary
#print axioms overlap
#print axioms extra
#print axioms splitCap
end Alternation
