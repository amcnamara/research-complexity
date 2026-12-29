import Mathlib.Data.Nat.Find

/-! Order arguments for observations of a partial decision.
    Circuit size and the existence of the host restrictions are separate premises. -/

namespace PinnedInterfaces

variable {X : Type*} [PartialOrder X]

-- The order is reversed for the rising test. A is the sign to be retained.
-- The cheap predicate tests equality with the current observation on the cone.
theorem fresh_change (y : X) (A B : X → Prop)
    (inside : ∀ z, A z → z ≤ y)
    (probe : ∀ z, B z → ¬ y ≤ z)
    (hard : ¬ ((∀ z, A z → y ≤ z) ∧ (∀ z, B z → ¬ y ≤ z))) :
    ∃ z, A z ∧ z < y := by
  by_contra none
  apply hard
  refine ⟨?_, probe⟩
  intro z hz
  by_contra ne
  exact none ⟨z, hz, lt_of_le_of_ne (inside z hz) (fun e => ne (le_of_eq e.symm))⟩

-- No raw bypass. Either the union of positive upsets separates, or a
-- genuine pair of ordered opposite codes fits under this positive.
theorem interlace (y : X) (A B : X → Prop)
    (inside : ∀ z, B z → z ≤ y)
    (disjoint : ∀ z, A z → ¬ B z)
    (top : ¬ B y)
    (hard : ¬ (∀ z, B z → ¬ ∃ p, A p ∧ p ≤ z)) :
    ∃ p n, A p ∧ B n ∧ p < n ∧ n < y := by
  by_contra none
  apply hard
  intro n hn h
  obtain ⟨p,hp,hle⟩ := h
  have pn : p ≠ n := fun he => disjoint n (he ▸ hp) hn
  have ny : n ≠ y := fun he => top (he ▸ hn)
  exact none ⟨p, n, hp, hn, lt_of_le_of_ne hle pn, lt_of_le_of_ne (inside n hn) ny⟩

-- Ranks on positive messages need only weak order and a strict increase
-- across each intervening negative. No ranks for negative messages are used.
variable (A B : X → Prop) (rank : X → ℕ) (d : ℕ)

def Pass (x : X) (i : ℕ) : Prop :=
  ∀ p, A p → x ≤ p → i ≤ rank p

open Classical in
noncomputable def level (x : X) :=
  Nat.findGreatest (Pass A rank x) d

theorem rising (i : ℕ) {x y : X} (h : x ≤ y) :
    Pass A rank x i → Pass A rank y i := by
  intro t p hp hy
  exact t p hp (le_trans h hy)

theorem positive_level (bound : ∀ p, A p → rank p ≤ d)
    (weak : ∀ p q, A p → A q → p ≤ q → rank p ≤ rank q)
    (x : X) (hx : A x) :
    level A rank d x = rank x := by
  classical
  unfold level
  apply Nat.findGreatest_eq_iff.mpr
  refine ⟨bound x hx, ?_, ?_⟩
  · intro _ p hp h
    exact weak x p hx hp h
  · intro i hi _ pass
    exact (Nat.not_le_of_gt hi) (pass x hx le_rfl)

theorem negative_level
    (last : ∀ p n, A p → B n → p ≤ n → rank p < d)
    (gap : ∀ p n q, A p → B n → A q → p ≤ n → n ≤ q → rank p < rank q)
    (x : X) (hx : B x) (p : X) (hp : A p) (hle : p ≤ x) :
    rank p < level A rank d x := by
  classical
  unfold level
  apply Nat.le_findGreatest (last p x hp hx hle)
  intro q hq h
  exact gap p x q hp hx hq hle h

-- The decoder searches increasing thresholds and then asks for a
-- positive below its input in exactly the selected layer.
theorem decode (bound : ∀ p, A p → rank p ≤ d)
    (weak : ∀ p q, A p → A q → p ≤ q → rank p ≤ rank q)
    (last : ∀ p n, A p → B n → p ≤ n → rank p < d)
    (gap : ∀ p n q, A p → B n → A q → p ≤ n → n ≤ q → rank p < rank q)
    (x : X) (hx : A x ∨ B x) :
    (∃ p, A p ∧ p ≤ x ∧ rank p = level A rank d x) ↔ A x := by
  constructor
  · rintro ⟨p,hp,hle,he⟩
    rcases hx with pos|neg
    · exact pos
    · exact (Nat.ne_of_lt (negative_level A B rank d last gap x neg p hp hle) he).elim
  · intro pos
    exact ⟨x, pos, le_rfl, (positive_level A rank d bound weak x pos).symm⟩

-- Every inserted negative forces a strict rank increment.
theorem length_bound
    (bound : ∀ p, A p → rank p ≤ d)
    (gap : ∀ p n q, A p → B n → A q → p ≤ n → n ≤ q → rank p < rank q)
    (p n : ℕ → X) (m : ℕ) (pos : ∀ i, i ≤ m → A (p i))
    (step : ∀ i, i < m → B (n i) ∧ p i ≤ n i ∧ n i ≤ p (i+1)) :
    m ≤ d := by
  have progress : ∀ i, i ≤ m → i ≤ rank (p i) := by
    intro i
    induction i with
    | zero => exact fun _ => Nat.zero_le _
    | succ j ih =>
      intro hj
      have prev : j ≤ m := Nat.le_of_succ_le hj
      obtain ⟨hn,hl,hr⟩ := step j hj
      exact Nat.lt_of_le_of_lt (ih prev)
        (gap _ _ _ (pos j prev) hn (pos _ hj) hl hr)
  exact le_trans (progress m le_rfl) (bound _ (pos m le_rfl))

#print axioms fresh_change
#print axioms interlace
#print axioms rising
#print axioms positive_level
#print axioms negative_level
#print axioms decode
#print axioms length_bound

end PinnedInterfaces
