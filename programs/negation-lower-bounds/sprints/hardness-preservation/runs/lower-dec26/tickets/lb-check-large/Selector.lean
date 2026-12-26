import Std

/-! Finite checks for the independent one-selector restriction.
A row labels some wires. Distinct parts can only test a pair of rows.
The verifier rows, output check, and witness choices form the control parts P.
-/
namespace SelectorCheck

variable {I W P A J : Type} {m : Nat}

def Compatible (f : I → W → Option Bool) : Prop :=
  ∀ i j, i ≠ j → ∀ w b c, f i w = some b → f j w = some c → b = c

def Evaluation (f : I → W → Option Bool) : Prop :=
  ∃ u : W → Bool, ∀ i w b, f i w = some b → u w = b

/-- Agreement tests need only run between different parts. -/
theorem glue (f : I → W → Option Bool) : Compatible f ↔ Evaluation f := by
  classical
  constructor
  · intro h
    refine ⟨fun w => decide (∃ i, f i w = some true), ?_⟩
    intro i w b hb
    cases b with
    | true => exact decide_eq_true (show ∃ j, f j w = some true from ⟨i, hb⟩)
    | false =>
      apply decide_eq_false
      rintro ⟨j, hj⟩
      by_cases e : i = j
      · subst j
        simp [hb] at hj
      · cases h i j e w false true hb hj
  · rintro ⟨u, hu⟩ i j _ w b c hi hj
    exact (hu i w b hi).symm.trans (hu j w c hj)

variable [DecidableEq W] {Row : P → Type}
    (input : Fin m → W) (spec : ∀ p, Row p → W → Option Bool)

/-- The first m labels come from the chosen input vertices. -/
def labels (z : Fin m → Bool) (r : ∀ p, Row p) : Fin m ⊕ P → W → Option Bool
  | .inl i, w => if input i = w then some (z i) else none
  | .inr p, w => spec p (r p) w

def Accept (z : Fin m → Bool) : Prop :=
  ∃ r : ∀ p, Row p, Evaluation (labels input spec z r)

/-- Each input chooses its group independently. A single vertex j serves
all the selector edges. Bit zero never reads an input variable. -/
def Transversal (X : A → J → Fin m → Bool) : Prop :=
  ∃ (a : Fin m → A) (j : J) (z : Fin m → Bool) (r : ∀ p, Row p),
    (∀ i i', i ≠ i' → a i = a i') ∧
    (∀ i, z i = true → X (a i) j i = true) ∧
    Compatible (labels input spec z r)

theorem projected (hm : 0 < m) (X : A → J → Fin m → Bool)
    (mono : ∀ z x, (∀ i, z i = true → x i = true) →
      Accept input spec z → Accept input spec x) :
    Transversal input spec X ↔ ∃ a j, Accept input spec (X a j) := by
  constructor
  · rintro ⟨a, j, z, r, same, flags, pairs⟩
    let t : Fin m := ⟨0, hm⟩
    refine ⟨a t, j, mono z _ ?_ ⟨r, (glue _).mp pairs⟩⟩
    intro i hi
    have e : a t = a i := by
      by_cases eq : t = i
      · exact congrArg a eq
      · exact same t i eq
    rw [e]
    exact flags i hi
  · rintro ⟨a, j, r, eval⟩
    exact ⟨fun _ => a, j, X a j, r, fun _ _ _ => rfl, fun _ hi => hi,
      (glue _).mpr eval⟩

def count (v d : Nat) := (v-1)/d + 1

theorem rounded {v d : Nat} (hv : 0 < v) (hd : 0 < d) :
    v ≤ d * count v d ∧ d * count v d < v + d := by
  have lo := (Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self ((v-1)/d))
  have hi := Nat.mul_div_le (v-1) d
  rw [Nat.mul_comm (_ + 1) d, Nat.mul_succ] at lo
  unfold count
  rw [Nat.mul_succ]
  omega

/-- Core size plus padding fits with either parity. g and w count gates
and witness bits. The core estimate includes the output singleton. -/
theorem room {v g w : Nat} (hv : 0 < v) (hm : 0 < m)
    (small : 8*(2*m + 2 + 4*g + 2*w) ≤ v) :
    let R := count v (16*m)
    let S := count v 8
    let T := m + g + w + 2
    let k := (v+1)/2
    T ≤ k ∧ 2*m*R + S + 4*g + 2*w + 1 + (k-T) ≤ v ∧
    v*v ≤ 128*m*(R*S) := by
  obtain ⟨ra, rb⟩ := rounded hv (show 0 < 16*m by omega)
  obtain ⟨sa, sb⟩ := rounded hv (show 0 < 8 by decide)
  dsimp only
  rw [Nat.mul_assoc 16] at rb
  constructor
  · omega
  constructor
  · rw [Nat.mul_assoc 2]
    omega
  · refine Nat.le_trans (Nat.mul_le_mul ra sa) (Nat.le_of_eq ?_)
    rw [show 128 = 16*8 by decide]
    ac_rfl

#print axioms glue
#print axioms projected
#print axioms rounded
#print axioms room

end SelectorCheck
