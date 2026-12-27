import Std

/-!
A certificate for the complete adaptive scan in adaptive.md. Address
positions are zero based. In a pending state k pairs have been completed,
and the next address bit is waiting for comparison. Only 'gate' specifies
the machine. 'Path' counts the three wire prefixes externally for proof.
-/

namespace AdaptiveScan

inductive Wire where
  | i (k : Nat)
  | x (k : Nat)
  | v (j : Nat)

inductive State where
  | ready (k : Nat) (e : Bool)
  | pending (k : Nat) (b e : Bool)
  | done (d : Bool)

open State

def half (n k : Nat) := 2 ^ (n - (k+1))

def gate (n t : Nat) : State → Wire × (Bool → State)
  | ready k e =>
    if k < n then (.i k, fun b => pending k b e)
    else (.v (t-2*n), fun d => done (e && d))
  | pending k b e =>
    let j := t - (2*k+1)
    let B := half n k
    if j % (2*B) = b.toNat * B then
      (.x k, fun a => ready (k+1) (e && (a == b)))
    else (.v j, fun _ => pending k b e)
  | done d => (.v (t-2*n), fun _ => done d)

def legal (n : Nat) : State → Prop
  | ready k _ => k ≤ n
  | pending k _ _ => k < n
  | done _ => True

def code (n : Nat) : State → Nat
  | ready k e => 2*k + e.toNat
  | pending k b e => 2*(n+1) + 4*k + 2*b.toNat + e.toNat
  | done d => 6*n + 2 + d.toNat

theorem gate_legal (n t : Nat) (s : State) (v : Bool) (h : legal n s) :
    legal n ((gate n t s).2 v) := by
  cases s with
  | ready k e => simp only [gate]; split <;> simp [legal, *]
  | pending k b e =>
    simp only [gate]
    split <;> simp only [legal] at * <;> omega
  | done d => trivial

theorem width (n : Nat) (s : State) (h : legal n s) : code n s < 6*n+4 := by
  cases s with
  | ready k e => cases e <;> simp [legal, code] at * <;> omega
  | pending k b e => cases b <;> cases e <;> simp [legal, code] at * <;> omega
  | done d => cases d <;> simp [code] <;> omega

theorem injective (n : Nat) (s s' : State) (h : legal n s) (h' : legal n s')
    (he : code n s = code n s') : s = s' := by
  cases s
  case' ready k e => cases e
  case' pending k b e => cases b <;> cases e
  case' done d => cases d
  all_goals
    cases s'
    case' ready l f => cases f
    case' pending l d f => cases d <;> cases f
    case' done a => cases a
  all_goals simp [legal, code] at * <;> omega

/-- The three counters are proof indices. An extension is allowed only
when the wire specified by the gate is the very next wire of its type.
The gate also specifies the successors for both possible bit values. -/
inductive Path (n : Nat) (z : Wire → Bool) :
    Nat → State → Nat → Nat → Nat → Prop where
  | start : Path n z 0 (ready 0 true) 0 0 0
  | addr {t s a c j f} (p : Path n z t s a c j)
      (h : gate n t s = (.i a, f)) :
      Path n z (t+1) (f (z (.i a))) (a+1) c j
  | other {t s a c j f} (p : Path n z t s a c j)
      (h : gate n t s = (.x c, f)) :
      Path n z (t+1) (f (z (.x c))) a (c+1) j
  | cell {t s a c j f} (p : Path n z t s a c j)
      (h : gate n t s = (.v j, f)) :
      Path n z (t+1) (f (z (.v j))) a c (j+1)

def pos (n : Nat) (z : Wire → Bool) : Nat → Nat
  | 0 => 0
  | k+1 => pos n z k + (z (.i k)).toNat * half n k

def equal (z : Wire → Bool) : Nat → Bool
  | 0 => true
  | k+1 => equal z k && (z (.x k) == z (.i k))

theorem compares (z : Wire → Bool) (k : Nat) :
    equal z k = true ↔ ∀ j < k, z (.x j) = z (.i j) := by
  induction k with
  | zero => simp [equal]
  | succ k ih =>
    simp only [equal, Bool.and_eq_true, beq_iff_eq, ih]
    constructor
    · rintro ⟨pre, last⟩ j hj
      by_cases h : j = k
      · rwa [h]
      exact pre j (by omega)
    · intro h
      exact ⟨fun j hj => h j (by omega), h k (by omega)⟩

theorem scale {k n : Nat} (hk : k < n) :
    2 ^ (n-k) = 2 * half n k := by
  unfold half
  rw [show n-k = n-(k+1)+1 by omega, Nat.pow_succ, Nat.mul_comm]

theorem block (n : Nat) (z : Wire → Bool) (k : Nat) (h : k ≤ n) :
    2^(n-k) ∣ pos n z k ∧ pos n z k + 2^(n-k) ≤ 2^n := by
  induction k with
  | zero => simp [pos]
  | succ k ih =>
    obtain ⟨dvd, size⟩ := ih (by omega)
    rw [scale (show k < n by omega)] at dvd size
    rw [pos]
    change half n k ∣ _ ∧ _ + half n k ≤ _
    constructor
    · exact Nat.dvd_add (Nat.dvd_trans (Nat.dvd_mul_left _ 2) dvd) (Nat.dvd_mul_left _ _)
    · cases (z (.i k)) <;> simp <;> omega

/-- Starting at a parent boundary, exactly b.toNat * B table reads
precede the comparison. No move can consume an earlier address bit. -/
theorem route {n k p : Nat} {b e : Bool} {z : Wire → Bool}
    (hp : 2 * half n k ∣ p)
    (pre : Path n z (2*k+1+p) (pending k b e) (k+1) k p) :
    Path n z (2*(k+1)+(p + b.toNat * half n k))
      (ready (k+1) (e && (z (.x k) == b))) (k+1) (k+1) (p + b.toNat * half n k) := by
  let B := half n k
  let stop := b.toNat * B
  have small : stop < 2*B := by
    have hb : 0 < B := Nat.pow_pos (by decide : 0 < 2)
    unfold stop
    cases b <;> simp <;> omega
  have residue (u : Nat) (hu : u ≤ stop) :
      (p + u) % (2*B) = u := by
    rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd hp, Nat.zero_add,
      Nat.mod_eq_of_lt (show u < 2 * B by omega), Nat.mod_eq_of_lt (show u < 2 * B by omega)]
  have waiting (u : Nat) (hu : u ≤ stop) :
      Path n z (2*k+1+(p+u)) (pending k b e) (k+1) k (p+u) := by
    induction u with
    | zero => exact pre
    | succ u ih =>
      have ne : (p+u) % (2 * half n k) ≠ b.toNat * half n k := by
        change (p+u) % (2*B) ≠ stop
        rw [residue u (by omega)]
        omega
      exact Path.cell (f := fun _ => pending k b e) (ih (by omega))
        (by simp [gate, Nat.add_sub_cancel_left, ne])
  have routed := Path.other (f := fun a => ready (k+1) (e && (a == b)))
    (waiting stop (Nat.le_refl _)) (by
      have atStop : (p+stop) % (2 * half n k) = b.toNat * half n k :=
        residue stop (Nat.le_refl _)
      simp [gate, Nat.add_sub_cancel_left, atStop])
  rw [show 2*k+1+(p+stop)+1 = 2*(k+1)+(p+stop) by omega] at routed
  exact routed

theorem readyPrefix (n : Nat) (z : Wire → Bool) (k : Nat) (hk : k ≤ n) :
    Path n z (2*k + pos n z k) (ready k (equal z k)) k k (pos n z k) := by
  induction k with
  | zero => exact Path.start
  | succ k ih =>
    have lt : k < n := hk
    have hp := (block n z k (by omega)).1
    rw [scale lt] at hp
    have first := Path.addr (f := fun b => pending k b (equal z k))
      (ih (by omega)) (by simp [gate, lt])
    rw [show 2*k+pos n z k+1 = 2*k+1+pos n z k by omega] at first
    exact route hp first

/-- Exactly the requested value, followed by the remaining table reads.
The path ends with both address counters at n and the table counter at 2^n. -/
theorem complete (n : Nat) (z : Wire → Bool) :
    Path n z (2*n+2^n)
      (done (equal z n && z (.v (pos n z n)))) n n (2^n) := by
  let j := pos n z n
  let d := equal z n && z (.v j)
  have room : j + 1 ≤ 2^n := by
    simpa [j] using (block n z n (Nat.le_refl _)).2
  have hit : Path n z (2*n+j+1) (done d) n n (j+1) :=
    Path.cell (f := fun v => done (equal z n && v))
      (readyPrefix n z n (Nat.le_refl _)) (by simp [gate, Nat.add_sub_cancel_left])
  have rest (u : Nat) : Path n z (2*n+(j+1+u)) (done d) n n (j+1+u) := by
    induction u with
    | zero => exact hit
    | succ u ih =>
      exact Path.cell (f := fun _ => done d) ih (by simp [gate, Nat.add_sub_cancel_left])
  have final := rest (2^n - (j+1))
  rw [Nat.add_sub_of_le room] at final
  exact final

/-- Reading the prescribed input in the layered machine. -/
def state (n : Nat) (z : Wire → Bool) : Nat → State
  | 0 => ready 0 true
  | t+1 =>
    let g := gate n t (state n z t)
    g.2 (z g.1)

theorem follows {n t a c j : Nat} {z : Wire → Bool} {s : State}
    (p : Path n z t s a c j) : state n z t = s := by
  induction p with
  | start => rfl
  | addr _ h ih | other _ h ih | cell _ h ih => simp [state, ih, h]

theorem reachable (n : Nat) (z : Wire → Bool) (t : Nat) :
    legal n (state n z t) := by
  induction t with
  | zero => exact Nat.zero_le n
  | succ t ih => exact gate_legal n t (state n z t) _ ih

theorem exact_output (n : Nat) (z : Wire → Bool) :
    state n z (2*n+2^n) =
      done (if ∀ j < n, z (.x j) = z (.i j) then z (.v (pos n z n)) else false) := by
  rw [follows (complete n z)]
  by_cases h : ∀ j < n, z (.x j) = z (.i j)
  · rw [if_pos h, (compares z n).mpr h, Bool.true_and]
  · have he : equal z n = false := by
      cases h' : equal z n with
      | false => rfl
      | true => exact False.elim (h ((compares z n).mp h'))
    rw [if_neg h, he, Bool.false_and]

#print axioms width
#print axioms injective
#print axioms reachable
#print axioms complete
#print axioms exact_output

end AdaptiveScan
