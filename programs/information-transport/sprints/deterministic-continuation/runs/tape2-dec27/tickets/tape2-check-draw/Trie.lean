import Mathlib.Data.Fintype.BigOperators

/- A deterministic finite transition table for one exceptional length.
The prefix is represented by its depth and any dictionary word extending it.
The table is chosen once. The scan receives only the next bit. -/
namespace DrawCheck

variable {m : ℕ} {X : Type}

abbrev Word (m : ℕ) := Fin m → Bool
abbrev State (m : ℕ) (X : Type) := Option (Fin (m + 1) × X)

def same (u v : Word m) (d : ℕ) : Prop := ∀ j, j.val < d → u j = v j

theorem next_bit (u v : Word m) (j : Fin m) :
    same u v (j.val + 1) ↔ same u v j.val ∧ u j = v j := by
  constructor
  · intro h
    exact ⟨fun i hi => h i (by omega), h j (by omega)⟩
  · rintro ⟨h, e⟩ i hi
    by_cases he : i.val = j.val
    · exact Fin.ext he ▸ e
    · exact h i (by omega)

variable (dict : X → Word m)

noncomputable def step (s : State m X) (b : Bool) : State m X := by
  classical
  exact match s with
    | none => none
    | some (d, x) =>
      if hd : d.val < m then
        if h : ∃ z, same (dict z) (dict x) d.val ∧ dict z ⟨d.val, hd⟩ = b then
          some (⟨d.val + 1, by omega⟩, Classical.choose h)
        else none
      else none

def valid (w : Word m) (d : ℕ) (s : State m X) : Prop :=
  match s with
  | none => ¬∃ z, same (dict z) w d
  | some (i, x) => i.val = d ∧ same (dict x) w d

theorem advance (w : Word m) (j : Fin m) (s : State m X)
    (ok : valid dict w j.val s) :
    valid dict w (j.val + 1) (step dict s (w j)) := by
  cases s with
  | none =>
    change ¬∃ z, same (dict z) w (j.val + 1)
    rintro ⟨z, hz⟩
    exact ok ⟨z, ((next_bit _ _ j).mp hz).1⟩
  | some pair =>
    obtain ⟨i, x⟩ := pair
    change i.val = j.val ∧ same (dict x) w j.val at ok
    have hi : i.val < m := by omega
    have eq : (⟨i.val, hi⟩ : Fin m) = j := Fin.ext ok.1
    have ext (z : X) : same (dict z) (dict x) i.val ∧ dict z ⟨i.val, hi⟩ = w j ↔
        same (dict z) w (j.val + 1) := by
      rw [next_bit _ _ j, eq, ok.1]
      exact and_congr_left' ⟨fun h k hk => (h k hk).trans (ok.2 k hk),
        fun h k hk => (h k hk).trans (ok.2 k hk).symm⟩
    simp only [step, dif_pos hi]
    split
    · next h => exact ⟨congrArg Nat.succ ok.1, (ext _).mp (Classical.choose_spec h)⟩
    · next h =>
        change ¬∃ z, same (dict z) w (j.val + 1)
        rintro ⟨z, hz⟩
        exact h ⟨z, (ext z).mpr hz⟩

noncomputable def scan (x₀ : X) (w : Word m) : ℕ → State m X
  | 0 => some (⟨0, by omega⟩, x₀)
  | d + 1 => if hd : d < m then step dict (scan x₀ w d) (w ⟨d, hd⟩) else none

theorem invariant (x₀ : X) (w : Word m) (d : ℕ) (hd : d ≤ m) :
    valid dict w d (scan dict x₀ w d) := by
  induction d with
  | zero => exact ⟨rfl, fun _ h => by omega⟩
  | succ d ih =>
    have lt : d < m := hd
    rw [scan, dif_pos lt]
    exact advance dict w ⟨d, lt⟩ _ (ih lt.le)

/-- On a match, reject immediately. Otherwise use the ordinary decider. -/
theorem matches_iff (x₀ : X) (w : Word m) :
    (scan dict x₀ w m).isSome = true ↔ ∃ x, dict x = w := by
  have good := invariant dict x₀ w m le_rfl
  cases e : scan dict x₀ w m with
  | none =>
    rw [e] at good
    constructor
    · intro h; contradiction
    · rintro ⟨x, hx⟩
      exact False.elim (good ⟨x, fun j _ => congrFun hx j⟩)
  | some p =>
    obtain ⟨i, x⟩ := p
    rw [e] at good
    exact ⟨fun _ => ⟨x, funext fun j => good.2 j j.isLt⟩, fun _ => rfl⟩

theorem states (m : ℕ) (X : Type) [Fintype X] :
    Fintype.card (State m X) = (m + 1) * Fintype.card X + 1 := by
  unfold State
  rw [Fintype.card_option, Fintype.card_prod, Fintype.card_fin]

/-- The fallback may be used on the same input without changing the answer. -/
theorem exact_on_slice (x₀ : X) (decideWord : Word m → Bool)
    (neg : ∀ x, decideWord (dict x) = false) (w : Word m) :
    (if (scan dict x₀ w m).isSome then false else decideWord w) = decideWord w := by
  split
  · next h =>
    obtain ⟨x, rfl⟩ := (matches_iff dict x₀ w).mp h
    exact (neg x).symm
  · rfl

/-- A rightward scan of m transitions, using i = n and a = 1.
The second inequality places every singly crossed edge below the threshold. -/
theorem both_costs (Z n Q : ℕ) (pos : 0 < Z) (width : 2^30 * n < Q)
    (cap : m ≤ 33 * Z) :
    m * (2^24 * n) < Z * Q ∧ 1 * (2^30 * n) < Q := by
  refine ⟨?_, by simpa using width⟩
  calc
    _ ≤ 33 * Z * (2^24 * n) := Nat.mul_le_mul_right _ cap
    _ = Z * (33 * (2^24 * n)) := by rw [Nat.mul_comm 33 Z, Nat.mul_assoc]
    _ < Z * Q := Nat.mul_lt_mul_of_pos_left (by omega) pos

#print axioms advance
#print axioms matches_iff
#print axioms states
#print axioms exact_on_slice
#print axioms both_costs

end DrawCheck
