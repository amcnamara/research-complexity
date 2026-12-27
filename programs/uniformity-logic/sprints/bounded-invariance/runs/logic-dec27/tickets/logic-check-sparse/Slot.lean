import Std

/- A one-cell advance buffer, then iteration. The transition table gets
   only its current state and the two physical letters. No position or
   equality predicate enters the construction. -/
namespace Sparse

inductive Letter where
  | left | zero | one | stop
  deriving DecidableEq

structure Tape where
  edge : Nat
  atPos : Nat → Letter
  right : ∀ j, j ≤ edge → (atPos j = .stop ↔ j = edge)

abbrev Point := Nat × Nat
abbrev Pair := Letter × Letter
abbrev Move := Bool × Bool

def scan (w : Tape) (p : Point) : Pair := (w.atPos p.1, w.atPos p.2)
def go (e : Nat) (p : Point) (b : Move) : Point :=
  (min e (p.1 + b.1.toNat), min e (p.2 + b.2.toNat))
def gap (p : Point) : Nat := p.1 - p.2 + (p.2 - p.1)

inductive Slot where
  | empty
  | first (s : Letter)
  | second (s : Letter)

def virtual (c : Slot) (a : Pair) : Pair :=
  match c with
  | .empty => a
  | .first z => (z, a.2)
  | .second z => (a.1, z)

def actual (a : Pair) (b : Move) : Move :=
  (if a.1 = .stop then false else b.1, if a.2 = .stop then false else b.2)

/-- Table on effective virtual moves. Consume a pending letter before
    prefetching for the other head. Both cannot be pending at once. -/
def react (c : Slot) (a : Pair) (u : Move) : Slot × Move :=
  match u, c with
  | (false, false), _ => (c, (false, false))
  | (true, true), .empty => (.empty, (true, true))
  | (true, true), .first _ => (.first a.1, (true, true))
  | (true, true), .second _ => (.second a.2, (true, true))
  | (true, false), .first _ => (.empty, (false, false))
  | (false, true), .second _ => (.empty, (false, false))
  | (true, false), .empty => (.second a.2, (true, true))
  | (false, true), .empty => (.first a.1, (true, true))
  | (true, false), .second _ => (c, (true, false))
  | (false, true), .first _ => (c, (false, true))

/-- Interpretation of a slot in the proof only. -/
def physical (e : Nat) (p : Point) (c : Slot) : Point :=
  match c with
  | .empty => p
  | .first _ => (min e (p.1+1), p.2)
  | .second _ => (p.1, min e (p.2+1))

def sound (w : Tape) (p : Point) (c : Slot) : Prop :=
  match c with
  | .empty => True
  | .first z => z = w.atPos p.1
  | .second z => z = w.atPos p.2

theorem sees (w : Tape) (p : Point) (c : Slot) (h : sound w p c) :
    virtual c (scan w (physical w.edge p c)) = scan w p := by
  cases c <;> simp_all [sound, physical, virtual, scan]

theorem effective (w : Tape) (p : Point) (b : Move)
    (x : p.1 ≤ w.edge) (y : p.2 ≤ w.edge) :
    let u := actual (scan w p) b
    go w.edge p u = go w.edge p b ∧
    p.1 + u.1.toNat ≤ w.edge ∧ p.2 + u.2.toNat ≤ w.edge := by
  rcases b with ⟨i,j⟩
  have hx := w.right p.1 x
  have hy := w.right p.2 y
  cases i <;> cases j <;> by_cases ax : p.1 = w.edge <;>
    by_cases ay : p.2 = w.edge <;>
      simp [go, actual, scan, hx, hy, w.right w.edge (Nat.le_refl _), ax, ay, Bool.toNat] <;> omega

theorem close (p : Point) (d : Nat) :
    gap p ≤ d ↔ p.1 ≤ p.2 + d ∧ p.2 ≤ p.1 + d := by
  unfold gap
  omega

theorem floorBound (e : Nat) (p : Point) (c : Slot)
    (x : p.1 ≤ e) (y : p.2 ≤ e) :
    gap p - 1 ≤ gap (physical e p c) := by
  cases c <;> simp [gap, physical] <;> omega

theorem motion (e : Nat) (p : Point) (c : Slot) (a : Pair) (u : Move) (d : Nat)
    (hi : p.1 + u.1.toNat ≤ e) (hj : p.2 + u.2.toNat ≤ e)
    (old : gap (physical e p c) ≤ d - 1) (limit : gap (go e p u) ≤ d) :
    let z := react c a u
    let q := go e p u
    let r := go e (physical e p c) z.2
    r = physical e q z.1 ∧ gap r ≤ d - 1 := by
  have x : p.1 ≤ e := by omega
  have y : p.2 ≤ e := by omega
  simp only [close, go, Nat.min_eq_right hi, Nat.min_eq_right hj] at old limit
  rcases u with ⟨i,j⟩
  cases c <;> cases i <;> cases j <;>
    simp [close, physical, react, go, Bool.toNat, Nat.min_eq_right x, Nat.min_eq_right y]
      at hi hj old limit ⊢ <;> omega

theorem letters (w : Tape) (p : Point) (c : Slot) (u : Move)
    (hi : p.1 + u.1.toNat ≤ w.edge) (hj : p.2 + u.2.toNat ≤ w.edge)
    (h : sound w p c) :
    sound w (go w.edge p u) (react c (scan w (physical w.edge p c)) u).1 := by
  rcases u with ⟨i,j⟩
  have x : p.1 ≤ w.edge := by omega
  have y : p.2 ≤ w.edge := by omega
  cases c <;> cases i <;> cases j <;>
    simp [sound, physical, react, scan, go, Bool.toNat, Nat.min_eq_right x, Nat.min_eq_right y] at h ⊢ <;> assumption

structure Machine (Q : Type) where
  start : Q
  halt : Q → Option Bool
  step : Q → Pair → Q × Move

variable {Q : Type}

/-- Product with nine slot values. The transition into a halt runs normally. -/
def liftOne (M : Machine Q) : Machine (Q × Slot) where
  start := (M.start, .empty)
  halt := fun s => M.halt s.1
  step := fun s a =>
    let old := virtual s.2 a
    let move := M.step s.1 old
    let z := react s.2 a (actual old move.2)
    ((move.1, z.1), z.2)

structure Config (Q : Type) where
  state : Q
  pos : Point
  peak : Nat

/-- Stutter after halting to index every prefix by a natural number. -/
def tick (M : Machine Q) (w : Tape) (v : Config Q) : Config Q :=
  match M.halt v.state with
  | some _ => v
  | none =>
    let instr := M.step v.state (scan w v.pos)
    let p := go w.edge v.pos instr.2
    ⟨instr.1, p, max v.peak (gap p)⟩

def run (M : Machine Q) (w : Tape) : Nat → Config Q
  | 0 => ⟨M.start, (0, 0), 0⟩
  | n+1 => tick M w (run M w n)

structure Tracks (w : Tape) (v : Config Q) (r : Config (Q × Slot)) : Prop where
  state : r.state.1 = v.state
  pos : r.pos = physical w.edge v.pos r.state.2
  letter : sound w v.pos r.state.2
  left : v.pos.1 ≤ w.edge
  right : v.pos.2 ≤ w.edge
  bound : gap r.pos ≤ r.peak
  peak : r.peak = v.peak - 1

theorem one (M : Machine Q) (w : Tape) (n : Nat) :
    Tracks w (run M w n) (run (liftOne M) w n) := by
  induction n with
  | zero => exact ⟨rfl, rfl, trivial, Nat.zero_le _, Nat.zero_le _, Nat.le_refl _, rfl⟩
  | succ n ih =>
    rw [run, run]
    generalize run M w n = v, run (liftOne M) w n = r at ih ⊢
    obtain ⟨q, p, d⟩ := v
    obtain ⟨⟨q', c⟩, u, d'⟩ := r
    obtain ⟨hq, hu, hc, hx, hy, old, hd⟩ := ih
    dsimp only at hq hu hd hx hy
    subst q u d'
    change sound w p c at hc
    change gap (physical w.edge p c) ≤ d - 1 at old
    have seen := sees w p c hc
    cases halt : M.halt q' with
    | some ans =>
      simp only [tick, liftOne, halt]
      exact ⟨rfl, rfl, hc, hx, hy, old, rfl⟩
    | none =>
      simp only [tick, liftOne, halt, seen]
      generalize (M.step q' (scan w p)) = action
      obtain ⟨eq, h1, h2⟩ := effective w p action.2 hx hy
      rw [← eq]
      let b := actual (scan w p) action.2
      let next := go w.edge p b
      let high := max d (gap next)
      have bigger : d - 1 ≤ high - 1 := Nat.sub_le_sub_right (Nat.le_max_left _ _) 1
      have lim : gap next ≤ high := Nat.le_max_right _ _
      obtain ⟨loc, small⟩ := motion w.edge p c (scan w (physical w.edge p c))
        b high h1 h2 (Nat.le_trans old bigger) lim
      have l : next.1 ≤ w.edge := Nat.min_le_left _ _
      have h : next.2 ≤ w.edge := Nat.min_le_left _ _
      refine ⟨rfl, loc, letters w p c b h1 h2 hc, l, h, Nat.le_max_right _ _, ?_⟩
      let z := react c (scan w (physical w.edge p c)) b
      let dest := go w.edge (physical w.edge p c) z.2
      have low : gap next - 1 ≤ gap dest := by
        dsimp [dest, z]
        rw [loc]
        exact floorBound w.edge next _ l h
      change max (d-1) (gap dest) = high-1
      change gap dest ≤ high-1 at small
      unfold high at *
      omega

def Levels (Q : Type) : Nat → Type
  | 0 => Q
  | k+1 => Levels Q k × Slot

def build (M : Machine Q) : (k : Nat) → Machine (Levels Q k)
  | 0 => M
  | k+1 => liftOne (build M k)

/-- Option Bool distinguishes running, accepting halt and rejecting halt.
    Equality at every index includes the first halt and preserves divergence. -/
theorem simulate (M : Machine Q) (k : Nat) (w : Tape) (n : Nat) :
    (build M k).halt (run (build M k) w n).state = M.halt (run M w n).state ∧
    (run (build M k) w n).peak = (run M w n).peak - k := by
  induction k with
  | zero => exact ⟨rfl, rfl⟩
  | succ k ih =>
    have h := one (build M k) w n
    constructor
    · change (build M k).halt (run (liftOne (build M k)) w n).state.1 = _
      rw [h.state, ih.1]
    · change (run (liftOne (build M k)) w n).peak = _
      rw [h.peak, ih.2, Nat.sub_sub]

#print axioms sees
#print axioms effective
#print axioms motion
#print axioms letters
#print axioms one
#print axioms simulate

end Sparse
