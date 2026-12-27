import Std.Tactic

/-! Address separation and the elementary inequalities for the setup comparison. -/
namespace SetupLayout

/-- The description has L-2 bits. Its integer i includes a leading one. -/
structure Slot where
  L : Nat
  i : Nat
  k : Nat
  g : Nat
  size : 2 ≤ L
  code : i < 2^(L-1)

namespace Slot

def a (s : Slot) := s.L * max 2 s.g
def h (s : Slot) := max s.a (2*s.k)
def b (s : Slot) := s.h / 2
def offset (s : Slot) := 2^s.b * s.k + s.i
def q (s : Slot) := 4 * (2^s.h + s.offset) + 1

theorem fits (s : Slot) : s.L ≤ s.b ∧ s.k ≤ s.b ∧ s.i < 2^s.b := by
  have ha : 2 * s.L ≤ s.a := by
    rw [Nat.mul_comm]
    exact Nat.mul_le_mul_left s.L (by omega : 2 ≤ max 2 s.g)
  have hb : s.L ≤ s.b ∧ s.k ≤ s.b := by
    unfold b h
    omega
  have bits := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : s.L - 1 ≤ s.b)
  exact ⟨hb.1, hb.2, Nat.lt_of_lt_of_le s.code bits⟩

theorem offset_bound (s : Slot) : s.offset < 2^s.h := by
  have le := s.fits.2.1
  have ok := s.fits.2.2
  have bound : s.k + 1 ≤ 2^s.b :=
    Nat.le_trans (Nat.succ_le_succ le) (Nat.lt_two_pow_self (n := s.b))
  have lim := Nat.mul_le_mul_left (2^s.b) bound
  rw [Nat.mul_succ, ← Nat.pow_add] at lim
  have exp : s.b + s.b ≤ s.h := by unfold b; omega
  have top := Nat.pow_le_pow_right (by decide : 0 < 2) exp
  unfold offset
  omega

theorem interval (s : Slot) : 4*2^s.h < s.q ∧ s.q < 8*2^s.h := by
  have := s.offset_bound
  unfold q
  omega

theorem cost (s : Slot) :
    4*(2^s.k)^2 < s.q ∧ s.q < 8*(2^s.a + (2^s.k)^2) ∧ s.q % 4 = 1 := by
  have two : (2^s.k)^2 = 2^(2*s.k) := by
    rw [← Nat.pow_mul, Nat.mul_comm s.k 2]
  have lo : 2^(2*s.k) ≤ 2^s.h :=
    Nat.pow_le_pow_right (by decide) (Nat.le_max_right _ _)
  have hi : 2^s.h ≤ 2^s.a + 2^(2*s.k) := by
    unfold h
    rcases Nat.le_total s.a (2*s.k) with le | le
    · rw [Nat.max_eq_right le]
      exact Nat.le_add_left _ _
    · rw [Nat.max_eq_left le]
      exact Nat.le_add_right _ _
  have iv := s.interval
  have rem : s.q % 4 = 1 := by unfold q; omega
  omega

theorem earlier {s t : Slot} (lt : s.h < t.h) : s.q < t.q := by
  have size := Nat.pow_le_pow_right (by decide : 0 < 2) (show s.h + 1 ≤ t.h from lt)
  rw [Nat.pow_succ] at size
  have hi := s.interval.2
  have lo := t.interval.1
  omega

theorem injective {s t : Slot} (eq : s.q = t.q) : s.k = t.k ∧ s.i = t.i := by
  have height : s.h = t.h := by
    rcases Nat.lt_trichotomy s.h t.h with lt | same | gt
    · exact False.elim (Nat.ne_of_lt (earlier lt) eq)
    · exact same
    · exact False.elim (Nat.ne_of_lt (earlier gt) eq.symm)
  have width : s.b = t.b := by simp [b, height]
  have sx := s.fits.2.2
  have tx := t.fits.2.2
  unfold q offset at eq
  rw [height, width] at eq
  rw [width] at sx
  rcases Nat.lt_trichotomy s.k t.k with lt | same | gt
  · have := Nat.mul_le_mul_left (2^t.b) (show s.k+1 ≤ t.k from lt)
    rw [Nat.mul_succ] at this
    omega
  · rw [same] at eq
    omega
  · have := Nat.mul_le_mul_left (2^t.b) (show t.k+1 ≤ s.k from gt)
    rw [Nat.mul_succ] at this
    omega

theorem visible {s : Slot} {K : Nat} (cap : s.q ≤ 2^K) :
    s.a ≤ K ∧ s.k ≤ K := by
  have lo := s.interval.1
  have bound := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    (by omega : 2^s.h ≤ 2^K)
  unfold h at bound
  omega

/-- A summary through this power-of-two horizon can only read earlier
layers. The cap T may truncate either layer. -/
theorem previous {s : Slot} {m j T : Nat}
    (visible : s.q ≤ min T (m^(2^(j+1)))) :
    2^s.k ≤ min T (m^(2^j)) := by
  have h := (Nat.le_min.mp visible)
  have small := s.cost.1
  have pos : 0 < 2^s.k := Nat.pow_pos (by decide)
  have le : 2^s.k ≤ (2^s.k)^2 := by
    rw [Nat.pow_two]
    exact Nat.le_mul_of_pos_right _ pos
  apply Nat.le_min.mpr
  constructor
  · omega
  · have large := h.2
    rw [Nat.pow_succ 2 j, Nat.pow_mul] at large
    apply Nat.le_of_not_gt
    intro bad
    have := Nat.pow_lt_pow_left bad (by decide : (2:Nat) ≠ 0)
    omega

end Slot

/-- The signal times are indexed from one. The zeroth value is unused. -/
structure Signals where
  tick : Nat → Nat
  later : ∀ r, 0 < r → r < tick r
  mono : ∀ r s, 0 < r → r ≤ s → tick r ≤ tick s

namespace Signals

def completed (a : Signals) (n : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => if a.tick (k+1) ≤ n then k+1 else a.completed n k

def g (a : Signals) (n : Nat) := a.completed n n + 1

theorem reach (a : Signals) {n k r : Nat} (pos : 0 < r) :
    r ≤ a.completed n k ↔ r ≤ k ∧ a.tick r ≤ n := by
  induction k with
  | zero => simp [completed]; omega
  | succ k ih =>
    rw [completed]
    split
    next h =>
      constructor
      · intro le
        exact ⟨le, Nat.le_trans (a.mono _ _ pos le) h⟩
      · exact fun pair => pair.1
    next h =>
      rw [ih]
      constructor
      · omega
      · rintro ⟨hr, hn⟩
        have : r ≠ k+1 := fun eq => h (eq ▸ hn)
        omega

theorem positive (a : Signals) (n : Nat) : 0 < a.g n := by unfold g; omega

theorem low (a : Signals) {n r : Nat} (pos : 0 < r) (delay : n < a.tick r) :
    a.g n ≤ r := by
  have h := a.reach (n := n) (k := n) pos
  unfold g
  omega

theorem bounded (a : Signals) {n : Nat} (pos : 0 < n) : a.g n ≤ n :=
  a.low pos (a.later n pos)

theorem nondecreasing (a : Signals) {n m : Nat} (le : n ≤ m) :
    a.g n ≤ a.g m := by
  unfold g
  by_cases pos : 0 < a.completed n n
  · obtain ⟨small, done⟩ := (a.reach (n := n) (k := n) pos).mp (Nat.le_refl _)
    have h := (a.reach (n := m) (k := m) pos).mpr
      ⟨Nat.le_trans small le, Nat.le_trans done le⟩
    omega
  · omega

theorem unbounded (a : Signals) (r : Nat) : ∃ n, 0 < n ∧ r < a.g n := by
  have pos : 0 < r+1 := by omega
  have later := a.later _ pos
  have h := (a.reach (n := a.tick (r+1)) (k := a.tick (r+1)) pos).mpr
    ⟨Nat.le_of_lt later, Nat.le_refl _⟩
  exact ⟨a.tick (r+1), by omega, by unfold g; omega⟩

/-- At any compiled length strictly before the signal for stage r, a
clock with coefficient and polynomial degree c at most r fits the cap. -/
theorem fits_cap (a : Signals) {r c L u : Nat} (rpos : 0 < r)
    (pos : 0 < L) (coeff : c ≤ r) (delay : L < a.tick r) :
    2^(c*L*a.g L) * (u+L)^c ≤ 2^(r^2*L) * (u+L)^r := by
  have low := a.low rpos delay
  rw [Nat.mul_right_comm c L, Nat.pow_two]
  exact Nat.mul_le_mul
    (Nat.pow_le_pow_right (by decide)
      (Nat.mul_le_mul_right L (Nat.mul_le_mul coeff low)))
    (Nat.pow_le_pow_right (by omega) coeff)

end Signals
end SetupLayout

#print axioms SetupLayout.Slot.injective
#print axioms SetupLayout.Slot.cost
#print axioms SetupLayout.Slot.visible
#print axioms SetupLayout.Slot.previous
#print axioms SetupLayout.Signals.bounded
#print axioms SetupLayout.Signals.nondecreasing
#print axioms SetupLayout.Signals.unbounded
#print axioms SetupLayout.Signals.fits_cap
