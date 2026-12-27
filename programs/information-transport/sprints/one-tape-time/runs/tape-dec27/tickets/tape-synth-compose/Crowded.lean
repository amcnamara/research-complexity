import Routes

/- One exceptional tile in short.md. The tape-specific splice supplies the
   accepted mixed words in fixedOnRecord. Coordinates in different filler
   slots are separate seed bits in the construction. -/

namespace TapeCompose

variable {B W Key : Type}

def here (a : Nat) (labels : Nat → Nat) : Nat :=
  if labels 1 = a then 1 else 0

def keep (a n : Nat) (labels : Nat → Nat) : Nat :=
  if labels 1 = a ∧ turns labels n = 0 then 1 else 0

/-- Blocks are indexed from the tag at offset 0 through offset n.
    The representative is at offset 1. Charge nonconstant blocks to
    internal label changes, once per block. -/
theorem manyBlocks (blocks : List B) (labels : B → Nat → Nat)
    (a n c : Nat)
    (crowded : blocks.length < 2 * tally blocks (fun b => here a (labels b)))
    (few : tally blocks (fun b => turns (labels b) n) ≤ c) :
    blocks.length / 2 - c ≤ tally blocks (fun b => keep a n (labels b)) := by
  have cost : tally blocks (fun b => here a (labels b)) ≤
      tally blocks (fun b => keep a n (labels b) + turns (labels b) n) := by
    apply mono
    intro b _
    unfold here keep
    split <;> split <;> omega
  rw [plus] at cost
  omega

theorem keptLabel (a n : Nat) (labels : Nat → Nat) (h : 1 ≤ n)
    (kept : keep a n labels = 1) (i : Fin (n+1)) : labels i.val = a := by
  unfold keep at kept
  split at kept
  · rename_i good
    have r := portBound labels 1 n h
    have p := portBound labels i n (Nat.le_of_lt_succ i.isLt)
    rw [good.2] at r p
    unfold change at r p
    split at r <;> split at p <;> omega
  · contradiction

/-- For each of the f filler slots in a kept block, an accepting splice
    takes its early bit from x and the later copy from y. The condition
    on accepted words forces equality within the whole refined record. -/
theorem fixedOnRecord (a n f : Nat) (h : 1 ≤ n)
    (labels : B → Nat → Nat) (loc : B → Fin f → Fin (n+1))
    (early late : W → B → Fin f → Bool) (accept : W → Prop) (code : W → Key)
    (valid : ∀ z, accept z → ∀ b i, early z b i = late z b i)
    (mix : ∀ x y, accept x → accept y → code x = code y →
      ∃ z, accept z ∧ (∀ b i, labels b (loc b i).val = a → early z b i = early x b i) ∧
        (∀ b i, late z b i = late y b i))
    (x y : W) (hx : accept x) (hy : accept y) (eq : code x = code y)
    (b : B) (hb : keep a n (labels b) = 1) (i : Fin f) :
    early x b i = early y b i := by
  obtain ⟨z, hz, first, second⟩ := mix x y hx hy eq
  exact (first b i (keptLabel a n (labels b) h hb (loc b i))).symm.trans
    ((valid z hz b i).trans ((second b i).trans (valid y hy b i).symm))

theorem fillerCount (blocks : List B) (labels : B → Nat → Nat)
    (a n c k : Nat)
    (crowded : blocks.length < 2 * tally blocks (fun b => here a (labels b)))
    (few : tally blocks (fun b => turns (labels b) n) ≤ c) :
    9 * (k - 1) * (blocks.length / 2 - c) ≤
      tally blocks (fun b => 9 * (k - 1) * keep a n (labels b)) := by
  rw [scale]
  exact Nat.mul_le_mul_left _ (manyBlocks blocks labels a n c crowded few)

#print axioms manyBlocks
#print axioms keptLabel
#print axioms fixedOnRecord
#print axioms fillerCount

end TapeCompose
