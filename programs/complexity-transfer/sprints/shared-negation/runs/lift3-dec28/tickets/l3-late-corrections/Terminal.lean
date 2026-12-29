import Mathlib.Data.Finset.Card
import Mathlib.Tactic

/- A local signed positive circuit is increasing in its negated-literal inputs
   when the positive inputs have been fixed. A call is indexed by a finite
   set of coordinates forced high. Complemented literals already in that set
   are zero. No claim here supplies a terminal or counts gates. -/
namespace LateCorrection

variable {I : Type*} [DecidableEq I]
def signs (x : I → Prop) (s : Finset I) (i : I) : Prop :=
  i ∉ s ∧ ¬ x i

def supplies (g : Finset I → Prop) (s : Finset I) (i : I) : Prop :=
  i ∉ s ∧ g (insert i s)

theorem rails (x : I → Prop) (d : ℕ)
    (f : Finset I → (I → Prop) → Prop) (g : Finset I → Prop)
    (inc : ∀ s, Monotone (f s))
    (step : ∀ s, s.card < d → (g s ↔ f s (supplies g s)))
    (p : Prop)
    (localOK : ∀ s : Finset I, s.card < d →
      (∀ i ∈ s, x i ↔ ¬ p) → (f s (signs x s) ↔ p))
    (leaf : ∀ s : Finset I, s.card = d →
      (∀ i ∈ s, x i ↔ ¬ p) → (g s ↔ p)) :
    g ∅ ↔ p := by
  suffices aux : ∀ n : ℕ, ∀ s : Finset I, s.card + n = d →
      (∀ i ∈ s, x i ↔ ¬ p) → (g s ↔ p) by
    exact aux d ∅ (by simp) (by simp)
  intro n
  induction n with
  | zero =>
    intro s hs hx
    exact leaf s (by omega) hx
  | succ n ih =>
    intro s hs hx
    have lt : s.card < d := by omega
    have child : ∀ i ∉ s, (x i ↔ ¬ p) → (g (insert i s) ↔ p) := by
      intro i hi he
      apply ih
      · rw [Finset.card_insert_of_not_mem hi]
        omega
      · intro j hj
        rcases Finset.mem_insert.mp hj with rfl | hj
        · exact he
        · exact hx j hj
    rw [step s lt]
    constructor
    · intro hg
      refine Classical.byContradiction ?_
      intro hp
      apply hp
      apply (localOK s lt hx).mp
      refine inc s (a := supplies g s) ?_ hg
      intro i hi
      exact ⟨hi.1, fun hxi =>
        hp ((child i hi.1 (iff_of_true hxi hp)).mp hi.2)⟩
    · intro hp
      have dom : signs x s ≤ supplies g s := by
        intro i hi
        exact ⟨hi.1, (child i hi.1 (iff_of_false hi.2 (not_not.mpr hp))).mpr hp⟩
      exact inc s dom ((localOK s lt hx).mpr hp)

theorem terminal (p : Prop) (a b t u q : ℕ)
    (covered : a ≤ t ∧ t ≤ b) (top : b ≤ q)
    (rise : p → (u = q ∨ t + (b - a) ≤ u))
    (same : ¬ p → u = t) :
    (b < u ∨ (b = u ∧ p)) ↔ p := by
  constructor
  · rintro (gt | he)
    · refine Classical.byContradiction ?_
      intro hp
      have := same hp
      omega
    · exact he.2
  · intro hp
    have : b ≤ u := by rcases rise hp with h|h <;> omega
    exact (Nat.lt_or_eq_of_le this).imp_right (fun h => ⟨h, hp⟩)

theorem rangeCut (p test low high : Prop) (a b t : ℕ) (hab : a ≤ b)
    (hl : low ↔ (a < t ∨ (a = t ∧ p)))
    (hh : high ↔ (b < t ∨ (b = t ∧ p)))
    (good : a ≤ t → t ≤ b → (test ↔ p)) :
    (low ∧ (high ∨ test)) ↔ (b < t ∨ (a ≤ t ∧ p)) := by
  rw [hl, hh]
  by_cases h : a ≤ t
  · by_cases e : t ≤ b
    · rw [good h e]
      have := Nat.lt_or_eq_of_le h
      have := Nat.not_lt.mpr e
      tauto
    · have : b < t := by omega
      have : a < t := by omega
      tauto
  · have : ¬ b < t := by omega
    have : ¬ a < t := by omega
    have : a ≠ t := by omega
    tauto

#print axioms rails
#print axioms terminal
#print axioms rangeCut
end LateCorrection
