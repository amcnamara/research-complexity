import Std

namespace OrbitPath

variable {X : Type}

-- A and B are opposite sides of a deficient cut. sep a b is the
-- amplified Boolean test for an individual ordered pair of orbits.
def merged (A B : X → Prop) (sep : X → X → X → Prop) (z : X) : Prop :=
  ∃ a, A a ∧ ∀ b, B b → sep a b z

theorem combine {A B : X → Prop} {sep : X → X → X → Prop}
    (pairs : ∀ a b, A a → B b → sep a b a ∧ ¬sep a b b) :
    (∀ a, A a → merged A B sep a) ∧ (∀ b, B b → ¬merged A B sep b) := by
  constructor
  · intro a ha
    exact ⟨a, ha, fun b hb => (pairs a b ha hb).1⟩
  · rintro b hb ⟨a, ha, allPairs⟩
    exact (pairs a b ha hb).2 (allPairs b hb)

-- An edge already enforces membership in the two prescribed supports.
def reach (start : X → Prop) (edge : Nat → X → X → Prop) : Nat → X → Prop
  | 0 => start
  | i+1 => fun b => ∃ a, reach start edge i a ∧ edge i a b

theorem realize {start : X → Prop} {edge : Nat → X → X → Prop}
    {t : Nat} {z : X} (hz : reach start edge t z) :
    ∃ p : Nat → X, start (p 0) ∧ p t = z ∧ ∀ i, i < t → edge i (p i) (p (i+1)) := by
  induction t generalizing z with
  | zero =>
    exact ⟨fun _ => z, hz, rfl, fun i lt => (Nat.not_lt_zero _ lt).elim⟩
  | succ t ih =>
    obtain ⟨a, ha, last⟩ := hz
    obtain ⟨p, base, pa, path⟩ := ih ha
    refine ⟨fun i => if i ≤ t then p i else z, ?_, ?_, ?_⟩
    · simpa using base
    · simp [show ¬t+1 ≤ t by omega]
    · intro i hi
      dsimp only
      rw [if_pos (show i ≤ t by omega)]
      by_cases endHere : i = t
      · subst i
        rw [pa, if_neg (show ¬t+1 ≤ t by omega)]
        exact last
      · rw [if_pos (show i+1 ≤ t by omega)]
        exact path i (by omega)

-- Quantized masses may include rounding losses in each link.
def lost (loss : Nat → Nat) : Nat → Nat
  | 0 => 0
  | i+1 => lost loss i + loss i

theorem commonPath (start : X → Prop) (edge : Nat → X → X → Prop)
    (mass : Nat → (X → Prop) → Nat) (loss : Nat → Nat) (t : Nat)
    (empty : ∀ A, (∀ x, ¬A x) → mass t A = 0)
    (hall : ∀ i, i < t → ∀ A, mass i A ≤
      mass (i+1) (fun b => ∃ a, A a ∧ edge i a b) + loss i)
    (budget : lost loss t < mass 0 start) :
    ∃ p : Nat → X, start (p 0) ∧ ∀ i, i < t → edge i (p i) (p (i+1)) := by
  have bound : ∀ j, j ≤ t → mass 0 start ≤ mass j (reach start edge j) + lost loss j := by
    intro j
    induction j with
    | zero => intro _; simp [lost, reach]
    | succ j ih =>
      intro le
      have prev := ih (by omega)
      have next := hall j (by omega) (reach start edge j)
      rw [reach, lost]
      omega
  by_cases ok : ∃ z, reach start edge t z
  · obtain ⟨z, hz⟩ := ok
    obtain ⟨p, h, _, links⟩ := realize hz
    exact ⟨p, h, links⟩
  · have none := empty (reach start edge t) (fun x hx => ok ⟨x, hx⟩)
    have total := bound t (Nat.le_refl _)
    omega

#print axioms combine
#print axioms realize
#print axioms commonPath
end OrbitPath
