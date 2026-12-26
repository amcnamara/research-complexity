import Std

/-!
Injection for the restricted mask lower bound in pools.md. W indexes the
positive words, M the available pairs (side, mask), and C the calls. Different
calls may have different conditions while using the very same paid pair.
The logical layer, pool cardinalities and circuit syntax are checked on paper.
-/

namespace OneProduct

variable {W M C L : Type}

def Avoids (mask support : L → Prop) : Prop :=
  ∀ i, support i → ¬ mask i

-- used w is any collection of true calls sufficient for acceptance, e.g.
-- the leaves of one proof. neg w is the call vector at a rejecting word.
-- For any other index v the negative has a legal witness supported in the
-- union of the two positive supports, for each used call.
theorem maskInjection
    (key : C → M) (mask : M → L → Prop)
    (pos : W → M → L → Prop) (pair : W → W → C → L → Prop)
    (used neg : W → C → Prop) (answer : (C → Prop) → Prop)
    (mono : ∀ u v, (∀ c, u c → v c) → answer u → answer v)
    (yes : ∀ w, answer (used w)) (no : ∀ w, ¬answer (neg w))
    (enabled : ∀ w c, used w c → Avoids (mask (key c)) (pos w (key c)))
    (subset : ∀ w v c, w ≠ v → used w c → ∀ i, pair w v c i →
      pos w (key c) i ∨ pos v (key c) i)
    (available : ∀ w v c, w ≠ v → used w c →
      Avoids (mask (key c)) (pair w v c) → neg w c) :
    ∃ pay : W → M, (∀ w, Avoids (mask (pay w)) (pos w (pay w))) ∧
      ∀ w v, pay w = pay v → w = v := by
  have separate (w : W) : ∃ c, used w c ∧ ¬neg w c := by
    apply Classical.byContradiction
    intro h
    apply no w
    apply mono (used w) (neg w) _ (yes w)
    intro c hc
    exact Classical.byContradiction (fun hn => h ⟨c, hc, hn⟩)
  let choose (w : W) := Classical.choose (separate w)
  have spec (w : W) : used w (choose w) ∧ ¬neg w (choose w) :=
    Classical.choose_spec (separate w)
  have missed (w : W) := enabled w (choose w) (spec w).1
  refine ⟨fun w => key (choose w), missed, ?_⟩
  intro w v heq
  change key (choose w) = key (choose v) at heq
  apply Classical.byContradiction
  intro hne
  apply (spec w).2
  apply available w v (choose w) hne (spec w).1
  intro i hi
  rcases subset w v (choose w) hne (spec w).1 i hi with hw | hv
  · exact missed w i hw
  · rw [heq] at hv ⊢
    exact missed v i hv

#print axioms maskInjection

end OneProduct
