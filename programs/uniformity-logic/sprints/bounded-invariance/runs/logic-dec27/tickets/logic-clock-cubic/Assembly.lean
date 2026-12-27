import Blocks
import Grid
import ClosedRows

namespace CubicClock
open ConnectedClock Function
variable {C : Type}

/-- Sign values may be any integers. Only the three signs matter. -/
structure Signs (a : Axis C) (s : C → ℤ) : Prop where
  start : ∀ x, a.b x = x → s x ≤ 0
  last : ∀ x, a.f x = x → 0 ≤ s x
  edge : ∀ x, a.f x ≠ x → (s x < 0 ↔ s (a.f x) ≤ 0)

variable {a : Axis C} {s : C → ℤ}

/-- From a zero the backward walk cannot enter or lie on a cycle. -/
theorem Signs.endpoint [Finite C] (rule : Signs a s) (x : C) (zero : s x = 0) :
    ∃ m, a.b (a.b^[m] x) = a.b^[m] x := by
  by_contra no
  have moves (i) : a.b (a.b^[i] x) ≠ a.b^[i] x := fun e => no ⟨i,e⟩
  have cancel (i) := a.redo _ (moves i)
  have neg (i) : s (a.b^[i+1] x) < 0 := by
    induction i with
    | zero =>
      rw [iterate_succ_apply']
      apply (rule.edge _ (by rw [cancel]; exact (moves 0).symm)).mpr
      rw [cancel, iterate_zero_apply, zero]
    | succ i ih =>
      rw [iterate_succ_apply']
      apply (rule.edge _ (by rw [cancel]; exact (moves (i+1)).symm)).mpr
      rw [cancel]
      exact ih.le
  have distinct (i j : ℕ) (e : a.b^[i] x = a.b^[j] x) : i = j := by
    induction i generalizing j with
    | zero =>
      cases j with
      | zero => rfl
      | succ j =>
        have h := neg j
        rw [← e, iterate_zero_apply, zero] at h
        omega
    | succ i ih =>
      cases j with
      | zero =>
        have h := neg i
        rw [e, iterate_zero_apply, zero] at h
        omega
      | succ j =>
        have u := congrArg a.f e
        rw [iterate_succ_apply', iterate_succ_apply', cancel, cancel] at u
        exact congrArg Nat.succ (ih j u)
  exact not_injective_infinite_finite (fun i => a.b^[i] x) (fun i j => distinct i j)

/-- A complete finite path has one zero, including a singleton. -/
theorem Signs.uniqueZero (rule : Signs a s) {z : C} {w : ℕ} (path : a.Line z w) :
    ∃! i : Fin (w+1), s (a.f^[i.val] z) = 0 := by
  classical
  let u (i : ℕ) := s (a.f^[i] z)
  have step (i : ℕ) (h : i < w) : u i < 0 ↔ u (i+1) ≤ 0 := by
    unfold u
    rw [iterate_succ_apply']
    exact rule.edge _ (path.clear i h)
  have ok : ∃ i, i ≤ w ∧ 0 ≤ u i := ⟨w, le_rfl, rule.last _ path.last⟩
  let m := Nat.find ok
  have hit : m ≤ w ∧ 0 ≤ u m := Nat.find_spec ok
  have first (i) (lt : i < m) : u i < 0 := by
    by_contra hn
    exact Nat.find_min ok lt ⟨by omega, by omega⟩
  have upper : ∀ i, i = m → u i ≤ 0 := by
    rintro (_|i) same
    · exact rule.start z path.start
    · exact (step i (by omega)).mp (first i (by omega))
  have later (i : ℕ) (lo : m < i) (hi : i ≤ w) : 0 < u i := by
    induction i with
    | zero => omega
    | succ i ih =>
      have edge := step i (by omega)
      by_cases e : i = m
      · rw [e] at edge ⊢
        omega
      have := ih (by omega) (by omega)
      omega
  refine ⟨⟨m, by omega⟩, le_antisymm (upper _ rfl) hit.2, ?_⟩
  intro i eq
  change u i.val = 0 at eq
  apply Fin.ext
  change i.val = m
  rcases lt_trichotomy i.val m with l | e | g
  · have := first _ l
    omega
  · exact e
  · have := later i.val g (by omega)
    omega

#print axioms Signs.endpoint
#print axioms Signs.uniqueZero

/-- Every row is as long as the bottom row. Apply again with axes
    exchanged for the columns. Resetting rules out any early end. -/
theorem parallelLine {d : Axis C} {z : C} {w n : ℕ}
    (line : a.Line z w) (other : d.Line z n)
    (ff : Function.Commute a.f d.f) (bf : Function.Commute a.b d.f) (fb : Function.Commute a.f d.b)
    (j : ℕ) (hj : j ≤ n) : a.Line (d.f^[j] z) w := by
  have reset (i) : d.b^[n] (a.f^[i] (d.f^[j] z)) = a.f^[i] z := by
    rw [fb.symm.iterate_iterate n i _, other.reset j hj]
  constructor
  · rw [bf.iterate_right j _, line.start]
  · intro i hi e
    have he := congrArg (d.b^[n]) e
    rw [fb.symm.iterate_left n _, reset] at he
    exact line.clear i hi he
  · rw [ff.iterate_iterate w j _, ff.iterate_right j _, line.last]

theorem squareOfSigns [Fintype C] (B : Board C) (sign : C → ℤ)
    (h : Signs B.h sign) (v : Signs B.v (fun x => -sign x))
    (marked : ∃ x, sign x = 0) :
    ∃ w, Fintype.card C = (w+1)^2 := by
  obtain ⟨x, hx⟩ := marked
  obtain ⟨i, hi⟩ := h.endpoint x hx
  obtain ⟨j, hj⟩ := v.endpoint x (by simp [hx])
  obtain ⟨z, hz, vz⟩ := B.corner x i j hi hj
  obtain ⟨w, row⟩ := B.h.finish z hz
  obtain ⟨n, col⟩ := B.v.finish z vz
  refine ⟨w, (B.square row col (fun y => sign y = 0) ?_ ?_).2⟩
  · intro r
    exact h.uniqueZero (parallelLine row col B.ff B.bf B.fb r.val (by omega))
  · intro c
    have eq := v.uniqueZero (parallelLine col row B.ff.symm B.fb.symm B.bf.symm
      c.val (by omega))
    have rotate (k) := B.ff.iterate_iterate c.val k z
    simpa only [Board.pos, rotate, neg_eq_zero] using eq

#print axioms parallelLine
#print axioms squareOfSigns

/-- If no cell is marked, a missing predecessor would give a
    complete path. Finiteness now forces a forward permutation. -/
theorem Signs.closed [Finite C] (rule : Signs a s) (none : ∀ x, s x ≠ 0) :
    Injective a.f ∧ ∀ x, a.f x ≠ x := by
  have prev (x) : a.b x ≠ x := by
    intro fix
    obtain ⟨w, line⟩ := a.finish x fix
    obtain ⟨i, zero, _⟩ := rule.uniqueZero line
    exact none _ zero
  have redo (x) := a.redo x (prev x)
  have inj : Injective a.f := Finite.injective_iff_surjective.mpr (fun x => ⟨a.b x, redo x⟩)
  exact ⟨inj, fun x eq => prev x (inj ((redo x).trans eq.symm))⟩

theorem returns [Finite C] {f : C → C} (inj : Injective f) (x : C) :
    ∃ n : ℕ, 0 < n ∧ f^[n] x = x := by
  by_contra no
  have ordered (i j : ℕ) (le : i ≤ j) (e : f^[i] x = f^[j] x) : i = j := by
    by_contra ne
    have eq : f^[j-i] x = x := by
      apply inj.iterate i
      rw [← iterate_add_apply, Nat.add_sub_of_le le, e]
    exact no ⟨j-i, by omega, eq⟩
  apply not_injective_infinite_finite (fun i => f^[i] x)
  intro i j e
  rcases le_total i j with le|le
  · exact ordered _ _ le e
  · exact (ordered _ _ le e.symm).symm

/-- Left and right carries are separate at genuine endpoints. -/
structure Digits (B : Board C) where
  value : C → ℕ
  positive : ∀ x, 0 < value x
  double : C → Bool
  left : C → ℤ
  right : C → ℤ
  horizontal : ∀ x, B.h.f x ≠ x →
    double (B.h.f x) = double x ∧ left (B.h.f x) = right x
  vertical : ∀ x, B.v.f x ≠ x →
    (if double x then 2*(value x : ℤ) - value (B.v.f x)
      else (value x : ℤ) - 3*value (B.v.f x)) = right x - left x

namespace Digits
variable {B : Board C} (d : Digits B)

def total : ℕ → C → ℕ
  | 0, _ => 0
  | n+1, x => d.value x + total n (B.h.f x)

theorem telescope (hh : ∀ x, B.h.f x ≠ x) (vv : ∀ x, B.v.f x ≠ x)
    (n : ℕ) (x : C) :
    (if d.double x then 2*(d.total n x : ℤ) - d.total n (B.v.f x)
      else (d.total n x : ℤ) - 3*d.total n (B.v.f x)) =
        d.left (B.h.f^[n] x) - d.left x := by
  induction n generalizing x with
  | zero => simp [total]
  | succ n ih =>
    have next := ih (B.h.f x)
    obtain ⟨mode, carry⟩ := d.horizontal x (hh x)
    rw [mode, carry] at next
    have edge := d.vertical x (vv x)
    rw [iterate_succ_apply]
    simp only [total, B.ff x]
    cases h : d.double x <;> simp only [h, Bool.false_eq_true, if_false, if_true] at * <;> omega

include d in
theorem marked [Finite C] [Nonempty C] (sign : C → ℤ)
    (h : Signs B.h sign) (v : Signs B.v (fun x => -sign x)) :
    ∃ x, sign x = 0 := by
  by_contra no
  have none (x) : sign x ≠ 0 := fun eq => no ⟨x,eq⟩
  obtain ⟨hi, hh⟩ := h.closed none
  obtain ⟨vi, vv⟩ := v.closed (by intro x; simpa using none x)
  obtain ⟨x⟩ := ‹Nonempty C›
  obtain ⟨m, hm, row⟩ := returns hi x
  obtain ⟨n, hn, col⟩ := returns vi x
  have run (i : ℕ) : ClosedRows.Run i (d.total m x) (d.total m (B.v.f^[i] x)) := by
    induction i with
    | zero => exact ClosedRows.Run.start _
    | succ i ih =>
      apply ClosedRows.Run.advance ih
      rw [iterate_succ_apply']
      have eq := d.telescope hh vv m (B.v.f^[i] x)
      rw [B.ff.iterate_iterate m i x, row] at eq
      unfold ClosedRows.Step
      split at eq <;> omega
  have done := run n
  rw [col] at done
  have pos : 0 < d.total m x := by
    cases m with
    | zero => omega
    | succ m =>
      rw [total]
      have := d.positive x
      omega
  exact ClosedRows.noCycle hn pos done

#print axioms marked
end Digits

/-- Data of the two parity classes recovered at checked cells.
    No shape, commutation of the raw permutations or corner is assumed. -/
structure Readout (C : Type) where
  phys : Bool → Equiv.Perm C
  p : C → Bool
  r : C → Bool
  X : Bool → C → C
  Y : Bool → C → C
  exactSteps : ∀ i, Presents (phys i) (X i) (Y i)
  horizontal : ∀ i, Flips p r (X i)
  vertical : ∀ i, Flips r p (Y i)
  connected : Connected (Physical phys)
  ff : Function.Commute (move X p) (move Y r)
  fb : Function.Commute (move X p) (rev Y r)
  bf : Function.Commute (rev X p) (move Y r)
  bb : Function.Commute (rev X p) (rev Y r)

namespace Readout
variable (c : Readout C)

def board : Board C where
  h := ⟨move c.X c.p, rev c.X c.p,
    fun x => (inverses c.exactSteps c.horizontal c.vertical x).1,
    fun x => (inverses c.exactSteps c.horizontal c.vertical x).2⟩
  v := ⟨move c.Y c.r, rev c.Y c.r,
    fun x => (inverses (fun i => (c.exactSteps i).swap) c.vertical c.horizontal x).1,
    fun x => (inverses (fun i => (c.exactSteps i).swap) c.vertical c.horizontal x).2⟩
  ff := c.ff
  fb := c.fb
  bf := c.bf
  bb := c.bb
  connected := by
    intro A seed closed
    apply (sameConnected c.exactSteps c.p c.r).mp c.connected A seed
    intro x y hx e
    obtain ⟨hr, hl, hu, hd⟩ := closed x hx
    rcases e with (h|h|h)|(h|h|h)
    · exact h.symm ▸ hx
    · exact h.symm ▸ hr
    · exact h.symm ▸ hl
    · exact h.symm ▸ hx
    · exact h.symm ▸ hu
    · exact h.symm ▸ hd

/-- The local hypotheses already imply a square cell count.
    The matrix, cubic encoding and legal machine tags are separate. -/
theorem square [Fintype C] [Nonempty C] (sign : C → ℤ)
    (h : Signs c.board.h sign) (v : Signs c.board.v (fun x => -sign x))
    (digits : Digits c.board) :
    ∃ w, Fintype.card C = (w+1)^2 :=
  squareOfSigns c.board sign h v (digits.marked sign h v)

#print axioms square
end Readout
end CubicClock
