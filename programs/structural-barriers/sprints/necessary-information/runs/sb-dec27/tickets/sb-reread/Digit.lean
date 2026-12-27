import Layout

/-!
Operational proof for a digit of c bits with child block size B.
The gate uses C (precomputed address count), t (current layer)
and the current mode. It has no p, j or counters as arguments.
A path counts address reads within this digit and the absolute
table prefix. The relation checks the wire at every single layer.
-/

namespace DigitScan

inductive Mode
  | trial (ok : Bool)
  | fill
  | exit

inductive Action
  | probe (u : ℕ) (branch : Bool → Mode)
  | skip (cell : ℕ) (after : Mode)
  | pad (after : Mode)
  | stop

def r (c : ℕ) := 2^c-1
def bit (c j u : ℕ) := j.testBit (c-1-u)
def ready := Mode.trial true
def doneOr (v P : ℕ) := if v = P then Mode.exit else Mode.fill
def nextOr (k c : ℕ) := if k = r c then Mode.exit else ready

def decideStep (c k u : ℕ) (ok : Bool) : Mode :=
  if u+1 < c then .trial ok else
  if ok then doneOr ((k+1)*c) (cost c) else ready

def gate (C B c t : ℕ) (m : Mode) : Action :=
  let e := (t-C) % (2^c*B)
  match m with
  | .trial ok =>
    let k := e / (B+c)
    let u := e % (B+c)
    if u < c then
      .probe u (fun b => decideStep c k u (ok && (b == bit c k u)))
    else
      .skip (t-C-(k+1)*c) (if u+1 = B+c then nextOr (k+1) c else ready)
  | .fill => .pad (doneOr (e % B + 1) (cost c))
  | .exit => .stop

/-- The second and third indices at either end are address probes
and consumed table cells. Pad reads one address wire and ignores it.
A skipped table wire must be the next unread wire and is discarded. -/
inductive Path (C B c j : ℕ) : Mode → ℕ → ℕ → Mode → ℕ → ℕ → Prop
  | refl {m v z} : Path C B c j m v z m v z
  | probe {m v z u f} (h : gate C B c (C+v+z) m = .probe u f) (hu : u < c) :
      Path C B c j m v z (f (bit c j u)) (v+1) z
  | skip {m v z a} (h : gate C B c (C+v+z) m = .skip z a) :
      Path C B c j m v z a v (z+1)
  | pad {v z a} (h : gate C B c (C+v+z) .fill = .pad a) :
      Path C B c j .fill v z a (v+1) z
  | trans {m v z s w x a i y}
      (h : Path C B c j m v z s w x) (k : Path C B c j s w x a i y) :
      Path C B c j m v z a i y

def equalSoFar (c j k : ℕ) : ℕ → Bool
  | 0 => true
  | u+1 => equalSoFar c j k u && (bit c j u == bit c k u)

theorem prefix_eq (c j k u : ℕ) :
    equalSoFar c j k u = true ↔ ∀ i < u, bit c j i = bit c k i := by
  induction u with
  | zero => simp [equalSoFar]
  | succ u ih =>
    rw [equalSoFar,Bool.and_eq_true,ih,beq_iff_eq]
    constructor
    · rintro ⟨h,e⟩ i hi
      by_cases a : i = u
      · exact a.symm ▸ e
      exact h i (by omega)
    · intro h
      exact ⟨fun i hi => h i (by omega),h u (by omega)⟩

theorem completed {c j k : ℕ} (hj : j < 2^c) (hk : k < 2^c) :
    equalSoFar c j k c = true ↔ j = k := by
  rw [prefix_eq]
  refine ⟨?_,by rintro rfl _ _; rfl⟩
  intro h
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < c
  · have e := h (c-1-i) (by omega)
    unfold bit at e
    rwa [show c-1-(c-1-i) = i by omega] at e
  · have le : 2^c ≤ 2^i := Nat.pow_le_pow_right (by decide) (by omega)
    rw [Nat.testBit_lt_two_pow (hj.trans_le le),Nat.testBit_lt_two_pow (hk.trans_le le)]

variable {C B c p j k : ℕ}

structure Fit (B c p : ℕ) : Prop where
  bits : 0 < c
  room : cost c ≤ B
  origin : 2^c*B ∣ p

theorem Fit.block (h : Fit B c p) : 0 < B := by
  have a : 2^1 ≤ 2^c := Nat.pow_le_pow_right (by decide) h.bits
  exact (Nat.mul_pos (by omega : 0 < 2^c-1) h.bits).trans_le h.room

theorem Fit.elapsed (h : Fit B c p) {v : ℕ} (hv : v < r c * (B+c)) :
    (p+v) % (2^c*B) = v := by
  have eq : 2^c*B = r c*B + B := by
    rw [← Nat.succ_mul]
    have a : 0 < 2^c := Nat.pow_pos (by decide)
    rw [show (r c).succ = 2^c by unfold r; omega]
  have le : r c*c ≤ B := h.room
  rw [Nat.mul_add] at hv
  have limit : v < 2^c*B := by omega
  obtain ⟨z,e⟩ := h.origin
  rw [e,Nat.mul_add_mod,Nat.mod_eq_of_lt limit]

theorem Fit.clock (h : Fit B c p) (hk : k < r c) {u : ℕ} (hu : u < B+c) :
    let e := (p+(k*(B+c)+u)) % (2^c*B)
    e / (B+c) = k ∧ e % (B+c) = u := by
  have lt : k*(B+c)+u < r c * (B+c) := by
    have b := Nat.mul_le_mul_right (B+c) hk
    rw [Nat.succ_mul] at b
    omega
  dsimp
  rw [h.elapsed lt,Nat.mul_comm k,Nat.mul_add_div (by omega : 0 < B+c),
    Nat.div_eq_of_lt hu,Nat.mul_add_mod,Nat.mod_eq_of_lt hu,Nat.add_zero]
  exact ⟨rfl,rfl⟩

theorem probe_step (h : Fit B c p) (hk : k < r c) {u : ℕ} (hu : u < c) :
    Path C B c j (.trial (equalSoFar c j k u)) (k*c+u) (p+k*B)
      (decideStep c k u (equalSoFar c j k (u+1))) (k*c+u+1) (p+k*B) := by
  have pair := h.clock hk (show u < B+c by omega)
  have eq : C+(k*c+u)+(p+k*B)-C = p+(k*(B+c)+u) := by
    rw [Nat.add_assoc C, Nat.add_sub_cancel_left]
    ring
  let f := fun b => decideStep c k u (equalSoFar c j k u && (b == bit c k u))
  apply Path.probe (f := f) _ hu
  simp only [gate,eq,pair.1,pair.2,if_pos hu,f]

theorem trial_prefix (h : Fit B c p) (hk : k < r c) {u : ℕ} (hu : u < c) :
    Path C B c j ready (k*c) (p+k*B)
      (.trial (equalSoFar c j k u)) (k*c+u) (p+k*B) := by
  induction u with
  | zero => exact .refl
  | succ u ih =>
    have h1 := ih (by omega)
    have h2 := probe_step (C := C) (j := j) h hk (show u < c by omega)
    rw [decideStep, if_pos hu] at h2
    exact h1.trans h2

theorem one_trial (h : Fit B c p) (hk : k < r c) (hj : j < 2^c) :
    Path C B c j ready (k*c) (p+k*B)
      (if j = k then doneOr ((k+1)*c) (cost c) else ready) ((k+1)*c) (p+k*B) := by
  have pos := h.bits
  have hu : c-1 < c := by omega
  have a := trial_prefix (C := C) (j := j) h hk hu
  have b := probe_step (C := C) (j := j) h hk hu
  have lt : k < 2^c := by unfold r at hk; omega
  rw [decideStep, Nat.sub_add_cancel pos, if_neg (Nat.lt_irrefl _),
    if_congr (completed hj lt) rfl rfl, Nat.add_assoc (k*c), Nat.sub_add_cancel pos,
    ← Nat.succ_mul] at b
  exact a.trans b

def skipMode (B c k v : ℕ) := if v = B then nextOr (k+1) c else ready

theorem skip_through (h : Fit B c p) (hk : k < r c) {v : ℕ} (hv : v ≤ B) :
    Path C B c j ready ((k+1)*c) (p+k*B)
      (skipMode B c k v) ((k+1)*c) (p+k*B+v) := by
  induction v with
  | zero =>
    rw [skipMode, if_neg h.block.ne]
    exact .refl
  | succ v ih =>
    have a := ih (by omega)
    rw [skipMode,if_neg (show v ≠ B by omega)] at a
    apply a.trans
    apply Path.skip
    have pair := h.clock hk (show c+v < B+c by omega)
    have eq : C+(k+1)*c+(p+k*B+v)-C = p+(k*(B+c)+(c+v)) := by
      rw [Nat.add_assoc C, Nat.add_sub_cancel_left]
      ring
    have cell : p+(k*(B+c)+(c+v))-(k+1)*c = p+k*B+v := by
      rw [Nat.mul_add,Nat.succ_mul]; omega
    simp only [gate,ready,eq,pair.1,pair.2,if_neg (show ¬ c+v < c by omega),cell,
      skipMode,show c+v+1 = B+c ↔ v+1 = B by omega]

theorem skips (h : Fit B c p) (hk : k < r c) :
    Path C B c j ready ((k+1)*c) (p+k*B)
      (nextOr (k+1) c) ((k+1)*c) (p+(k+1)*B) := by
  have a := skip_through (C := C) (j := j) h hk (le_refl B)
  rw [skipMode,if_pos rfl,Nat.add_assoc p,← Nat.succ_mul] at a
  exact a

theorem before (h : Fit B c p) (hj : j < 2^c) (hk : k ≤ j) :
    Path C B c j ready 0 p (nextOr k c) (k*c) (p+k*B) := by
  induction k with
  | zero =>
    have pos := h.bits
    have two : 2^1 ≤ 2^c := Nat.pow_le_pow_right (by decide) pos
    rw [nextOr,if_neg (show 0 ≠ r c by unfold r; omega),zero_mul,zero_mul,add_zero]
    exact .refl
  | succ k ih =>
    have lt : k < r c := by unfold r; omega
    have a := ih (by omega)
    rw [nextOr,if_neg lt.ne] at a
    have b := one_trial (C := C) h lt hj
    rw [if_neg (show j ≠ k by omega)] at b
    exact (a.trans b).trans (skips h lt)

theorem pad_through (h : Fit B c p) (hj : j < r c) {a v : ℕ}
    (ha : a ≤ v) (hv : v ≤ cost c) :
    Path C B c j (doneOr a (cost c)) a (p+j*B)
      (doneOr v (cost c)) v (p+j*B) := by
  induction v, ha using Nat.le_induction with
  | base => exact .refl
  | succ v _ ih =>
    have a := ih (by omega)
    rw [show doneOr v (cost c) = .fill by simp [doneOr, show v ≠ cost c by omega]] at a
    apply a.trans
    apply Path.pad
    have le := Nat.mul_le_mul_right B hj.le
    have lim : v < B := (show v < cost c by omega).trans_le h.room
    have lt : j*B+v < r c*(B+c) := by
      rw [Nat.mul_add]
      change v+1 ≤ r c*c at hv
      omega
    have eq : C+v+(p+j*B)-C = p+(j*B+v) := by omega
    simp only [gate,eq]
    rw [h.elapsed lt,Nat.add_comm (j*B) v,Nat.add_mul_mod_self_right,Nat.mod_eq_of_lt lim]

/-- Exactly P probes, exactly the j preceding blocks of table cells
in increasing order. In particular the last candidate is implicit. -/
theorem digit (C : ℕ) (h : Fit B c p) (hj : j < 2^c) :
    Path C B c j ready 0 p .exit (cost c) (p+j*B) := by
  have a := before (C := C) h hj (le_refl j)
  by_cases last : j = r c
  · rw [nextOr,if_pos last,last] at a
    rw [last]
    exact a
  have lt : j < r c := by unfold r at *; omega
  rw [nextOr,if_neg last] at a
  have b := one_trial (C := C) h lt hj
  rw [if_pos rfl] at b
  have tail := pad_through (C := C) h lt (Nat.mul_le_mul_right c lt) (le_refl (cost c))
  rw [show doneOr (r c*c) (cost c) = .exit by simp [doneOr,cost,r]] at tail
  exact (a.trans b).trans tail

theorem group_digit {n l : ℕ} (C : ℕ) (hn : 3 ≤ n) (hl : l < groups n)
    (hp : 2^bits n * 2^(n-(l+1)*bits n) ∣ p) (hj : j < 2^bits n) :
    Path C (2^(n-(l+1)*bits n)) (bits n) j ready 0 p .exit (cost (bits n))
      (p+j*2^(n-(l+1)*bits n)) :=
  digit C ⟨bits_pos hn,room hn hl,hp⟩ hj

theorem binary_digit (C : ℕ) (hb : 0 < B) (hp : 2*B ∣ p) (hj : j < 2) :
    Path C B 1 j ready 0 p .exit 1 (p+j*B) :=
  digit C ⟨by decide,hb,hp⟩ hj

#print axioms digit
#print axioms group_digit
#print axioms binary_digit
end DigitScan
