/- The binary seam equations for any measurement graph. A connected
   piece has one residual bit after subtracting the prescribed disk.
   The PL decomposition into pieces is an input, as are the two local
   coface descriptions. No model of covers or PL topology here. -/
namespace CommonPages

variable {V E T : Type} (left right : E → V) (disk : T → Bool)
  (patch : T → V ⊕ E)

def readBit (x : V → Bool) : V ⊕ E → Bool
  | .inl v => x v
  | .inr e => xor (x (left e)) (x (right e))

def fill (x : V → Bool) (t : T) : Bool :=
  xor (disk t) (readBit left right x (patch t))

def legal (f : T → Bool) : Prop :=
  ∃ r : V ⊕ E → Bool,
    (∀ t, xor (disk t) (f t) = r (patch t)) ∧
    ∀ e, xor (xor (r (.inl (left e))) (r (.inl (right e)))) (r (.inr e)) = false

private theorem cancel (a b : Bool) : xor a (xor a b) = b := by
  cases a <;> cases b <;> rfl

private theorem seam (a b : Bool) : xor a b = false ↔ b = a := by
  cases a <;> cases b <;> decide

theorem exact_image (f : T → Bool) :
    legal left right disk patch f ↔ ∃ x, f = fill left right disk patch x := by
  constructor
  · rintro ⟨r,h,p⟩
    let x := fun v => r (.inl v)
    have eq : ∀ i, r i = readBit left right x i := by
      intro i
      cases i with
      | inl v => rfl
      | inr e => exact (seam _ _).mp (p e)
    refine ⟨x, ?_⟩
    funext t
    unfold fill
    rw [← eq, ← h, cancel]
  · rintro ⟨x,rfl⟩
    refine ⟨readBit left right x, fun t => cancel _ _, ?_⟩
    intro e
    exact (seam _ _).mpr rfl

theorem trace (rep : V ⊕ E → T) (hp : ∀ i, patch (rep i) = i)
    (hd : ∀ i, disk (rep i) = false) (x : V → Bool) (i : V ⊕ E) :
    fill left right disk patch x (rep i) = readBit left right x i := by
  unfold fill
  rw [hd, hp]
  cases readBit left right x i <;> rfl

theorem unique (rep : V ⊕ E → T) (hp : ∀ i, patch (rep i) = i)
    (hd : ∀ i, disk (rep i) = false) (x y : V → Bool)
    (eq : fill left right disk patch x = fill left right disk patch y) : x = y := by
  funext v
  change readBit left right x (.inl v) = readBit left right y (.inl v)
  rw [← trace left right disk patch rep hp hd x, eq, trace left right disk patch rep hp hd y]

#print axioms exact_image
#print axioms trace
#print axioms unique
end CommonPages
