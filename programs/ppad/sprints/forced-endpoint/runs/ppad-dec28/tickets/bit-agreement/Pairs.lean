import Std

/-!
Local checks in the two-input construction, using only Lean 4.19 and Std.
The first calculation is Lee, Lemma 3.1. The second is a layered variant
of the trace induction in Lemma 3.4, allowing unequal adjacent prefixes.
-/
namespace Agreement

abbrev Triple := Bool × Bool × Bool

def guard (bad : Bool) (t : Triple) : Triple :=
  (bad, t.1 && !t.2.2, t.2.1)

theorem reciprocal_guard (b c : Bool) (x y : Triple) :
    (y = guard b x ∧ x = guard c y) ↔
    (b = false ∧ c = false ∧ x = (false, false, false) ∧ y = (false, false, false)) := by
  constructor
  · rintro ⟨rfl, h⟩
    obtain ⟨p, q, r⟩ := x
    cases b <;> cases c <;> cases p <;> cases q <;> cases r <;>
      simp_all [guard]
  · rintro ⟨rfl, rfl, rfl, rfl⟩
    exact ⟨rfl, rfl⟩

structure Net (W : Type) where
  layer : W → Nat
  left : W → W
  right : W → W
  gate : W → Bool → Bool → Bool
  lower : ∀ i, 0 < layer i → layer (left i) < layer i ∧ layer (right i) < layer i

namespace Net

variable {W : Type} (c : Net W)

def update (x : W → Bool) (i : W) : Bool := c.gate i (x (c.left i)) (x (c.right i))

def Trace (t : W → Bool) : Prop :=
  ∀ i, 0 < c.layer i → t i = c.update t i

-- k counts the retained layers, so 0 denotes an empty prefix.
-- On gates the new word reads only the opposite register.
def From (t dst src : W → Bool) (k : Nat) : Prop :=
  ∀ i, c.layer i < k →
    (c.layer i = 0 → dst i = t i) ∧
    (0 < c.layer i → dst i = c.update src i)

theorem oneLayer {t dst src : W → Bool} {k l : Nat}
    (good : c.Trace t) (step : c.From t dst src k) (adj : k ≤ l + 1)
    (i : W) (hi : c.layer i < k)
    (ih : ∀ j, c.layer j < c.layer i → c.layer j < l → src j = t j) :
    dst i = t i := by
  by_cases hz : c.layer i = 0
  · exact (step i hi).1 hz
  have hp : 0 < c.layer i := by omega
  have ⟨hl, hr⟩ := c.lower i hp
  rw [(step i hi).2 hp, good i hp]
  unfold update
  rw [ih _ hl (by omega), ih _ hr (by omega)]

theorem reciprocal_prefix {t x y : W → Bool} {k l : Nat}
    (good : c.Trace t) (xy : c.From t x y k) (yx : c.From t y x l)
    (kl : k ≤ l + 1) (lk : l ≤ k + 1) :
    ∀ i, (c.layer i < k → x i = t i) ∧ (c.layer i < l → y i = t i) := by
  have aux : ∀ d, ∀ i, c.layer i = d →
      (c.layer i < k → x i = t i) ∧ (c.layer i < l → y i = t i) := by
    intro d
    induction d using Nat.strongRecOn with
    | ind d ih =>
      intro i hd
      constructor
      · intro hi
        apply c.oneLayer good xy kl i hi
        intro j hj
        exact (ih (c.layer j) (by omega) j rfl).2
      · intro hi
        apply c.oneLayer good yx lk i hi
        intro j hj
        exact (ih (c.layer j) (by omega) j rfl).1
  exact fun i => aux _ i rfl

end Net

-- A local port is active exactly on a valid mutual direction.
-- The constancy of the new colour follows from the two directional
-- lifting properties. Zero, isolated words and auxiliary states do not
-- appear in "answer". This part requires the diagram proof in two.md.
theorem agreement_iff {X Y : Type}
    (answer : X → Prop) (answer' : Y → Prop)
    (label : X → Bool) (label' : Y → Bool) (enc : X → Y)
    (lifts : ∀ x, answer x → answer' (enc x))
    (covers : ∀ y, answer' y → ∃ x, answer x ∧ y = enc x)
    (reads : ∀ x, answer x → label' (enc x) = label x)
    (b : Bool) :
    (∀ x, answer x → label x = b) ↔ (∀ y, answer' y → label' y = b) := by
  constructor
  · intro h y hy
    obtain ⟨x, hx, rfl⟩ := covers y hy
    exact (reads x hx).trans (h x hx)
  · intro h x hx
    exact (reads x hx).symm.trans (h _ (lifts x hx))

#print axioms reciprocal_guard
#print axioms Net.reciprocal_prefix
#print axioms agreement_iff
end Agreement
