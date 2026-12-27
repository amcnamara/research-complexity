import Std
namespace ProductSeparation

variable {I X : Type}

/-- One datum per coordinate. Holes are allowed. -/
def covers (z : I → X → Prop) (t : (I → X) → Prop) :=
  ∀ x, (∀ i, z i (x i)) → t x

def excludes (y : I → X → Prop) (t : (I → X) → Prop) :=
  ∀ x, t x → ∀ i, ¬ y i (x i)

/-- Specify positive core tuples by one occupied positive position, and
    test a tuple with empty positions filled by designated negatives. -/
def decode (d : I → X) (x : I → Option X) := fun i => (x i).getD (d i)
def hit (y : I → X → Prop) (x : I → Option X) :=
  ∃ i v, x i = some v ∧ y i v
def below (x x' : I → Option X) :=
  ∀ i v, x i = some v → x' i = some v

theorem productCoverage {z : I → X → Prop} {t : (I → X) → Prop}
    (c : covers z t) (d : I → X) (ok : ∀ i, z i (d i))
    (x : I → Option X) (neg : ∀ i v, x i = some v → z i v) :
    t (decode d x) := by
  apply c
  intro i
  unfold decode
  cases e : x i with
  | none => exact ok i
  | some v => exact neg i v e

/-- Exact role of the exclusion on arbitrary tuples, including holes. -/
theorem orderIff (y : I → X → Prop) (t : (I → X) → Prop) (d : I → X) :
    excludes y t ↔ ∀ x x', below x x' → hit y x → ¬t (decode d x') := by
  constructor
  · intro h x x' ord yes no
    obtain ⟨i,v,on,pos⟩ := yes
    have ne := h _ no i
    rw [decode,ord i v on] at ne
    exact ne pos
  · intro h x no i yes
    let z := fun i => some (x i)
    have eq : decode d z = x := by funext j; rfl
    exact h z z (fun _ _ p => p) ⟨i,x i,rfl,yes⟩ (eq.symm ▸ no)

theorem ordinarySlice {y z : I → X → Prop} {t : (I → X) → Prop}
    (c : covers z t) (e : excludes y t) (d : I → X) (ok : ∀ i, z i (d i))
    (i : I) (value : X) (f : I → X) (same : f i = value)
    (other : ∀ j, j ≠ i → f j = d j) :
    (y i value → ¬t f) ∧ (z i value → t f) := by
  constructor
  · intro p h
    exact e _ h i (same.symm ▸ p)
  intro n
  apply c
  intro j
  by_cases ji : j = i
  · subst j
    exact same.symm ▸ n
  rw [other j ji]
  exact ok j

theorem recoverFromRecords {W : Type} (a b : X → W → Prop) (enc : X → I)
    (decision : I → Prop) (pos : ∀ x w, a x w → decision (enc x))
    (neg : ∀ x w, b x w → ¬decision (enc x)) (x : X) :
    ((∃ w, a x w) → decision (enc x)) ∧ ((∃ w, b x w) → ¬decision (enc x)) := by
  constructor
  · rintro ⟨w,p⟩
    exact pos x w p
  rintro ⟨w,n⟩
  exact neg x w n

#print axioms productCoverage
#print axioms orderIff
#print axioms ordinarySlice
#print axioms recoverFromRecords
end ProductSeparation
