import Mathlib.Data.Nat.Basic

namespace RenewalCenter

variable {A X L V : Type*}
abbrev Tape (A : Type*) := ℕ → A

def eqTo (r : ℕ) (x y : Tape A) := ∀ i, 0 < i → i ≤ r → x i = y i
def eqOn (r b : ℕ) (x y : Tape A) :=
  ∀ i, 0 < i → r < i+b → i ≤ r+b → x i = y i

/-- Dependence on positive coordinates of displacement at most D. -/
def localMap (D : ℕ) (U : Tape A → Tape A) :=
  ∀ i, 0 < i → ∀ x y, (∀ j, 0 < j → j ≤ i+D → i ≤ j+D → x j = y j) →
    U x i = U y i

variable {D b r : ℕ} {X₀ B : Tape A} {U V₀ P : Tape A → Tape A}

theorem prefix_agrees (bounded : localMap D U) (h : eqTo (r+D) X₀ B) :
    eqTo r (U X₀) (U B) := by
  intro i pos hi
  apply bounded _ pos
  intro j hp hj _
  exact h _ hp (by omega)

theorem center_window (bounded : localMap D U) (h : eqOn r (D+b) X₀ B) :
    eqOn r b (U X₀) (U B) := by
  intro i pos lo hi
  apply bounded _ pos
  intro j hp hj kj
  exact h _ hp (by omega) (by omega)

/-- If two values pass the receiver equations, then each receiver
    coordinate before the global window agrees. -/
theorem early (inv : localMap D V₀) (undo : ∀ x, V₀ (U x) = x)
    (pinv : Tape A → Tape A) (small : localMap b pinv)
    (unpack : ∀ x, pinv (P x) = x)
    (h : eqTo r (P (U X₀)) (P (U B))) :
    eqTo (r-(D+b)) X₀ B := by
  intro i pos top
  have back : eqTo (i+D) (U X₀) (U B) := by
    have narrow : eqTo (i+D+b) (P (U X₀)) (P (U B)) :=
      fun j hp hj => h j hp (by omega)
    have aux := prefix_agrees small narrow
    rw [unpack, unpack] at aux
    exact aux
  have aux := prefix_agrees inv back
  rw [undo, undo] at aux
  exact aux i pos le_rfl

def patch (r w : ℕ) (Z R : Tape A) : Tape A :=
  fun i => if r < i+w ∧ i ≤ r+w then Z i else R i

/-- The global right side formed in one center gives an available
    mathematical member in the other center, before checking storage. -/
theorem sender (lo : eqTo (r-(D+b)) X₀ B)
    (outside : localMap D U) (inside : localMap b P) :
    eqTo r (P (U X₀)) (P (U (patch r (D+b) X₀ B))) := by
  apply prefix_agrees inside
  apply prefix_agrees outside
  intro i pos hi
  unfold patch
  split
  · rfl
  · exact lo _ pos (by omega)

/-- Discarding a false state or failing the index check only silences.
    At a matching state, the key can still be computed from a different
    representation of the same label argument. -/
theorem safe (F : X → Prop) (key : X → L) (symbol : X → V)
    (stored : L → V → Prop) (active : Prop)
    (injective : ∀ x y, F x → F y → key x = key y → x = y)
    (upper : ∀ a v, stored a v → ∃ x, F x ∧ key x = a ∧ symbol x = v)
    (x : X) (hx : F x) (a : L) (ha : a = key x) (v : V)
    (out : active ∧ stored a v) : symbol x = v := by
  obtain ⟨y,hy,hk,val⟩ := upper _ _ out.2
  exact (congrArg symbol (injective y x hy hx (hk.trans ha))).symm.trans val

theorem attach {W : Type*} (F : X → Prop) (key : X → L)
    (base : X → V) (extra : X → W)
    (injective : ∀ x y, F x → F y → key x = key y → x = y)
    (a : L) (v : V) (w : W)
    (old : ∃ x, F x ∧ key x = a ∧ base x = v)
    (renewed : ∃ y, F y ∧ key y = a ∧ extra y = w) :
    ∃ x, F x ∧ key x = a ∧ base x = v ∧ extra x = w := by
  obtain ⟨x, hx, hk, hv⟩ := old
  obtain ⟨y, hy, hl, hw⟩ := renewed
  have h := injective x y hx hy (hk.trans hl.symm)
  exact ⟨x, hx, hk, hv, (congrArg extra h).trans hw⟩

#print axioms prefix_agrees
#print axioms center_window
#print axioms early
#print axioms sender
#print axioms safe
#print axioms attach
end RenewalCenter
