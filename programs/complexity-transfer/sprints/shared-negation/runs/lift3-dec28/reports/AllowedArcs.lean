import Mathlib.Tactic

/- Local statements about the NOT-input words indexed by a chain or a rank.
   An edge designates an allowed direct input from an earlier NOT output. -/
namespace LiftThree.AllowedArcs

variable {I T : Type*} [LinearOrder I] [LinearOrder T]
variable {E : I → I → Prop} {w : T → I → Prop}

def admissible (E : I → I → Prop) (w : T → I → Prop) : Prop :=
  ∀ u t, u < t → ∀ j, w u j → ¬ w t j →
    ∃ i, E i j ∧ ¬ w u i ∧ w t i

omit [LinearOrder I] in
/-- A positive exposed cone cannot fall if its incoming wires increase. -/
theorem necessary
    (step : ∀ u t, u < t → ∀ j, (∀ i, E i j → ¬ w u i → ¬ w t i) →
      w u j → w t j) : admissible E w := by
  intro u t h j yes no
  by_contra bad
  apply no
  refine step u t h j ?_ yes
  intro i e a b
  exact bad ⟨i, e, a, b⟩

def produce (E : I → I → Prop) (w : T → I → Prop)
    (t : T) (p : I → Prop) (j : I) : Prop :=
  ∃ u, u ≤ t ∧ w u j ∧ ∀ i, E i j → ¬ w u i → ¬ p i

/-- Replay all inputs of the NOTs, with no raw complements. -/
theorem replay (law : admissible E w) (order : ∀ i j, E i j → i < j)
    (wf : WellFounded ((· < ·) : I → I → Prop))
    (t : T) (p : I → Prop) (run : ∀ j, p j ↔ produce E w t p j) :
    ∀ j, p j ↔ w t j := by
  intro j
  induction j using wf.induction with
  | h j ih =>
    rw [run j]
    constructor
    · rintro ⟨u, le, yes, ok⟩
      rcases le.eq_or_lt with rfl | lt
      · exact yes
      by_contra no
      obtain ⟨i,e,a,b⟩ := law u t lt j yes no
      exact ok i e a ((ih i (order i j e)).mpr b)
    · intro yes
      refine ⟨t, le_rfl, yes, ?_⟩
      intro i e a b
      exact a ((ih i (order i j e)).mp b)

omit [LinearOrder I] [LinearOrder T] in
/-- Leaf matching reads both the physical NOT inputs and their complements. -/
theorem oneLeaf (inj : Function.Injective w) {t u : T} {p : I → Prop}
    (actual : ∀ j, p j ↔ w t j) : (∀ j, p j ↔ w u j) ↔ u = t := by
  constructor
  · intro hu
    apply inj
    funext j
    exact propext ((hu j).symm.trans (actual j))
  · rintro rfl
    exact actual

theorem rankFits {P D x : ℕ} (h : 0 < D) (le : x ≤ P) :
    x / (P / D + 1) < D := by
  apply (Nat.div_lt_iff_lt_mul (Nat.succ_pos (P / D))).mpr
  have h₁ := Nat.mod_lt P h
  have h₂ := Nat.mod_add_div P D
  rw [Nat.mul_succ]
  omega

theorem padded {P g x : ℕ} (h : 0 < g) (le : x ≤ P) :
    P ≤ x + (P - g * (x / g)) ∧ x + (P - g * (x / g)) < P + g := by
  have h₁ := Nat.mod_lt x h
  have h₂ := Nat.mod_add_div x g
  omega

#print axioms necessary
#print axioms replay
#print axioms oneLeaf
#print axioms rankFits
#print axioms padded
end LiftThree.AllowedArcs
