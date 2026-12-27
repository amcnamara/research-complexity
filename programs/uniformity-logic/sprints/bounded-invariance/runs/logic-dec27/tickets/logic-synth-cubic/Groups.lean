import Std

/- A group of admissible words may have an arbitrarily long nondeterministic
   schedule. Only the group identifier has to be a single short word. -/
namespace Grouped

variable {X I : Type}
variable (legal bad : X → Prop) (generates : I → X → Prop)

def goodGroup (i : I) := ∀ x, generates i x → ¬ bad x
def clean := ∀ x, legal x → ¬ bad x
def quick (x : X) := ∃ i, generates i x ∧ goodGroup bad generates i

theorem joint (covers : ∀ x, legal x ↔ ∃ i, generates i x) :
    clean legal bad ↔ ∀ i, goodGroup bad generates i := by
  constructor
  · intro h i x hx
    exact h x ((covers x).mpr ⟨i, hx⟩)
  · intro h x hx
    obtain ⟨i, hi⟩ := (covers x).mp hx
    exact h i x hi

theorem safe {x : X} (h : quick bad generates x) : ¬ bad x := by
  obtain ⟨i, hi, hg⟩ := h
  exact hg x hi

theorem fast (covers : ∀ x, legal x ↔ ∃ i, generates i x)
    (hc : clean legal bad) {x : X} (hx : legal x) : quick bad generates x := by
  obtain ⟨i, hi⟩ := (covers x).mp hx
  exact ⟨i, hi, (joint legal bad generates covers).mp hc i⟩

-- No bound on the first failure is supplied to the recognizer.
theorem finiteMax (f : Nat → Nat) (n : Nat) : ∃ b, ∀ i, i < n → f i ≤ b := by
  induction n with
  | zero => exact ⟨0, by intros; omega⟩
  | succ n ih =>
    obtain ⟨b, hb⟩ := ih
    refine ⟨max b (f n), ?_⟩
    intro i hi
    by_cases he : i = n
    · subst i; omega
    · have := hb i (by omega)
      omega

theorem beforeFailure (cost : Nat → Nat → Nat) (words : Nat → Nat) (v : Nat) :
    ∃ b, ∀ n, n < v → ∀ i, i < words n → cost n i ≤ b := by
  have hb : ∀ n, ∃ b, ∀ i, i < words n → cost n i ≤ b :=
    fun n => finiteMax (cost n) (words n)
  let B := fun n => Classical.choose (hb n)
  obtain ⟨b, h⟩ := finiteMax B v
  exact ⟨b, fun n hn i hi => Nat.le_trans (Classical.choose_spec (hb n) i hi) (h n hn)⟩

#print axioms joint
#print axioms safe
#print axioms fast
#print axioms beforeFailure
end Grouped
