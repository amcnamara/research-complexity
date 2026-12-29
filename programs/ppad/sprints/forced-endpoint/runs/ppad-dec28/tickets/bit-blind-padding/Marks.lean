import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Card

/- The two marks land on the same orbit iff the seed sees the event.
   The event is tested before each step. No property of the event is assumed. -/
namespace Detached

variable {A : Type} (T : Equiv.Perm A) (event : A → Bool) (Q : ℕ)

def step : Equiv.Perm (A × ZMod Q) where
  toFun z := (T z.1, z.2 + ↑(event z.1).toNat)
  invFun z := (T.symm z.1, z.2 - ↑(event (T.symm z.1)).toNat)
  left_inv z := by simp
  right_inv z := by simp

def forward : ℕ → Equiv.Perm (A × ZMod Q)
  | 0 => Equiv.refl _
  | k+1 => (step T event Q).trans (forward k)

def hits : ℕ → A → ℕ
  | 0, _ => 0
  | k+1, a => (event a).toNat + hits k (T a)

theorem counter (k : ℕ) (a : A) (c : ZMod Q) :
    (forward T event Q k (a,c)).2 = c + ↑(hits T event k a) := by
  induction k generalizing a c with
  | zero => simp [forward, hits]
  | succ k ih =>
    change (forward T event Q k (T a, c + ↑(event a).toNat)).2 = _
    rw [ih, hits, Nat.cast_add, add_assoc]

theorem hits_le (k : ℕ) (a : A) : hits T event k a ≤ k := by
  induction k generalizing a with
  | zero => simp [hits]
  | succ k ih =>
    have h := ih (T a)
    rw [hits]
    cases event a <;> simp <;> omega

theorem no_wrap (k : ℕ) (a : A) (hk : k < Q) :
    (forward T event Q k (a,0)).2 ≠ 0 ↔ hits T event k a ≠ 0 := by
  rw [counter, zero_add]
  apply not_congr
  constructor
  · intro h
    have hv := ZMod.val_natCast_of_lt ((hits_le T event k a).trans_lt hk)
    simpa [h] using hv.symm
  · intro h
    simp [h]

variable [Fintype A] [DecidableEq A] [NeZero Q]

def marked : Finset (A × ZMod Q) :=
  Finset.univ.filter fun z => z.2 ≠ 0

def touched (k : ℕ) (a : A) : Finset (A × ZMod Q) :=
  insert (a,0) ((marked (A := A) Q).map (forward T event Q k).symm.toEmbedding)

theorem overlap (k : ℕ) (a : A) (hk : k < Q) :
    (touched T event Q k a).card + (if hits T event k a ≠ 0 then 1 else 0)
      = (marked (A := A) Q).card + 1 := by
  let s := (marked (A := A) Q).map (forward T event Q k).symm.toEmbedding
  have hmem : (a,0) ∈ s ↔ hits T event k a ≠ 0 := by
    unfold s
    rw [Finset.mem_map_equiv, Equiv.symm_symm]
    simpa [marked] using no_wrap T event Q k a hk
  have hc : s.card = (marked (A := A) Q).card := Finset.card_map _
  unfold touched
  rw [← hc]
  by_cases h : (a,0) ∈ s
  · rw [Finset.insert_eq_of_mem h, if_pos (hmem.mp h)]
  · rw [Finset.card_insert_of_not_mem h, if_neg (mt hmem.mpr h), Nat.add_zero]

#print axioms counter
#print axioms hits_le
#print axioms no_wrap
#print axioms overlap
end Detached
