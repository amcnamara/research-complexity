import Std.Tactic
namespace SignMasks
variable {V : Type}
abbrev Word (V : Type) := V → Bool
def leBits (x y : Word V) := ∀ i, x i = true → y i = true
def neg (x : Word V) : Word V := fun i => !(x i)
def clear (x t : Word V) : Word V := fun i => x i && !(t i)

/- H has separate positive and negative raw ports on the chosen coordinates.
   All other inputs and the formal word are fixed. -/
theorem implicitUnion (H : Word V → Word V → Prop)
    (restore : ∀ y t u, leBits t u → H y t → H y u)
    (x : Word V) (gate : Word V → Prop) :
    (∃ t, gate (clear x t) ∧ H (clear x t) t) ↔
    (∃ z, leBits z x ∧ gate z ∧ H z (neg z)) := by
  constructor
  · rintro ⟨t, ok, h⟩
    refine ⟨clear x t, ?_, ok, restore _ _ _ ?_ h⟩
    · intro i hi
      exact (Bool.and_eq_true_iff.mp hi).1
    · intro i hi
      simp [neg, clear, hi]
  · rintro ⟨z, sub, ok, h⟩
    have eq : clear x (neg z) = z := by
      funext i
      cases hz : z i with
      | true => simp [clear, neg, hz, sub i hz]
      | false => simp [clear, neg, hz]
    refine ⟨neg z, ?_⟩
    rw [eq]
    exact ⟨ok, h⟩

/- Raise just the relaxed coordinates to the actual input, keeping
   the ports fixed, whenever the residual test permits doing this. -/
def raiseOn (t x z : Word V) : Word V :=
  fun i => if t i then x i else z i

theorem liftPorts {P : Type} (x t : Word V) (ports : Word V → P)
    (gate : Word V → Prop) (test : Word V → P → Prop)
    (guardUp : ∀ y z, leBits y z → gate y → gate z)
    (relax : ∀ z, leBits z x → test z (ports z) → test z (ports (raiseOn t x z)))
    (restore : ∀ z p, leBits z x → test z p → test (raiseOn t x z) p) :
    (∃ z, leBits z x ∧ gate z ∧ test z (ports (raiseOn t x z))) ↔
    (∃ z, leBits z x ∧ gate z ∧ test z (ports z)) := by
  constructor
  · rintro ⟨z, sub, ok, h⟩
    refine ⟨raiseOn t x z, ?_, guardUp z _ ?_ ok, restore _ _ sub h⟩
    · intro i hi
      cases e : t i with
      | true => simpa [raiseOn, e] using hi
      | false => exact sub i (by simpa [raiseOn, e] using hi)
    · intro i hi
      cases e : t i with
      | true => simpa [raiseOn, e] using sub i hi
      | false => simpa [raiseOn, e] using hi
  · rintro ⟨z, sub, ok, h⟩
    exact ⟨z, sub, ok, relax _ sub h⟩

/- At a jump the mask is disjoint from the input. The sharp example's
   two threshold tests force every absent member of the block into it. -/
theorem forced (x t : Word V) (labels : List V)
    (away : ∀ i, x i = true → t i = false)
    (j : Nat) (inPos : j ≤ labels.countP x)
    (inNeg : labels.length - j ≤ labels.countP t) :
    ∀ i ∈ labels, t i = neg x i := by
  have count : ∀ l : List V, l.countP x + l.countP t ≤ l.length := by
    intro l
    induction l with
    | nil => exact Nat.le_refl 0
    | cons i l ih =>
      rw [List.countP_cons, List.countP_cons, List.length_cons]
      cases h : x i with
      | true => rw [away i h]; simp; omega
      | false => simp; split <;> omega
  have exactCount : labels.countP x + labels.countP t = labels.length :=
    Nat.le_antisymm (count labels) (by omega)
  clear inPos inNeg
  induction labels with
  | nil => simp
  | cons i l ih =>
    have bound := count l
    rw [List.countP_cons, List.countP_cons, List.length_cons] at exactCount
    cases h : x i <;> cases e : t i <;>
      simp [h, e] at exactCount <;> try omega
    · intro a ha
      rcases List.mem_cons.mp ha with rfl | ha
      · simp [neg, h, e]
      · exact ih (by omega) a ha
    · intro a ha
      rcases List.mem_cons.mp ha with rfl | ha
      · simp [neg, h, e]
      · exact ih (by omega) a ha
    · rw [away i h] at e
      contradiction

#print axioms implicitUnion
#print axioms liftPorts
#print axioms forced
end SignMasks
