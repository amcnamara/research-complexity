import Mathlib.Data.Nat.Log
import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Ring

/-!
The fixed-count reconstruction and decision enter as hypotheses. The
integer thresholds and the saturation of a finite tape are checked here.
-/
namespace Startup

def count (n : ℕ) := Nat.sqrt (Nat.clog 2 (n+1) - 1) + 1
def start (k : ℕ) := 2 ^ ((k-1)^2)

theorem ceiling (n j : ℕ) (hn : 0 < n) :
    count n ≤ j ↔ Nat.clog 2 (n+1) ≤ j^2 := by
  have h := Nat.clog_pos (b := 2) (n := n+1) (by decide) (by omega)
  rw [count, Nat.succ_le_iff, Nat.sqrt_lt']
  omega

theorem upper (n j : ℕ) (hn : 0 < n) : count n ≤ j ↔ n < 2 ^ (j^2) := by
  rw [ceiling n j hn, ← Nat.le_pow_iff_clog_le (by decide : 1 < 2)]
  omega

theorem lower (n k : ℕ) (hn : 0 < n) (hk : 0 < k) :
    k ≤ count n ↔ start k ≤ n := by
  have u := upper n (k-1) hn
  unfold start
  omega

def size (q k : ℕ) :=
  let s := 2*k
  let u := s*q
  let g := 2^(q+1)
  (1+u)*(s^2*g^2) + 3*u*g^s

lemma envelope (q k : ℕ) (hq : 0 < q) (hk : 0 < k) :
    size q k ≤ 2 ^ ((10*q+6)*k) := by
  let s := 2*k
  let u := s*q
  let g := 2^(q+1)
  have pos : 2 ≤ s := by unfold s; omega
  have kq : k ≤ q*k := Nat.le_mul_of_pos_left k hq
  have base : q*k < 2^(q*k) := Nat.lt_two_pow_self
  have lin : 1+u+3*u ≤ 2^(q*k+4) := by
    have eq : u = 2*(q*k) := by unfold u s; ring
    rw [Nat.pow_add, eq]
    omega
  have sq : s^2 ≤ 2^((q*k+1)*2) := by
    rw [Nat.pow_mul]
    apply Nat.pow_le_pow_left
    rw [Nat.pow_succ]
    unfold s
    omega
  have last : g^s ≤ 2^(4*(q*k)) := by
    unfold g
    rw [← Nat.pow_mul]
    apply Nat.pow_le_pow_right (by decide)
    calc
      (q+1)*s = 2*(q*k)+2*k := by unfold s; ring
      _ ≤ 4*(q*k) := by omega
  have cmp : g^2 ≤ g^s := Nat.pow_le_pow_right (by unfold g; exact Nat.pow_pos (by decide)) pos
  have pad : g^s ≤ s^2*g^s := Nat.le_mul_of_pos_left _ (Nat.pow_pos (by omega))
  calc
    size q k ≤ (1+u)*(s^2*g^s) + 3*u*(s^2*g^s) :=
      Nat.add_le_add (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ cmp))
        (Nat.mul_le_mul_left _ pad)
    _ = (1+u+3*u)*(s^2*g^s) := (Nat.add_mul _ _ _).symm
    _ ≤ 2^(q*k+4)*(2^((q*k+1)*2)*2^(4*(q*k))) :=
      Nat.mul_le_mul lin (Nat.mul_le_mul sq last)
    _ ≤ 2 ^ ((10*q+6)*k) := by
      rw [← Nat.pow_add, ← Nat.pow_add, Nat.add_mul (10*q) 6 k, Nat.mul_assoc 10]
      exact Nat.pow_le_pow_right (by decide) (by omega)

theorem beyond (q n : ℕ) (hq : 0 < q) (hn : 0 < n) (hk : 10*q+8 ≤ count n) :
    size q (count n) < n := by
  let k := count n
  change 10*q+8 ≤ k at hk
  have pos : 0 < k := by omega
  have gap : (10*q+6)*k < (k-1)^2 := by
    have mult := Nat.mul_le_mul_right k (show 10*q+6 ≤ k-2 by omega)
    rw [Nat.sub_mul] at mult
    rw [pow_two, Nat.sub_mul, Nat.mul_sub, Nat.mul_one, Nat.one_mul]
    have enough := Nat.mul_le_mul_right k (show 2 ≤ k by omega)
    omega
  exact Nat.lt_of_lt_of_le
    (Nat.lt_of_le_of_lt (envelope q k hq pos) (Nat.pow_lt_pow_right (by decide) gap))
    ((lower n k hn pos).mp le_rfl)

def every (W : ℕ → ℕ → Prop) := ∀ k, 0 < k → ∃ n, 0 < n ∧ W n k

-- The cutoff only promises a failed count at or below B in the
-- negative case. A single k attainable at some size need not stabilize
-- to yes. To force a large witness use a larger *count* first.
theorem tail (W : ℕ → ℕ → Prop) (q B : ℕ) (hq : 0 < q)
    (capacity : ∀ n k, W n k → k ≤ n)
    (down : ∀ n k j, 0 < j → j ≤ k → W n k → W n j)
    (stable : ∀ k, 0 < k → ∀ m n, size q k ≤ m → size q k ≤ n → W m k → W n k)
    (bound : ¬ every W → ∃ j, 0 < j ∧ j ≤ B ∧ ∀ n, 0 < n → ¬ W n j)
    (n : ℕ) (hn : 0 < n) (big : start (max (10*q+8) B) ≤ n) :
    W n (count n) ↔ every W := by
  have hi := (lower n (max (10*q+8) B) hn (by omega)).mpr big
  have hk : 0 < count n := by omega
  constructor
  · intro atN
    by_contra no
    obtain ⟨j, hj, small, fails⟩ := bound no
    exact fails n hn (down n (count n) j hj (by omega) atN)
  · intro all
    have less := beyond q n hq hn (by omega)
    obtain ⟨m, _, witness⟩ := all (max n (count n)) (by omega)
    have many := capacity _ _ witness
    exact stable (count n) hk m n (by omega) less.le
      (down m _ _ hk (by omega) witness)

-- One action per input mark. Testing the terminal tag on the physical
-- cell implements the branch without computing a numerical comparison.
def tick {N : ℕ} (i : Fin (N+1)) : Fin (N+1) :=
  if h : i.val < N then ⟨i.val+1, Nat.succ_lt_succ h⟩ else i

def walk (N : ℕ) : ℕ → Fin (N+1)
  | 0 => 0
  | n+1 => tick (walk N n)

theorem position (N n : ℕ) : (walk N n).val = min n N := by
  induction n with
  | zero => simp [walk]
  | succ n ih =>
    rw [walk, tick]
    split
    · dsimp only
      omega
    · omega

def tape (answer : ℕ → Prop) (last : Prop) {N : ℕ} (i : Fin (N+1)) :=
  if i.val < N then answer i.val else last

theorem scan (N : ℕ) (answer : ℕ → Prop) (last : Prop)
    (constant : ∀ n, 0 < n → N ≤ n → (answer n ↔ last))
    (n : ℕ) (hn : 0 < n) :
    tape answer last (walk N n) ↔ answer n := by
  rw [tape, position]
  split
  · rw [Nat.min_eq_left (show n ≤ N by omega)]
  · exact (constant n hn (by omega)).symm

#print axioms ceiling
#print axioms lower
#print axioms envelope
#print axioms beyond
#print axioms tail
#print axioms position
#print axioms scan
end Startup
