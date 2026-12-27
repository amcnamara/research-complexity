import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Perm

/- Positions are indexed by a pair number and a side. A labelling is a
   bijection onto an initial segment, with labels shifted down by one. -/
namespace PathCheck

variable {I : Type} {v : ℕ}

abbrev Lab (I : Type) (v : ℕ) := (I × Bool) ≃ Fin v

def readBits (p : Lab I v) (i : I) : Bool :=
  decide (p (i, false) < p (i, true))

def flipAt (s : I → Bool) : Equiv.Perm (I × Bool) where
  toFun x := (x.1, if s x.1 then !x.2 else x.2)
  invFun x := (x.1, if s x.1 then !x.2 else x.2)
  left_inv := by rintro ⟨i, b⟩; cases h : s i <;> simp [h]
  right_inv := by rintro ⟨i, b⟩; cases h : s i <;> simp [h]

def writeBits (p : Lab I v) (w : I → Bool) : Lab I v :=
  (flipAt (fun i => decide (readBits p i ≠ w i))).trans p

theorem read_write (p : Lab I v) (w : I → Bool) :
    readBits (writeBits p w) = w := by
  funext i
  have hne : p (i, false) ≠ p (i, true) := p.injective.ne (by simp)
  rcases lt_or_gt_of_ne hne with h | h <;> cases hw : w i <;>
    simp [writeBits, readBits, flipAt, h, not_lt_of_gt h, hw]

theorem restore (p : Lab I v) (w : I → Bool) :
    writeBits (writeBits p w) (readBits p) = p := by
  change (flipAt (fun i => decide (readBits (writeBits p w) i ≠ readBits p i))).trans
    (writeBits p w) = p
  rw [read_write]
  apply Equiv.ext
  rintro ⟨i, b⟩
  cases h : readBits p i <;> cases g : w i <;> simp [writeBits, flipAt, h, g]

/-- Exchange the comparison word with a free word, keeping each unordered pair. -/
def exchange (P : (I → Bool) → Prop) :
    ({p : Lab I v // P (readBits p)} × (I → Bool)) ≃
    (Lab I v × {w : I → Bool // P w}) where
  toFun x := (writeBits x.1.val x.2, ⟨readBits x.1.val, x.1.property⟩)
  invFun y := (⟨writeBits y.1 y.2.val, by rw [read_write]; exact y.2.property⟩, readBits y.1)
  left_inv := by
    rintro ⟨⟨p, hp⟩, w⟩
    exact Prod.ext (Subtype.ext (restore p w)) (read_write p w)
  right_inv := by
    rintro ⟨p, ⟨w, hw⟩⟩
    exact Prod.ext (restore p w) (Subtype.ext (read_write p w))

theorem exact_count [Fintype I] [DecidableEq I] (P : (I → Bool) → Prop) [DecidablePred P] :
    Fintype.card {p : Lab I v // P (readBits p)} * 2 ^ Fintype.card I =
      Fintype.card (Lab I v) * Fintype.card {w : I → Bool // P w} := by
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_bool] using
    Fintype.card_congr (exchange (v := v) P)

abbrev Index (m k : ℕ) := Option (Fin m ⊕ Fin k)
abbrev Payload (m k : ℕ) := (Fin m → Bool) × (Fin k → Bool)

variable {m k : ℕ}

def extract (w : Index m k → Bool) : Payload m k :=
  (fun i => w (some (.inl i)), fun j => w (some (.inr j)))

def gate (B : Payload m k → Bool) (w : Index m k → Bool) : Prop :=
  w none = true ∧ B (extract w) = true

instance (B : Payload m k → Bool) : DecidablePred (gate B) :=
  fun _ => instDecidableAnd

def pack (z : Payload m k) : Index m k → Bool
  | none => true
  | some (.inl i) => z.1 i
  | some (.inr j) => z.2 j

def dropGate (B : Payload m k → Bool) :
    {w : Index m k → Bool // gate B w} ≃ {z : Payload m k // B z = true} where
  toFun w := ⟨extract w.val, w.property.2⟩
  invFun z := ⟨pack z.val, rfl, z.property⟩
  left_inv := by
    intro w
    apply Subtype.ext
    funext i
    match i with
    | none => exact w.property.1.symm
    | some (.inl _) => rfl
    | some (.inr _) => rfl
  right_inv := by intro z; rfl

/-- At the supported size the fraction is the accepted payload count
    divided by the number of all comparison words, including the gate. -/
theorem path_count (B : Payload m k → Bool) :
    Fintype.card {p : Lab (Index m k) (2 * (1 + m + k)) // gate B (readBits p)} *
      2 ^ (1 + m + k) =
    Fintype.card (Lab (Index m k) (2 * (1 + m + k))) *
      Fintype.card {z : Payload m k // B z = true} := by
  have h := exact_count (v := 2 * (1 + m + k)) (gate B)
  have hc : Fintype.card (Index m k) = 1 + m + k := by
    simp only [Index, Fintype.card_option, Fintype.card_sum, Fintype.card_fin]
    omega
  rw [hc, Fintype.card_congr (dropGate B)] at h
  exact h

#print axioms path_count

end PathCheck
