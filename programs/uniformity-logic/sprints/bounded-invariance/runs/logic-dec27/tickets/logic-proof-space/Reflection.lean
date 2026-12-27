import Std

/-!
Row naming and bounded search for the reverse direction of proof.md.
Local constraints and the operational clocks of machines are hypotheses.
-/

namespace LocalReflection

abbrev Row (w : Nat) := Fin w → Bool
abbrev Assignment := Nat → Bool

def pack {w : Nat} (r : Nat → Row w) (x : Nat) : Bool :=
  if pos : 0 < w then r (x / w) ⟨x % w, Nat.mod_lt _ pos⟩ else false

def row (w : Nat) (a : Assignment) (i : Nat) : Row w :=
  fun j => a (i * w + j.val)

theorem pack_row {w : Nat} (r : Nat → Row w) : row w (pack r) = r := by
  funext i j
  have pos : 0 < w := Nat.zero_lt_of_lt j.isLt
  simp [row, pack, pos, Nat.add_comm (i * w), Nat.add_mul_div_right,
    Nat.add_mul_mod_self_right, Nat.div_eq_of_lt j.isLt, Nat.mod_eq_of_lt j.isLt]

-- Each block i uses addresses i*w .. (i+2)*w-1. Even the maximum
-- reached by an earlier block lies less than 2*w above today's address.
theorem retreat {i k w x y : Nat} (order : i ≤ k)
    (earlier : x < (i + 2) * w) (current : k * w ≤ y) : x < y + 2 * w := by
  rw [Nat.add_mul] at earlier
  have := Nat.mul_le_mul_right w order
  omega

structure Tests (w : Nat) where
  start : Row w → Prop
  step : Nat → Row w → Row w → Prop
  stop : Row w → Prop

def passes {w : Nat} (T : Tests w) (t : Nat) (r : Nat → Row w) : Prop :=
  T.start (r 0) ∧ (∀ i, i < t → T.step i (r i) (r (i+1))) ∧ T.stop (r t)

theorem rows_iff {w : Nat} (T : Tests w) (t : Nat) :
    (∃ a : Assignment, passes T t (row w a)) ↔ ∃ r, passes T t r := by
  constructor
  · rintro ⟨a, h⟩
    exact ⟨_, h⟩
  · rintro ⟨r, h⟩
    exact ⟨pack r, by rw [pack_row]; exact h⟩

/- Each simulated program takes the canonical custom proof for length t.
   run i t s is the proof it returns within s steps, if it has halted.
   The check concerns equality of formulas, without an oracle for truth.
   first s reports a least eligible time if it has found one by stage s. -/

structure Search (Y F : Type) where
  hit : Nat → Prop
  truth : F → Prop
  target : Y → F
  goal : Nat → F
  run : Nat → Nat → Nat → Option Y
  first : Nat → Option Nat

variable {Y F : Type} (A : Search Y F)

def Yes (n : Nat) := ∃ t, t ≤ n ∧ A.hit t

def Verified (s n : Nat) := ∀ t, t ≤ n → ∃ i, i < s ∧
  ∃ y, A.run i t s = some y ∧ A.target y = A.goal t

def Stage (s n : Nat) (b : Bool) :=
  match A.first s with
  | some t => b = decide (t ≤ n)
  | none => b = false ∧ Verified A s n

structure Hyp : Prop where
  sound : ∀ y, A.truth (A.target y)
  reflect : ∀ t, A.truth (A.goal t) ↔ ¬ A.hit t
  least : ∀ s t, A.first s = some t → A.hit t ∧ ∀ u, A.hit u → t ≤ u
  reaches : (∃ t, A.hit t) → ∃ s t, A.first s = some t
  translator : (∀ t, ¬ A.hit t) → ∃ i c k : Nat, ∀ t s, c * (t+1)^k ≤ s →
    ∃ y, A.run i t s = some y ∧ A.target y = A.goal t

theorem decision (h : Hyp A) {s n b} (ans : Stage A s n b) :
    b = true ↔ Yes A n := by
  unfold Stage at ans
  cases found : A.first s with
  | some t =>
    rw [found] at ans
    obtain ⟨hit, small⟩ := h.least _ _ found
    rw [ans, decide_eq_true_eq]
    constructor
    · intro le
      exact ⟨t, le, hit⟩
    · rintro ⟨u, le, hu⟩
      exact Nat.le_trans (small u hu) le
  | none =>
    rw [found] at ans
    obtain ⟨rfl, good⟩ := ans
    constructor
    · intro impossible
      cases impossible
    · rintro ⟨t, le, hit⟩
      obtain ⟨_, _, y, _, eq⟩ := good t le
      exact False.elim ((h.reflect t).mp (eq ▸ h.sound y) hit)

theorem stage_bound (h : Hyp A) :
    ∃ a c k : Nat, ∀ n, ∃ s, s ≤ a + c * (n+1)^k ∧ ∃ b, Stage A s n b := by
  by_cases bad : ∃ t, A.hit t
  · obtain ⟨s, t, found⟩ := h.reaches bad
    refine ⟨s, 0, 0, fun n => ⟨s, by simp, decide (t ≤ n), ?_⟩⟩
    simp [Stage, found]
  · obtain ⟨i, c, k, trans⟩ := h.translator (fun t hit => bad ⟨t, hit⟩)
    refine ⟨i+1, c, k, fun n => ?_⟩
    let s := i + 1 + c * (n+1)^k
    have noneYet : A.first s = none := by
      cases found : A.first s with
      | none => rfl
      | some t => exact False.elim (bad ⟨t, (h.least s t found).1⟩)
    refine ⟨s, Nat.le_refl _, false, ?_⟩
    rw [Stage, noneYet]
    refine ⟨rfl, fun t le => ⟨i, by unfold s; omega, trans t s ?_⟩⟩
    exact Nat.le_trans (Nat.mul_le_mul_left c
      (Nat.pow_le_pow_left (Nat.succ_le_succ le) k)) (Nat.le_add_left _ _)

#print axioms retreat
#print axioms rows_iff
#print axioms decision
#print axioms stage_bound
end LocalReflection
