import Std

/- The two nonuniform estimates in bounds.md and data.md.
   Word indices use a fixed enumeration by length, so the legal indices at
   scale n form [0, words n). A single index suffices for blank absence. -/
namespace ProofLength

def Clean (words : Nat → Nat) (ok : Nat → Nat → Prop) (n : Nat) : Prop :=
  ∀ i, i < words n → ∀ t, t ≤ n → ok i t

theorem cleanDown {words : Nat → Nat} {ok : Nat → Nat → Prop}
    (grow : ∀ a b, a ≤ b → words a ≤ words b) {a b : Nat} (hle : a ≤ b)
    (h : Clean words ok b) : Clean words ok a :=
  fun i hi t ht => h i (Nat.lt_of_lt_of_le hi (grow a b hle)) t (Nat.le_trans ht hle)

def peak (f : Nat → Nat) : Nat → Nat
  | 0 => f 0
  | n+1 => max (peak f n) (f (n+1))

theorem belowPeak {f : Nat → Nat} {m n : Nat} (h : m ≤ n) : f m ≤ peak f n := by
  induction n with
  | zero =>
    have : m = 0 := by omega
    subst m
    exact Nat.le_refl _
  | succ n ih =>
    by_cases e : m = n+1
    · subst m
      exact Nat.le_max_right _ _
    · exact Nat.le_trans (ih (by omega)) (Nat.le_max_left _ _)

-- A word of length r is written as unary r, a separator, and r data bits.
def batch (length : Nat → Nat) : Nat → Nat
  | 0 => 2 * length 0 + 1
  | n+1 => batch length n + (2 * length (n+1) + 1)

theorem batchBound {length : Nat → Nat} {n top : Nat}
    (h : ∀ t, t ≤ n → length t ≤ top) :
    batch length n ≤ (n+1) * (2*top+1) := by
  induction n with
  | zero =>
    rw [batch, Nat.one_mul]
    have := h 0 (by omega)
    omega
  | succ n ih =>
    rw [batch, Nat.succ_mul (n+1) (2*top+1)]
    have before := ih (fun t ht => h t (by omega))
    have last := h (n+1) (by omega)
    omega

/-- cost n i t is the shortest proof length for the reflected formula,
    totalized arbitrarily when no proof exists. Only a globally clean
    description receives a short-proof guarantee in the hypothesis. -/
theorem allCleanBatches (words : Nat → Nat) (ok : Nat → Nat → Prop)
    (cost : Nat → Nat → Nat → Nat)
    (grow : ∀ a b, a ≤ b → words a ≤ words b)
    (global : (∀ n, Clean words ok n) →
      ∃ a h : Nat, ∀ n i, i < words n → ∀ t, t ≤ n → cost n i t ≤ a * (n+2)^h) :
    ∃ a h : Nat, ∀ n, Clean words ok n → ∀ i, i < words n →
      batch (cost n i) n ≤ (n+1) * (2*(a*(n+2)^h)+1) := by
  by_cases hc : ∀ n, Clean words ok n
  · obtain ⟨a, h, short⟩ := global hc
    exact ⟨a, h, fun n _ i hi => batchBound (short n i hi)⟩
  · obtain ⟨v, bad⟩ := Classical.not_forall.mp hc
    let row (n i : Nat) := peak (cost n i) n
    let level (n : Nat) := peak (row n) (words n)
    refine ⟨peak level v, 0, ?_⟩
    intro n hn i hi
    have nv : n ≤ v := by
      by_cases h : v ≤ n
      · exact (bad (cleanDown grow h hn)).elim
      · omega
    apply batchBound
    intro t ht
    rw [Nat.pow_zero, Nat.mul_one]
    exact Nat.le_trans (belowPeak (f := cost n i) ht)
      (Nat.le_trans (belowPeak (f := row n) (Nat.le_of_lt hi))
        (belowPeak (f := level) nv))

-- At the true query n = s, a forced delay already bounds the simulated halt.
theorem delayBoundsHalt {s a h : Nat}
    (clock : (s+2)^(s+1) ≤ a * (s+2)^h) : s ≤ a+h := by
  by_cases le : s ≤ a+h
  · exact le
  have pos : 0 < s+2 := by omega
  have lower := Nat.mul_lt_mul_of_pos_right (show a < s+2 by omega)
    (Nat.pow_pos (n := h) pos)
  rw [Nat.mul_comm (s+2) _, ← Nat.pow_succ] at lower
  have upper := Nat.pow_le_pow_right pos (show h+1 ≤ s+1 by omega)
  exact (Nat.lt_irrefl _ (Nat.lt_of_lt_of_le lower (Nat.le_trans upper clock))).elim

def stopTime (s : Nat) := 2*(s+1) + (2*(s+1)+1) * 2^(s+1)

theorem lateStop (s : Nat) : s < stopTime s ∧ 2^(s+1) ≤ stopTime s := by
  have := Nat.le_mul_of_pos_left (2^(s+1)) (show 0 < 2*(s+1)+1 by omega)
  unfold stopTime
  omega

-- Every proof of the tag at n=s on the halting slice uses G.
-- The assumed row cost below omits even the additional zero name.
theorem truthTableClock {s digits bits a h : Nat}
    (log : s+2 ≤ 2^digits)
    (rows : 2^((s+1)*digits) ≤ bits)
    (time : bits ≤ a * (s+2)^h) : s ≤ a+h := by
  rw [Nat.mul_comm (s+1) digits, Nat.pow_mul] at rows
  exact delayBoundsHalt
    (Nat.le_trans (Nat.pow_le_pow_left log (s+1)) (Nat.le_trans rows time))

-- Check the two quantifiers in the clean-bound argument at the level of
-- Boolean relations. The same word i gets every pointwise certificate.
theorem pointwiseProofs {α : Type} (proves : Nat → Nat → α → Prop)
    (ok : Nat → Nat → Prop)
    (exactOutput : ∀ i t, (∃ y, proves i t y) ↔ ok i t)
    (i n : Nat) :
    (∃ y : Nat → α, ∀ t, t ≤ n → proves i t (y t)) ↔
      (∀ t, t ≤ n → ok i t) := by
  constructor
  · rintro ⟨y, hy⟩ t ht
    exact (exactOutput i t).mp ⟨y t, hy t ht⟩
  · intro good
    let proof (t : Nat) := (exactOutput i (min t n)).mpr
      (good (min t n) (Nat.min_le_right t n))
    refine ⟨fun t => Classical.choose (proof t), ?_⟩
    intro t ht
    have claim := Classical.choose_spec (proof t)
    exact (show proves i (min t n) (Classical.choose (proof t)) from claim) |>
      fun h => (congrArg (fun a => proves i a (Classical.choose (proof t)))
        (Nat.min_eq_left ht)).mp h

#print axioms pointwiseProofs
#print axioms lateStop
#print axioms truthTableClock
#print axioms cleanDown
#print axioms batchBound
#print axioms allCleanBatches
#print axioms delayBoundsHalt
end ProofLength
